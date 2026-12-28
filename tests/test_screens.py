"""The screens in Brazilian Portuguese: who sees them, and that nothing but known words is changed."""

import contextlib
import io
import os
import re
from pathlib import Path
from unittest import mock

from fuck_data_brokers import cli, pages, person, prompts, replies, screens, storage, tracker

from .support import FdbCase


class ScreenTests(FdbCase):
    def setUp(self):
        super().setUp()
        os.environ.pop('FDB_LANG')
        self.addCleanup(screens.STATE.update, on=False)

    def resident(self, place='brazil'):
        person.set_profile(self.state, 'Avery Exampleton', 'avery@example.com', 'Curitiba', 'PR', '', place)
        self.state['brokers'] = {'more-dados': {'name': 'Dados Exemplo Ltda', 'email': 'dpo@dados.example', 'website': '', 'rights_url': '', 'source': 'test', 'language': 'pt'}}

    def test_brazil_sees_portuguese_and_everyone_else_english(self):
        for place, language, asked, shown in [('brazil', '', '', True), ('brazil', 'en', '', False), ('uk', '', '', False), ('uk', '', 'pt', True), ('brazil', '', 'en', False)]:
            with self.subTest(place=place, language=language, asked=asked), mock.patch.dict(os.environ, {'FDB_LANG': asked}):
                screens.use({'profile': {'place': place, 'language': language}})
                self.assertEqual(screens.STATE['on'], shown)
        for here, shown in [('Portuguese_Brazil', True), ('pt_BR', True), ('pt_PT', False), ('en_US', False), (None, False)]:
            with mock.patch('locale.getlocale', return_value=(here, None)), mock.patch.dict(os.environ, {'LANG': '', 'LC_ALL': '', 'LC_MESSAGES': ''}):
                screens.use({})
                self.assertEqual(screens.STATE['on'], shown, here)

    def test_an_unknown_line_and_a_changing_part_are_left_as_they_are(self):
        screens.STATE['on'] = True
        self.assertEqual(screens.say('A brand new message.'), 'A brand new message.')
        self.assertEqual(screens.say('\n  Sent: Get started Ltda <a@example.com>\nThe clock is running. They hate that.'), '\n  Enviadas: Get started Ltda <a@example.com>\nO prazo está correndo. Elas detestam isso.')
        self.assertEqual(screens.say(None), None)

    def test_every_translation_keeps_its_changing_parts_and_its_links(self):
        for table in (screens.LINES, screens.MEANINGS):
            for english, portuguese in table.items():
                with self.subTest(english=english):
                    self.assertEqual(english.count('{}'), portuguese.count('{}'))
                    self.assertEqual(re.findall(r'https?://\S+', english), re.findall(r'https?://\S+', portuguese))
        meanings = {text for kind, text in replies.MEANING.items()}
        self.assertEqual(set(screens.MEANINGS), meanings, 'a changed meaning needs its translation changed too')
        tips = [text for places, text in person.MORE if 'brazil' in places]
        self.assertTrue(tips and all(text in screens.LINES for text in tips))

    def test_yes_can_be_said_in_portuguese_and_s_still_sends(self):
        screens.STATE['on'] = True
        with mock.patch('builtins.input', return_value='s') as asked:
            self.assertEqual(prompts.ask('Write to them anyway? (y/N)'), 'y')
            self.assertEqual(asked.call_args[0][0], 'Escrever para elas mesmo assim? (s/N): ')
            self.assertEqual(prompts.ask('S to send these emails and prepare forms, D for drafts and forms only, Enter to cancel'), 's')
            self.assertTrue(prompts.confirm_quit())

    def test_the_send_page_is_translated_around_the_letter_and_never_inside_it(self):
        self.resident()
        tracker.prepare(self.state, 1)
        english = Path(pages.write_send_page(self.state)).read_text(encoding='utf-8')
        screens.use(self.state)
        portuguese = Path(pages.write_send_page(self.state)).read_text(encoding='utf-8')
        letter = re.compile(r'<pre>.*?</pre>', re.S)
        self.assertEqual(letter.findall(english), letter.findall(portuguese))
        self.assertIn('>Copiar carta<', portuguese)
        self.assertIn('<h1>1 carta para enviar</h1>', portuguese)
        self.assertNotRegex(letter.sub('', portuguese), r'>(?:Copy|Open)')

    def test_a_command_speaks_portuguese_to_a_person_in_brazil(self):
        self.resident()
        storage.save(self.state)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cli.main(['chase'])
        self.assertIn('Ninguém para cobrar hoje.', out.getvalue())
