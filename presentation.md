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
- **Regras cumpridas:** sem *scanning* ativo (Nmap, Nessus, Nikto, dirbuster ou *bruteforce*) e sem tráfego direto para a infraestrutura do alvo.
- **Domínio rejeitado:** `cm-sines.pt` descartado após verificação.

## Resumo Executivo

| Dimensão | Resultado Principal |
|---|---|
| Presença digital | Portal institucional (`sines.pt`), \url{servicosonline.sines.pt}, `sig.sines.pt`, `gov.pt` |
| Infraestrutura | 17 subdomínios (`subfinder`), DNS em ClouDNS, correio em Microsoft EOP |
| Exposição documental | Despachos de pessoal e pelouros, GOP 2025–2029 (220 pp.), 191 contratos (2026) |
| Risco dominante | Engenharia social passiva / *phishing* dirigido (`@mun-sines.pt`) |
| Pendente de validação | Metadados ExifTool (6 PDFs), Mapa de Pessoal 2026, fornecedores TI |

# 2. Inteligência Passiva

## 2.1 Organização e Presença Física

- **Sede:** Paços do Concelho, Largo Ramos da Costa, 21-A, 7520-159 Sines (`37.954653, -8.864333`).
- **Contactos:** `+351 269 630 600` | `geral@mun-sines.pt` | `info@mun-sines.pt` | NIPC `502 563 010`.
- **Outras instalações:** Espaço Cidadão de Porto Covo (confirmado); referências históricas a São Marcos e ZIL 2 (ocupação atual por confirmar).
- **Segurança física:** sem observação presencial; concurso público de 2024 para vigilância e assistência balnear publicado na área de contratação.

## 2.2 Pegada Lógica — DNS e Correio

| Registo | Valor observado | Nota |
|---|---|---|
| `sines.pt` (A) | \url{195.23.140.168} | NOS Comunicações |
| `sines.pt` (NS) | `dns3`, `dns4`, `dns7`, `dns8.cloudns.net` | `185.136.96–99.88` |
| `sines.pt` (MX) | *(nenhum)* | Sem receção de correio |
| `mun-sines.pt` (MX) | 10 \url{munsines-pt0i.mail.protection.outlook.com} | Microsoft EOP (AS8075) |

- Separação clara entre o domínio web (`sines.pt`) e o domínio de correio (`mun-sines.pt`).
- IPs do Exchange Online Protection são dinâmicos (*anycast*).

## 2.2 Pegada Lógica — Redes e ASNs

| Serviço / Domínio | IPv4 | Rede / ASN | PTR |
|---|---|---|---|
| `sines.pt` | \url{195.23.140.168} | \url{195.23.140.0/24} — NOS (rota `AS1897`, `AS2860-MNT`) | \url{195-23-140-168.net.novis.pt} |
| \url{servicosonline.sines.pt} | \url{213.228.152.6} | \url{213.228.152.0/24} — NOWO (`AS13156`) | \url{est-213-228-152-6.netvisao.pt} |
| `sig.sines.pt` (SinesGeo) | \url{213.228.152.4} | \url{213.228.152.0/24} — NOWO (`AS13156`) | \url{est-213-228-152-4.netvisao.pt} |

- **Histórico IP (passivo):** `193.126.238.122` e `62.28.222.60` observados em índices passivos (`rapiddns`); registo anterior Claranet (`193.227.239.57`) mantido como preliminar.

## 2.2 Subdomínios e Transparência de Certificados

- **`subfinder`:** 17 subdomínios identificados (ex.: `www`, `servicosonline`, `sig`, `biblioteca`, `arquivo`, `centrodeartes`, `informa`, `nautical`, `tasquinhas`).
- **`crt.sh`:** 16 registos para 3 nomes únicos (`*.sines.pt`, `sines.pt`, `informa.sines.pt`), com certificados GlobalSign AlphaSSL e Let's Encrypt históricos.
- **Serviços remotos:** sem resultados passivos para AnyConnect, Citrix ou *favicon hashes*.

## 2.3 Metadados, Ficheiros Expostos e Histórico Web

- **PDFs públicos verificados:**
  - Biografia de conselheiro (nome, mandato, partido, contactos, NIPC).
  - *Grandes Opções do Plano e Orçamento 2025–2029* (220 páginas).
  - *Relatório Anual de Avaliação* 2010 (25 páginas, riscos de corrupção).
  - Boletins municipais (*Sines em Agenda*, *SINEENSE*, *Sines Municipal*).
- **Wayback Machine (CDX):** 20 capturas entre `2007-03-28` e `2016-06-25`.
- **Fugas de dados:** sem resultados em GitHub/Pastebin; HIBP por domínio não consultado (sem chave API).

## 2.3 Nota de Auditoria — Metadados Pendentes

- **ExifTool (6 PDFs):** notas preliminares referiam Xerox AltaLink C8135, iTextSharp e 4 autores, mas os ficheiros originais e o log do ExifTool não foram arquivados — **classificado como pendente**.
- **`Zone.Identifier` (`ZoneId=3`):** clarificado tecnicamente como artefacto NTFS criado localmente pelo Windows durante o *download*, **não** representando fuga de metadados da autarquia.

## 2.4 Inteligência sobre Colaboradores

- **Padrão de email confirmado:** `@mun-sines.pt` (e não `@sines.pt`).
- **Despacho n.º 45435/2025 (10/11/2025):** redistribuição de pelouros por:
  - **Álvaro dos Santos Beijinha** (Presidente — administração, finanças, tecnologia, desenvolvimento económico).
  - **Fernanda Maria da Silva Duarte** (Vereadora — urbanismo, obras, proteção civil, ambiente, educação).
  - **Ana Isabel Dias Correia** (Vereadora — habitação, cultura, saúde, ação social, RH).
- **Despacho de afetação (2025):** expõe unidades orgânicas e 4 nomes completos no Setor de Sistemas e Tecnologias de Informação.
- **LinkedIn:** perfis excluídos por impossibilidade de confirmação passiva.

## 2.5 Informação de Negócio e Relacionamentos

| Indicador | Evidência Verificada |
|---|---|
| Orçamento 2026 | 41,467 M€ (≈ 41,5 M€) — GOP 2026–2030 |
| Contratação pública (jan–ago 2026) | 191 contratos públicos, ~8,9 M€ (Portal BASE / Trinta) |
| Financiamento europeu | Projetos Portugal 2020 e PRR publicados em `sines.pt` |
| Cooperação institucional | Protocolos e parcerias no Portal Autárquico (DGAL) |

- **Pendente:** Mapa de Pessoal 2026 (636 postos) e validação contratual de fornecedores TI (Aquasis, Visualforma, SECTOR ZERO, Wire Maze).

# 3. Modelação de Ameaças

## 3.1 Ativos Críticos e Agentes de Ameaça

**Ativos críticos identificados:**
- Portal institucional (`sines.pt`) e portal de serviços online (\url{servicosonline.sines.pt}).
- Presença oficial no `gov.pt` e Portal Autárquico.
- Documentação nominal (mapa de pessoal, despachos de pelouros) e dados orçamentais.

**Agentes de ameaça prioritários:**
- Atores de engenharia social e fraude por email (*BEC*).
- Atacantes focados em falsificação de fornecedores e recolha de credenciais.

## 3.2 Superfície e Vetores de Ataque

| Vetor de Ataque | Base Passiva | Impacto Potencial |
|---|---|---|
| *Phishing* dirigido (RH / TI) | Nomes reais + `@mun-sines.pt` | Comprometimento de contas internas |
| Fraude a fornecedores (*BEC*) | 191 contratos + concursos públicos | Desvio financeiro / falsificação |
| Clonagem do portal de serviços | \url{servicosonline.sines.pt} público | Recolha de credenciais de cidadãos |
| Pretextos a decisores políticos | Pelouros do Despacho 45435/2025 | Escalada de credibilidade em ataques |

- **Superfície externa:** portais web, subdomínios públicos, formulários e PDFs indexados (sem validação ativa).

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

- O reconhecimento passivo permitiu mapear a pegada digital e modelar ameaças realistas sem qualquer interação ativa com o alvo.
- A auditoria interna das fontes assegurou rigor científico, separando factos verificados de itens pendentes.
- **Próximo passo (Componente 2):** transpor um vetor relevante para o Laboratório de Ciberespaço (sem nunca testar sistemas reais).