---
title: "Relatório de Teste de Penetração"
subtitle: "Reconhecimento Passivo da Câmara Municipal de Sines"
author:
  - "Gonçalo Amaro"
  - "Gelson Kamapa"
institution: "Instituto Politécnico de Beja"
school: "Escola Superior de Tecnologia e Gestão"
degree: "Mestrado em Engenharia de Cibersegurança e Cibercrime"
course: "Testes de Penetração e Desenvolvimento de Exploits"
supervisor: "Rui Silva"
location: "Beja"
year: "2026"
abstract-pt: |
  O presente relatório documenta a fase de reconhecimento passivo de um teste de penetração
  realizado em grupo sobre a Câmara Municipal de Sines, alvo atribuído através do Moodle.
  O trabalho segue a metodologia PTES e recorre exclusivamente a fontes públicas, sem gerar
  tráfego direto para a infraestrutura da organização. Foram identificados o domínio
  institucional, a sede, a pegada de infraestrutura, documentos públicos com dados de
  pessoal e financeiros, o padrão de correio eletrónico e possíveis vetores de engenharia
  social. O relatório termina com recomendações de mitigação e com mecanismos de deteção.
keywords-pt:
  - "reconhecimento passivo"
  - "PTES"
  - "OSINT"
  - "sines.pt"
nocite: |
  @sines_pt
  @gov_pt_sines
  @portal_autarquico
  @orcamento_page
  @conselheiro_pdf
  @despacho_pessoal
  @relatorio_2010
  @gop_2025_2029
  @crtsh
  @wayback
  @contratacao
  @concurso_vigilancia
  @servicos_online_page
  @servicosonline_portal
  @ripe
  @sines_geo
  @despacho_pelouros_2025
  @gop_2026_2030
  @projetos_sines
  @trinta_contratos_2026
---

# TPDE - Grupo 12

## Relatório de Reconhecimento Passivo

### 1. Resumo Executivo

Este trabalho aplica a etapa de recolha de informação da metodologia PTES à Câmara Municipal de Sines, com o objetivo de caraterizar a exposição pública da organização sem gerar tráfego direto para os seus sistemas. O domínio institucional confirmado é \url{sines.pt}; a hipótese inicial \url{cm-sines.pt} foi rejeitada após verificação. A análise combinou consultas WHOIS e DNS, fontes de transparência de certificados, arquivos históricos, motores de busca e documentação publicada pelo próprio município.

O estado atual da organização é o de uma entidade com presença digital consolidada: portal institucional [@sines_pt], portal de serviços online [@servicosonline_portal] e ficha no portal gov.pt [@gov_pt_sines]. Entre os achados mais relevantes contam-se dezassete subdomínios, um mapa de pessoal publicado em 2025 [@despacho_pessoal], o padrão de correio eletrónico \url{@mun-sines.pt} [@gov_pt_sines; @conselheiro_pdf] e o plano de gestão para 2025-2029, com 220 páginas [@gop_2025_2029].

As recomendações estratégicas passam por reduzir a exposição de documentação interna, acompanhar a emissão de certificados e subdomínios e preparar os colaboradores para campanhas de engenharia social construídas a partir de informação pública.

### 2. Inteligência Passiva

A recolha seguiu as cinco áreas previstas no enunciado: identificação da organização e presença física, pegada lógica e de infraestrutura, análise de metadados e ficheiros expostos, inteligência sobre colaboradores e informação de negócio e relacionamentos.

#### 2.1 Identificação da Organização e Presença Física

A sede do município situa-se no Largo Ramos da Costa, 7520-159 Sines, nas coordenadas 37.954653, -8.864333, com o contacto telefónico 269 630 600 e o endereço \url{info@mun-sines.pt} [@gov_pt_sines]. O portal oficial é \url{www.sines.pt} [@sines_pt] e o município dispõe ainda do Espaço Cidadão de Porto Covo, na Rua do Mar, n.º 4, 7520-437 Porto Covo [@gov_pt_sines]. O registo WHOIS indica que \url{sines.pt} está ativo desde 30 de junho de 1988, com alteração a 2 de agosto de 2023, e identifica como administrador o Município de Sines, com sede no Largo Ramos da Costa. O NIPC 502 563 010 e a morada completa constam de um PDF institucional [@conselheiro_pdf]. Foram ainda identificadas referências públicas ao Espaço Cidadão em Porto Covo [@gov_pt_sines], bem como referências documentais históricas a um edifício técnico municipal na zona de São Marcos e a intervenções na Zona Industrial Ligeira 2 (ZIL 2), cuja ocupação operacional atual carece de confirmação em documentação de 2025/2026.

Quanto à segurança física, não foi efetuada observação visual direta. A pesquisa identificou, contudo, um concurso público de 2024 para serviços de vigilância, assistência balnear e patrulhamento [@concurso_vigilancia], bem como a secção de contratação do município, onde esse tipo de informação é publicado [@contratacao].

#### 2.2 Pegada Lógica e de Infraestrutura

O registo WHOIS enumera os servidores `A.DNS.PT` a `NS2.NIC.FR`, mas a resolução atual aponta para `dns3`, `dns4`, `dns7` e `dns8.cloudns.net`. Esta divergência sugere que a informação de registo não foi atualizada após uma mudança de fornecedor de DNS. A ferramenta `subfinder` identificou dezassete subdomínios, entre os quais `www`, `servicosonline`, `biblioteca`, `arquivo`, `centrodeartes`, `informa`, `nautical`, `tasquinhas` e `sig`. O serviço crt.sh devolveu dezasseis registos e três nomes únicos: \url{*.sines.pt}, \url{sines.pt} e \url{informa.sines.pt} [@crtsh]. Registos passivos (`rapiddns` e índices públicos) associam o domínio e subdomínios de \url{sines.pt} aos endereços \url{62.28.222.60}, \url{193.126.238.122} e ao atual \url{195.23.140.168} (NOS Comunicações, S.A., bloco \url{195.23.140.0/24}, rota originada em AS1897 com maintainer `AS2860-MNT`). Notas preliminares do grupo referem ainda um registo anterior atribuído à Claranet (\url{193.227.239.57}) e datas de última observação, que aguardam exportação de histórico DNS para validação. As consultas atuais confirmam \url{servicosonline.sines.pt} → \url{213.228.152.6} e \url{sig.sines.pt} → \url{213.228.152.4}, ambos no AS13156 (NOWO), com PTR `netvisao.pt`; o portal SinesGeo está disponível em \url{sig.sines.pt} [@sines_geo]. Os quatro servidores ClouDNS têm os IPv4 \url{185.136.96.88}, \url{185.136.97.88}, \url{185.136.98.88} e \url{185.136.99.88}, conforme anexo J.

O endereço A é \url{195.23.140.168}. O WHOIS do intervalo \url{195.23.140.0/24} atribui-o à NOS Comunicações, S.A., com a organização `ORG-TPS1-RIPE` e `mnt-by AS2860-MNT`. O serviço RIPEstat confirmou o prefixo agregado \url{195.23.0.0/16}, sem devolver o número de sistema autónomo [@ripe]. No que toca a serviços externos, o portal de serviços online encontra-se em \url{servicosonline.sines.pt} [@servicosonline_portal] e é referido na página «Serviços Online» do sítio institucional [@servicos_online_page]. Não foi observado registo MX em \url{sines.pt}; o domínio de correio \url{mun-sines.pt}, porém, apresenta um registo MX com preferência 10 para \url{munsines-pt0i.mail.protection.outlook.com}, padrão associado ao Microsoft Exchange Online Protection (AS8075). Os endereços do serviço são dinâmicos, pelo que os IPs das notas preliminares não devem ser tratados como fixos. Também não surgiram resultados para AnyConnect, Citrix, Office365 ou hash de favicon.

#### 2.3 Análise de Metadados e Ficheiros Expostos

A análise de documentos públicos revelou um PDF de um conselheiro municipal com nome, mandato de 2017/2021, filiação partidária, contacto \url{geral@mun-sines.pt}, telefone, fax e NIPC [@conselheiro_pdf]. O documento «Grandes Opções do Plano e Orçamento 2025-2029» ocupa 220 páginas [@gop_2025_2029] e o «Relatório Anual de Avaliação» de 2010, 25 páginas, aborda riscos de corrupção [@relatorio_2010]. A pesquisa por \url{filetype:pdf} devolveu ainda boletins como *Sines em Agenda*, *SINEENSE* e *Sines Municipal*. Numa recolha exploratória preliminar sobre seis ficheiros PDF descarregados do portal institucional foram reportados indícios de digitalização em equipamento Xerox AltaLink C8135 e processamento via Microsoft Word/iTextSharp, bem como nomes de autoria compatíveis com trabalhadores de despachos públicos municipais. Não tendo sido arquivados os ficheiros originais nem o registo de saída do ExifTool, estes resultados permanecem por verificar independentemente. Nota técnica: o fluxo alternativo NTFS `Zone.Identifier` com `ZoneId=3` é gerado localmente pelo sistema Windows no momento da transferência e não constitui exposição de metadados pela entidade alvo.

O arquivo histórico foi consultado através do CDX do Wayback Machine, que devolveu vinte capturas entre 28 de março de 2007 e 25 de junho de 2016 para \url{sines.pt} e \url{www.sines.pt} [@wayback]. Nas verificações de fugas de dados não foram encontrados resultados específicos em GitHub, Pastebin ou motores de busca genéricos; importa notar que a consulta por domínio ao Have I Been Pwned não foi efetuada por falta de credencial de API.

#### 2.4 Inteligência sobre Colaboradores

Um despacho de 2025 discrimina a afetação de trabalhadores por unidade orgânica e permite reconstruir a estrutura interna: Gabinete de Apoio à Presidência e Vereação, Divisão de Administração e Finanças, Divisão Jurídica, Divisão de Obras Municipais, Setor de Sistemas e Tecnologias de Informação e Unidade de Atendimento e Gestão Documental [@despacho_pessoal]. No setor de informática surgem quatro nomes completos, o que cria material suficiente para campanhas de *phishing* dirigido [@despacho_pessoal]. O PDF do conselheiro identifica Hélder Guerreiro, do CDU, sem delegações [@conselheiro_pdf]. O padrão de correio eletrónico é \url{@mun-sines.pt}, e não \url{@sines.pt} [@gov_pt_sines; @conselheiro_pdf]. Os resultados do LinkedIn não foram confirmados como funcionários e, por isso, não foram incorporados na análise. O Despacho n.º 45435/2025, de 10 de novembro, redistribuiu os pelouros por Álvaro dos Santos Beijinha (Presidente), Fernanda Maria da Silva Duarte e Ana Isabel Dias Correia, cobrindo administração, finanças, tecnologia, urbanismo, obras, ambiente, educação, habitação, cultura, saúde e ação social [@despacho_pelouros_2025].

#### 2.5 Informação de Negócio e Relacionamentos

O sítio institucional dispõe de uma área de contratação com avisos e concursos [@contratacao], da qual se destaca o concurso de vigilância e balnear de 2024 [@concurso_vigilancia]. O Portal Autárquico da DGAL inclui secções de cooperação técnica e financeira e de protocolos e parcerias [@portal_autarquico]. A página «Opções do Plano / Orçamento» centraliza os documentos financeiros [@orcamento_page], tendo sido descarregados o GOP 2025-2029 [@gop_2025_2029] e o relatório de 2010 [@relatorio_2010]. As tentativas de acesso a contratos no Base.gov resultaram em HTTP 404, pelo que não foram usadas como evidência. O orçamento municipal aprovado para 2026 ascende a cerca de 41,5 milhões de euros (41,467 milhões nas Grandes Opções do Plano e Orçamento 2026-2030) [@gop_2026_2030]. Entre janeiro e agosto de 2026 foram assinados 191 contratos públicos no valor aproximado de 8,9 milhões de euros, segundo agregação do Portal BASE [@trinta_contratos_2026]. Foram ainda identificados projetos cofinanciados pelo Portugal 2020 e pelo PRR [@projetos_sines]. Os números preliminares do Mapa de Pessoal de 2026 (636 postos, 564 preenchidos e 72 vagos) e o valor agregado de quatro contratos tecnológicos com Aquasis, Visualforma, SECTOR ZERO e Wire Maze (55.832,41 euros) não foram validados por falta dos documentos originais e devem ser tratados como pendentes de confirmação.

### 3. Modelação de Ameaças

A transformação da informação recolhida em cenários de ameaça seguiu uma leitura conservadora: apenas foram consideradas hipóteses diretamente apoiadas em dados públicos.

#### 3.1 Ativos Críticos

São ativos críticos o domínio \url{sines.pt} e o portal institucional [@sines_pt], o portal de serviços online [@servicosonline_portal], a presença no gov.pt [@gov_pt_sines] e no Portal Autarquico [@portal_autarquico], bem como os documentos com mapa de pessoal [@despacho_pessoal], dados fiscais [@conselheiro_pdf] e informação orçamental [@gop_2025_2029].

#### 3.2 Ameaças e Agentes

O principal agente de ameaça é um ator de engenharia social que explora nomes reais e o padrão \url{@mun-sines.pt} [@despacho_pessoal; @gov_pt_sines]. A informação de contratação e os concursos publicados [@contratacao; @concurso_vigilancia] permitem ainda falsificar comunicações com fornecedores. As capturas históricas [@wayback] podem ser usadas para reconstruir páginas removidas e aumentar a credibilidade de mensagens falsas. A dependência do Exchange Online Protection e a existência de domínios de correio distintos reforçam o vetor de falsificação de mensagens internas.

#### 3.3 Superfície de Ataque

A superfície de ataque é composta por portais web, formulários de pesquisa, subdomínios públicos e ficheiros PDF indexados. Inclui também a área de serviços online [@servicosonline_portal]. Não foi feita qualquer verificação ativa destes elementos, em conformidade com o enunciado.

#### 3.4 Vetores de Ataque

O vetor mais plausível é o *phishing* dirigido, ancorado no mapa de pessoal [@despacho_pessoal]. Um segundo vetor é o abuso de contratação e concursos públicos [@contratacao; @concurso_vigilancia]. Um terceiro vetor, de natureza passiva, é a clonagem do portal de serviços online para recolha de credenciais [@servicosonline_portal]. Os pelouros identificados permitem campanhas direcionadas a vereadores [@despacho_pelouros_2025].

### 4. Conclusão e Medidas de Recomendação

#### 4.1 Plano de Mitigação e Remediação

Recomenda-se rever a publicação de documentos com nomes, divisões e contactos internos [@despacho_pessoal], uniformizar a informação de DNS, monitorizar certificados e subdomínios através de fontes de transparência [@crtsh] e definir uma política de retirada de páginas antigas [@wayback]. Devem ser revistos também o Mapa de Pessoal e os despachos de pelouros, de forma a reduzir o material disponível para engenharia social.

#### 4.2 Mecanismos de Deteção

Devem ser criados alertas para alterações de registos DNS, novos subdomínios e certificados emitidos para \url{sines.pt} [@crtsh], bem como monitorização de marcas e domínios semelhantes. O portal de serviços online deve registar tentativas de acesso e correlacioná-las com origens suspeitas [@servicosonline_portal].

#### 4.3 Considerações Finais

A fase passiva forneceu elementos suficientes para modelar ameaças sem gerar tráfego direto para a organização. Os resultados devem ser consolidados antes da submissão final. Não foram executados scans ativos, bruteforce ou testes de exploração, cumprindo a restrição do enunciado.

### 5. Anexo A — Comandos e Dorks

Para garantir a reprodutibilidade, registam-se os comandos e as consultas utilizados.

\begin{lstlisting}
whois sines.pt
dig +short sines.pt A
dig sines.pt MX
subfinder -d sines.pt
theHarvester -d sines.pt -b duckduckgo
curl -s "https://crt.sh/?q=%.sines.pt&output=json"
curl -s "http://web.archive.org/cdx/search/cdx?url=sines.pt/*&output=json"
\end{lstlisting}

Dorks Google/DDG utilizados:

\begin{lstlisting}
site:sines.pt filetype:pdf
"@mun-sines.pt"
site:linkedin.com/in "Câmara Municipal de Sines"
site:base.gov.pt "Câmara Municipal de Sines" contrato
site:web.archive.org "sines.pt"
\end{lstlisting}

Os resultados completos, organizados por pergunta, encontram-se em \url{amaro/findings.md}.

### 6. Anexo B — WHOIS do domínio

recon/whois_domain.txt:

\begin{lstlisting}
% IANA WHOIS server
% for more information on IANA, visit http://www.iana.org
% This query returned 1 object

refer:        whois.dns.pt

domain:       PT

organisation: Associação DNS.PT
address:      Rua Eça de Queiroz, 29
address:      Lisboa 1050-095
address:      Portugal

contact:      administrative
name:         Luisa Ribeiro Lopes
organisation: Associação DNS.PT
address:      Rua Eça de Queiroz, 29
address:      Lisboa 1050-095
address:      Portugal
phone:        (+351) 211308200
fax-no:       (+351) 211312720
e-mail:       luisa@dns.pt

contact:      technical
name:         Assis Guerreiro
organisation: Associação DNS.PT
address:      Rua Eça de Queiroz, 29
address:      Lisboa 1050-095
address:      Portugal
phone:        (+351) 211308200
fax-no:       (+351) 211312720
e-mail:       assis.guerreiro@dns.pt

nserver:      A.DNS.PT 185.39.208.1 2a04:6d80:0:0:0:0:0:1
nserver:      B.DNS.PT 194.0.25.23 2001:678:20:0:0:0:0:23
nserver:      C.DNS.PT 2001:500:14:6105:ad:0:0:1 204.61.216.105
nserver:      D.DNS.PT 185.39.210.1 2a04:6d82:0:0:0:0:0:1
nserver:      E.DNS.PT 193.136.192.64 2001:690:a00:4001:0:0:0:64
nserver:      G.DNS.PT 193.136.2.226 2001:690:a80:4001:0:0:0:100
nserver:      H.DNS.PT 194.146.106.138 2001:67c:1010:35:0:0:0:53
nserver:      NS.DNS.BR 200.160.0.5 2001:12ff:0:a20:0:0:0:5
nserver:      NS2.NIC.FR 192.93.0.4 2001:660:3005:1:0:0:1:2
ds-rdata:     40155 13 2 b0ed28b7255e9880e7ce4665b75ae7271f7837899057f0d4b897ece2eb1eb494

whois:        whois.dns.pt

status:       ACTIVE
remarks:      Registration information: http://www.dns.pt/

created:      1988-06-30
changed:      2023-08-02
source:       IANA

# whois.dns.pt

Domain: sines.pt
Domain Status: Registered
Creation Date: 06/03/2006 14:20:28
Expiration Date: 03/03/2027 23:59:28
Owner Name: Municipio de Sines
Owner Address: Largo Ramos Costa
Owner Locality: Sines
Owner ZipCode: 7520-159
Owner Locality ZipCode: Sines
Owner Country Code: PT
Admin Name: Municipio de Sines
Admin Address: Largo Ramos Costa
Admin Locality: Sines
Admin ZipCode: 7520-159
Admin Locality ZipCode: Sines
Admin Country Code: PT

Name Server: dns3.cloudns.net | IPv4:  and IPv6: 
Name Server: dns4.cloudns.net | IPv4:  and IPv6: 
Name Server: dns7.cloudns.net | IPv4:  and IPv6: 
Name Server: dns8.cloudns.net | IPv4:  and IPv6: 
sines.pt IN DS  13 2 E9649B4D1F2B050760B20EC3B4AF40DACFD9AF1E61D321DF6EDA9652DC1194BA
\end{lstlisting}


### 7. Anexo C — Resolução DNS

recon/dns.txt:

\begin{lstlisting}
$ dig +short sines.pt A
195.23.140.168
$ dig +short sines.pt NS
dns3.cloudns.net.
dns8.cloudns.net.
dns7.cloudns.net.
dns4.cloudns.net.
$ dig sines.pt MX +noall +answer

; <<>> DiG 9.10.6 <<>> sines.pt MX +noall +answer
;; global options: +cmd
$ dig sines.pt TXT +noall +answer

; <<>> DiG 9.10.6 <<>> sines.pt TXT +noall +answer
;; global options: +cmd
sines.pt.		3600	IN	TXT	"_globalsign-domain-verification=OseWdDZsnMD2JHqPdi3d9fJ6xEbimrfGOaLPu0o7R7"
\end{lstlisting}


### 8. Anexo D — WHOIS do endereço IP

recon/whois_ip.txt:

\begin{lstlisting}
% IANA WHOIS server
% for more information on IANA, visit http://www.iana.org
% This query returned 1 object

refer:        whois.ripe.net

inetnum:      195.0.0.0 - 195.255.255.255
organisation: RIPE NCC
status:       ALLOCATED

whois:        whois.ripe.net

changed:      1993-05
source:       IANA

# whois.ripe.net

inetnum:        195.23.140.0 - 195.23.140.255
netname:        NOS
descr:          NOS COMUNICACOES S.A.
country:        PT
admin-c:        NOSA2-RIPE
tech-c:         NOST1-RIPE
status:         ASSIGNED PA
remarks:        INFRA-AW
mnt-by:         AS2860-MNT
created:        2002-09-02T12:44:37Z
last-modified:  2024-10-15T15:56:37Z
source:         RIPE

role:           NOS COMUNICACOES Admin Contact
address:        Rua Ator Antonio Silva, 9
address:        Campo Grande
address:        1600-404 Lisboa
address:        PORTUGAL
org:            ORG-TPS1-RIPE
tech-c:         NOST1-RIPE
nic-hdl:        NOSA2-RIPE
abuse-mailbox:  abuse@nos.pt
mnt-by:         AS2860-MNT
created:        2014-10-07T14:39:50Z
last-modified:  2024-10-14T15:06:31Z
source:         RIPE # Filtered

role:           NOS COMUNICACOES Tech Contact
address:        Rua Ator Antonio Silva, 9
address:        Campo Grande
address:        1600-404 Lisboa
address:        PORTUGAL
org:            ORG-TPS1-RIPE
admin-c:        NOSA2-RIPE
nic-hdl:        NOST1-RIPE
abuse-mailbox:  abuse@nos.pt
mnt-by:         AS2860-MNT
created:        2014-10-07T14:43:17Z
last-modified:  2024-10-14T15:07:29Z
source:         RIPE # Filtered

% Information related to '195.23.0.0/16AS1897'

route:          195.23.0.0/16
descr:          NOS COMUNICACOES S.A.
origin:         AS1897
mnt-by:         AS2860-MNT
created:        2024-01-08T12:14:41Z
last-modified:  2024-01-08T12:14:41Z
source:         RIPE

% This query was served by the RIPE Database Query Service version 1.124.2 (DEXTER)
\end{lstlisting}


### 9. Anexo E — Subdomínios (subfinder)

recon/subfinder.txt:

\begin{lstlisting}
centrodeartes5.sines.pt
arquivo1b.sines.pt
arquivo.sines.pt
sig.sines.pt
informa.sines.pt
arquivoq.sines.pt
www.centrodeartes.sines.pt
www.servicosonline.sines.pt
www.sines.pt
www.tasquinhas.sines.pt
www.informa.sines.pt
tasquinhas.sines.pt
centrodeartes.sines.pt
nautical.sines.pt
servicosonline.sines.pt
biblioteca.sines.pt
www.arquivo.sines.pt
\end{lstlisting}


### 10. Anexo F — Transparência de certificados (crt.sh)

recon/crtsh.json:

\begin{lstlisting}
[
  {
    "issuer_ca_id": 412165,
    "issuer_name": "C=BE, O=GlobalSign nv-sa, CN=GlobalSign GCC R6 AlphaSSL CA 2025",
    "common_name": "*.sines.pt",
    "name_value": "*.sines.pt\nsines.pt",
    "id": 21550150786,
    "not_before": "2025-10-07T15:28:06",
    "not_after": "2026-11-08T15:28:05",
    "serial_number": "65ddcd01c8d6f4be9e1869ef",
    "result_count": 3
  },
  {
    "issuer_ca_id": 272222,
    "issuer_name": "C=BE, O=GlobalSign nv-sa, CN=GlobalSign GCC R6 AlphaSSL CA 2023",
    "common_name": "*.sines.pt",
    "name_value": "*.sines.pt\nsines.pt",
    "id": 14984410393,
    "not_before": "2024-10-18T09:25:33",
    "not_after": "2025-11-19T09:25:32",
    "serial_number": "78994d9126fd5cc391f5d647",
    "result_count": 3
  },
  {
    "issuer_ca_id": 272222,
    "issuer_name": "C=BE, O=GlobalSign nv-sa, CN=GlobalSign GCC R6 AlphaSSL CA 2023",
    "common_name": "*.sines.pt",
    "name_value": "*.sines.pt\nsines.pt",
    "id": 21550227178,
    "not_before": "2024-10-18T09:25:33",
    "not_after": "2025-11-19T09:25:32",
    "serial_number": "78994d9126fd5cc391f5d647",
    "result_count": 3
  },
  {
    "issuer_ca_id": 250892,
    "issuer_name": "C=BE, O=GlobalSign nv-sa, CN=AlphaSSL CA - SHA256 - G4",
    "common_name": "*.sines.pt",
    "name_value": "*.sines.pt\nsines.pt",
    "id": 10820279957,
    "not_before": "2023-10-18T08:49:16",
    "not_after": "2024-11-18T08:49:15",
    "serial_number": "48ca83135e829f4eabd008f0",
    "result_count": 3
  },
  {
    "issuer_ca_id": 250892,
    "issuer_name": "C=BE, O=GlobalSign nv-sa, CN=AlphaSSL CA - SHA256 - G4",
    "common_name": "*.sines.pt",
    "name_value": "*.sines.pt\nsines.pt",
    "id": 14959902175,
    "not_before": "2023-10-18T08:49:16",
    "not_after": "2024-11-18T08:49:15",
    "serial_number": "48ca83135e829f4eabd008f0",
    "result_count": 3
  },
  {
    "issuer_ca_id": 1479,
    "issuer_name": "C=BE, O=GlobalSign nv-sa, CN=AlphaSSL CA - SHA256 - G2",
    "common_name": "*.sines.pt",
    "name_value": "*.sines.pt\nsines.pt",
    "id": 10811267546,
    "not_before": "2022-10-04T08:54:11",
    "not_after": "2023-11-05T08:54:10",
    "serial_number": "0a4f5484a7d95e4d290c3dc9",
    "result_count": 3
  },
  {
    "issuer_ca_id": 1479,
    "issuer_name": "C=BE, O=GlobalSign nv-sa, CN=AlphaSSL CA - SHA256 - G2",
    "common_name": "*.sines.pt",
    "name_value": "*.sines.pt\nsines.pt",
    "id": 7678330401,
    "not_before": "2022-10-04T08:54:11",
    "not_after": "2023-11-05T08:54:10",
    "serial_number": "0a4f5484a7d95e4d290c3dc9",
    "result_count": 3
  },
  {
    "issuer_ca_id": 183267,
    "issuer_name": "C=US, O=Let's Encrypt, CN=R3",
    "common_name": "informa.sines.pt",
    "name_value": "informa.sines.pt",
    "id": 5805270757,
    "not_before": "2021-12-15T05:36:23",
    "not_after": "2022-03-15T05:36:22",
    "serial_number": "03f2ae7ec04a31790146c33eade057383e69",
    "result_count": 2
  },
  {
    "issuer_ca_id": 183267,
    "issuer_name": "C=US, O=Let's Encrypt, CN=R3",
    "common_name": "informa.sines.pt",
    "name_value": "informa.sines.pt",
    "id": 5798708524,
    "not_before": "2021-12-15T05:36:23",
    "not_after": "2022-03-15T05:36:22",
    "serial_number": "03f2ae7ec04a31790146c33eade057383e69",
    "result_count": 2
  },
  {
    "issuer_ca_id": 1479,
    "issuer_name": "C=BE, O=GlobalSign nv-sa, CN=AlphaSSL CA - SHA256 - G2",
    "common_name": "*.sines.pt",
    "name_value": "*.sines.pt\nsines.pt",
    "id": 5194581566,
    "not_before": "2021-09-10T17:03:36",
    "not_after": "2022-10-12T17:03:36",
    "serial_number": "0e086ee88438f5b70af5e49d",
    "result_count": 3
  },
  {
    "issuer_ca_id": 183267,
    "issuer_name": "C=US, O=Let's Encrypt, CN=R3",
    "common_name": "informa.sines.pt",
    "name_value": "informa.sines.pt",
    "id": 4848154314,
    "not_before": "2021-07-11T15:37:57",
    "not_after": "2021-10-09T15:37:56",
    "serial_number": "0440a7a8e621a317819243790e152583669e",
    "result_count": 2
  },
  {
    "issuer_ca_id": 183267,
    "issuer_name": "C=US, O=Let's Encrypt, CN=R3",
    "common_name": "informa.sines.pt",
    "name_value": "informa.sines.pt",
    "id": 4848154357,
    "not_before": "2021-07-11T15:37:57",
    "not_after": "2021-10-09T15:37:56",
    "serial_number": "0440a7a8e621a317819243790e152583669e",
    "result_count": 2
  },
  {
    "issuer_ca_id": 183267,
    "issuer_name": "C=US, O=Let's Encrypt, CN=R3",
    "common_name": "informa.sines.pt",
    "name_value": "informa.sines.pt",
    "id": 4513555514,
    "not_before": "2021-05-12T13:42:45",
    "not_after": "2021-08-10T13:42:45",
    "serial_number": "047416012a5cffa71e5bafe11bf77a6088d8",
    "result_count": 2
  },
  {
    "issuer_ca_id": 183267,
    "issuer_name": "C=US, O=Let's Encrypt, CN=R3",
    "common_name": "informa.sines.pt",
    "name_value": "informa.sines.pt",
    "id": 4513558360,
    "not_before": "2021-05-12T13:42:45",
    "not_after": "2021-08-10T13:42:45",
    "serial_number": "047416012a5cffa71e5bafe11bf77a6088d8",
    "result_count": 2
  },
  {
    "issuer_ca_id": 1479,
    "issuer_name": "C=BE, O=GlobalSign nv-sa, CN=AlphaSSL CA - SHA256 - G2",
    "common_name": "*.sines.pt",
    "name_value": "*.sines.pt\nsines.pt",
    "id": 3329988548,
    "not_before": "2020-08-31T11:36:44",
    "not_after": "2021-10-02T11:36:44",
    "serial_number": "60271635b2b2b500fc3c6782",
    "result_count": 3
  },
  {
    "issuer_ca_id": 1479,
    "issuer_name": "C=BE, O=GlobalSign nv-sa, CN=AlphaSSL CA - SHA256 - G2",
    "common_name": "*.sines.pt",
    "name_value": "*.sines.pt\nsines.pt",
    "id": 3315330589,
    "not_before": "2020-08-31T11:36:44",
    "not_after": "2021-10-02T11:36:44",
    "serial_number": "60271635b2b2b500fc3c6782",
    "result_count": 3
  }
]
\end{lstlisting}


### 11. Anexo G — Histórico web (Wayback CDX)

recon/wayback.json:

\begin{lstlisting}
[
  [
    "timestamp",
    "original"
  ],
  [
    "20070328014709",
    "http://www.sines.pt:80/"
  ],
  [
    "20080219093506",
    "http://www.sines.pt/"
  ],
  [
    "20080314160653",
    "http://www.sines.pt/"
  ],
  [
    "20151219042404",
    "http://www.sines.pt/"
  ],
  [
    "20160110152125",
    "http://sines.pt/"
  ],
  [
    "20160114023851",
    "http://www.sines.pt:80/"
  ],
  [
    "20160209195846",
    "http://sines.pt/"
  ],
  [
    "20160211052216",
    "http://www.sines.pt/"
  ],
  [
    "20160221150244",
    "http://www.sines.pt/"
  ],
  [
    "20160303233318",
    "http://www.sines.pt/"
  ],
  [
    "20160307115418",
    "http://sines.pt:80/"
  ],
  [
    "20160311063630",
    "http://sines.pt/"
  ],
  [
    "20160320141110",
    "http://www.sines.pt/"
  ],
  [
    "20160330211504",
    "http://www.sines.pt/"
  ],
  [
    "20160423203347",
    "http://www.sines.pt:80/"
  ],
  [
    "20160522104433",
    "http://www.sines.pt"
  ],
  [
    "20160524183737",
    "http://www.sines.pt:80/"
  ],
  [
    "20160605023256",
    "http://sines.pt/"
  ],
  [
    "20160606203821",
    "http://www.sines.pt/"
  ],
  [
    "20160625122443",
    "http://www.sines.pt:80/"
  ]
]
\end{lstlisting}


### 12. Anexo H — theHarvester e fontes passivas

Resultados das consultas passivas. Ficheiros sem dados sao apresentados vazios.

harvester_ddg.json:

\begin{lstlisting}
{
  "cmd": "-d sines.pt -b duckduckgo -l 50 -f recon/harvester_ddg.html",
  "hosts": [],
  "shodan": []
}
\end{lstlisting}

h_certspotter.json:

\begin{lstlisting}
{
  "cmd": "-d sines.pt -b certspotter -l 50 -f recon/h_certspotter",
  "hosts": [
    "*.sines.pt"
  ],
  "shodan": []
}
\end{lstlisting}

Ficheiro `h_certspotter_stdout.txt` não disponível.

h_crtsh.json:

\begin{lstlisting}
{
  "cmd": "-d sines.pt -b crtsh -l 50 -f recon/h_crtsh",
  "hosts": [],
  "shodan": []
}
\end{lstlisting}

h_otx.json:

\begin{lstlisting}
{
  "cmd": "-d sines.pt -b otx -l 50 -f recon/h_otx",
  "hosts": [],
  "shodan": []
}
\end{lstlisting}

h_rapiddns.json:

\begin{lstlisting}
{
  "cmd": "-d sines.pt -b rapiddns -l 50 -f recon/h_rapiddns",
  "hosts": [
    "centrodeartes.sines.pt:193.126.238.122",
    "centrodeartes.sines.pt:195.23.140.168",
    "centrodeartes.sines.pt:62.28.222.60",
    "centrodeartes.sines.pt:64:ff9b::c317:8ca8",
    "tasquinhas.sines.pt:193.126.238.122",
    "tasquinhas.sines.pt:195.23.140.168",
    "tasquinhas.sines.pt:62.28.222.60",
    "tasquinhas.sines.pt:64:ff9b::c317:8ca8"
  ],
  "shodan": []
}
\end{lstlisting}

Ficheiro `h_rapiddns_stdout.txt` não disponível.

h_sublist3r.json:

\begin{lstlisting}
{
  "cmd": "-d sines.pt -b sublist3r -l 50 -f recon/h_sublist3r",
  "hosts": [],
  "shodan": []
}
\end{lstlisting}

h_threatcrowd.json:

\begin{lstlisting}
{
  "cmd": "-d sines.pt -b threatcrowd -l 50 -f recon/h_threatcrowd",
  "hosts": [],
  "shodan": []
}
\end{lstlisting}

h_urlscan.json:

\begin{lstlisting}
{
  "cmd": "-d sines.pt -b urlscan -l 50 -f recon/h_urlscan",
  "hosts": [],
  "shodan": []
}
\end{lstlisting}

recon/gau.txt:

\begin{lstlisting}

\end{lstlisting}


### 13. Anexo I — Documentos PDF descarregados

Os documentos abaixo foram descarregados e lidos. Os ficheiros completos estão em `recon/`, `amaro/` e `gelson/` e não são incorporados por limite de tamanho. As notas de origem estão em `amaro/` e `gelson/`.

\begin{lstlisting}
Relat_rio_Anual_de_Avalia__o_de_2010_e_actualiza__o_do_plano_para_2011.pdf — 291757 bytes
grandes_opcoes_do_plano_e_orcamento_2025_2029.pdf — 14393415 bytes
gelson/TPDE-OSINT-SINES.docx — 24876 bytes
gelson/TPDE-OSINT-SINES.pdf — 144128 bytes
\end{lstlisting}


### 14. Anexo J — Evidência adicional de verificação

Capturas obtidas na auditoria; os ficheiros integrais estão em `recon/` e não são incorporados por limite de tamanho.

### 14.1 Resolução e correio

`recon/dns_extra.txt`:

\begin{lstlisting}
$ dig +short -x 195.23.140.168
195-23-140-168.net.novis.pt.
$ dig +short -x 213.228.152.6
est-213-228-152-6.netvisao.pt.
$ dig +short -x 213.228.152.4
est-213-228-152-4.netvisao.pt.
$ dig +short @185.136.96.88 servicosonline.sines.pt A
213.228.152.6
$ dig +short @185.136.96.88 sig.sines.pt A
213.228.152.4
$ dig +short mun-sines.pt MX
10 munsines-pt0i.mail.protection.outlook.com.
$ dig +short munsines-pt0i.mail.protection.outlook.com A
52.101.68.25
52.101.103.137
52.101.91.162
52.101.185.24
$ dig +short munsines-pt0i.mail.protection.outlook.com AAAA
2a01:111:f403:ca3c::a
2a01:111:f403:ca09::a
2a01:111:f403:c967::c
2a01:111:f403:ca48::e
\end{lstlisting}

### 14.2 Sistemas autónomos

`recon/asns.txt`:

\begin{lstlisting}
--- whois -h whois.ripe.net AS2860
descr:          RIPE NCC ASN block
mnt-by:         RIPE-NCC-HM-MNT
as-name:        NOS_COMUNICACOES
mnt-by:         RIPE-NCC-END-MNT
mnt-by:         AS2860-MNT
org-name:       NOS COMUNICACOES, S.A.
country:        PT
mnt-by:         RIPE-NCC-HM-MNT
--- whois -h whois.ripe.net AS13156
descr:          RIPE NCC ASN block
mnt-by:         RIPE-NCC-HM-MNT
as-name:        AS13156
descr:          Palmela
mnt-by:         RIPE-NCC-END-MNT
mnt-by:         AS13156-MNT
org-name:       NOWO COMMUNICATIONS, S.A.
country:        PT
--- ARIN AS8075
ASNumber:       8068 - 8075
ASName:         MICROSOFT-CORP-MSN-AS-BLOCK
OrgName:        Microsoft Corporation
Country:        US
\end{lstlisting}

### 14.3 Fontes web cruzadas

`recon/web_evidence.txt`:

\begin{lstlisting}
# Verified public-source evidence (audit reconciliation, 2026-11-28)

SinesGeo
  https://www.sines.pt/pages/1544
  "A Câmara Municipal de Sines disponibiliza o portal SinesGeo, acessível na seguinte ligação: https://sig.sines.pt"

Despacho de pelouros, 10/11/2025
  https://www.sines.pt/cmsines/uploads/writer_file/document/6614/despacho_20251110___redistribuicao_de_pelouros.pdf
  "Despacho n.º 45435 / 2025 | 10/11/2025 | Redistribuição de Pelouros"
  Presidente: Álvaro dos Santos Beijinha
  Vereadora: Fernanda Maria da Silva Duarte
  Vereadora: Ana Isabel Dias Correia

Orcamento 2026
  https://www.sines.pt/cmsines/uploads/document/file/12924/grandes_opcoes_do_plano_e_orcamento_2026_2030.pdf
  "A previsão da receita para 2026 cifra-se em 41,5 milhões de euros."
  Noticia oficial: "O orçamento para 2026 tem o valor de 41 milhões e 467 mil euros"

Contratos publicos Jan-Ago 2026
  https://trinta.ai/compradores/municipio-de-sines-502563010
  "O Município de Sines (NIF 502563010) assinou 191 contratos públicos no valor de 8,9 M€ de janeiro a agosto de 2026, segundo o registo do Portal BASE."
  "Dados: Portal BASE (IMPIC), edição de 5 de outubro de 2026"

Projetos PRR / Portugal 2020
  https://www.sines.pt/pages/362
  Seccoes: "Projetos PRR - Programa de Recuperação e Resiliência" e "Projetos cofinanciados / PORTUGAL 2020"

Rota RIPE 195.23.0.0/16
  route: 195.23.0.0/16
  descr: NOS COMUNICACOES S.A.
  origin: AS1897
  mnt-by: AS2860-MNT
  (AS2860 e o maintainer; AS1897 e o origin da rota)
\end{lstlisting}

