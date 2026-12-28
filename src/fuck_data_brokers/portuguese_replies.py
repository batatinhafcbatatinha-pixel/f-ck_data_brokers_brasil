"""What a reply written in Portuguese means. Accents are dropped first, so "nao" and "não" read alike.
A reply is read a sentence at a time. A demand anywhere in it comes before a confirmation, and a confirmation counts only
when its own sentence says so plainly and nothing else in the reply takes it back: a wrong close costs far more than a
reply left for you to read. Every gap in a pattern is bounded and stays within one sentence, so a long reply reads fast."""

import re
import unicodedata

SPOKEN = r'\b(?:nao|voce|seus|sua|suas|dados|solicitacao|pedido|titular|prezad[oa]|informamos|recebemos|mensagem|foram)\b'
G = r'[^.!?;]'
DATA = r'(?:dados|informacoes|registros?|cadastros?)'
YOURS = r'\b(?:seus?|suas?|vossos?|vossas?|voce|titular|sr\.?a?|senhora?|cpf|em nome de|seu nome)\b'
GONE = r'(?:excluid|eliminad|apagad|removid|deletad|anonimizad|descartad)[oa]s?'
ERASE = r'(?:exclu|elimin|remo[vc]|apag|delet|anonimiz|descart)'
ASK = (r'\b(?:envi(?:e|ar|em|o d[eoa])|encaminh(?:e|ar|em)|apresent(?:e|ar|em)|fornec(?:er|a)|inform(?:e|ar|em)|precis(?:amos|a|ara)|necessit\w+|necessari[oa]s?|solicit(?:amos|e|ar)'
       r'|exig\w+|pedimos|requer(?:emos|ido|ida)?|favor|gentileza|dever[ai]o?|deve(?:m)?|anex(?:e|ar)|preench\w+|acess(?:e|ar)|utiliz(?:e|ar)|us(?:e|ar)|cliqu?(?:e|ar)|confirm(?:e|ar)|poderia|responda|valid(?:e|ar))\b')
NO_NEED = r'\bnao (?:e|sera|ha|se faz) (?:mais )?(?:necessari|preciso|obrigat|necessidade)|\bnao (?:precisa|envie|encaminhe|solicitamos|exigimos|pedimos|clique|informe)\b'
A_POINTER = r'\b(?:duvidas?|mais informacoes|maiores informacoes|(?:outr|nov|futur)[oa]s? (?:solicitac|pedido|duvida|assunto|questo|requisic)\w*|saiba mais|politica de privacidade)\b'
ID = (r'\b(?:documentos? (?:\w+ ){0,3}?(?:identi\w+|foto|oficia(?:l|is)|pessoa(?:l|is))|(?:copia|foto|imagem|frente e verso) (?:\w+ ){0,3}?(?:documento|rg|cnh|cpf|identidade|passaporte)|carteira de (?:identidade|motorista|habilitacao)'
      r'|selfie|rg|cnh|passaporte|comprovante de (?:identidade|residencia|endereco)|reconhecimento (?:facial|de firma))\b')
FORM = r'\b(?:formulario|portal|canal (?:\w+ ){0,3}?(?:privacidade|titular(?:es)?|lgpd)|(?:nosso|proprio) (?:site|canal))\b'
DETAILS = (r'\b(?:cpf|data de nascimento|nome (?:completo|da mae)|(?:seu|numero d[eo]) telefone|(?:seu endereco|endereco (?:completo|residencial))|(?:dados|informacoes) (?:adicionais|complementares)'
           r'|mais (?:dados|detalhes)|confirm\w+ (?:\w+ ){0,2}?identidade|valid\w+ (?:\w+ ){0,2}?identidade|e-?mail (?:cadastrad|utilizad)o)\b')
IF = r'(?<!-)\b(?:se|caso|quando|assim que|enquanto|ate que|desde que|mediante|sem)\b'
OPEN = (r'\b(?:ainda nao|em andamento|em analise|em tratamento|estamos (?:analisando|verificando|avaliando|processando|providenciando)|(?:sera|serao|seriam|poderao ser) (?:\w+mente )?' + GONE +
        r'|(?:iremos|vamos|vai|poderemos) (?:\w+ )?' + ERASE + r'\w*|excluiremos|eliminaremos|removeremos|apagaremos'
        r'|exceto|salvo|exce[cs]ao|excetuad\w+|ressalvad\w+|parcial(?:mente)?|porem|entretanto|contudo|todavia|no entanto|mas(?! tambem)|alguns|algumas|parte d[eoa]s?|apenas|somente'
        r'|manteremos|mantemos|retemos|reteremos|(?:mantid|conservad|retid|preservad)[oa]s|permanece\w*|continuar(?:ao|emos)|nao (?:foram|foi|estao|esta) (?:\w+mente )?' + GONE + r')\b')
A_LIST = r'\b(?:lista|mailing|marketing|newsletter|comunicac\w+|promocion\w+|publicidade|campanhas?|telemarketing)\b'
OUT = (r'\b(?:' + DATA + r'\b' + G + r'{0,100}?\b(?:foram|foi|estao|esta|encontram-se|ja foram) (?:\w+ ){0,3}?' + GONE
       + r'|(?:excluimos|eliminamos|removemos|apagamos|deletamos|anonimizamos)\b' + G + r'{0,60}?\b' + DATA
       + r'|(?:realizamos|efetuamos|concluimos|procedemos (?:com |a )?)' + G + r'{0,20}?\b(?:exclusao|eliminacao|remocao|anonimizacao)\b' + G + r'{0,40}?\b' + DATA
       + r'|(?:exclusao|eliminacao|remocao|anonimizacao) (?:\w+ )?d[eoa]s?\b' + G + r'{0,80}?\b' + DATA + r'\b' + G + r'{0,60}?\bfoi (?:\w+ ){0,2}?(?:realizada|concluida|efetuada|efetivada|finalizada))\b')
NONE = (r'\b(?:nao (?:\w+ ){0,3}?(?:encontr\w+|localiz\w+|identific\w+|possu\w+|const\w+|ha|existem?|temos|armazenamos|detemos|dispomos)|nenhum(?:a)?)\b' + G + r'{0,70}?\b' + DATA + r'\b')
NOT_NONE = (r'\b(?:outr[oa]s|demais|adiciona(?:l|is)|alem d|sensive(?:l|is)|bancari\w+|biometric\w+|financeir\w+|medic\w+|atualizad\w+|corret\w+|incorret\w+|suficient\w+|necessari\w+|divergen\w+|irregular\w*|para (?:fins|fim|finalidade|marketing|vend\w+)'
            r'|protocolo|solicitacao anterior|vazament\w*|compartilh\w+|obrigac\w+|motivo)\b')
REFUSED = (r'\bnao (?:\w+ ){0,3}?(?:poder(?:emos|a)|podemos|pode|(?:e|sera|foi) possivel|iremos|vamos|atenderemos|procede)\b' + G + r'{0,80}?\b(?:' + ERASE + r'\w*|atend\w+|prosseguir|acolh\w+|cancelar)\b'
           r'|\b(?:solicitacao|pedido|requerimento|requisicao)\b' + G + r'{0,60}?\b(?:negad|indeferid|recusad|rejeitad|improcedente)'
           r'|\b(?:manteremos|mantemos|mantid[oa]s|continuar\w+|permanecer\w*|conservad[oa]s)\b' + G + r'{0,160}?\b(?:legitimo interesse|protecao (?:do|ao) credito|obrigac(?:ao|oes) lega(?:l|is)|base legal|exercicio regular)')
BOUNCED = (r'\b(?:mensagem|e-?mail)\b' + G + r'{0,60}?\bnao (?:\w+ ){0,2}?(?:entregue|entregar)\b|\bnao foi possivel entregar\b|\bendereco (?:de e-?mail )?(?:\w+ ){0,2}?nao (?:foi )?(?:encontrado|existe|localizado)\b'
           r'|\bcaixa (?:de entrada|postal|de correio)\b' + G + r'{0,20}?\b(?:cheia|lotada)\b|\b(?:usuario|destinatario) (?:desconhecido|inexistente)\b')
CONFIRM_LINK = (r'\b(?:cliqu\w+|clicar|acess\w+)\b' + G + r'{0,60}?\b(?:link|botao)\b' + G + r'{0,80}?\b(?:confirm|valid|verific|conclu|finaliz|prosseg)'
                r'|\bpara (?:confirmar|validar|verificar|concluir|finalizar|prosseguir)\b' + G + r'{0,80}?\b(?:cliqu\w+|acess\w+)\b' + G + r'{0,40}?\b(?:link|botao)\b')
BLOCKED = (r'\b(?:bloqueamos|suprimimos)\b' + G + r'{0,60}?\b(?:' + DATA + r'|contatos?)\b|\b' + DATA + r'\b' + G + r'{0,60}?\bforam (?:\w+ ){0,2}?(?:bloqueados|suprimidos)\b'
           r'|\b(?:incluid|inserid|adicionad)[oa]s?\b' + G + r'{0,40}?\blista de (?:bloqueio|supressao|exclusao|opt-?out)\b')
RECEIVED = (r'\brecebemos (?:\w+ ){0,3}?(?:solicitacao|pedido|mensagem|e-?mail|requisicao|contato|requerimento)|\bconfirmamos o recebimento\b|\b(?:solicitacao|pedido|mensagem|requisicao|chamado)\b' + G +
            r'{0,60}?\b(?:recebid|registrad|protocolad|abert|em analise|sera analisad)|\bresposta automatica\b|\b(?:retornaremos|responderemos|entraremos em contato)\b|\bestamos (?:analisando|verificando|avaliando)\b')
MAIL = r'(?<![\w.+-])[\w.+-]{1,64}@[\w-]{1,63}(?:\.[\w-]{1,63})+'


def plain(text):
    return ''.join(c for c in unicodedata.normalize('NFD', ' '.join(str(text).lower().split())) if not unicodedata.combining(c))


def read(text):
    """The meaning of a Portuguese reply, or '' when it is in another language or says nothing plain."""
    flat = plain(text)
    if len(set(re.findall(SPOKEN, flat))) < 2:
        return ''
    # A point inside a web address, an email address or an article number ends no sentence.
    pieces = [p.strip() for p in re.split(r'(?<=[!?;])|(?<=\.)(?=\s)(?<!\bart\.)(?<!\bsr\.)(?<!\bsra\.)(?<!\bn\.)', flat) if p.strip()]
    says = lambda pattern, piece: re.search(pattern, re.sub(MAIL, ' ', piece).replace('.', ' ') if pattern is not BOUNCED else piece)
    if any(says(BOUNCED, p) for p in pieces):
        return 'bounced'
    asks = [p for p in pieces if re.search(ASK, p) and not re.search(NO_NEED, p)]
    if any(says(CONFIRM_LINK, p) for p in asks):
        return 'click_link'
    if any(says(ID, p) for p in asks):
        return 'wants_id'
    direct = [p for p in asks if not re.search(A_POINTER, p)]
    if any(says(FORM, p) for p in direct):
        return 'use_form'
    if any(re.search(MAIL, p) and re.search(r'\b(?:envi|encaminh|direcion|reenvi)\w+', p) for p in direct):
        return 'moved'
    if any(says(DETAILS, p) for p in direct):
        return 'wants_details'
    if any(says(REFUSED, p) and not re.search(IF, p) for p in pieces):
        return 'refused'
    settled = not re.search(OPEN, flat) and not any(p.endswith('?') and re.search(ASK + r'|\b(?:qual|quais|pode)\b', p) for p in pieces)
    if settled:
        for piece in pieces:
            found = says(OUT, piece)
            if found and not re.search(IF, piece) and not re.search(r'\b(?:nao|nunca|nenhum|deve\w*|pode\w*|solicit\w+ (?:que|a))\b', found.string[:found.end()]):
                return 'suppressed' if re.search(A_LIST, piece) else 'done'
        for piece in pieces:
            # "Nothing under this email address" answers for one address, not for the name: left for you to read.
            found = says(NONE, piece)
            if (found and not re.search(r'\b(?:solicitac|pedido|mensagem|contato)', found[0]) and re.search(YOURS, piece) and not re.search(NOT_NONE, piece) and not re.search(IF, piece)
                    and (not re.search(r'\be-?mail\b', piece) or re.search(r'\bnome\b', piece))):
                return 'no_record'
        if any(says(BLOCKED, p) and not re.search(IF, p) and not re.search(r'\bnao\b', p) for p in pieces):
            return 'suppressed'
    return 'received' if any(says(RECEIVED, p) for p in pieces) else ''
