"""The Brazilian letters. Every request under the LGPD to a company that works in Portuguese is written here.

The words between quotation marks are the law's own: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm
docs/carta-brasileira.md shows the first letter beside each article it uses, and a test compares the two."""

from . import clock, person


LAW = 'lgpd'
REGULATOR = 'a Agência Nacional de Proteção de Dados (ANPD)'
SUBJECT = 'Requerimento de titular de dados (LGPD, art. 18): eliminação e oposição ['
FORM_TITLE = 'Requerimento de titular de dados (LGPD, art. 18)'
REQUEST = (
    'Este é um requerimento expresso sobre os meus próprios dados pessoais, feito com base no art. 18 da Lei Geral de Proteção de Dados Pessoais (LGPD, Lei nº 13.709/2018). Solicito que a empresa:',
    '1. Confirme se trata dados pessoais meus e informe quais são, além da "origem dos dados", dos "critérios utilizados" e da "finalidade do tratamento", no prazo de até 15 (quinze) dias previsto no art. 19, II (art. 18, I e II).\n'
    '2. Elimine os dados pessoais tratados com o meu consentimento, que revogo neste ato (art. 18, VI e IX, e art. 8º, § 5º).\n'
    '3. Anonimize, bloqueie ou elimine os "dados desnecessários, excessivos ou tratados em desconformidade" com a Lei (art. 18, IV).\n'
    '4. Informe com quais entidades públicas e privadas compartilhou os meus dados (art. 18, VII) e avise esses agentes, "de maneira imediata", para que repitam o mesmo procedimento (art. 18, § 6º).',
    'Também me oponho, nos termos do art. 18, § 2º, ao tratamento realizado sem o meu consentimento em descumprimento à Lei. Peço que cessem a venda, a publicação e o compartilhamento dos meus dados e o uso deles para marketing, prospecção e enriquecimento de cadastros.',
    'Este requerimento não trata de dívidas, não pede o cancelamento do meu Cadastro Positivo e não pede a exclusão de registros que a empresa tenha obrigação legal de manter.',
    'Se não for possível atender de imediato, peço que a resposta indique "as razões de fato ou de direito que impedem a adoção imediata da providência", com a base legal e os dados mantidos, ou aponte quem é o agente de tratamento (art. 18, § 4º). O atendimento é "sem custos para o titular" (art. 18, § 5º).',
    'Localize apenas registros que correspondam a mim, sem afetar homônimos, e mantenha somente o mínimo necessário para que os meus dados não voltem à base. Se não houver nenhum registro, basta confirmar isso.',
)
CLOSING = (
    'Se for indispensável confirmar a minha identidade, peço que solicitem apenas o "mínimo necessário" (art. 6º, III) e indiquem um canal seguro. Não envio cópia de documento por e-mail. Usem os dados acima somente para atender a este requerimento.',
    'Aguardo resposta neste e-mail, com as providências adotadas e a data em que foram concluídas.',
)
ANSWERS = {
    'form_broken': 'Não consegui concluir o formulário ou abrir o link de verificação. Enviem um link que funcione ou expliquem como concluir este requerimento por e-mail. Peço que mantenham aberto o requerimento original.',
    'form_details': 'Foram pedidos dados pessoais adicionais que não desejo fornecer. Usem os dados do requerimento original e as informações que a empresa já possui. Se for preciso confirmar algo mais, ofereçam uma alternativa por e-mail e expliquem por que o dado é necessário (art. 6º, III, da LGPD).',
    'use_form': 'A empresa me direcionou a um formulário ou portal. O art. 18, § 3º, da LGPD exige apenas "requerimento expresso do titular", e o meu foi enviado ao contato que a empresa divulga para assuntos de privacidade. Peço que o atendam com os dados já informados. Se não aceitarem o requerimento por e-mail, indiquem a norma em que se baseiam.',
    'wants_id': 'Foi pedido um documento de identidade. Não concordo em enviar cópia de documento por e-mail. Confirmem o requerimento com os dados já informados e com os que a empresa possui, limitando-se ao "mínimo necessário" (art. 6º, III, da LGPD). Desde já, cessem a publicação, a venda e o compartilhamento dos dados que correspondam a mim: essa parte não revela nada a quem pede. Se ainda assim considerarem o documento indispensável, indiquem a norma em que se baseiam e um canal seguro.',
    'wants_details': 'Peço que atendam ao requerimento com os dados que já informei e com as informações que a empresa possui. Se precisarem de mais algum dado, expliquem por que ele é necessário e ofereçam uma alternativa. Se não encontraram registro correspondente, basta uma breve confirmação.',
    'refused': 'A empresa recusou este requerimento. O art. 18, § 4º, II, da LGPD prevê que a resposta indique "as razões de fato ou de direito que impedem a adoção imediata da providência". Peço essa indicação, com a base legal de cada tratamento mantido, e que ao menos cessem a publicação, a venda e o compartilhamento dos meus dados e o uso deles para marketing.',
}
ID_WALL = 'O formulário do site não aceita este requerimento sem um documento de identidade, que não concordo em enviar. Esta mensagem é o meu requerimento, feito por escrito ao contato que a empresa divulga para assuntos de privacidade.'


def chosen(profile, broker, law):
    """Portuguese is the rule for a Brazilian company, unless the person asked for English with "setup --language en"."""
    return law == LAW and (broker or {}).get('language') == 'pt' and profile.get('language') != 'en'


def day(moment):
    year, month, date = clock.day(moment).split('-')
    return date + '/' + month + '/' + year


def to(broker):
    return 'Ao Encarregado pelo Tratamento de Dados Pessoais (DPO) de ' + broker['name'] + ','


def listed(addresses):
    return ' e '.join(addresses) if len(addresses) < 3 else ', '.join(addresses[:-1]) + ' e ' + addresses[-1]


def reply_only_note(profile):
    return ('Escrevo de ' + profile['email'] + ', um endereço que uso somente para pedidos de privacidade. Ele não consta nos registros da empresa: '
            'não o incluam nem o associem a mim, e usem-no apenas para responder a este requerimento.') if profile.get('reply_only') else ''


def first_letter(profile, broker, ref, where=''):
    emails = person.lookup_emails(profile)
    details = ['  Nome completo: ' + profile['name'], '  E-mail: ' + emails[0]] + ['  Outro e-mail: ' + address for address in emails[1:]]
    details += ['  Localidade (sem endereço): ' + where] * bool(where)
    subject = broker['request_subject'] + ' [' if broker.get('request_subject') else SUBJECT
    return subject + ref + ']', '\n\n'.join([
        to(broker), 'Meu nome é ' + profile['name'] + '. ' + REQUEST[0], *REQUEST[1:],
        'Dados informados apenas para localizar os meus registros:\n' + '\n'.join(details),
        *filter(None, [reply_only_note(profile)]), *CLOSING, 'Referência: ' + ref, profile['name']])


def about(request):
    return 'Trata-se do meu requerimento ' + request['ref'] + ', de ' + day(request['sent_at']) + '.'


def reminder_letter(profile, broker, request):
    days = max(1, (clock.now() - request['sent_at']) // clock.DAY)
    return 'Re: ' + request['subject'], '\n\n'.join([
        to(broker),
        'Em ' + day(request['sent_at']) + ', enviei um requerimento com base no art. 18 da LGPD (referência ' + request['ref'] + '). '
        + ('Já se passou 1 dia' if days == 1 else 'Já se passaram ' + str(days) + ' dias')
        + (' e não recebi resposta.' if request['state'] == 'sent' else ' e a empresa ainda não confirmou o atendimento.'),
        'Peço que o atendam agora e informem as providências adotadas e a data, ou indiquem as razões de fato ou de direito que impedem o atendimento (art. 18, § 4º, II). Se não houver registro com os dados informados, basta uma resposta dizendo isso.',
        profile['name']])


def answer_letter(profile, broker, request, kind):
    return 'Re: ' + request['subject'], '\n\n'.join([to(broker), about(request), ANSWERS[kind], profile['name']])


def partial_letter(profile, broker, request, kind, missing):
    said = {'done': 'confirmou o atendimento', 'no_record': 'informou não ter registros'}[kind]
    return 'Re: ' + request['subject'], '\n\n'.join([
        to(broker), about(request),
        'A empresa ' + said + ' para parte dos e-mails que informei, mas não mencionou: ' + listed(missing) + '. O meu requerimento abrange todos eles. '
        'Peço que o apliquem também ao que faltou e confirmem, ou informem que não há registro.', profile['name']])


def search_again_letter(profile, broker, request, given):
    return 'Re: ' + request['subject'], '\n\n'.join([
        to(broker), about(request),
        'A empresa informou não ter encontrado dados para um e-mail. O meu requerimento também trazia o meu nome completo, ' + profile['name'] + ', e o seguinte: ' + listed(given) + '. '
        + ('O endereço de onde escrevo é usado somente para pedidos de privacidade, então uma busca apenas por ele não encontra os meus registros. ' if profile.get('reply_only') else '')
        + 'Peço que busquem por todos os dados do requerimento, inclusive o nome completo. Se isso já foi feito, ou se ainda assim nada for encontrado, basta uma resposta dizendo isso.',
        profile['name']])


def final_notice(profile, broker, request, days):
    return 'Re: ' + request['subject'], '\n\n'.join([
        to(broker), about(request) + ' A empresa o recusou novamente.',
        'Gostaria de resolver isto diretamente com a empresa. Peço que atendam ao requerimento, ou indiquem uma forma de confirmá-lo por e-mail, até ' + day(clock.now() + days * clock.DAY) + '.',
        'Se a recusa continuar depois dessa data, apresentarei petição contra o controlador perante ' + REGULATOR + ', como permite o art. 18, § 1º, da LGPD, com cópia deste requerimento e das respostas da empresa. O art. 18, § 8º, permite levar o caso também aos órgãos de defesa do consumidor.',
        'Se não houver registro com os dados informados, uma resposta dizendo isso encerra o requerimento.', profile['name']])


def form_text(profile, ref, key=''):
    if key == 'more-serasa':
        return ('Entre na sua conta e use a seção 2 da página de preferências. Escolha “Quero interromper” para parar o compartilhamento '
                'e o uso dos seus dados em ofertas direcionadas e confirme. “Quero retomar” liga tudo de novo. Essa escolha não mexe nos seus registros de crédito.')
    return ('Com base no art. 18 da LGPD (Lei nº 13.709/2018), solicito a confirmação do tratamento e a origem dos meus dados, a eliminação dos dados tratados com o meu consentimento, '
            'que revogo neste ato, e dos desnecessários, excessivos ou tratados em desconformidade com a Lei, e a informação sobre com quem foram compartilhados. '
            'Oponho-me à venda, à publicação, ao compartilhamento e ao uso dos meus dados para marketing. Não peço alteração de registros de crédito. '
            'Localizem apenas registros que correspondam a mim, sem afetar homônimos. Referência: ' + ref + '. ' + profile['name'])
