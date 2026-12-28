"""Replies written in Portuguese, read by meaning. These are made-up examples, not letters from a company."""

import time

from fuck_data_brokers import replies

from .support import FdbCase

READ = {
    'done': ['Prezado titular, informamos que seus dados pessoais foram excluídos de nossa base. Caso tenha dúvidas, entre em contato.',
             'Olá! Seus dados foram definitivamente eliminados dos nossos sistemas e não serão mais utilizados.',
             'Confirmamos que realizamos a exclusão definitiva dos seus dados pessoais, conforme o art. 18 da LGPD.',
             'Informamos que excluimos todos os seus dados da nossa plataforma. Não é necessário enviar nenhum documento.',
             'Após análise da sua solicitação, a eliminação dos seus dados cadastrais foi concluída em 10/12/2026.'],
    'no_record': ['Prezada, não localizamos dados pessoais vinculados ao seu nome em nossas bases.',
                  'Informamos que não possuímos nenhum registro em nome de Avery Exampleton. Atenciosamente, equipe de privacidade, seus dados importam.',
                  'Após busca, não foram encontrados dados pessoais do titular em nossos sistemas.',
                  'Nao foi possivel localizar cadastro com seu nome e e-mail em nossa base de dados.'],
    'wants_id': ['Para prosseguir com a sua solicitação, envie uma cópia do seu RG ou CNH.', 'Precisamos que você envie um documento de identificação com foto para excluir os dados.',
                 'Seus dados foram excluídos? Para confirmar, solicitamos o envio de uma selfie com documento.'],
    'use_form': ['Prezado titular, para exercer seus direitos, preencha o formulário em https://dados.example/lgpd.', 'Sua solicitação deve ser feita pelo nosso portal de privacidade.',
                 'Não é possível atender o pedido por e-mail, sendo necessário acessar o canal de privacidade para excluir os dados.'],
    'wants_details': ['Para localizar seus dados, por favor informe seu CPF.', 'Precisamos confirmar sua identidade antes de excluir os dados. Informe a data de nascimento.',
                      'Não localizamos seus dados. Poderia nos informar o CPF para uma nova busca?'],
    'click_link': ['Recebemos sua solicitação. Para confirmar o pedido, clique no link abaixo.', 'Acesse o link para validar sua solicitação de exclusão de dados.'],
    'refused': ['Informamos que não podemos excluir seus dados, pois o tratamento tem como base a proteção do crédito.', 'Sua solicitação de exclusão dos dados foi indeferida.',
                'Seus dados serão mantidos com fundamento no legítimo interesse da empresa, conforme pedido analisado.'],
    'moved': ['Para tratar dos seus dados, encaminhe sua solicitação para privacidade@dados.example.'],
    'suppressed': ['Informamos que bloqueamos seus dados para uso comercial.', 'Seus dados foram removidos da nossa lista de marketing.'],
    'received': ['Recebemos a sua solicitação e retornaremos em até 15 dias com os seus dados.', 'Resposta automática: sua mensagem foi recebida. Seu pedido está em análise.'],
    'bounced': ['Sua mensagem não pôde ser entregue. O endereço de e-mail não foi encontrado. Verifique os dados.'],
}
# None of these says the data is gone, or that nothing is held.
LEFT_OPEN = ['Seus dados serão excluídos em até 15 dias.', 'Seus dados ainda não foram excluídos.', 'Seus dados não foram excluídos de nossa base.',
             'Seus dados foram excluídos, exceto os necessários para cumprir obrigação legal.', 'Seus dados foram parcialmente excluídos do cadastro.',
             'Seus dados foram excluídos, mas mantivemos o CPF do titular.', 'Caso seus dados tenham sido localizados, eles foram excluídos.',
             'Não localizamos a sua solicitação de exclusão de dados.', 'Não localizamos dados vinculados ao e-mail informado por você.',
             'Não possuímos seus dados bancários.', 'Não localizamos outros dados além do seu nome.', 'Não temos obrigação de excluir os seus dados.',
             'Sem o seu nome completo não encontramos dados do titular.', 'Vamos excluir seus dados.', 'Alguns dos seus dados foram removidos.',
             'Seus dados podem ser excluídos a qualquer momento.', 'Solicitamos que os seus dados foram excluídos?', 'Não identificamos irregularidade no uso dos dados do titular.']


class PortugueseReplyTests(FdbCase):
    def test_what_a_reply_says_is_read_by_meaning(self):
        for kind, texts in READ.items():
            for text in texts:
                with self.subTest(kind=kind, text=text):
                    self.assertEqual(replies.classify(text), kind)

    def test_nothing_short_of_a_plain_confirmation_closes_a_request(self):
        for text in LEFT_OPEN:
            with self.subTest(text=text):
                self.assertNotIn(replies.classify(text), ('done', 'no_record', 'suppressed'))

    def test_a_demand_in_portuguese_beats_a_confirmation_in_english(self):
        self.assertEqual(replies.classify('Your data has been deleted. Para concluir o pedido sobre seus dados, envie uma cópia do seu RG.'), 'wants_id')

    def test_an_automatic_reply_refuses_nothing(self):
        self.assertEqual(replies.classify('Não podemos atender sua solicitação sobre dados neste momento.', automatic=True), 'received')

    def test_portuguese_mail_headers_are_no_answer_about_an_address(self):
        import re
        for line in ('De: a@example.com Enviada em: 3 de dezembro', 'De: a@example.com Para: b@example.org', 'Em 3 de dez., a@example.com escreveu:'):
            self.assertRegex(line, re.compile(replies.QUOTED_SENDER, re.I))

    def test_a_long_portuguese_reply_with_no_full_stops_is_read_quickly(self):
        started = time.monotonic()
        for words in ('não localizamos seus dados foram ', 'informe os dados do titular nao ', 'a exclusao dos seus dados foi '):
            replies.portuguese_replies.read(words * 3000)
        self.assertLess(time.monotonic() - started, 20)
