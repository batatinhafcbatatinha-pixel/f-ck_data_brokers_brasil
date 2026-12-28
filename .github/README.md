# f*ck_data_brokers_brasil

Versão brasileira de [f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers), criado por gary23w.

Esta ferramenta escreve para as empresas que juntam e vendem os seus dados e pede a exclusão, em seu nome e com base na LGPD. Ela roda no seu computador, é gratuita e não precisa de cadastro, chave de API nem inteligência artificial.

Você envia as cartas e responde por elas. Leia a [política de uso](../policy.md). Nada aqui é assessoria jurídica.

## Como usar

Você precisa do [Python](https://www.python.org/downloads/) 3.8 ou mais novo e de um e-mail. Baixe este repositório (botão verde **Code**, depois **Download ZIP**), descompacte, abra o terminal na pasta dele e rode:

```
python fuck_data_brokers.py
```

1. Escolha a opção **1** e cadastre nome e e-mail. Quando perguntar onde você mora, digite `brasil`.
2. Escolha a opção **A**. Ela mostra as empresas que atuam no Brasil antes de fazer qualquer coisa.
3. Digite **D** para criar só os rascunhos. Abra a página indicada, revise e envie cada carta pelo seu e-mail.
4. Volte ao menu, escolha a opção **4** e responda que já enviou. O prazo começa a contar.
5. Quando uma empresa responder, escolha a opção **6** e cole a resposta. A ferramenta diz o que ela significa e escreve a sua próxima mensagem.
6. Depois de 30 dias, a opção **7** cobra quem não respondeu.

Prefira a opção **A** à opção **3**. A opção 3 escreve para centenas de empresas do mundo todo, e cada carta entrega seu nome e e-mail a quem talvez nem tivesse os seus dados.

## A carta e a lei

A carta para empresas brasileiras sai em português e cita a [LGPD, Lei nº 13.709/2018](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), artigos 18 e 19. [Veja a carta inteira e o artigo por trás de cada frase](../docs/carta-brasileira.md). Empresas de fora recebem a carta em inglês, com a mesma lei.

Ela pede que a empresa diga quais dados tem e de onde vieram, elimine o que puder ser eliminado e avise quem os recebeu. A empresa pode manter dados que a lei a obriga a guardar, mas precisa dizer qual é o motivo.

Se a empresa ignorar ou recusar o pedido, você pode [abrir um requerimento na ANPD](https://www.gov.br/pt-br/servicos/abrir-requerimento-relacionado-a-lgpd). É gratuito, exige conta gov.br e uma prova de que você pediu primeiro à empresa.

## Quais empresas estão na lista

São **27 empresas brasileiras**, além das de fora que têm dados do Brasil. Dessas, 22 entram direto na opção A e 5 só entram com **E**.

* **Birôs e consulta de dados:** Assertiva, BigDataCorp, Credilink, Direct Data, Equifax BoaVista, Lemit, Neoway, Nova Vida TI, Procob, Quod, Serasa, SPC Brasil e Unitfour.
* **Listas de marketing:** Contact Pró, Contatus, Data Mailing, Data Stone e Target Data.
* **Busca de pessoas e processos:** 102 Busca, Escavador e Jusbrasil.
* **Contatos profissionais:** Ramper. Driva, Econodata, EmpresAqui, Leads2b e Speedio só entram se você digitar **E** na opção A.
* **De fora, com dados do Brasil:** CallApp, LeadsBlue, Lusha e outras.

O contato de cada empresa foi lido no site dela. Contatus, Data Stone, Direct Data, Jusbrasil, Serasa e Target Data atendem por formulário: a ferramenta prepara o texto e você envia. A [lista de fontes](../docs/batch-sources.csv) mostra a página de cada uma.

## Cuidados

* **CPF:** a carta não leva o seu CPF. Se a empresa pedir, confira o endereço e informe só pelo canal oficial dela.
* **Documento:** não mande foto de RG ou CNH por e-mail. Use a opção **6** e a ferramenta escreve a recusa.
* **Score:** a carta não contesta dívida nem cancela o Cadastro Positivo.
* **Processos judiciais:** excluir uma página do Escavador ou do Jusbrasil não apaga o processo no tribunal.

A opção **9** mostra outros passos gratuitos, como bloquear telemarketing no Não Me Perturbe.

## Idioma

As telas principais, as cartas e as páginas de envio saem em português para quem mora no Brasil. Alguns comandos menos usados e a ajuda (`--help`) continuam em inglês. Para usar tudo em inglês, rode `python fuck_data_brokers.py setup --language en`. Para voltar, use `--language pt`.

O [README original](../README.md), em inglês, explica todos os comandos.
