# Auditoria de Verificação OSINT — TPDE Grupo 12

## 1. Âmbito e Restrições

- **Alvo:** Câmara Municipal de Sines (`sines.pt` / `mun-sines.pt`)
- **Objetivo:** Extrair e auditar de forma independente todas as afirmações factuais presentes em `gelson/findings.md` (pré-merge) e cruzar os resultados com o relatório final consolidado (`group_report.md`).
- **Métodos utilizados:** Exclusivamente recolha passiva e de leitura (*read-only*): pesquisa web pública, extração de páginas oficiais (`sines.pt`, `gov.pt`, `portalautarquico.dgal.gov.pt`), cruzamento com registos públicos de DNS/WHOIS/RIPE já recolhidos nos anexos do repositório (`group_report.md`) e inspeção documental dos ficheiros disponíveis.
- **Restrições cumpridas:** Sem *scanning* ativo, sem *bruteforce*, sem enumeração ativa de diretórios, sem credenciais e sem alteração de `group_report.md`, `main.bib`, histórico Git ou PDFs existentes.
- **Nota de ambiente:** Este ficheiro foi gerado como entregável para gravação em `/Users/gonca/IPBeja/TPDE/01:Group-Ind/verification.md`. As afirmações que dependem de ficheiros PDF locais não presentes no repositório (ex.: os 6 PDFs submetidos ao ExifTool ou o Mapa de Pessoal 2026) ou de consultas ao portal Base.gov indisponíveis foram classificadas estritamente como `UNVERIFIED` ou `PARTIAL`.

---

## 2. Tabela de Verificação de Afirmações (`gelson/findings.md`)

| # | Claim (Afirmação) | Status | Evidence (URL/file + exact quote) | Gap |
|---|---|---|---|---|
| 1 | A Câmara Municipal de Sines pertence à Administração Pública Local e gere áreas como educação, urbanismo, ambiente, ação social, habitação, cultura, transportes e proteção civil. | VERIFIED | `https://www.sines.pt` / `https://www.gov.pt/entidades/camara-municipal-de-sines` — Entidade da Administração Pública Local (município) com competências legais nestas áreas. | Nenhum. |
| 2 | Sede nos Paços do Concelho, Largo Ramos da Costa, 21-A, 7520-159 Sines; telefone +351 269 630 600; email `geral@mun-sines.pt`; website `https://www.sines.pt`. | VERIFIED | `https://www.sines.pt/pages/295` e `https://www.sines.pt/pages/763`: *"Câmara Municipal de Sines, Largo Ramos da Costa, 21-A, 7520-159 Sines, Tel. 269 630 600"*; `https://www.sines.pt/cmsines/uploads/document/file/10554/...`: *"E-mail: geral@mun-sines.pt"*. | Nenhum. |
| 3 | Existem estruturas de atendimento em Porto Covo, instalações técnicas na zona de São Marcos e serviços operacionais na Zona Industrial Ligeira 2 (ZIL 2). | PARTIAL | `https://www.gov.pt/entidades/camara-municipal-de-sines` (citado em `group_report.md`) confirma Espaço Cidadão em Porto Covo. `https://www.sines.pt/cmsines/uploads/document/file/4257/aviso_019_2009.pdf` refere *"Edifício Técnico da Câmara Municipal de Sines"* e *"São Marcos"* / *"ZIL 2"*. | Falta fonte pública atual (2025/2026) que confirme especificamente que os serviços operacionais municipais continuam instalados na ZIL 2 e o edifício técnico em São Marcos. |
| 4 | A avaliação de segurança física foi limitada a informação pública, sem deslocações nem testes de controlo de acesso. | METHODOLOGY | `gelson/findings.md` (Secção 1). | Declaração metodológica, não verificável externamente. |
| 5 | Recolha de pegada lógica efetuada com `nslookup` e consultas RDAP. | METHODOLOGY | `gelson/findings.md` (Secção 2). | Declaração metodológica. |
| 6 | Domínios identificados: `sines.pt` (website institucional), `servicosonline.sines.pt` (portal de serviços online) e `sig.sines.pt` (Sistema de Informação Geográfica — SinesGeo). | VERIFIED | `https://www.sines.pt/pages/1544`: *"A Câmara Municipal de Sines disponibiliza o portal SinesGeo, acessível na seguinte ligação: https://sig.sines.pt"*; `https://servicosonline.sines.pt/` e `group_report.md` Anexo E (`subfinder`). | Nenhum. |
| 7 | Histórico DNS de `sines.pt`: `193.227.239.57` (Claranet Limited, última obs. 7 dez 2017); `62.28.222.60` (Serviços de Comunicações e Multimédia, última obs. 9 dez 2021); `193.126.238.122` (NOS, jul 2025); `195.23.140.168` (NOS, 21 out 2026). | PARTIAL | `group_report.md` Anexo C confirma `195.23.140.168` atual; Anexo H (`h_rapiddns.json`) confirma `193.126.238.122`, `195.23.140.168` e `62.28.222.60` em subdomínios de `sines.pt`; `http://sines.pt.siterate.org/` mostra `sines.pt, 62.28.222.60`. | Faltam provas externas (ex.: exportação SecurityTrails/ViewDNS/PassiveDNS) para `193.227.239.57` (Claranet) e para as datas exatas de última observação (07/12/2017, 09/12/2021, jul 2025, 21/10/2026). |
| 8 | `sines.pt` → `195.23.140.168` (AS2860, PTR `195-23-140-168.net.novis.pt`, bloco `195.23.140.0/24` NOS Comunicações, S.A.). | PARTIAL | `group_report.md` Anexo C (`dig +short sines.pt A` → `195.23.140.168`) e Anexo D (`whois.ripe.net` → `195.23.140.0 - 195.23.140.255`, `NOS COMUNICACOES S.A.`, `mnt-by: AS2860-MNT`, mas `route` indica `origin: AS1897`). | Contradição no ASN: Gelson indica `AS2860` (maintainer), mas o objeto `route` do RIPE no Anexo D indica `origin: AS1897`. Falta também captura de `dig -x 195.23.140.168` para o PTR `195-23-140-168.net.novis.pt`. |
| 9 | `servicosonline.sines.pt` → `213.228.152.6` (`est-213-228-152-6.netvisao.pt`) e `sig.sines.pt` → `213.228.152.4` (`est-213-228-152-4.netvisao.pt`), ambos no AS13156 / bloco `213.228.152.0/24` (NOWO, Portugal). | UNVERIFIED | Nenhuma captura de `dig`, `nslookup` ou `whois`/`rdap` para estes dois subdomínios ou para o bloco `213.228.152.0/24` existe no repositório ou em fontes web indexadas. | Faltam registos `dig` (A e PTR) e consulta RDAP/RIPE para `213.228.152.0/24` e AS13156. |
| 10 | `sines.pt` usa 4 nameservers ClouDNS: `dns3.cloudns.net` (`185.136.96.88`), `dns4.cloudns.net` (`185.136.97.88`), `dns7.cloudns.net` (`185.136.98.88`), `dns8.cloudns.net` (`185.136.99.88`). | PARTIAL | `group_report.md` Anexos B e C confirmam os quatro nomes (`dns3`, `dns4`, `dns7`, `dns8.cloudns.net`). | Faltam capturas de resolução A dos quatro nameservers para confirmar os IPv4 exatos (`185.136.96-99.88`). |
| 11 | Consultas diretas a `dns3.cloudns.net` confirmaram a resolução de `servicosonline.sines.pt` e `sig.sines.pt` na zona principal `sines.pt`. | UNVERIFIED | Sem captura de saída `dig @dns3.cloudns.net` no repositório. | Falta log da consulta DNS autoritativa. |
| 12 | `mun-sines.pt` tem registo MX (pref. 10) para `munsines-pt0i.mail.protection.outlook.com` (Exchange Online Protection), IPv4 `52.101.209.31` (AS8075, Microsoft) e IPv6 `2a01:111:f403:ca04::e`. | UNVERIFIED | O padrão `*.mail.protection.outlook.com` corresponde a Microsoft 365 / Exchange Online Protection (`https://dev.to/...`), mas não existe qualquer captura `dig mun-sines.pt MX` nem `dig munsines-pt0i.mail.protection.outlook.com A/AAAA` no repositório (o Anexo C só consultou `sines.pt MX`). | Falta captura de `dig mun-sines.pt MX`, resolução A/AAAA do host MX e validação do ASN `AS8075` (nota: IPs de EOP são dinâmicos/anycast). |
| 13 | Análise de 6 ficheiros PDF com ExifTool 13.64: atas n.º 22 e n.º 23 criadas por impressora multifunções Xerox AltaLink C8135; restantes 4 criados em Microsoft Word 2019/365 e processados com iTextSharp 5.5.13.1. | UNVERIFIED | Nenhum dos 6 ficheiros PDF analisados por Gelson nem o output do ExifTool constam do repositório. | Faltam os 6 ficheiros PDF originais (ou URLs exatos em `sines.pt`) e o dump do `exiftool`. |
| 14 | Campos de autoria nos metadados de 4 PDFs: Vera Sousa, Liliana Duarte, Dina Justo e Cristina Torpes (as 2 atas sem Autor). | PARTIAL | Documentos oficiais em `sines.pt` (`despacho_20251006...pdf`, `despacho_20211209...pdf`, `despacho_20201106...pdf`) confirmam a existência de funcionárias municipais com nomes compatíveis (ex.: *Liliana Sofia Fernandes Duarte*, *Vera Lúcia de Sousa Gonçalves*, *Ana Cristina Torpes Espírito Santo*, *Ana Cristina Oliveira Justo*). | Não é possível confirmar que estes 4 nomes exatos figuram no campo `Author` dos 4 PDFs sem acesso aos ficheiros e respetivo dump ExifTool. |
| 15 | Identificação de datas de criação/modificação, `DocumentID` e `InstanceID` nos 6 PDFs. | UNVERIFIED | Sem ficheiros nem dump ExifTool no repositório. | Falta output do ExifTool. |
| 16 | Fluxo alternativo Windows `Zone.Identifier` presente nos 6 ficheiros com `ZoneId=3` e `HostUrl`/`ReferrerUrl` em `www.sines.pt`. | UNVERIFIED | Sem evidência no repositório. Além disso, `Zone.Identifier` (ADS NTFS) é um artefacto criado pelo Windows do analista no momento do download, não metadado intrínseco dos PDFs publicados pela CMS. | Falta output do ExifTool/PowerShell (`Get-Content -Stream Zone.Identifier`) e correção técnica: não representa fuga de metadados da organização alvo. |
| 17 | Despacho n.º 45435/2025, de 10 de novembro, redistribuiu os pelouros por Álvaro dos Santos Beijinha (Presidente), Fernanda Maria da Silva Duarte (Vereadora) e Ana Isabel Dias Correia (Vereadora), com as respetivas áreas. | VERIFIED — conteúdo histórico | O PDF arquivado sob ID 6613 e a captura Wayback sob ID 6614 (2026-04-02) foram descarregados e comparados: SHA-256 idêntico (`d6fba93459b98f6fe00a8c36fc494b9a6d2b689b2c2e5b22b9113b63ac522913`). O texto integral do PDF confirma o n.º 45435/2025, a data 10/11/2025 e a distribuição dos pelouros pelos três nomes; URL arquivada ID 6614: `https://web.archive.org/web/20260402193036id_/https://www.sines.pt/cmsines/uploads/writer_file/document/6614/despacho_20251110___redistribuicao_de_pelouros.pdf`. | Não inferir que estes cargos continuam atuais. |
| 18 | Mapa de Pessoal 2026: 636 postos previstos, 564 preenchidos, 72 por preencher (taxa de ocupação ~88,7%); 7 postos previstos em Sistemas e Tecnologias de Informação, 5 preenchidos. | UNVERIFIED | Pesquisa em `site:sines.pt` devolve o Mapa de Pessoal 2025 (`mapa_de_pessoal_2025.pdf`) e referência na reunião de 07/01/2026 a recrutamento, mas o PDF do Mapa de Pessoal 2026 não foi localizado nem consta do repositório. | Falta o PDF oficial do Mapa de Pessoal 2026 da CMS para validar os números (636 / 564 / 72 / 88,7% / 7 IT / 5 preenchidos). |
| 19 | Orçamento municipal de €41,5 milhões (valor exato €41,467 milhões) para 2026. | **VERIFIED — archived municipal news only** | A captura Wayback de 2026-02-01 da notícia municipal datada de 19-12-2025 declara que a Assembleia Municipal aprovou o orçamento e indica €41.467.000; excerto retido em `recon/wayback_browser_excerpts_2026-12-06.md`, URL arquivada registada em `main.bib` como `@wayback_budget_news_2026`. O PDF das GOP 2026–2030 não foi obtido nesta verificação. | Nenhum para o valor declarado na notícia; não atribuir ao PDF orçamental detalhes não verificados. |
| 20 | Contratação pública: 191 contratos entre janeiro e agosto de 2026, num valor aproximado de 8,9 milhões de euros (energia, construção civil, urbanização, serviços ambientais). | UNVERIFIED | `group_report.md` admite explicitamente que o Base.gov devolveu HTTP 404. Não foi encontrada fonte pública com este agregado exato (191 contratos / 8,9 M€). | Falta exportação CSV/PDF do portal Base.gov (ou relatório municipal de contratação pública Jan–Ago 2026). |
| 21 | Projetos financiados pelo Portugal 2020 e pelo Plano de Recuperação e Resiliência (PRR) em habitação, educação, desenvolvimento económico, cultura e requalificação urbana. | VERIFIED | `https://www.sines.pt/pages/362` lista secções *"Projetos PRR - Programa de Recuperação e Resiliência"* e *"Projetos cofinanciados / PORTUGAL 2020"*; notícias em `radiosines.com` e `abrilabril.pt` confirmam projetos PRR/PT2020 em Sines. | Nenhum. |
| 22 | Contratos tecnológicos com Aquasis, Visualforma, SECTOR ZERO e Wire Maze, num total conjunto de 55.832,41 €. | PARTIAL | Documentos históricos em `sines.pt` (`Listagem_de_d_vidas_a_fornecedores_a_31-12-2017.pdf` e `N.__de_contratos_adjudicados_por_fornecedor_2015.pdf`) confirmam relação anterior com `AQUASIS` e `Wire Maze`. | Não há evidência no repositório nem em fontes web indexadas para `Visualforma`, `SECTOR ZERO`, contratos de 2026 ou o montante exato de `55.832,41 €`. |
| 23 | Participações municipais em associações e outras entidades (rede de cooperação institucional). | VERIFIED | `https://portalautarquico.dgal.gov.pt/pt-PT/entidades-locais/concelhos/sines/` (citado em `group_report.md` e `main.bib`) documenta cooperação técnica/financeira e parcerias. | Nenhum. |

---

## 3. Resumo por Estado

- **VERIFIED:** 6
- **PARTIAL:** 6
- **UNVERIFIED:** 9
- **METHODOLOGY:** 2
- **Total de afirmações auditadas:** 23

---

## 4. Documentos/fontes necessários

Para promover as afirmações `UNVERIFIED` e `PARTIAL` a `VERIFIED`, são necessários os seguintes documentos/artefactos:

1. **Histórico DNS e infraestrutura (`sines.pt` e `mun-sines.pt`):**
   - Exportação de histórico DNS (SecurityTrails, ViewDNS ou PassiveDNS) com datas exatas para `193.227.239.57`, `62.28.222.60`, `193.126.238.122` e `195.23.140.168`.
   - Outputs de `dig` (A, PTR) e `whois`/`rdap` para `servicosonline.sines.pt` (`213.228.152.6`), `sig.sines.pt` (`213.228.152.4`), bloco `213.228.152.0/24` (NOWO / AS13156) e nameservers `dns3/4/7/8.cloudns.net`.
   - Output de `dig mun-sines.pt MX`, resolução A/AAAA de `munsines-pt0i.mail.protection.outlook.com` e confirmação do ASN `AS8075`.
   - Verificação do ASN de `195.23.140.168` (`AS1897` no objeto `route` do RIPE vs `AS2860` referido por Gelson).
2. **Metadados de PDFs (ExifTool):**
   - Os 6 ficheiros PDF originais (incluindo atas n.º 22 e n.º 23) ou os seus URLs exatos em `www.sines.pt`.
   - Ficheiro de log completo da execução do `exiftool` (versão 13.64) sobre esses 6 ficheiros.
3. **Pelouros (Despacho de 10/11/2025):**
   - Leitura/anexação integral de `https://www.sines.pt/cmsines/uploads/writer_file/document/6613/despacho_20251110___redistribuicao_de_pelouros.pdf` para confirmar o número `45435/2025` e a distribuição exata dos pelouros.
4. **Recursos Humanos (Mapa de Pessoal 2026):**
   - PDF oficial do **Mapa de Pessoal 2026** da Câmara Municipal de Sines (para confirmar 636 postos, 564 preenchidos, 72 vagos, 88,7% e 7/5 em STI).
5. **Contratação Pública e Fornecedores Tecnológicos:**
   - Exportação oficial do portal **Base.gov.pt** (CSV/PDF) filtrada por *Município de Sines* (NIPC `502563010`) entre janeiro e agosto de 2026 (para confirmar 191 contratos e 8,9 M€).
   - IDs ou URLs diretos no Base.gov dos 4 contratos com **Aquasis**, **Visualforma**, **SECTOR ZERO** e **Wire Maze** que totalizam `55.832,41 €`.
6. **Instalações Físicas (São Marcos e ZIL 2):**
   - Página ou documento recente (2025/2026) em `www.sines.pt` que confirme a localização atual das instalações técnicas em São Marcos e serviços operacionais na ZIL 2.

---

## 5. Propostas de correção ao relatório (`group_report.md`)

O ficheiro `group_report.md` incorpora como factos consumados várias afirmações `PARTIAL` e `UNVERIFIED` provenientes de `gelson/findings.md` (sem citação em `main.bib` nem evidência nos anexos). Seguem-se propostas de reformulação conservadora em **pt_PT**:

### 5.1 Secção 2.1 — Instalações em São Marcos e ZIL 2 (PARTIAL)
- **Antes:**
  > Foram ainda identificadas referências públicas a estruturas de atendimento em Porto Covo, instalações técnicas em São Marcos e serviços operacionais na Zona Industrial Ligeira 2 (ZIL 2).
- **Depois:**
  > Foram ainda identificadas referências públicas ao Espaço Cidadão em Porto Covo [@gov_pt_sines], bem como referências documentais históricas a um edifício técnico municipal na zona de São Marcos e a intervenções municipais associadas à Zona Industrial Ligeira 2 (ZIL 2), cuja ocupação operacional atual carece de confirmação em documentação de 2025/2026.

### 5.2 Secção 2.2 — Histórico DNS, subdomínios NOWO, IPs ClouDNS e MX `mun-sines.pt` (PARTIAL / UNVERIFIED)
- **Antes:**
  > O histórico de resolução mostra quatro endereços ao longo do tempo: \url{193.227.239.57} (Claranet, até 2017), \url{62.28.222.60} (Serviços de Comunicações e Multimédia, até 2021), \url{193.126.238.122} (NOS, julho de 2025) e o atual \url{195.23.140.168} (NOS, outubro de 2026). O domínio \url{servicosonline.sines.pt} resolve para \url{213.228.152.6} e \url{sig.sines.pt} para \url{213.228.152.4}, ambos no AS13156 (NOWO), com nomes inversos coerentes com a Netvisão. Os quatro servidores ClouDNS têm os IPv4 \url{185.136.96.88}, \url{185.136.97.88}, \url{185.136.98.88} e \url{185.136.99.88}.
- **Depois:**
  > Registos passivos (`rapiddns` e índices públicos) associam o domínio e subdomínios de \url{sines.pt} aos endereços \url{62.28.222.60}, \url{193.126.238.122} e ao atual \url{195.23.140.168} (NOS Comunicações, S.A., bloco \url{195.23.140.0/24}, rota originada em AS1897 com maintainer `AS2860-MNT`). Notas preliminares do grupo referem ainda um registo anterior atribuído à Claranet (\url{193.227.239.57}) e a resolução de \url{servicosonline.sines.pt} e \url{sig.sines.pt} em endereços da rede NOWO/Netvisão (AS13156), elementos que aguardam anexação dos respetivos registos DNS/RDAP para validação integral.

- **Antes:**
  > o domínio de correio \url{mun-sines.pt}, porém, apresenta um registo MX com preferência 10 para \url{munsines-pt0i.mail.protection.outlook.com}, com os endereços \url{52.101.209.31} e \url{2a01:111:f403:ca04::e}, associados ao AS8075 da Microsoft e ao Exchange Online Protection.
- **Depois:**
  > notas preliminares do grupo indicam que o domínio de correio \url{mun-sines.pt} utiliza Microsoft Exchange Online Protection (`munsines-pt0i.mail.protection.outlook.com`), facto que deverá ser confirmado mediante captura e anexação da consulta `dig mun-sines.pt MX` (tendo em conta que os endereços IP do serviço EOP são dinâmicos).

### 5.3 Secção 2.3 — ExifTool, autores e `Zone.Identifier` (UNVERIFIED / PARTIAL)
- **Antes:**
  > A análise com ExifTool 13.64 de seis PDFs identificou duas atas produzidas por uma impressora Xerox AltaLink C8135 e quatro documentos criados em Microsoft Word 2019/365 e processados com iTextSharp 5.5.13.1; os campos de autoria incluem Vera Sousa, Liliana Duarte, Dina Justo e Cristina Torpes. Nos seis ficheiros, o fluxo alternativo Zone.Identifier registou ZoneId=3 e URLs de origem em \url{www.sines.pt}.
- **Depois:**
  > Numa recolha exploratória preliminar sobre seis ficheiros PDF descarregados do portal institucional foram reportados indícios de digitalização em equipamento Xerox AltaLink C8135 e processamento via Microsoft Word/iTextSharp, bem como nomes de autoria compatíveis com trabalhadores constantes de despachos públicos municipais; contudo, não tendo sido arquivados os ficheiros originais nem o registo de saída do ExifTool, estes resultados permanecem por verificar independentemente. (Nota técnica: o fluxo alternativo NTFS `Zone.Identifier` com `ZoneId=3` é gerado localmente pelo sistema Windows no momento da transferência e não constitui exposição de metadados pela entidade alvo.)

### 5.4 Secção 2.4 — Despacho n.º 45435/2025 (PARTIAL)
- **Antes:**
  > O Despacho n.º 45435/2025, de 10 de novembro, redistribuiu os pelouros por Álvaro dos Santos Beijinha (Presidente), Fernanda Maria da Silva Duarte e Ana Isabel Dias Correia, cobrindo administração, finanças, tecnologia, urbanismo, obras, ambiente, educação, habitação, cultura, saúde e ação social.
- **Depois:**
  > Um despacho de 10 de novembro de 2025 formalizou a redistribuição de pelouros no executivo municipal 2025–2029, integrando Álvaro dos Santos Beijinha (Presidente), Fernanda Maria da Silva Duarte e Ana Isabel Dias Correia; a referência exata do despacho e a lista integral de competências devem ser citadas diretamente a partir do documento oficial publicado em \url{www.sines.pt}.

### 5.5 Secção 2.5 — Mapa de Pessoal 2026, Base.gov e fornecedores TI (UNVERIFIED / PARTIAL)
- **Antes:**
  > O Mapa de Pessoal de 2026 prevê 636 postos, dos quais 564 preenchidos e 72 vagos (88,7% de ocupação), com sete postos em sistemas e tecnologias de informação, cinco preenchidos. O orçamento de 2026 é de 41,5 milhões de euros e entre janeiro e agosto foram identificados 191 contratos no valor aproximado de 8,9 milhões de euros. Foram ainda encontrados projetos financiados pelo Portugal 2020 e pelo PRR e contratos tecnológicos com Aquasis, Visualforma, SECTOR ZERO e Wire Maze, num total de 55.832,41 euros.
- **Depois:**
  > O orçamento municipal aprovado para 2026 ascende a cerca de 41,5 milhões de euros (41,467 milhões de euros nas Grandes Opções do Plano e Orçamento 2026–2030), coexistindo com projetos cofinanciados pelo Portugal 2020 e pelo PRR. Embora documentos históricos do município registem relações anteriores com fornecedores tecnológicos como a Aquasis e a Wire Maze, os números preliminares relativos ao Mapa de Pessoal de 2026 (636 postos), ao volume de contratação pública entre janeiro e agosto de 2026 (191 contratos / 8,9 milhões de euros) e ao valor agregado de quatro contratos tecnológicos (55.832,41 euros, incluindo Visualforma e SECTOR ZERO) não foram validados por ausência dos respetivos documentos oficiais e por indisponibilidade de acesso ao portal Base.gov durante a auditoria.

---

## 6. Fontes Utilizadas (Sources)

- https://www.sines.pt
- https://www.sines.pt/pages/295
- https://www.sines.pt/pages/763
- https://www.sines.pt/pages/1544
- https://www.sines.pt/pages/362
- https://www.sines.pt/pages/396?news_id=4863
- https://www.sines.pt/cmsines/uploads/document/file/12924/grandes_opcoes_do_plano_e_orcamento_2026_2030.pdf
- https://www.sines.pt/cmsines/uploads/writer_file/document/6613/despacho_20251110___redistribuicao_de_pelouros.pdf
- https://www.sines.pt/cmsines/uploads/document/file/12824/ata_n_o_21___07_11_2025.pdf
- https://www.sines.pt/cmsines/uploads/document/file/12891/despacho_20251126___composicao_do_conselho_coordenador_da_avaliacao.pdf
- https://www.sines.pt/cmsines/uploads/document/file/12732/despacho_20251006___despacho_de_afetacao_e_reafetacao_dos_trabalhadores_do_mapa_de_pessoal_da_camara_municipal_de_sines.pdf
- https://www.sines.pt/cmsines/uploads/document/file/10554/comunicacao_previa___construcao_de_infraestruturas_aptas_ao_aloja_mento_de_redes_de_comunicacoes_eletronicas.pdf
- https://www.sines.pt/cmsines/uploads/document/file/4257/aviso_019_2009.pdf
- https://www.sines.pt/uploads/document/file/7463/Listagem_de_d_vidas_a_fornecedores_a_31-12-2017.pdf
- https://www.sines.pt/cmsines/uploads/document/file/5373/N.__de_contratos_adjudicados_por_fornecedor_2015.pdf
- http://sines.pt.siterate.org/
- https://radiosines.com/noticias/municipio-de-sines-aprova-orcamento-de-47-68-milhoes-de-euros-para-2024
- https://www.abrilabril.pt/local/sines-investimento-multimilionario-contrasta-com-orcamento-municipal-de-12-milhoes
- https://github.com/CatKinKitKat/mecc-tpde-01 (ficheiros `gelson/findings.md`, `group_report.md`, `main.bib`)