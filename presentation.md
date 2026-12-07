---
title: "Reconhecimento Passivo — Câmara Municipal de Sines"
subtitle: "TPDE — Grupo 12 (Metodologia PTES)"
author:
  - "Gonçalo Amaro"
  - "Gelson Kamapa"
institute: "Instituto Politécnico de Beja — ESTIG (MECC)"
date: "2026"
lang: pt-PT
toc: true
---

# 1. Âmbito e Resumo Executivo

## Âmbito e Restrições (PTES)

- **Alvo:** Câmara Municipal de Sines (`sines.pt` / `mun-sines.pt`).
- **Fase PTES:** *Intelligence Gathering* exclusivamente passivo.
- **Limite metodológico:** não foram executados scans nem exploração; contudo, os artefactos do grupo incluem consultas DNS a nomes-alvo, incluindo consultas dirigidas a `185.136.96.88`. Não se deve afirmar que o projeto inteiro gerou zero tráfego direto.
- **Hipótese de domínio inicial:** `cm-sines.pt` surge como hipótese descartada nas notas; a verificação específica não foi preservada nesta auditoria.

## Resumo Executivo

| Dimensão | Resultado Principal |
|---|---|
| Presença digital | Portal institucional; referências arquivadas a serviços online e SinesGeo; disponibilidade atual não verificada |
| Infraestrutura | 17 nomes no output `subfinder`; DNS/MX apenas em snapshots de consultas de 2026-11-28; propriedade de serviços não estabelecida |
| Exposição documental | Despacho de pelouros e orçamento sustentados por cópias arquivadas; estatísticas TRINTA são secundárias |
| Risco modelado | Engenharia social/*phishing* como cenário hipotético, não incidente ou falha confirmada |
| Leads técnicos | Shodan associa Apache 2.4.46 a duas etiquetas CVE; atribuição/configuração não confirmadas |
| Não verificado | ExifTool (6 PDFs), Mapa de Pessoal 2026, fornecedores TI, ocupação atual de instalações |

# 2. Inteligência Passiva

## 2.1 Organização e Presença Física

- **Sede/contactos publicados:** Largo Ramos da Costa, 7520-159 Sines; telefone 269 630 600; `info@mun-sines.pt` em gov.pt e `geral@mun-sines.pt` na captura municipal de 2026-11-07. A captura DGAL indica coordenadas `37.9545722,-8.8641678`; a coordenada diferente anteriormente indicada não foi reconciliada.
- **NIPC:** `502 563 010` aparece como NIF do comprador na agregação secundária TRINTA; confirmar em fonte primária antes de o apresentar como dado de registo fiscal.
- **Outras instalações:** há referência a atendimento em Porto Covo em conteúdo arquivado; endereço exato e operação atual não foram confirmados. O aviso municipal de 2009 menciona São Marcos/ZIL II, sem demonstrar ocupação atual.
- **Segurança física:** não houve observação presencial nem validação de câmaras, perímetros ou controlos. A referência a concurso de 2024 é apenas um lead documental.

## 2.2 Pegada Lógica — DNS e Correio

| Registo | Valor observado | Nota |
|---|---|---|
| `sines.pt` (A) | \url{195.23.140.168} | NOS Comunicações |
| `sines.pt` (NS) | `dns3`, `dns4`, `dns7`, `dns8.cloudns.net` | O artefacto regista consulta direta a `185.136.96.88`; outros IPs não preservados |
| `sines.pt` (MX) | *(nenhum no snapshot)* | Não prova ausência de receção de correio |
| `mun-sines.pt` (MX) | 10 \url{munsines-pt0i.mail.protection.outlook.com} | Microsoft EOP (AS8075) |

- Todos os valores da tabela são snapshots de consultas DNS datadas de 2026-11-28, não uma verificação do estado atual. As consultas `dig` são interação DNS direta, pelo que não devem ser descritas como exclusivamente passivas.
- O resultado MX de `mun-sines.pt` apontava para um hostname Microsoft EOP nesse snapshot; não prova o estado atual nem a titularidade da infraestrutura.

## 2.2 Pegada Lógica — Redes e ASNs

| Serviço / Domínio | IPv4 | Rede / ASN | PTR |
|---|---|---|---|
| `sines.pt` | \url{195.23.140.168} | \url{195.23.140.0/24} — NOS (rota `AS1897`, `AS2860-MNT`) | \url{195-23-140-168.net.novis.pt} |
| \url{servicosonline.sines.pt} | \url{213.228.152.6} | \url{213.228.152.0/24} — NOWO (`AS13156`) | \url{est-213-228-152-6.netvisao.pt} |
| `sig.sines.pt` (SinesGeo) | \url{213.228.152.4} | \url{213.228.152.0/24} — NOWO (`AS13156`) | \url{est-213-228-152-4.netvisao.pt} |

- **Histórico IP:** o output do backend RapidDNS associa alguns endereços a subdomínios (`centrodeartes`/`tasquinhas`), não prova histórico do domínio raiz. A atribuição de `193.227.239.57` à Claranet e as datas de última observação não estão demonstradas.

## 2.2 Leads CVE para laboratório (não confirmados)

Shodan InternetDB (2026-12-06) associa `213.228.152.4` ao CPE Apache HTTP Server 2.4.46 e etiqueta ambas as CVEs [@shodan_internetdb_213_228_152_4]. O bloco é da NOWO; atribuição e configuração municipal não confirmadas.

- **CVE-2021-40438:** SSRF em `mod_proxy`; versões até 2.4.48, dependente da configuração [@cve_2021_40438].
- **CVE-2023-25690:** request smuggling em configurações específicas de proxy/rewrite; versões até 2.4.55 [@cve_2023_25690].

**Próxima fase:** reproduzir apenas em VMs Proxmox isoladas, com origem fictícia e versões corrigidas de controlo. Nenhum teste ao Sines.

## 2.2 Subdomínios e Transparência de Certificados

- **`subfinder`:** 17 subdomínios identificados (ex.: `www`, `servicosonline`, `sig`, `biblioteca`, `arquivo`, `centrodeartes`, `informa`, `nautical`, `tasquinhas`).
- **`crt.sh`:** o artefacto guardado tem 16 linhas, 9 números de série únicos e 3 nomes (`*.sines.pt`, `sines.pt`, `informa.sines.pt`); não são 16 certificados distintos nem um inventário atual.
- **CertSpotter:** uma emissão para `*.sines.pt`/`sines.pt` foi devolvida em 2026-12-06, válida até 2027-05-02; CT não prova serviço alojado ou vulnerabilidade.
- **Serviços remotos:** as pesquisas limitadas não produziram resultados para AnyConnect, Citrix ou hashes de favicon; isso não prova inexistência.

## 2.3 Metadados, Ficheiros Expostos e Histórico Web

- **PDFs públicos verificados:**
  - Biografia de conselheiro (nome, mandato, partido, contactos, NIPC).
  - *Grandes Opções do Plano e Orçamento 2025–2029* (220 páginas).
  - *Relatório Anual de Avaliação* 2010 (25 páginas, riscos de corrupção).
  - Boletins municipais (*Sines em Agenda*, *SINEENSE*, *Sines Municipal*).
- **Wayback Machine (CDX):** 20 linhas numa consulta limitada a 20, entre `2007-03-28` e `2016-06-25`; não é um inventário completo.
- **Fugas de dados:** GitHub devolveu resultados de índice ambíguos; nenhum foi confirmado como segredo municipal. Pastebin foi inconclusivo e HIBP não foi consultado; não afirmar ausência de fugas.

## 2.3 Nota de Auditoria — Metadados Pendentes

- **ExifTool (6 PDFs):** notas preliminares referiam Xerox AltaLink C8135, iTextSharp e 4 autores, mas os ficheiros originais e o log do ExifTool não foram arquivados — **classificado como pendente**.
- **`Zone.Identifier` (`ZoneId=3`):** artefacto NTFS local criado pelo Windows durante o *download*, **não** evidência de fuga de metadados da autarquia.

## 2.4 Inteligência sobre Colaboradores

- **Endereços públicos observados:** `info@mun-sines.pt` e `geral@mun-sines.pt`; isto não valida um padrão de endereço para colaboradores.
- **Despacho n.º 45435/2025 (10/11/2025):** redistribuição de pelouros por:
  - **Álvaro dos Santos Beijinha** (Presidente — administração, finanças, tecnologia, desenvolvimento económico).
  - **Fernanda Maria da Silva Duarte** (Vereadora — urbanismo, obras, proteção civil, ambiente, educação).
  - **Ana Isabel Dias Correia** (Vereadora — habitação, cultura, saúde, ação social, RH).
- **Despacho de afetação (2025):** o PDF citado não foi obtido nem capturado na pesquisa CDX específica; nomes/unidades atribuídos a esse ficheiro permanecem por verificar.
- **LinkedIn:** perfis excluídos por impossibilidade de confirmação passiva.

## 2.5 Informação de Negócio e Relacionamentos

| Indicador | Evidência Verificada |
|---|---|
| Orçamento 2026 | €41,467 M em notícia municipal arquivada; PDF orçamental não obtido nesta verificação |
| Contratação pública (jan–ago 2026) | 191 contratos / €8,9 M segundo TRINTA, agregador secundário baseado em BASE; sem reconciliação de registos individuais |
| Financiamento europeu | Página municipal arquivada lista secções PRR e Portugal 2020; não valida projetos ativos |
| Relações institucionais | DGAL lista CIMAL, AMAGRA e Município – Empresa de Cartografia; não prova fornecedores com acesso à infraestrutura |

- **Pendente:** Mapa de Pessoal 2026 (636 postos) e soma alegada de €55.832,41 por fornecedores TI. Documentos históricos de 2015/2017 não demonstram contratos de 2026 nem acesso a sistemas.

# 3. Modelação de Ameaças

## 3.1 Ativos Críticos e Agentes de Ameaça

**Ativos críticos identificados:**
- Portal institucional (`sines.pt`) e referência arquivada a serviços online; disponibilidade e funções atuais não verificadas.
- Presença oficial no `gov.pt` e Portal Autárquico.
- Documentação nominal em despacho histórico e dados orçamentais; Mapa de Pessoal 2026 não obtido.

**Agentes de ameaça prioritários:**
- Atores de engenharia social e fraude por email (*BEC*).
- Atacantes focados em falsificação de fornecedores e recolha de credenciais.

## 3.2 Superfície e Vetores de Ataque

| Vetor de Ataque | Base Passiva | Impacto Potencial |
|---|---|---|
| *Phishing* dirigido (hipótese) | Nomes em despacho histórico; emails gerais; padrão individual não validado | Potencial; incidente não observado |
| Fraude a fornecedores (*BEC*, hipótese) | Dados secundários de contratos; fornecedores/acessos não validados | Potencial; incidente não observado |
| Clonagem do portal (hipótese) | Serviços online arquivados; operação/autenticação atuais não verificadas | Potencial; falha não confirmada |
| Pretextos a decisores políticos (hipótese) | Pelouros em despacho histórico | Potencial; cargos atuais não inferidos |

# 4. Conclusão e Recomendações

## 4.1 Mitigação e Deteção

**Plano de mitigação:**
- Rever a publicação de documentos com nomes, divisões e contactos internos.
- Uniformizar registos DNS e definir política de remoção de conteúdos obsoletos.
- Formação direcionada contra *phishing* e fraude de fornecedores (*BEC*).

**Mecanismos de deteção:**
- Alertas automáticos de transparência de certificados (`crt.sh`) e novos subdomínios.
- Monitorização de domínios semelhantes (*typosquatting*) face a `sines.pt` e `mun-sines.pt`.
- Registo e correlação de acessos anómalos no portal \url{servicosonline.sines.pt}.

## 4.2 Considerações Finais

- O trabalho não executou scans nem exploração; os artefactos do grupo incluem consultas DNS diretas a nomes-alvo. Esta auditoria não repetiu essas consultas.
- A revisão separou factos verificados, evidência histórica e lacunas; a cobertura documental completa ainda está pendente.
- **Próximo passo (Componente 2):** transpor um vetor relevante para o Laboratório de Ciberespaço (sem nunca testar sistemas reais).