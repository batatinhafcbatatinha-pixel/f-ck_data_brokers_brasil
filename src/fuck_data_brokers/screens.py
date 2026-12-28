"""The screens in Brazilian Portuguese, for people who live in Brazil.

Each line on its way to the screen is looked up whole. A line that is not here stays in English, so a new or changed
message is never lost. {} stands for a part that changes, such as a company's name, and is carried over untouched."""

import builtins
import locale
import os
import re

STATE = {'on': False}

LINES = {
    # Menu
    'Because "We value your privacy" is the funniest thing a data broker ever wrote.': 'Porque "Nós valorizamos a sua privacidade" é a coisa mais engraçada que um vendedor de dados já escreveu.',
    'Get started ({}/{})': 'Comece aqui ({}/{})', 'Manage requests ({}/{})': 'Cuide dos pedidos ({}/{})', 'More tools ({}/{})': 'Mais ferramentas ({}/{})',
    '{}. Set up or edit my details': '{}. Cadastrar ou editar meus dados', '{}. Browse brokers by region': '{}. Ver empresas por região',
    '{}. Prepare deletion letters for review': '{}. Preparar as cartas de exclusão para eu revisar', '{}. Send reviewed letters by email': '{}. Enviar por e-mail as cartas revisadas',
    '{}. Brokers with only a web form': '{}. Empresas que só atendem por formulário', '{}. A broker answered. What now?': '{}. Uma empresa respondeu. E agora?',
    '{}. Chase the quiet ones, complain about the rest': '{}. Cobrar quem não respondeu e reclamar do resto', '{}. Where things stand': '{}. Como está cada pedido',
    '{}. More you can do for free': '{}. O que mais dá para fazer de graça', '{}. Read their replies from my mailbox': '{}. Ler as respostas na minha caixa de e-mail',
    '{}. A form or verification link failed or asks for more details': '{}. Um formulário ou link falhou ou pede dados demais',
    'A. Opt out of all eligible brokers in my region': 'A. Pedir exclusão a todas as empresas indicadas para a minha região',
    'F. Forward   0. Quit (Ctrl+Q)': 'F. Avançar   0. Sair (Ctrl+Q)', 'B. Back   F. Forward   0. Quit (Ctrl+Q)': 'B. Voltar   F. Avançar   0. Sair (Ctrl+Q)', 'B. Back   0. Quit (Ctrl+Q)': 'B. Voltar   0. Sair (Ctrl+Q)',
    'Choose an option:': 'Escolha uma opção:', 'Already on the first page.': 'Você já está na primeira página.', 'Already on the last page.': 'Você já está na última página.',
    'Are you sure you want to quit? [y/N]': 'Quer mesmo sair? [s/N]', 'Stopped. Nothing was lost.': 'Interrompido. Nada se perdeu.',
    'Tell me who you are first: run "setup".': 'Primeiro cadastre os seus dados: use "setup" (opção 1 do menu).',
    # Setup
    'Whose details should the brokers remove? Your answers are saved on this computer.': 'De quem são os dados que as empresas devem excluir? As respostas ficam salvas neste computador.',
    'When you send a request, the broker receives the details in that letter.': 'Ao enviar um pedido, a empresa recebe os dados que estão naquela carta.',
    'Enter to continue | Ctrl+Q to quit': 'Enter para continuar | Ctrl+Q para sair',
    'Location details are optional. Leave them blank if they do not apply, or type - to clear a saved value.': 'Cidade, estado e país são opcionais. Deixe em branco, ou digite - para apagar o que está salvo.',
    '/back for the previous field | /forward to keep an answer': '/back volta à pergunta anterior | /forward mantém a resposta',
    'This is the first field.': 'Esta é a primeira pergunta.', 'Answer y or n.': 'Responda s ou n.',
    'Answer this field first, or press Enter to leave an optional field blank.': 'Responda primeiro, ou aperte Enter para deixar em branco uma pergunta opcional.',
    'Your full legal name': 'Seu nome completo', 'Your email address (brokers reply here)': 'Seu e-mail (as empresas respondem nele)',
    'Other emails brokers may have, separated by commas (optional; - to clear)': 'Outros e-mails seus que as empresas podem ter, separados por vírgula (opcional; - apaga)',
    'Is your first address new, made only for these requests? Then letters give brokers only the other one (y/n)': 'O primeiro e-mail é novo, criado só para estes pedidos? Se for, as cartas mostram só o outro (s/n)',
    'Your own catch-all domain, such as optout.example.com, to give each broker its own address (optional; - to clear)': 'Seu domínio próprio que recebe qualquer endereço, como optout.example.com, para usar um e-mail por empresa (opcional; - apaga)',
    'Country or territory (optional)': 'País (opcional)', 'Town, city, village or other locality (optional)': 'Cidade (opcional)', 'State (optional)': 'Estado (opcional)',
    'County, province, state or other region (optional)': 'Estado (opcional)',
    'Which location should the tool use for your request? Choose Anywhere else for a general privacy-policy request.': 'Onde você mora? Isso define a lei citada na carta. Para o Brasil, digite brasil.',
    'Pick a number': 'Digite o número, ou brasil',
    'Pick one number from the list. If you move around, pick where you live most of the year. Not sure? Pick {}.': 'Escolha um número da lista. Se você se muda muito, escolha onde passa a maior parte do ano. Na dúvida, escolha {}.',
    'Enter your full legal name as you use it.': 'Digite o seu nome completo, como você usa.', 'That does not look like an email address.': 'Isso não parece um endereço de e-mail.',
    'That does not look like an email address. Press Enter to leave it blank.': 'Isso não parece um endereço de e-mail. Aperte Enter para deixar em branco.',
    'The other email has to be different from the first one.': 'O outro e-mail precisa ser diferente do primeiro.',
    'Saved. No street address, no birthday, no ID. They get the minimum.': 'Salvo. Sem endereço, sem data de nascimento, sem CPF nem documento. Elas recebem o mínimo.',
    'Letters will list both email addresses so brokers can find either one.': 'As cartas mostram os dois e-mails, para a empresa achar qualquer um deles.',
    'Letters will list all {} email addresses so brokers can find any of them.': 'As cartas mostram os {} e-mails, para a empresa achar qualquer um deles.',
    'Letters give brokers only {} to find you by, and are sent from {}, which they are asked not to add to your records.': 'As cartas mostram só {} para achar você e saem de {}, que as empresas não devem guardar.',
    'Use "optout-all --preview" to see brokers with evidence for your location and "optout-all" to review them together.': 'Use "optout-all --preview" para ver as empresas que atuam no Brasil e "optout-all" (opção A do menu) para tratar de todas juntas.',
    '{} letter not sent yet now carry these details.': '{} carta ainda não enviada já traz estes dados.', '{} letters not sent yet now carry these details.': '{} cartas ainda não enviadas já trazem estes dados.',
    # All eligible companies
    'Where do you live? Enter your country, US state, Quebec or setup location (list for options)': 'Onde você mora? Digite o país (list mostra as opções)',
    'Brazil - one-time regional opt-out': 'Brasil - pedido único para as empresas da região',
    'Coverage describes the market, not a match to your record. Use --preview to see sources.': 'A lista mostra quem atua no Brasil. Ninguém verificou se a empresa tem os seus dados. Use --preview para ver as fontes.',
    'First emails ({})': 'Primeiros e-mails ({})', 'Forms you submit yourself ({})': 'Formulários que você mesmo envia ({})', '{} (saved draft)': '{} (rascunho salvo)', '{} (already waiting)': '{} (já está esperando você)',
    'Skipped by you: {}': 'Deixadas de fora por você: {}', 'Already handled or unavailable: {}': 'Já tratadas ou indisponíveis: {}', 'Browser or phone steps you complete yourself: {}': 'Passos que você mesmo faz no navegador ou no telefone: {}',
    'Sellers of work contacts left out ({}): {}': 'Vendedoras de contatos profissionais deixadas de fora ({}): {}', 'To include everyone, add --everyone.': 'Para incluir todas, use --everyone.',
    'Some of these companies may not have you yet. This letter gives them your name and email.': 'Algumas destas empresas podem ainda não ter os seus dados. A carta entrega a elas o seu nome e o seu e-mail.',
    'Some of these companies may not have you yet. This letter gives them your name and email. To exclude a broker, cancel and run "skip NAME" after setup.': 'Algumas destas empresas podem ainda não ter os seus dados. A carta entrega a elas o seu nome e o seu e-mail. Para tirar uma empresa, cancele e use "skip NOME".',
    'Preview only. Nothing saved or sent.': 'Só uma prévia. Nada foi salvo nem enviado.', 'Cancelled. Nothing saved or sent.': 'Cancelado. Nada foi salvo nem enviado.',
    'E for everyone, adding the {} sellers of work contacts, S to send these emails and prepare forms, D for drafts and forms only, Enter to cancel': 'E para incluir também as {} vendedoras de contatos profissionais, S para enviar estes e-mails e preparar os formulários, D só para rascunhos e formulários, Enter para cancelar',
    'S to send these emails and prepare forms, D for drafts and forms only, Enter to cancel': 'S para enviar estes e-mails e preparar os formulários, D só para rascunhos e formulários, Enter para cancelar',
    'Prepare the form sheets? (y/N)': 'Preparar as fichas dos formulários? (s/N)', 'Full name': 'Nome completo', 'Email address': 'E-mail',
    'No new requests or unsent first letters.': 'Nenhum pedido novo nem carta esperando envio.', 'No email to send.': 'Nenhum e-mail para enviar.',
    'Remaining steps: {}': 'O que falta: {}', 'Open for the remaining steps: {}': 'Abra para fazer o que falta: {}',
    'Submit each form yourself, then run "sent REF" for that form. No site was opened.': 'Envie você mesmo cada formulário e depois use "sent REF" com a referência dele. Nenhum site foi aberto.',
    'Drafts saved before sending: {}': 'Rascunhos salvos antes do envio: {}', 'Email results: {}': 'Resultado dos e-mails: {}',
    'Drafts saved. Nothing sent. Run "optout-all" again to send these together.': 'Rascunhos salvos. Nada foi enviado. Use "optout-all" de novo para enviar todos juntos.',
    # Letters and sending
    'Getting the list of data brokers first...': 'Buscando primeiro a lista de empresas...', 'Write to them anyway? (y/N)': 'Escrever para elas mesmo assim? (s/N)',
    'Write to every broker, or only names containing a word? (Enter for every broker)': 'Escrever para todas as empresas ou só para nomes com uma palavra? (Enter para todas)',
    'Nothing was written. Look the companies up with "find", skip any you do not want, then run "letters" again.': 'Nenhuma carta foi escrita. Procure as empresas com "find", tire as que não quiser com "skip" e use "letters" de novo.',
    'No new letters to write. Run "list" to see existing requests or "forms" for brokers without email.': 'Nenhuma carta nova para escrever. Use "list" para ver os pedidos ou "forms" para as empresas sem e-mail.',
    'No new letters to write for this filter. Run "list" to see existing requests or "forms" for brokers without email.': 'Nenhuma carta nova para este filtro. Use "list" para ver os pedidos ou "forms" para as empresas sem e-mail.',
    'Each letter lists your name, lookup addresses and any location details you supplied.': 'Cada carta mostra o seu nome, os e-mails para busca e o lugar, se você informou.',
    'Each letter includes your name and email address, plus any second email, locality, region and country or territory you supplied.': 'Cada carta mostra o seu nome e e-mail, e também o segundo e-mail, a cidade, o estado e o país, se você informou.',
    'Wrote {} letter. Drafts are in {}': '{} carta escrita. Os rascunhos estão em {}', 'Wrote {} letters. Drafts are in {}': '{} cartas escritas. Os rascunhos estão em {}', '... and {} more.': '... e mais {}.',
    'Review the letters here, then run "send" with your saved mail settings.': 'Revise as cartas aqui e depois use "send" com o e-mail que você configurou.',
    'Sending costs nothing. Use the free mailbox you already have. Two ways:': 'Enviar não custa nada. Use o e-mail gratuito que você já tem. Há dois jeitos:',
    '1. Open this page and click one button per letter, then run "sent all" (in the menu: "Send reviewed letters by email", then yes):': '1. Abra esta página, clique em um botão por carta e depois use "sent all" (no menu: "Enviar por e-mail as cartas revisadas", e responda sim):',
    'Tip: a separate free address just for this keeps their replies out of your real inbox.': 'Dica: um e-mail gratuito só para isto deixa as respostas fora da sua caixa principal.',
    'Did you send them yourself, with the buttons on your send page or forms page? (y/N)': 'Você mesmo já enviou, pelos botões da página de cartas ou da página de formulários? (s/N)',
    'Did you already send letters or submit forms yourself? (y/N)': 'Você mesmo já enviou cartas ou formulários? (s/N)',
    'Which ones? Their references, with spaces between them (Enter for every letter on your send page)': 'Quais? Digite as referências separadas por espaço (Enter para todas as cartas da página)',
    'Marked as sent: nothing': 'Marcadas como enviadas: nenhuma', 'Marked as sent: {}': 'Marcadas como enviadas: {}', 'Sent: {}': 'Enviadas: {}', 'Not sent: {}': 'Não enviadas: {}',
    'The clock is running. They hate that.': 'O prazo está correndo. Elas detestam isso.', 'No email is waiting for automatic sending.': 'Nenhum e-mail esperando envio automático.',
    'App password for {} (not saved):': 'Senha de app de {} (não fica salva):',
    'Forms waiting for you: {}. Run "forms --limit 0" to see them. After submitting each one, run "sent REF" with its reference.': 'Formulários esperando você: {}. Use "forms --limit 0" para ver todos. Depois de enviar cada um, use "sent REF" com a referência dele.',
    '{} broker insists on their own form. Of course they do.': '{} empresa só aceita o próprio formulário. Claro que sim.', '{} brokers insist on their own form. Of course they do.': '{} empresas só aceitam o próprio formulário. Claro que sim.',
    'Open this page. It has each form and your details ready to paste:': 'Abra esta página. Ela tem cada formulário e os seus dados prontos para colar:',
    'You press submit and you do the CAPTCHA. Then run "sent" with the references you finished (in the menu: "Send reviewed letters by email", then yes).': 'Você faz o CAPTCHA e aperta enviar. Depois use "sent" com as referências prontas (no menu: "Enviar por e-mail as cartas revisadas", e responda sim).',
    'If a form demands a photo of your ID, close the tab and run "noid" with its reference. The request carries on without it.': 'Se o formulário exigir foto de documento, feche a página e use "noid" com a referência. O pedido continua sem isso.',
    'If the form fails, run "formproblem REF broken". To decline other required personal details, run "formproblem REF details".': 'Se o formulário falhar, use "formproblem REF broken". Para recusar outros dados pessoais exigidos, use "formproblem REF details".',
    'No form-only brokers waiting. Either you did them all, or run "brokers" first.': 'Nenhum formulário esperando. Ou você já fez todos, ou precisa usar "brokers" primeiro.',
    # Replies and follow-up
    'Paste the reply. Finish with a line containing only a dot.': 'Cole a resposta. Para terminar, digite uma linha só com um ponto.',
    'Which request is this about (the req-... reference in the subject line; "find" with the company\'s name shows it)': 'De qual pedido é a resposta? (a referência req-... do assunto; "find" com o nome da empresa mostra qual é)',
    'Which request is this about? Type its number, or the req-... reference': 'De qual pedido é a resposta? Digite o número ou a referência req-...',
    'There is no reference in it, but it names a company you wrote to. It may answer:': 'A resposta não traz a referência, mas cita uma empresa para quem você escreveu. Pode ser sobre:',
    'Your answer is written. Reply to their email with this text. It is also on your send page:': 'A sua resposta está pronta. Responda ao e-mail deles com este texto. Ele também está na página de cartas:',
    'Your answer is written. Reply to their email with this text:': 'A sua resposta está pronta. Responda ao e-mail deles com este texto:',
    'Nobody to chase today. Come back when they are late. They will be late.': 'Ninguém para cobrar hoje. Volte quando atrasarem. Elas vão atrasar.',
    'Reminder for {} written.': 'Cobrança para {} escrita.', 'Reminder for {} placed on your forms page.': 'Cobrança para {} colocada na página de formulários.',
    'Review your reminders here, then run "send".': 'Revise as cobranças aqui e depois use "send".', 'Review your answers here, then run "send".': 'Revise as respostas aqui e depois use "send".',
    'No new replies.': 'Nenhuma resposta nova.', 'No requests yet. Run "letters" to write the first ones.': 'Nenhum pedido ainda. Use "letters" para escrever os primeiros.',
    # More you can do for free
    'Block telemarketing calls for free with Não Me Perturbe, for phone and TV companies and for banks that offer payroll loans. It can take up to 30 days to work. https://www.naomeperturbe.com.br/': 'Bloqueie de graça as ligações de telemarketing no Não Me Perturbe. Vale para operadoras de telefonia e TV e para bancos que oferecem crédito consignado. Pode levar até 30 dias para funcionar. https://www.naomeperturbe.com.br/',
    'You can leave the Cadastro Positivo for free (Law No. 12,414/2011, Article 5, item I). Ask any one bureau, such as Quod, and it passes the request to the others. Lenders then stop seeing your payment history, which can change your score. https://www.quod.com.br/cadastro-positivo': 'Você pode sair de graça do Cadastro Positivo (Lei nº 12.414/2011, art. 5º, I). Peça a um dos birôs, como a Quod, e ele repassa o pedido aos outros. Os credores deixam de ver seu histórico de pagamentos, e isso pode mudar o seu score. https://www.quod.com.br/cadastro-positivo',
    'Stop Navegg from collecting your browsing for advertising. Use its opt-out page in each browser you use. https://www.navegg.com/br/politica-de-privacidade/sair-da-rede': 'Impeça a Navegg de coletar a sua navegação para publicidade. Use a página de saída em cada navegador. https://www.navegg.com/br/politica-de-privacidade/sair-da-rede',
    'If a company ignores or refuses your request, petition the ANPD for free. It needs a gov.br account and proof that you asked the company first, so keep the letter and any reply. https://www.gov.br/pt-br/servicos/abrir-requerimento-relacionado-a-lgpd': 'Se a empresa ignorar ou recusar o pedido, abra de graça um requerimento na ANPD. É preciso ter conta gov.br e provar que você pediu primeiro à empresa. Por isso, guarde a carta e as respostas. https://www.gov.br/pt-br/servicos/abrir-requerimento-relacionado-a-lgpd',
}
# What a reply means, shown after the company's name and sometimes followed by a next step.
MEANINGS = {
    'They report a successful opt-out or suppression. They may still hold your data. Deletion is unconfirmed.': 'Disseram que bloquearam o uso dos seus dados. Ainda podem guardá-los. A exclusão não foi confirmada.',
    'They say it is done. A broker saying so is a claim, not proof, but it is the answer you wanted.': 'Disseram que excluíram. É a palavra deles, não uma prova, mas é a resposta que você queria.',
    'They say they hold nothing on you. Fine. One down.': 'Disseram que não têm nada sobre você. Ótimo. Uma a menos.',
    'They want you to click a link to confirm. This tool never clicks links for you. Look at where the link goes: if it is on the broker\'s own website, click it yourself. If it goes anywhere else, ignore it. Decide soon: these links expire, some within the hour, and a request nobody confirms is usually cancelled.':
        'Querem que você clique em um link para confirmar. Esta ferramenta nunca clica por você. Veja para onde o link leva: se for o site da própria empresa, clique você mesmo. Se for outro lugar, ignore. Decida logo: esses links vencem, às vezes em uma hora, e o pedido sem confirmação costuma ser cancelado.',
    'They want your ID. A company that sells personal data wants more personal data. No.': 'Querem o seu documento. Uma empresa que vende dados pessoais quer mais dados pessoais. Não.',
    'They want you to use a form or portal. Check what it asks for before you share anything else.': 'Querem que você use um formulário ou portal. Veja o que ele pede antes de informar qualquer outra coisa.',
    'They want more details about you before they will delete the details they have about you.': 'Querem mais dados seus antes de excluir os que já têm.',
    'They refused. Answer once; if they refuse again, send the final notice.': 'Recusaram. Responda uma vez. Se recusarem de novo, envie o aviso final.',
    'An automatic "we got it". Means nothing yet. The clock keeps running.': 'Só avisaram que receberam. Ainda não significa nada. O prazo continua correndo.',
    'Your letter bounced: that address is dead and nothing reached them. Look on their own website for a privacy address or a form.': 'A carta voltou: aquele endereço não funciona e nada chegou. Procure no site da empresa um e-mail de privacidade ou um formulário.',
    'They want the request sent to a different address. I only believe an address on the broker\'s own domain; check any other one on their website before you use it.': 'Querem o pedido em outro endereço. Só confio em endereço do domínio da própria empresa. Confira qualquer outro no site dela antes de usar.',
    'I cannot tell what this means. Read it yourself; if they ask for a link click or an ID, do not.': 'Não consegui entender esta resposta. Leia você mesmo. Se pedirem clique em link ou documento, não faça.',
}

# The send page and the forms page. Only the page's own words: ">" and "<" around a button's words never occur inside a
# letter, which is escaped.
BUTTONS = {
    '>Open in my mail app<': '>Abrir no meu app de e-mail<', '>Open in Gmail<': '>Abrir no Gmail<', '<p>Or copy and paste: ': '<p>Ou copie e cole: ', '>Copy address<': '>Copiar endereço<',
    '>Copy subject<': '>Copiar assunto<', '>Copy letter<': '>Copiar carta<', '>Copy from address<': '>Copiar remetente<', '<b>From:</b>': '<b>De:</b>',
    '<strong>This letter is too long for some mail apps to open in one go.</strong> If it opens empty, press Copy letter and paste it in.<':
        '<strong>Esta carta é longa demais para alguns apps de e-mail.</strong> Se abrir vazia, aperte Copiar carta e cole.<',
    '>Open their form<': '>Abrir o formulário<', '<b>What it asks:</b>': '<b>O que ele pede:</b>', '<b>It needs:</b>': '<b>Ele exige:</b>', '<p>Paste as needed: ': '<p>Cole o que for preciso: ',
    '>Copy name<': '>Copiar nome<', '>Copy email<': '>Copiar e-mail<', '>Copy other email<': '>Copiar outro e-mail<', '>Copy locality<': '>Copiar cidade<', '>Copy region<': '>Copiar estado<',
    '>Copy country or territory<': '>Copiar país<', '>Copy phone<': '>Copiar telefone<', '>Copy request text<': '>Copiar texto do pedido<', '<small>reminder</small>': '<small>cobrança</small>', '>Inspect the page<': '>Ver a página<',
}
PAGES = {
    'Letters to send': 'Cartas para enviar', 'Forms to fill in': 'Formulários para preencher', 'Regional opt-outs': 'Pedidos da região',
    'letter to send': 'carta para enviar', 'letters to send': 'cartas para enviar', 'requests for review': 'pedidos para revisar',
    'broker that hides behind a form': 'empresa que se esconde atrás de um formulário', 'brokers that hide behind a form': 'empresas que se escondem atrás de um formulário',
}
INTROS = {
    'send.html': 'Cada botão abre a carta pronta no seu e-mail. Aperte enviar e volte para a próxima. Se "Abrir no meu app de e-mail" não fizer nada, use os botões de copiar e cole a carta no e-mail que você usa no navegador. '
                 'No fim, use <code>sent all</code> para o prazo começar a correr (no menu: &quot;Enviar por e-mail as cartas revisadas&quot;, e responda sim). Para deixar uma de fora, use antes <code>skip</code> com a referência dela.',
    'optout-send.html': 'Use <code>optout-all</code> para enviar todas juntas. Se enviar uma por conta própria, marque só essa carta com <code>sent REF</code>, trocando REF pela referência dela.',
    'optout-forms.html': 'Revise cada destino. Faça a verificação no site oficial e envie você mesmo o formulário. Use <code>sent REF</code> só depois de enviar aquele formulário.',
    'forms.html': 'Primeiro confirme que a página recebe pedidos de privacidade. Evite cadastros e testes grátis. Veja o que cada etapa pede antes de digitar dados pessoais. '
                  'Escolha a opção de excluir ou eliminar os dados e a de se opor ao tratamento, quando houver. Informe só o que está nesta página. Se for em frente, faça o CAPTCHA e envie você mesmo. '
                  'Se o formulário exigir foto de documento, feche a página e use <code>noid</code> com a referência: o pedido continua sem o formulário. '
                  'Se o formulário ou o link falhar, use <code>formproblem REF broken</code>. Para recusar outros dados pessoais exigidos, use <code>formproblem REF details</code>. '
                  'No fim, use <code>sent</code> com as referências que você enviou (no menu: &quot;Enviar por e-mail as cartas revisadas&quot;, e responda sim).',
}
FILL_BOX = ('<p><a class="go" href="%s">Preencher com meus dados</a> Arraste este botão para a barra de favoritos. Depois abra o formulário da empresa e clique no favorito: '
            'ele coloca nome, e-mail, telefone e lugar nos campos que pedem isso e destaca cada um. Ele não marca opções nem aperta enviar. Confira cada campo e faça o resto você mesmo. '
            'O favorito guarda o seu nome, e-mail e telefone. Apague no fim se o navegador sincroniza os favoritos.</p>')


def compiled():
    made = []
    for english, portuguese in LINES.items():
        if '{}' in english:
            parts = [re.escape(part) for part in english.split('{}')]
            made.append((re.compile('(.+?)'.join(parts[:-1]) + '(.+)' + parts[-1] if len(parts) > 1 else parts[0]), portuguese))
    return made


PATTERNS = compiled()


def use(state=None):
    """Portuguese for a person who chose Brazil, or before setup on a computer set to Brazilian Portuguese.
    "setup --language en" keeps both the letters and the screens in English. FDB_LANG=pt or en decides for one run."""
    asked, profile = os.environ.get('FDB_LANG', '').strip().lower()[:2], (state or {}).get('profile') or {}
    if asked:
        STATE['on'] = asked == 'pt'
    elif profile:
        STATE['on'] = profile.get('place') == 'brazil' and profile.get('language') != 'en'
    else:
        try:
            here = (locale.getlocale()[0] or '') + ' ' + (os.environ.get('LC_ALL') or os.environ.get('LC_MESSAGES') or os.environ.get('LANG') or '')
        except ValueError:
            here = ''
        STATE['on'] = 'pt_BR' in here or 'Portuguese_Brazil' in here


def line(text):
    core = text.strip()
    if not core:
        return text
    found = LINES.get(core)
    if found is None:
        for english, portuguese in MEANINGS.items():
            if english in core:  # after "Company: " and before a next step
                return text.replace(english, portuguese)
        for pattern, portuguese in PATTERNS:
            match = pattern.fullmatch(core)
            if match:
                pieces = portuguese.split('{}')
                found = ''.join(piece + value for piece, value in zip(pieces, [*match.groups(), '']))
                break
    return text if found is None else text.replace(core, found, 1)


def say(text):
    """The text in Portuguese where it is known and the person reads Portuguese, or as it came."""
    return '\n'.join(line(part) for part in text.split('\n')) if STATE['on'] and isinstance(text, str) else text


def show(*values, **options):
    """print, for the modules that talk to a person."""
    builtins.print(*(say(value) for value in values), **options)


def question(prompt):
    """A prompt ends in ": " and may carry the saved answer in brackets: only the words before them are looked up."""
    if not STATE['on']:
        return prompt
    start, last = prompt.rpartition('\n')[0], prompt.rpartition('\n')[2]
    match = re.fullmatch(r'(.*?)( \[[^\[\]]*\])?(: ?)', last)
    if say(last) == last and match:
        last = say(match[1]) + (match[2] or '') + match[3]
    return (say(start) + '\n' if start or prompt.startswith('\n') else '') + say(last)


def page(name, title, heading, intro, body, script):
    """The words of a local page, with every letter left as it is."""
    if not STATE['on'] or name not in INTROS or 'SimpleLogin' in intro:
        return title, heading, intro, body, script
    for english, portuguese in BUTTONS.items():
        body = body.replace(english, portuguese)
    fill = re.search(r'<a class="go" href="(javascript:[^"]*)"', intro)
    script = script.replace('"Copied"', '"Copiado"').replace('Could not copy. Select the text below.', 'Não deu para copiar. Selecione o texto abaixo.')
    return PAGES.get(title, title), PAGES.get(heading, heading), (FILL_BOX.replace('%s', fill[1]) if fill else '') + INTROS[name], body, script


def answered(prompt, answer):
    """"s" and "sim" answer a yes-or-no question that shows (s/n)."""
    if STATE['on'] and re.search(r'[(\[]s/n[)\]]', question(prompt), re.I):
        return {'s': 'y', 'sim': 'y', 'não': 'n', 'nao': 'n'}.get(answer.strip().lower(), answer)
    return answer
