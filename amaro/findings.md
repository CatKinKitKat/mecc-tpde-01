# TPDE - Grupo 12 - Recon Passiva

## Ficha de Reconhecimento Passivo - Camara Municipal de Sines

> TLDR: recolha em fontes públicas/índices e consultas DNS diretas registadas; não foram feitos scans nem exploração.

Alvo: Camara Municipal de Sines (Moodle, 16 Nov 2026).
Domínio institucional indicado pelas fontes: `sines.pt`. `cm-sines.pt` foi hipótese inicial; a evidência específica usada para a descartar não foi preservada nesta auditoria.
Executado: whois, dig, subfinder, theHarvester, curl, dorks Google/DDG, leitura de PDFs publicos.
Nao executado: dirbuster/gobuster, Nmap, Nessus, Nikto, bruteforce, ataques.
Merge com o Gelson: comparar outputs e consolidar no relatorio LaTeX.

### 1. Identificacao da Organizacao e Presenca Fisica

#### a) Sede e filiais: localizacao exata e mapeamento de instalacoes

> `whois sines.pt`
> `dig +short sines.pt A`
> `curl -s https://www.gov.pt/entidades/camara-municipal-de-sines`

Queries:
- `Camara Municipal de Sines site oficial dominio`
- `"Camara Municipal de Sines" morada contactos`
- `site:gov.pt "Camara Municipal de Sines"`

Info encontrada:
- Sede/contactos publicados: Largo Ramos da Costa, 7520-159 Sines; telefone 269 630 600; gov.pt indica info@mun-sines.pt. DGAL apresenta coordenadas 37.9545722,-8.8641678; coordenadas anteriormente anotadas não foram reconciliadas.
- Portal oficial: www.sines.pt .
- Porto Covo: há referência a atendimento em conteúdo arquivado; endereço Rua do Mar n.º 4 e funcionamento atual não foram confirmados nesta auditoria.
- WHOIS DNS.PT (consulta 2026-12-06): domínio registado para Município de Sines; criação 06/03/2006; nameservers dns3/dns4/dns7/dns8.cloudns.net. A data 1988-06-30 que aparece no início do WHOIS é da zona .PT, não de sines.pt.
- PDF biográfico arquivado em 2021 informa morada Largo Ramos da Costa 21 A e NIPC 502 563 010; evidência histórica, não confirmação atual.

#### b) Seguranca fisica: perimetros, camaras e controlos de acesso

> Sem comando local; observacao visual a fazer manualmente no Google Maps.

Queries:
- `"Camara Municipal de Sines" camaras seguranca acesso`
- `site:sines.pt "camaras" OR "vigilancia" OR "seguranca"`

Info encontrada:
- Sem observacao visual verificada de camaras ou perimetros; usar as coordenadas acima.
- Achado publico: concurso para "Servico de vigilancia, assistencia balnear, patrulhamento e coordenacao de nadadores salvadores - Epoca Balnear 2024" .
- Area de "Contratacao" do municipio publica avisos e concursos .

### 2. Pegada Logica e de Infraestrutura (Footprinting)

#### a) Propriedades de dominio: WHOIS, subdominios e historico DNS

> `whois sines.pt`
> `dig sines.pt ANY +noall +answer`
> `subfinder -d sines.pt -silent -o recon/subfinder.txt`
> `curl -s "https://crt.sh/?q=%.sines.pt&output=json"` -> artefacto guardado com 16 linhas, não 16 certificados únicos.

Queries:
- `site:crt.sh "sines.pt"`
- `"sines.pt" -site:sines.pt`

Info encontrada:
- WHOIS: a linha `created: 1988-06-30` pertence ao ccTLD .PT no cabeçalho IANA. O registo específico DNS.PT lista sines.pt como criado em 06/03/2006 e titular Municipio de Sines.
- A lista A.DNS.PT/B.DNS.PT/... no início do ficheiro é a infraestrutura do ccTLD .PT, não NS de sines.pt. O registo específico de sines.pt no WHOIS DNS.PT lista dns3/dns4/dns7/dns8.cloudns.net.
- O snapshot DNS de 2026-11-28 também lista os quatro NS ClouDNS; outputs `dig` são consultas DNS diretas e não devem ser classificados como estritamente passivos.
- TXT: o snapshot `dig` de 2026-11-28 registou um token GlobalSign; não repetir/publicar o valor completo nem inferir controlo atual.
- `subfinder`: 17 subdominios, entre eles www, servicosonline, biblioteca, arquivo, centrodeartes, informa, nautical, tasquinhas, sig.
- crt.sh: 16 linhas no artefacto guardado, 9 números de série únicos e 3 nomes: `*.sines.pt`, `sines.pt`, `informa.sines.pt`; não é um inventário atual.

#### b) Enderecamento IP: netblocks, ASN e topologia externa

> `dig +short sines.pt A`
> `whois 195.23.140.168`
> `curl -s "https://stat.ripe.net/data/prefix-overview/data.json?resource=195.23.140.168"` -> `data: null`

Queries:
- `site:bgp.he.net "sines.pt"`
- `site:ripe.net "sines.pt"`

Info encontrada:
- A: `195.23.140.168` no snapshot de 2026-11-28; estado atual não verificado.
- WHOIS do IP: `195.23.140.0/24`, netname `NOS`, descr `NOS COMUNICACOES S.A.`, country PT, org `ORG-TPS1-RIPE`, mnt-by `AS2860-MNT`, abuse `abuse@nos.pt`.
- RIPE indica rota `195.23.0.0/16` com origin AS1897 e maintainer AS2860-MNT; o maintainer não é o origin. RDAP atribui o bloco /24 a NOS, sem provar controlo municipal do serviço.

#### c) Servicos externos: cloud, VPN, Citrix, e-mail, favicon e tecnologias

> `dig sines.pt MX` -> sem registos MX
> `theHarvester -d sines.pt -b duckduckgo -l 50` -> 0 IPs, 0 emails, 0 pessoas, 0 hosts

Queries:
- `site:sines.pt "servicosonline" OR "balcao" OR "autenticacao"`
- `"Municipio de Sines" VPN OR Citrix OR Office365`
- `site:sines.pt "vpn" OR "citrix" OR "office365" OR "webmail"`

Info encontrada:
- Portal de servicos online em `servicosonline.sines.pt` , tambem linkado na pagina "Servicos Online" do site oficial .
- Sem resposta MX no snapshot de 2026-11-28; isto não prova ausência atual. O domínio `mun-sines.pt` devolveu um MX EOP nesse snapshot.
- Pesquisas limitadas não encontraram AnyConnect, Citrix ou favicon hash; ausência de resultado não prova inexistência.
- `theHarvester` DuckDuckGo nao encontrou IPs, emails, pessoas ou hosts.

### 3. Analise de Metadados e Ficheiros Expostos

#### a) Metadados de documentos publicos (PDF, DOCX, XLSX)

> `curl -sL -o recon/<ficheiro>.pdf <url>`
> `python3 -c "from pypdf import PdfReader; r=PdfReader('<ficheiro>'); print(r.pages.__getitem__(0).extract_text())"`
> `exiftool` disponivel, nao corrido sobre o conjunto todo

Queries:
- `site:sines.pt filetype:pdf`
- `site:sines.pt "@mun-sines.pt" OR "@sines.pt"`

Info encontrada:
- PDF biográfico arquivado em 2021: Hélder Alexandre Gil Guerreiro, mandato 2017/2021, CDU e sem delegações; conteúdo histórico verificado, não prova cargo atual.
- PDF "Grandes Opcoes do Plano e Orcamento 2025-2029", 220 paginas .
- PDF "Relatorio Anual de Avaliacao ... 2010", 25 paginas, riscos de corrupcao .
- Dork `filetype:pdf` tambem devolveu boletins "Sines em Agenda", "SINEENSE" e "Sines Municipal".

#### b) Fugas de credenciais ou dados em repositorios de terceiros

> Sem API key HIBP; nao consultado por dominio.

Queries:
- `site:github.com "sines.pt"`
- `site:pastebin.com "mun-sines.pt"`
- `"@mun-sines.pt" "password" OR "senha"`

Info encontrada:
- As pesquisas GitHub realizadas em 2026-12-06 devolveram resultados de índice ambíguos; nenhum conteúdo foi validado como fuga municipal. Pastebin foi inconclusivo e HIBP não foi consultado; não afirmar ausência de fugas.

#### c) Historico web: paginas e ficheiros removidos

> `curl -s "http://web.archive.org/cdx/search/cdx?url=sines.pt/*&output=json&filter=statuscode:200&fl=timestamp,original&collapse=digest&limit=20"` -> 200

Queries:
- `site:web.archive.org "sines.pt"`

Info encontrada:
- Wayback CDX: 20 linhas preservadas na query limitada a 20, entre 2007-03-28 e 2016-06-25; não é inventário completo.

#### d) Enumeracao muito leve de diretorios (opcional)

> NAO EXECUTADO nesta fase. Limites se for feito manualmente: wordlist curta, 1-2 threads, sem recursao, sem login, sem payloads, sem exploits.
> `gobuster dir -u https://www.sines.pt -w /usr/share/wordlists/dirb/common.txt -t 2 -q -o recon/gobuster.txt`
> `dirb https://www.sines.pt/ /usr/share/dirb/wordlists/small.txt -o recon/dirb.txt`
> Alternativa passiva: `site:sines.pt inurl:/admin/ OR inurl:/backup/ OR inurl:/uploads/`

Info encontrada:
- Nao executado; sem dados.

### 4. Inteligencia sobre Colaboradores

#### a) Estrutura organizacional, cargos e departamentos

Queries:
- `site:linkedin.com/in "Camara Municipal de Sines"`
- `site:linkedin.com/company "Municipio de Sines"`

Info encontrada:
- PDF de afetação de 2025 citado nos apontamentos não foi obtido nem capturado na pesquisa CDX específica; divisões e nomes atribuídos a esse documento permanecem não verificados.
- Conselheiro Helder Guerreiro, CDU, sem delegacoes .
- gov.pt descreve areas: saude, educacao, acao social, ambiente, transportes, comunicacoes, abastecimento, desporto, cultura, defesa do consumidor, protecao civil .
- Resultados LinkedIn nao foram confirmados como funcionarios; nao usar sem validacao.

#### b) Formato do e-mail institucional

> `theHarvester -d sines.pt -b duckduckgo -l 50` -> 0 emails

Queries:
- `"@mun-sines.pt"`
- `site:sines.pt "@"`

Info encontrada:
- Endereços públicos observados: `info@mun-sines.pt` e `geral@mun-sines.pt`; isto não valida um padrão individual de email dos colaboradores.
- theHarvester nao encontrou emails adicionais.

#### c) Exposicao de e-mails corporativos em bases de fuga

Queries:
- `"@mun-sines.pt" site:haveibeenpwned.com`
- `"@mun-sines.pt" "breach" OR "vazamento"`

Info encontrada:
- Nenhuma fuga foi confirmada. GitHub devolveu resultados de índice ambíguos; Pastebin foi inconclusivo e HIBP não foi consultado. Não concluir que não existem fugas.

### 5. Informacao de Negocio e Relacionamentos

#### a) Parceiros e fornecedores com acesso a infraestrutura

Queries:
- `site:base.gov.pt "Camara Municipal de Sines" contrato`
- `site:sines.pt "ajuste direto" OR "contrato"`

Info encontrada:
- Painel "Contratacao" no site oficial .
- Concurso publico de vigilancia/balnear 2024 .
- A ficha DGAL lista CIMAL, AMAGRA e uma entidade empresarial municipal; isso não comprova fornecedores de TI, acesso à infraestrutura ou dependência operacional.
- Base.gov: dork encontrou contratos, mas os PDFs tentados devolveram 404; nao usar como evidencia.

#### b) Dados financeiros, aquisicoes e tecnologias criticas

> `curl -sL -o recon/gop_2025_2029.pdf https://www.sines.pt/cmsines/uploads/document/file/12287/grandes_opcoes_do_plano_e_orcamento_2025_2029.pdf`

Queries:
- `site:sines.pt "relatorio anual" OR "orcamento"`

Info encontrada:
- Pagina "Opcoes do Plano / Orcamento" .
- GOP 2025-2029, 220 paginas .
- Relatorio Anual de Avaliacao 2010, 25 paginas .

### 6. Modelacao de Ameacas

- Ativos críticos/indicadores: `sines.pt`, perfis institucionais em `gov.pt`/Portal Autárquico e uma referência arquivada a `servicosonline.sines.pt`; disponibilidade e funções atuais do portal de serviços não foram verificadas.
- Documentos públicos incluem informação de planeamento/orçamento; o Mapa de Pessoal 2026 não foi obtido e nomes/unidades nele atribuídos não foram verificados.
- Ameaças hipotéticas: phishing/BEC usando dados públicos; não foi observado incidente e o padrão individual `@mun-sines.pt` não foi validado.
- Fraude/BEC baseada em informação de contratação é apenas hipótese; TRINTA é agregador secundário e não se validaram fornecedores, contratos individuais ou acesso a sistemas.
- Indicadores públicos observados: portal institucional, nomes de subdomínios nos artefactos recolhidos e PDFs históricos arquivados; disponibilidade atual, formulários e indexação não verificados.
- Cenários de engenharia social baseiam-se em pelouros históricos e contactos gerais publicados; mapa de pessoal e padrão individual de email não verificados. Não se estabeleceu relação atual de fornecedores com a infraestrutura.

## Fontes

 https://www.sines.pt
 https://www.gov.pt/entidades/camara-municipal-de-sines
 https://portalautarquico.dgal.gov.pt/pt-PT/entidades-locais/concelhos/sines
 https://www.sines.pt/pages/343
 https://www.sines.pt/cmsines/uploads/writer_file/document/2147/councillor_helder_guerreiro.pdf
 https://www.sines.pt/cmsines/uploads/document/file/12471/despacho_20250509___afetacao_e_reafetacao_dos_trabalhadores_do_mapa_de_pessoal_da_camara_municipal_de_sines.pdf
 https://www.sines.pt/uploads/document/file/1471/Relat_rio_Anual_de_Avalia__o_de_2010_e_actualiza__o_do_plano_para_2011.pdf
 https://www.sines.pt/cmsines/uploads/document/file/12287/grandes_opcoes_do_plano_e_orcamento_2025_2029.pdf
 https://crt.sh/?q=%.sines.pt&output=json
 http://web.archive.org/cdx/search/cdx?url=sines.pt/*&output=json&filter=statuscode:200&fl=timestamp,original&collapse=digest&limit=20
 https://www.sines.pt/pages/302
 https://www.sines.pt/pages/862?news_id=3969
 https://www.sines.pt/pages/1512
 https://servicosonline.sines.pt
 https://stat.ripe.net/data/network-info/data.json?resource=195.23.140.168
