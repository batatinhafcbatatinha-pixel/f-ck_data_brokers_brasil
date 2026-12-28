"""The Brazilian letters: who gets them, what they quote, and that our own words are never read as the company's."""

import contextlib
import io
from pathlib import Path
from unittest import mock

from fuck_data_brokers import cli, clock, laws, person, portuguese, registry, replies, roster, storage, templates, tracker

from .support import FdbCase

SHOWN = Path(__file__).resolve().parents[1] / 'docs' / 'carta-brasileira.md'
GREETING = 'Ao Encarregado pelo Tratamento de Dados Pessoais'


class PortugueseLetterTests(FdbCase):
    def setUp(self):
        super().setUp()
        self.live_in('brazil')
        broker = {'website': '', 'rights_url': '', 'source': 'test'}
        self.state['brokers'] = {'more-dados': {**broker, 'name': 'Dados Exemplo Ltda', 'email': 'dpo@dados.example', 'language': 'pt', 'only': ['brazil']},
                                 'more-world': {**broker, 'name': 'World Data Inc', 'email': 'privacy@world.example'}}

    def live_in(self, place, **more):
        person.set_profile(self.state, 'Avery Exampleton', 'avery@example.com', 'Curitiba', 'PR', 'Brasil' if place == 'brazil' else '', place, **more)

    def sent(self, key='more-dados'):
        tracker.prepare(self.state, 9)
        request = next(r for r in self.state['requests'].values() if r['broker'] == key)
        tracker.mark_sent(self.state, [request['ref']])
        return request

    def test_the_page_shows_the_letter_that_goes_out(self):
        page = SHOWN.read_text(encoding='utf-8')
        subject, body = portuguese.first_letter({'name': '[Nome completo]', 'email': '[E-mail]'}, {'name': '[Empresa]'}, '[Referência]', '[Cidade, estado e país, se informados]')
        self.assertTrue(page.endswith('## Assunto\n\n' + subject + '\n\n## Carta\n\n' + body + '\n'))
        self.assertIn('planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm', page)

    def test_brazil_writes_to_brazilian_companies_in_portuguese_and_to_others_in_english(self):
        tracker.prepare(self.state, 9)
        body = {r['broker']: r['body'] for r in self.state['requests'].values()}
        self.assertTrue(body['more-dados'].startswith(GREETING))
        for words in ('Lei nº 13.709/2018', 'art. 19, II', 'art. 18, IV', 'art. 18, VI e IX', 'art. 18, VII', 'art. 18, § 2º', 'art. 18, § 4º', 'art. 18, § 6º',
                      '  E-mail: avery@example.com', 'Curitiba, PR, Brasil', 'Cadastro Positivo'):
            self.assertIn(words, body['more-dados'])
        self.assertNotIn('CPF', body['more-dados'], 'the letter never carries or offers it')
        self.assertIn("Brazil's General Data Protection Law", body['more-world'])

    def test_every_later_letter_is_in_portuguese_too(self):
        request = self.sent()
        profile, broker = self.state['profile'], self.state['brokers']['more-dados']
        letters = [templates.reminder_letter(profile, broker, 'lgpd', request), templates.partial_letter(profile, broker, request, 'done', ['a@example.org']),
                   templates.search_again_letter(profile, broker, request, ['a@example.org'])]
        letters += [templates.answer_letter(profile, broker, 'lgpd', request, kind) for kind in templates.ANSWERS]
        letters.append(templates.final_notice(profile, broker, 'lgpd', request))
        self.assertEqual(set(portuguese.ANSWERS), set(templates.ANSWERS))
        for subject, body in letters:
            self.assertEqual(subject, 'Re: ' + request['subject'])
            self.assertTrue(body.startswith(GREETING) and body.endswith('Avery Exampleton'))
            self.assertNotRegex(body, r'\b(?:request|please|privacy)\b')
        self.assertIn('Agência Nacional de Proteção de Dados (ANPD)', letters[-1][1])
        year, month, day = clock.day(clock.now() + laws.NOTICE_DAYS * clock.DAY).split('-')
        self.assertIn('até ' + day + '/' + month + '/' + year, letters[-1][1])

    def test_our_own_words_quoted_back_are_never_read_as_the_companys(self):
        request = self.sent()
        quoted = '\n\n' + '\n'.join('> ' + line for line in request['body'].splitlines())
        self.assertEqual(replies.read_reply(self.state, request['ref'], 'Bom dia.' + quoted)['kind'], 'unclear')
        self.assertEqual(replies.read_reply(self.state, request['ref'], 'Your data has been deleted.' + quoted)['kind'], 'done')

    def test_a_confirmation_for_one_address_asks_about_the_other(self):
        self.live_in('brazil', email2='other@example.org')
        request = self.sent()
        answer = replies.read_reply(self.state, request['ref'], 'Your data for avery@example.com has been deleted.')['answer']
        self.assertEqual(answer['kind'], 'partial')
        self.assertIn('não mencionou: other@example.org.', answer['body'])

    def test_english_is_one_command_away_and_back(self):
        def choose(language):
            storage.save(self.state)
            with mock.patch.object(roster, 'keep_current'), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                code = cli.main(['setup', '--language', language])
            self.state = storage.load()
            return code, next((r['body'] for r in self.state['requests'].values() if r['broker'] == 'more-dados'), '')
        tracker.prepare(self.state, 9)
        self.assertTrue(choose('en')[1].startswith('To the privacy contact'))
        self.live_in('brazil')
        self.assertEqual(self.state['profile']['language'], 'en', 'entering details again keeps the choice')
        self.assertTrue(choose('pt')[1].startswith(GREETING))
        self.live_in('uk')
        self.assertNotEqual(choose('pt')[0], 0)

    def test_a_form_that_demands_an_id_becomes_a_portuguese_letter(self):
        broker = self.state['brokers']['more-dados']
        broker.update(email='', rights_url='https://dados.example/titular')
        request = tracker.prepare_forms(self.state, 1)[0]
        self.assertTrue(request['subject'].startswith(portuguese.FORM_TITLE))
        self.assertIn('Com base no art. 18 da LGPD', request['body'])
        broker['email'] = 'dpo@dados.example'
        tracker.form_demands_id(self.state, request['ref'])
        self.assertEqual(request['body'].count(portuguese.ID_WALL), 1)
        self.live_in('brazil', email2='other@example.org')
        tracker.redraft(self.state)
        self.assertEqual(request['body'].count(portuguese.ID_WALL), 1, 'and still when it is written again')
        self.assertIn('Outro e-mail: other@example.org', request['body'])

    def test_every_shipped_brazilian_company_is_written_to_in_portuguese(self):
        registry.MORE_LIST = self.more
        local = [b for b in registry.read_more().values() if b.get('only') == ['brazil']]
        self.assertGreaterEqual(len(local), 6)
        self.assertTrue(all(b.get('language') == 'pt' for b in local))
