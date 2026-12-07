# Auditoria independente de afirmações — TPDE Grupo 12

**Recolha:** 2026-12-06 (Europe/Lisbon; timestamps UTC indicados nos artefactos). **Escopo:** claims em `amaro/findings.md`, `group_report.md`, `presentation.md`, `verification.md` e artefactos relacionados de `recon/`. A verificação foi passiva: fontes públicas de terceiros, registos públicos, CT/Shodan indexados e Wayback; não houve acesso ao site vivo `sines.pt`, ao Base.gov nem aos IPs do alvo nesta auditoria. As evidências são datadas: snapshot antigo ou índice de terceiros não prova estado atual, controlo municipal, nem vulnerabilidade.

## Ledger claim-by-claim

| ID | Afirmação auditada | Veredito | Evidência / limite |
|---|---|---|---|
| O1 | Município de Sines, morada, telefone e email geral. | **Verificada como informação publicada, com data** | gov.pt lista Largo Ramos da Costa, 7520-159 Sines, 269 630 600 e `info@mun-sines.pt`.[3] Uma captura Wayback de 2026-11-07 apresenta Largo Ramos da Costa, 21-A, 7520-159, telefone e `geral@mun-sines.pt`.[1] Tratar como dados de publicação nos respetivos snapshots, não como teste de disponibilidade atual. |
| O2 | Coordenadas exatas indicadas no rascunho (`37.954653, -8.864333`). | **Não confirmada; substituir ou omitir** | DGAL apresenta `37.9545722,-8.8641678`.[4] A coordenada diferente do rascunho não foi reconciliada com fonte oficial; usar a coordenada DGAL com atribuição, sem alegar precisão independente. |
| O3 | NIPC 502563010. | **Corroborado apenas por agregador secundário** | TRINTA identifica Município de Sines pelo NIF 502563010.[14] A confirmação primária do registo fiscal não foi obtida nesta auditoria. |
| O4 | Balcão municipal de Porto Covo, endereço Rua do Mar n.º 4, permanece operacional. | **Não verificada** | A versão de gov.pt obtida nesta auditoria confirma os contactos gerais, mas não contém a alegação específica de Porto Covo.[3] A navegação de serviços na captura municipal antiga lista atendimento em Porto Covo, mas isso não valida o endereço alegado nem funcionamento atual.[1] |
| O5 | Ocupação atual de instalações em São Marcos / ZIL 2. | **Não suportada como estado atual** | Aviso municipal de 2009 refere Edifício Técnico, serviço de Urbanismo e São Marcos, no contexto de consulta de operação de loteamento ZIL II.[11] Documento histórico não demonstra ocupação, operação ou segurança física em 2026. |
| O6 | Segurança física, câmaras, perímetros ou controlos de acesso foram observados. | **Não observado** | Os apontamentos dizem que não houve observação presencial. O concurso de 2024 para vigilância/assistência balnear não comprova controlos da sede nem a eficácia de segurança física; a alegação de concurso não foi revalidada nesta auditoria. |
| I1 | WHOIS identifica `sines.pt` como registado pelo Município e lista quatro NS ClouDNS. | **Verificada no snapshot DNS.PT de 2026-12-06** | WHOIS consultado em DNS.PT indica Município de Sines, criação 06/03/2006 e NS `dns3/4/7/8.cloudns.net`.[28] Registo é evidência do titular registado, não de quem administra cada serviço atual. |
| I2 | `sines.pt` A atual, NS, MX e TXT; correio de `mun-sines.pt` via EOP. | **Snapshot histórico de consultas DNS, não evidência passiva nem estado atual** | `recon/dns.txt` e `recon/dns_extra.txt` registam respostas `dig` de 2026-11-28, incluindo A `195.23.140.168`, NS ClouDNS, resposta MX vazia para `sines.pt`, MX de `mun-sines.pt` para Microsoft EOP e endereços A/AAAA. Não foram reconsultados nesta auditoria; “sem resposta” não prova ausência persistente. |
| I3 | Não houve qualquer tráfego direto para infraestrutura do alvo durante o projeto. | **Contradita pelos próprios artefactos do grupo** | `recon/dns_extra.txt` guarda `dig` contra `185.136.96.88` para nomes `servicosonline.sines.pt` e `sig.sines.pt`, além de consultas DNS diretas a nomes-alvo. Assim, pode dizer-se “sem scanning ou exploração”; não se deve declarar “zero tráfego direto” para o trabalho inteiro. A presente auditoria não repetiu essas consultas. |
| I4 | Bloco `195.23.140.0/24` é NOS; AS1897 é origem da rota e AS2860 é maintainer. | **Suportada, com distinção importante** | RIPE RDAP de 2026-12-06 identifica o bloco como NOS.[16] Snapshot RIPE local `recon/whois_ip.txt` indica rota `195.23.0.0/16`, origin AS1897, maintainer `AS2860-MNT`; AS2860 não deve ser descrito como origem. O bloco/rota não prova que o município controla ou dedica o IP. |
| I5 | `servicosonline.sines.pt` e `sig.sines.pt` resolvem atualmente para `.6` e `.4` em NOWO/AS13156; PTR indica Netvisão. | **Parcial; histórico, não atual** | `recon/dns_extra.txt` contém respostas diretas de 2026-11-28. RDAP de 2026-12-06 atribui os blocos consultados a NOWO.[17] Shodan InternetDB também indexa `sines.pt` nos hostnames de `.4` e `.6`, sem provar controlo municipal.[22][23] |
| I6 | `193.126.238.122` e `62.28.222.60` são endereços históricos do domínio raiz `sines.pt`; `193.227.239.57` era Claranet. | **Atribuição ao domínio raiz não comprovada** | RapidDNS guardado associa `193.126.238.122`, `195.23.140.168` e `62.28.222.60` a `centrodeartes.sines.pt` e `tasquinhas.sines.pt`, não prova histórico do domínio raiz. RDAP identifica `.122` como NOS,[19] `.60` como PTPRIME-DC[18] e `.57` como PT-3GNTW.[20] Nenhum desses dados prova que os endereços serviram o domínio raiz ou que a alegação Claranet/datas está correta. |
| I7 | O stack Ruby/Rails/nginx observado em `195.23.140.168` é da Câmara de Sines. | **Atribuição indevida; remover** | Shodan lista hostnames alheios (`cim-ttm.pt`, `www.cm-rpena.pt` e PTR de NOS) para o mesmo IP.[27] Evidência de host partilhado/vhosts não autoriza atribuir o stack a Sines. |
| I8 | Existem 17 subdomínios e 16 certificados/3 nomes únicos. | **Contagens do artefacto confirmadas; não inventário atual** | `recon/subfinder.txt` tem 17 linhas únicas; `recon/crtsh.json` tem 16 linhas, 9 números de série únicos e 3 nomes (`*.sines.pt`, `sines.pt`, `informa.sines.pt`). São resultados guardados, sem prova de resolução atual; 16 é número de linhas, não número de certificados distintos. |
| I9 | Um certificado de `sines.pt` estava válido em 2026-12-06. | **Verificada em CT passivo** | CertSpotter devolveu uma emissão para `*.sines.pt` e `sines.pt`, válida 2026-10-16–2027-05-02, não revogada no resultado consultado.[15] CT prova emissão/nomes reportados, não alojamento, controlo de serviço ou segurança. `crt.sh` respondeu 502 na consulta desta auditoria; não interpretar como ausência de certificados. |
| I10 | `213.228.191.205` é VPN municipal exposta/vulnerável. | **Não estabelecida; apenas lead para revisão de proprietário** | Shodan indexou em 2026-12-06 NOWO/AS13156, 443, rótulo Check Point web security, HTTP 403 e certificado cujo CN inclui “FW-CMS VPN Certificate” e emissor contém `mun-sines.pt`.[26] RDAP indica alocação NOWO.[30] Isso não confirma propriedade/gestão municipal, serviço atual, configuração incorreta, VPN funcional ou explorabilidade. Valor SAN RFC1918 foi redigido dos apontamentos. |
| I11 | A pesquisa passiva não encontrou VPN/Citrix/favicons e não há outros serviços. | **Conclusão negativa não demonstrada** | As notas apenas registam ausência de resultados nos métodos/queries usados. Resultados vazios, 404, 502 ou limitação de cobertura não provam inexistência de serviços. Reformular como “não observado nas fontes consultadas”. |
| F1 | Seis PDFs revelam Xerox AltaLink, iTextSharp e autores específicos. | **Não verificada** | Ficheiros originais e saída ExifTool não estão retidos. O próprio `group_report.md` classifica a análise como pendente; nomes de autor e software não devem ser apresentados como achados confirmados. |
| F2 | `Zone.Identifier` / `ZoneId=3` é metadado publicado pela autarquia ou fuga de dados. | **Tecnicamente incorreta** | É um alternate data stream NTFS local criado pelo Windows no download; não demonstra metadado incorporado no PDF nem divulgação pela Câmara. Remover como exposição. |
| F3 | PDF do GOP 2025–2029 tem 220 páginas; relatório de avaliação 2010 tem 25 páginas. | **Verificado nos ficheiros locais** | `pdfinfo` nos PDFs retidos em `recon/` devolveu 220 e 25 páginas, respetivamente. A existência/conteúdo do ficheiro local não equivale a uma nova validação de cada alegação substantiva desses documentos. |
| D1 | PDF biográfico do vereador Hélder Alexandre Gil Guerreiro indica mandato 2017/2021, eleição CDU e ausência de delegações. | **Verificado como conteúdo histórico arquivado** | Wayback capturou o PDF em 2021-03-16; o documento declara mandato 2017/2021 e ausência de delegações.[40] Não confirma cargo, afiliação ou contactos atuais. |
| F4 | Wayback teve exatamente 20 capturas no total entre 2007-03-28 e 2016-06-25. | **Contagem limitada; não total** | `recon/wayback.json` preserva 20 linhas, query originalmente limitada a 20.[39] Uma consulta separada em 2026-12-06 devolveu 1000 linhas para cada padrão `www` e apex, atingindo o limite 1000; portanto não é inventário completo. Capturas indicam URLs/datas, não conteúdo nem sensibilidade. |
| F5 | Capturas Wayback confirmam páginas municipais e serviços atuais. | **Suportado somente como conteúdo histórico** | Página de contacto captura 2026-11-07; SinesGeo, 2025-04-07; projetos, 2024-12-22; contratação e serviços, 2026-04-02; notícia do orçamento, 2026-02-01.[1][5][6][7][8][9] Requisições de conteúdo de algumas capturas falharam inicialmente; presença na CDX não prova o conteúdo quando não foi descarregado. Nenhuma captura prova funcionamento atual. |
| F6 | O arquivo comprova referências municipais a PRR/Portugal 2020, contratação ANOGOV e portal de serviços online. | **Confirmado como texto de páginas arquivadas** | A página de projetos lista secções PRR e Portugal 2020.[6] Captura de contratação diz que a plataforma então usada era ANOGOV.[7] Captura de serviços descreve o portal online e o cofinanciamento.[8] Estas páginas históricas não provam estado atual dos projetos/serviços. |
| L1 | Não houve resultados de fuga relevantes em GitHub/Pastebin; não existem fugas. | **Não estabelecido** | Pesquisa GitHub `mun-sines.pt` devolveu 4 metadados de resultados e `@mun-sines.pt` devolveu 3; não foram abertas ocorrências para validar atribuição ou segredo.[35][36] Bing foi ruidoso para Pastebin; DuckDuckGo apresentou challenge não ultrapassado; HIBP não foi consultado. Não reproduzir/testar potenciais credenciais; não afirmar ausência de fugas. |
| P1 | Despacho n.º 45435/2025, de 10/11/2025, distribuiu pelouros pelos três nomes indicados. | **Verificado como conteúdo histórico; capturas IDs 6613/6614 byte-idênticas** | O PDF ID 6613 e a captura Wayback ID 6614 (2026-04-02) foram descarregados e comparados; ambos têm SHA-256 `d6fba93459b98f6fe00a8c36fc494b9a6d2b689b2c2e5b22b9113b63ac522913`. A cópia retida indica número, data e nomes/pelouros.[10][29] Isto resolve a divergência de conteúdo entre IDs, mas não prova cargos atuais. |
| P2 | Despacho de afetação de 2025 expõe quatro nomes no setor de TI e estrutura orgânica; Mapa de Pessoal 2026 tem 636 postos. | **Não verificado de forma independente** | O URL de 2025 (`document/file/12471`) está citado nos apontamentos, mas a consulta CDX específica não encontrou captura; o PDF e log de metadados não foram obtidos. Nomes, funções e números 636/564/72/7/5 permanecem sem validação documental. Não os tratar como atuais. |
| B1 | Orçamento 2026 é exatamente €41,467 milhões. | **Verificado por notícia municipal arquivada** | Notícia de 19-12-2025 afirma orçamento de €41.467.000 aprovado pela Assembleia Municipal.[9] É uma página municipal arquivada, não o PDF orçamental que não foi encontrado nas URLs consultadas. |
| B2 | TRINTA confirma 191 contratos, €8,9M, 62,3% ajuste direto, Jan–Ago 2026. | **Confirmado apenas como agregação secundária** | TRINTA declara 191 contratos e €8,9M com base em dados Portal BASE (IMPIC), edição 05-10-2026.[14] Não se reconciliaram registos individuais com BASE; os totais não são prova de contratos específicos, fornecedores ou acesso a sistemas. |
| B3 | Fornecedores Aquasis, Visualforma, SECTOR ZERO e Wire Maze somam €55.832,41 em contratos tecnológicos. | **Não suportada para 2026; remover** | PDF de dívidas 2017 contém Aquasis e Wire Maze em saldos históricos (incluindo dívida, não contratação atual).[12] PDF de adjudicações 2015 lista Wire Maze com um contrato de €21.465,96.[13] Nada nos documentos comprova a soma de 2026, Visualforma/SECTOR ZERO, relação atual ou acesso a infraestrutura. |
| B4 | DGAL/Portugal 2020/PRR comprovam rede de fornecedores e parcerias com acesso à infraestrutura. | **Inferência indevida** | DGAL lista Comunidade Intermunicipal do Alentejo Litoral, AMAGRA e Município – Empresa de Cartografia e Sistemas de Informação.[4] Página de projetos mostra categorias PRR/Portugal 2020.[6] Não demonstram contratos com fornecedores TI, acesso privilegiado, dependência operacional ou relacionamento atual. |
| T1 | Nomes, pelouros e contratos permitem phishing/BEC/clonagem de portais. | **Cenários, não achados técnicos** | Podem ser descritos como cenários hipotéticos de ameaça; os artefactos não evidenciam incidentes, contas expostas, falhas de autenticação ou probabilidade mensurada. Evitar linguagem que sugira vulnerabilidade confirmada. |

## Correções necessárias nos documentos

1. Substituir “sem tráfego direto para a infraestrutura” por: **“não foram executados scans nem exploração; os artefactos do grupo incluem consultas DNS a nomes-alvo, incluindo consultas dirigidas a `185.136.96.88`; por isso não se afirma ausência total de tráfego.”**
2. Identificar DNS e endereços de correio como observações datadas de 2026-11-28, não como estado atual ou recolha passiva de terceiro. Separar organização do bloco IP de controlo do serviço.
3. Remover as coordenadas `37.954653, -8.864333` salvo fonte independente; se mantida, usar a coordenada DGAL `37.9545722,-8.8641678` e atribuir-lhe a fonte.
4. Trocar “sem fugas” por “pesquisas limitadas não confirmaram fuga atribuível”; documentar contagens/limitações e manter HIBP como não consultado.
5. Manter ExifTool, Mapa de Pessoal 2026, ocupação atual de São Marcos/ZIL 2 e soma de fornecedores como **não verificados**, ou removê-los do resumo executivo.
6. Reformular IPs antigos como associações indexadas de subdomínios (não do domínio raiz), e não atribuir stack/serviço de IP partilhado à Câmara.
7. Tratar 191 contratos/€8,9M como estatística secundária TRINTA, com janela e edição explícitas; não chamá-la validação primária do BASE.
8. Remover a inferência de que projetos, protocolos ou listagens DGAL provam fornecedores com acesso à infraestrutura.
9. Citar a cópia arquivada do Despacho n.º 45435/2025 que foi efetivamente lida (ID 6613); manter nota de que outro artefacto menciona ID 6614, sem presumir que os ficheiros são idênticos.

## Cobertura e estado

Estado intermédio: o ledger cobre as principais afirmações identificadas nos relatórios e nos artefactos consultados, mas ainda não há reconciliação exaustiva de todas as claims com fontes primárias. A matriz `recon_audit_inventory.md` enumera e reconcilia os 36 ficheiros atuais: 34 revistos no nível especificado por linha (inclui uma cópia sanitizada), 1 artefacto preservado sem revisão substantiva e 1 original marcado local-only. “Revisto” não significa auditoria integral do ficheiro. O único artefacto preservado sem revisão substantiva é um payload Shodan suplementar, explicitamente excluído como evidência; as claims correspondentes usam excertos revistos. O JSON bruto com dados RFC1918 deve permanecer local; para partilha, usar a cópia sanitizada. A auditoria de claims continua incompleta pelas afirmações não verificadas e pela reconciliação pendente das fontes/citações; outputs ausentes permanecem lacunas, não evidência negativa.

A validação `sources.py verify --evidence`, executada com `HERMES_CITATION_LEDGER=amaro/sources_reassessment_2026-12-06.json`, devolve `citations OK`: 30 fontes distintas citadas, todas com quotes de evidência, num ledger de 40 entradas. Permanecem 10 entradas registadas mas não citadas neste documento. A ferramenta reporta 0/24 frases de prosa com proveniência porque exclui deliberadamente linhas de tabela, onde está a matriz claim-by-claim; esse resultado não demonstra cobertura integral. As 10 fontes não usadas e a cobertura narrativa devem continuar reconciliadas antes da entrega final; `citations OK` não equivale a auditoria completa.

## Sources

[1] https://web.archive.org/web/20261107012426/https://www.sines.pt/pages/295
    > "Largo Ramos da Costa, 21-A"
[3] https://www.gov.pt/entidades/camara-municipal-de-sines
    > "Largo Ramos da Costa
7520-159 SINES"
[4] https://portalautarquico.dgal.gov.pt/pt-PT/entidades-locais/concelhos/sines
    > "Comunidade Intermunicipal do Alentejo Litoral"
[5] https://web.archive.org/web/20250407192817/https://www.sines.pt/pages/1544
    > "A Câmara Municipal de Sines disponibiliza o portal SinesGeo"
[6] https://web.archive.org/web/20241222171936/https://www.sines.pt/pages/362
    > "Projetos cofinanciados / PORTUGAL 2020"
[7] https://web.archive.org/web/20260402182302/https://www.sines.pt/pages/302
    > "a Câmara Municipal de Sines adotou a utilização de plataformas eletrónicas de contratação"
[8] https://web.archive.org/web/20260402183843/https://www.sines.pt/pages/1512
    > "O Município de Sines disponibiliza o seu novo Portal de Serviços Online"
[9] https://web.archive.org/web/20260201233235/https://www.sines.pt/pages/396?news_id=4863
    > "O orçamento para 2026 tem o valor de 41 milhões e 467 mil euros"
[10] https://web.archive.org/web/20260429120555id_/https://www.sines.pt/cmsines/uploads/writer_file/document/6613/despacho_20251110___redistribuicao_de_pelouros.pdf
    > "Despacho n.º 45435 / 2025 10/11/2025"
[11] https://web.archive.org/web/20241126034705id_/https://www.sines.pt/cmsines/uploads/document/file/4257/aviso_019_2009.pdf
    > "Edifício Técnico da Câmara Municipal de Sines - Servi-"
[12] https://web.archive.org/web/20181112001308id_/https://www.sines.pt/uploads/document/file/7463/Listagem_de_d_vidas_a_fornecedores_a_31-12-2017.pdf
    > "AQUASIS- Sistema de informação, S.A. 47 124,77 €"
[13] https://web.archive.org/web/20220124230705id_/https://www.sines.pt/cmsines/uploads/document/file/5373/N.__de_contratos_adjudicados_por_fornecedor_2015.pdf
    > "Wire Maze - Sistemas de Informação, S.A 1 21.465,96 €"
[14] https://trinta.ai/compradores/municipio-de-sines-502563010
    > "O Município de Sines (NIF 502563010) assinou 191 contratos públicos no valor de 8,9 M€ de janeiro a agosto de 2026"
[15] https://api.certspotter.com/v1/issuances?domain=sines.pt&include_subdomains=true&expand=dns_names
    > ""not_before": "2026-10-16T00:00:00Z", "not_after": "2027-05-02T23:59:59Z""
[16] https://rdap.db.ripe.net/ip/195.23.140.168
    > ""handle": "195.23.140.0 - 195.23.140.255", "startAddress": "195.23.140.0", "endAddress": "195.23.140.255", "ipVersion": "v4", "name": "NOS""
[17] https://rdap.db.ripe.net/ip/213.228.152.4
    > ""handle": "213.228.152.0 - 213.228.152.255", "startAddress": "213.228.152.0", "endAddress": "213.228.152.255", "ipVersion": "v4", "name": "NOWO""
[18] https://rdap.db.ripe.net/ip/62.28.222.60
    > ""handle": "62.28.222.0 - 62.28.222.255", "startAddress": "62.28.222.0", "endAddress": "62.28.222.255", "ipVersion": "v4", "name": "PTPRIME-DC""
[19] https://rdap.db.ripe.net/ip/193.126.238.122
    > ""handle": "193.126.238.0 - 193.126.238.255", "startAddress": "193.126.238.0", "endAddress": "193.126.238.255", "ipVersion": "v4", "name": "NOS""
[20] https://rdap.db.ripe.net/ip/193.227.239.57
    > ""handle": "193.227.238.0 - 193.227.239.255", "startAddress": "193.227.238.0", "endAddress": "193.227.239.255", "ipVersion": "v4", "name": "PT-3GNTW""
[22] https://internetdb.shodan.io/213.228.152.4
    > ""hostnames": ["est-213-228-152-4.netvisao.pt", "sines.pt"]"
[23] https://internetdb.shodan.io/213.228.152.6
    > ""hostnames": ["sines.pt", "est-213-228-152-6.netvisao.pt"]"
[26] https://www.shodan.io/host/213.228.191.205
    > "Service label: Connectra Check Point Web Security httpd"
[27] https://www.shodan.io/host/195.23.140.168
    > "Hostnames include unrelated municipal/provider names: cim-ttm.pt, www.cm-rpena.pt, and 195-23-140-168.net.novis.pt."
[28] whois://whois.dns.pt/sines.pt — DNS.PT WHOIS record queried 2026-12-06
    > "Domain: sines.pt
Domain Status: Registered
Creation Date: 06/03/2006 14:20:28"
[29] https://web.archive.org/web/20260402193036id_/https://www.sines.pt/cmsines/uploads/writer_file/document/6614/despacho_20251110___redistribuicao_de_pelouros.pdf
    > "Despacho n.º 45435 / 2025 10/11/2025"
[30] https://rdap.db.ripe.net/ip/213.228.191.205
    > ""handle": "213.228.191.0 - 213.228.191.255", "startAddress": "213.228.191.0", "endAddress": "213.228.191.255", "ipVersion": "v4", "name": "NOWO""
[35] https://github.com/search?q=mun-sines.pt&type=code
    > "Query: `mun-sines.pt`
Result count returned: 4"
[36] https://github.com/search?q=%40mun-sines.pt&type=code
    > "Query: `@mun-sines.pt`
Result count returned: 3"
[39] http://web.archive.org/cdx/search/cdx?url=sines.pt/*&output=json&filter=statuscode:200&fl=timestamp,original&collapse=digest&limit=20 — Wayback CDX result saved in recon/wayback.json (limit 20)
    > ""timestamp",
    "original"
  ],
  [
    "20070328014709","
[40] https://web.archive.org/web/20210316043152id_/https://www.sines.pt/cmsines/uploads/writer_file/document/2147/councillor_helder_guerreiro.pdf — Wayback archived councillor biography PDF, capture 2021-03-16
    > "Mr. HÉLDER Alexandre Gil GUERREIRO
Councillor at Sines Municipal Council, Portugal
Term
2017/2021
Elected by CDU (Communist and Green parties coalition)
Areas of responsibility
No delegated or sub-delegated responsabilities."
