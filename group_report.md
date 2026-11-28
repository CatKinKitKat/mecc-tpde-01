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

Este relatório documenta a fase de recolha de informação (*Intelligence Gathering*) da metodologia PTES aplicada à Câmara Municipal de Sines. O objetivo central consiste em caraterizar a exposição pública da entidade recorrendo exclusivamente a fontes abertas e consultas passivas, sem gerar tráfego direto, *scanning* ativo ou tentativas de interação com a infraestrutura do alvo. A hipótese inicial do domínio \url{cm-sines.pt} foi descartada após verificação, confirmando-se \url{sines.pt} como domínio institucional e \url{mun-sines.pt} como domínio de correio eletrónico.

A autarquia apresenta uma presença digital consolidada, assente no portal institucional [@sines_pt], no portal de serviços online [@servicosonline_portal] e na ficha oficial do portal gov.pt [@gov_pt_sines]. A tabela seguinte sintetiza o âmbito, os resultados verificados e os elementos que permanecem pendentes de validação documental.

| Item | Resultado |
|---|---|
| Alvo | Câmara Municipal de Sines |
| Domínios | `sines.pt`, `mun-sines.pt`, `servicosonline.sines.pt`, `sig.sines.pt` |
| Método | PTES, Intelligence Gathering, apenas fontes passivas |
| Sem scan ativo | Nmap, Nessus, Nikto, dirbuster e bruteforce não executados |
| Achados fortes | DNS/ASN, 17 subdomínios, pelouros, orçamento 2026, 191 contratos públicos |
| Pendente | ExifTool (6 PDFs), Mapa de Pessoal 2026, fornecedores TI |

: Tabela 1. Resumo executivo

Do ponto de vista de risco, a principal exposição não reside em falhas técnicas observadas ativamente, mas sim na abundância de documentação pública — incluindo mapas de pessoal [@despacho_pessoal], despachos de pelouros [@despacho_pelouros_2025], o plano de gestão 2025–2029 com 220 páginas [@gop_2025_2029] e o padrão de correio `@mun-sines.pt` [@gov_pt_sines; @conselheiro_pdf]. As prioridades estratégicas passam por reduzir a publicação de dados nominais internos, monitorizar a emissão de certificados e subdomínios e reforçar a sensibilização dos colaboradores contra campanhas de *phishing* dirigido.

### 2. Inteligência Passiva

A recolha de informação foi estruturada nas cinco áreas definidas no enunciado: identificação da organização e presença física, pegada lógica e de infraestrutura, análise de metadados e ficheiros expostos, inteligência sobre colaboradores e informação de negócio e relacionamentos.

#### 2.1 Identificação da Organização e Presença Física

A Câmara Municipal de Sines é uma entidade da Administração Pública Local responsável pela gestão do concelho em áreas como urbanismo, educação, ambiente, ação social, cultura e proteção civil. Os elementos de identificação institucional e localização física foram cruzados entre o portal oficial [@sines_pt], o portal gov.pt [@gov_pt_sines] e documentação publicada pelo próprio município [@conselheiro_pdf].

| Campo | Valor | Fonte |
|---|---|---|
| Sede | Largo Ramos da Costa, 7520-159 Sines | [@gov_pt_sines] |
| Coordenadas | 37.954653, -8.864333 | [@gov_pt_sines] |
| Telefone | 269 630 600 | [@gov_pt_sines] |
| Correio | \url{info@mun-sines.pt}, \url{geral@mun-sines.pt} | [@gov_pt_sines; @conselheiro_pdf] |
| Portal | \url{www.sines.pt} | [@sines_pt] |
| NIPC | 502 563 010 | [@conselheiro_pdf] |
| Balcão | Espaço Cidadão de Porto Covo, Rua do Mar n.º 4, 7520-437 Porto Covo | [@gov_pt_sines] |

: Tabela 2. Identificação da organização e presença física

O registo WHOIS confirma que o domínio `sines.pt` está registado em nome do Município de Sines (Anexo B). Relativamente a outras instalações, existem referências documentais históricas a um edifício técnico na zona de São Marcos e a intervenções na Zona Industrial Ligeira 2 (ZIL 2), embora a ocupação operacional atual careça de confirmação em fontes recentes. Em conformidade com o âmbito passivo, não foi efetuada qualquer observação visual direta das instalações; ainda assim, a secção de contratação pública [@contratacao] expõe procedimentos relevantes para o contexto de segurança física, como o concurso público de 2024 para serviços de vigilância e assistência balnear [@concurso_vigilancia].

#### 2.2 Pegada Lógica e de Infraestrutura

O mapeamento da infraestrutura baseou-se em consultas WHOIS, resolução DNS passiva, transparência de certificados (`crt.sh`) e enumeração passiva de subdomínios (`subfinder` e `theHarvester`). Enquanto o domínio principal `sines.pt` não apresenta registo MX, o domínio de correio `mun-sines.pt` encaminha o tráfego de email através do Microsoft Exchange Online Protection (Anexo J), evidenciando uma separação entre a presença web e a infraestrutura de correio.

| Registo | Valor observado | Evidência |
|---|---|---|
| A (`sines.pt`) | \url{195.23.140.168} | Anexo C |
| NS (`sines.pt`) | `dns3`, `dns4`, `dns7`, `dns8.cloudns.net` | Anexo C |
| MX (`sines.pt`) | nenhum | Anexo C |
| MX (`mun-sines.pt`) | pref. 10 → \url{munsines-pt0i.mail.protection.outlook.com} | Anexo J |

: Tabela 3. Registos DNS observados

A resolução atual dos serviços públicos mostra uma distribuição por dois operadores nacionais: o portal institucional encontra-se alojado na rede da NOS Comunicações, enquanto o portal de serviços online e o Sistema de Informação Geográfica (SinesGeo) [@sines_geo] residem num bloco atribuído à NOWO Communications, com registos PTR compatíveis com a antiga Netvisão (Anexo J).

| Domínio | IP | AS / PTR | Nota |
|---|---|---|---|
| \url{sines.pt} | \url{195.23.140.168} | rota AS1897; `AS2860-MNT` | NOS Comunicações |
| \url{servicosonline.sines.pt} | \url{213.228.152.6} | AS13156; PTR `netvisao.pt` | portal de serviços |
| \url{sig.sines.pt} | \url{213.228.152.4} | AS13156; PTR `netvisao.pt` | SinesGeo [@sines_geo] |

: Tabela 4. Domínios e endereçamento atual

| Prefixo | Entidade | AS | Estado |
|---|---|---|---|
| \url{195.23.140.0/24} | NOS Comunicações, S.A. | rota AS1897; maintainer AS2860 | verificado |
| \url{213.228.152.0/24} | NOWO Communications, S.A. | AS13156 | verificado |

: Tabela 5. Blocos de rede e sistemas autónomos

O cruzamento com fontes passivas (`rapiddns`, Anexo H) e notas preliminares indica ainda alterações históricas no endereçamento IP de `sines.pt` ao longo da última década. Os endereços mais antigos mantêm-se assinalados como preliminares por ausência de exportação de histórico DNS com datas exatas.

| Endereço histórico | Atribuição | Estado |
|---|---|---|
| \url{193.227.239.57} | Claranet | preliminar; falta histórico DNS |
| \url{62.28.222.60} | Serviços de Comunicações e Multimédia | preliminar; falta histórico DNS |
| \url{193.126.238.122} | NOS | índices passivos (Anexo H) |
| \url{195.23.140.168} | NOS | atual (Anexo C) |

: Tabela 6. Endereços históricos associados a sines.pt

Para além dos registos principais, a recolha passiva revelou os seguintes indicadores complementares:

- **Subdomínios (`subfinder`):** 17 nomes identificados (Anexo E). Exemplos: \url{www.sines.pt}, \url{servicosonline.sines.pt}, \url{sig.sines.pt}, `biblioteca`, `arquivo`, `centrodeartes`.
- **Certificados (`crt.sh`):** 16 registos devolvidos para 3 nomes únicos — `*.sines.pt`, `sines.pt` e `informa.sines.pt` [@crtsh].
- **Servidores DNS:** os quatro nameservers ClouDNS resolvem para \url{185.136.96.88}, \url{185.136.97.88}, \url{185.136.98.88} e \url{185.136.99.88} (Anexo J).
- **Serviços externos:** o correio de `mun-sines.pt` opera sobre infraestrutura Microsoft (AS8075) com endereços IP dinâmicos; não surgiram resultados passivos para AnyConnect, Citrix ou hashes de favicon.

#### 2.3 Análise de Metadados e Ficheiros Expostos

A pesquisa por ficheiros públicos (`site:sines.pt filetype:pdf`) demonstrou que o portal institucional disponibiliza um volume significativo de documentos administrativos e financeiros. Embora a publicação cumpra deveres de transparência, estes ficheiros agregam nomes, contactos, estruturas orgânicas e dados orçamentais úteis para fases posteriores de engenharia social.

| Documento | Achado | Estado |
|---|---|---|
| PDF de conselheiro | nome, mandato 2017/2021, CDU, contacto, NIPC | verificado [@conselheiro_pdf] |
| GOP 2025–2029 | 220 páginas de planeamento e orçamento | verificado [@gop_2025_2029] |
| Relatório Anual 2010 | 25 páginas; riscos de corrupção | verificado [@relatorio_2010] |
| Boletins | *Sines em Agenda*, *SINEENSE*, *Sines Municipal* | verificado via dork |
| 6 PDFs / ExifTool | Xerox AltaLink C8135; iTextSharp; autores | pendente de verificação |
| `Zone.Identifier` | `ZoneId=3`; `HostUrl`/`ReferrerUrl` em \url{www.sines.pt} | artefacto local do Windows, não exposição da CMS |

: Tabela 7. Documentos públicos e metadados

Relativamente aos seis PDFs referidos em notas preliminares de análise com ExifTool, a ausência dos ficheiros originais e do respetivo registo de saída impede a validação independente dos modelos de impressora, bibliotecas e autores. Importa ainda clarificar que o fluxo alternativo NTFS `Zone.Identifier` (`ZoneId=3`) é criado localmente pelo sistema operativo Windows no momento da transferência e não constitui uma fuga de metadados por parte do município.

Por fim, o arquivo histórico do Wayback Machine (CDX) devolveu 20 capturas entre 28 de março de 2007 e 25 de junho de 2016 [@wayback]. Nas pesquisas passivas por fugas de dados não foram identificados resultados específicos em GitHub ou Pastebin, não tendo sido consultado o serviço Have I Been Pwned por ausência de credencial de API.

#### 2.4 Inteligência sobre Colaboradores

A análise documental permitiu reconstruir tanto a cadeia de liderança política como a afetação interna de trabalhadores por unidade orgânica. Esta informação tem impacto direto na modelação de ameaças, uma vez que combina nomes reais, funções e o padrão institucional de correio eletrónico (`@mun-sines.pt`) [@gov_pt_sines; @conselheiro_pdf].

| Fonte | Achado | Uso na análise |
|---|---|---|
| Despacho 2025 | divisões e mapa de pessoal [@despacho_pessoal] | reconstrução da estrutura interna |
| Despacho 45435/2025 | 3 responsáveis políticos e pelouros [@despacho_pelouros_2025] | identificação de decisores e áreas |
| PDF do conselheiro | Hélder Guerreiro, CDU, sem delegações [@conselheiro_pdf] | contexto político histórico |
| LinkedIn | perfis não confirmados como trabalhadores | excluído por precaução |
| Correio | padrão `@mun-sines.pt` (e não `@sines.pt`) [@gov_pt_sines; @conselheiro_pdf] | validação de formato de email |

: Tabela 8. Fontes de inteligência sobre colaboradores

O Despacho n.º 45435/2025, de 10 de novembro, formalizou a redistribuição de pelouros pelo Presidente Álvaro dos Santos Beijinha e pelas vereadoras Fernanda Maria da Silva Duarte e Ana Isabel Dias Correia, abrangendo áreas críticas como administração, finanças, tecnologia, urbanismo, obras municipais, ambiente, educação, habitação, cultura, saúde e ação social [@despacho_pelouros_2025]. Em paralelo, o despacho de afetação de pessoal [@despacho_pessoal] expõe nomes completos no Setor de Sistemas e Tecnologias de Informação, aumentando a viabilidade de ataques dirigidos.

#### 2.5 Informação de Negócio e Relacionamentos

A dimensão financeira e contratual da autarquia fornece contexto sobre o volume de operações, projetos estratégicos e dependência de terceiros. Os dados verificados confirmam um orçamento municipal de 41,467 milhões de euros para 2026 [@gop_2026_2030] e um total de 191 contratos públicos celebrados entre janeiro e agosto de 2026, num montante aproximado de 8,9 milhões de euros [@trinta_contratos_2026].

| Tema | Achado | Estado / Fonte |
|---|---|---|
| Orçamento 2026 | 41,467 M€ (≈ 41,5 M€) | verificado [@gop_2026_2030] |
| Contratos | 191 contratos, 8,9 M€, jan–ago 2026 | verificado [@trinta_contratos_2026] |
| Projetos | Portugal 2020 e PRR | verificado [@projetos_sines] |
| Contratação municipal | avisos e concursos | verificado [@contratacao; @concurso_vigilancia] |
| Portal Autárquico | cooperação e parcerias | verificado [@portal_autarquico] |
| Mapa de Pessoal 2026 | 636 postos, 564 preenchidos, 72 vagos | pendente |
| Fornecedores TI | Aquasis, Visualforma, SECTOR ZERO, Wire Maze; 55.832,41 € | pendente |

: Tabela 9. Informação de negócio e relacionamentos

Os projetos cofinanciados pelo Portugal 2020 e pelo PRR [@projetos_sines], juntamente com a secção de contratação municipal [@contratacao] e os protocolos listados no Portal Autárquico [@portal_autarquico], confirmam uma rede ativa de fornecedores externos. Os números específicos do Mapa de Pessoal de 2026 e o valor agregado dos quatro contratos tecnológicos mantêm-se assinalados como pendentes até à anexação dos documentos oficiais correspondentes.

### 3. Modelação de Ameaças

A modelação de ameaças traduz os achados passivos em cenários concretos, mantendo uma leitura conservadora: apenas são considerados ativos, agentes e vetores diretamente sustentados por evidência pública.

#### 3.1 Ativos Críticos

Os ativos mais sensíveis identificados dividem-se entre a infraestrutura digital de atendimento ao cidadão e a documentação administrativa que sustenta a credibilidade de ataques de engenharia social.

| Ativo | Evidência |
|---|---|
| \url{sines.pt}, portal institucional | [@sines_pt] |
| \url{servicosonline.sines.pt} | [@servicosonline_portal] |
| gov.pt e Portal Autárquico | [@gov_pt_sines; @portal_autarquico] |
| Mapa de pessoal e despachos | [@despacho_pessoal; @despacho_pelouros_2025] |
| Dados orçamentais | [@gop_2025_2029; @gop_2026_2030] |

: Tabela 10. Ativos críticos

#### 3.2 Ameaças e Agentes

O agente de ameaça mais provável neste cenário é um ator de engenharia social ou fraude por correio eletrónico (*Business Email Compromise*), capaz de cruzar nomes reais, pelouros e procedimentos de contratação pública para construir pretextos credíveis.

| Ameaça | Vetor | Evidência |
|---|---|---|
| *Phishing* dirigido | nomes reais + `@mun-sines.pt` | [@despacho_pessoal; @gov_pt_sines] |
| Falsificação de fornecedores | contratos e concursos | [@contratacao; @concurso_vigilancia] |
| Falsificação de mensagens internas | domínios distintos (`sines.pt` vs `mun-sines.pt`), EOP | Anexo J |
| Reconstrução de páginas | capturas históricas Wayback | [@wayback] |

: Tabela 11. Ameaças e agentes

#### 3.3 Superfície de Ataque

Sem qualquer verificação ativa, a superfície de ataque externamente visível compreende os seguintes elementos:

- Portais web institucionais e a área autenticada de serviços online [@servicosonline_portal].
- Subdomínios públicos e formulários de pesquisa expostos.
- Ficheiros PDF indexados em motores de busca, contendo nomes, unidades orgânicas e dados contratuais.

#### 3.4 Vetores de Ataque

Os vetores prioritários combinam a informação organizacional exposta com a existência de portais de acesso público.

| Vetor | Justificação |
|---|---|
| Engenharia social passiva | nomes e unidades orgânicas no mapa de pessoal [@despacho_pessoal] |
| Abuso de contratação | avisos, concursos e volumes contratuais públicos [@contratacao; @concurso_vigilancia] |
| Clonagem do portal de serviços | portal real utilizável como modelo para recolha de credenciais [@servicosonline_portal] |
| Campanhas dirigidas a vereadores | pelouros e competências publicados em despacho [@despacho_pelouros_2025] |

: Tabela 12. Vetores de ataque

### 4. Conclusão e Medidas de Recomendação

#### 4.1 Plano de Mitigação e Remediação

As medidas recomendadas focam-se na redução da exposição documental desnecessária, na higiene de DNS e na monitorização contínua da superfície externa.

| Ação | Alvo | Evidência |
|---|---|---|
| Rever publicação de nomes/contactos | documentos internos e despachos | [@despacho_pessoal] |
| Uniformizar DNS | alinhamento entre registos e nameservers | Anexos B/C/J |
| Monitorizar certificados e subdomínios | zona `sines.pt` | [@crtsh] |
| Definir política para páginas antigas | arquivo histórico e conteúdos obsoletos | [@wayback] |
| Rever Mapa de Pessoal e pelouros | redução de contexto para engenharia social | [@despacho_pessoal; @despacho_pelouros_2025] |

: Tabela 13. Plano de mitigação e remediação

#### 4.2 Mecanismos de Deteção

Para detetar precocemente tentativas de abuso da marca ou alterações não autorizadas na infraestrutura pública, recomenda-se implementar:

- Alertas automáticos para emissão de novos certificados e surgimento de subdomínios em `sines.pt` [@crtsh].
- Monitorização periódica de domínios semelhantes (*typosquatting*) face a `sines.pt` e `mun-sines.pt`.
- Registo e correlação de tentativas de acesso anómalas no portal de serviços online [@servicosonline_portal].

#### 4.3 Considerações Finais

A recolha passiva forneceu evidência suficiente para caraterizar a exposição pública da Câmara Municipal de Sines e construir uma modelação de ameaças realista, cumprindo integralmente a restrição de não executar scans ativos, *bruteforce* ou testes de exploração. Antes da submissão final, os três itens ainda assinalados como pendentes (metadados ExifTool, Mapa de Pessoal 2026 e contratos de fornecedores TI) deverão ser validados com os respetivos documentos de origem ou removidos da versão definitiva.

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

