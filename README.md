# mecc-tpde-grupo12

TPDE 2026/2027 - Grupo 12

Alvo: Câmara Municipal de Sines (`sines.pt`)

## Componentes

- Teste de penetração: reconhecimento passivo, metodologia PTES (20%)
- Tutorial de ataque web: trabalho individual (20%)

## Entregáveis

- Relatório, apresentação, vídeo
- Nomenclatura: `TPDE.2627.GRUPO.12.Y.Z`
- Prazo: 24 de janeiro de 2027, 23h59

## Ficheiros do grupo

- `amaro/findings.md` — notas de origem do Gonçalo (ASCII, pré-merge)
- `gelson/findings.md`, `gelson/TPDE-OSINT-SINES.*` — notas de origem do Gelson (pré-merge)
- `group_report.md` — relatório em prosa, pronto para Pandoc
- `main.bib` — bibliografia completa usada no relatório
- `verification.md` — auditoria independente das afirmações do Gelson
- `TPDE.2627.GRUPO.12.relatorio.pdf` — draft gerado a partir do Markdown
- `presentation.md` — slides em Markdown para o template Beamer
- `TPDE.2627.GRUPO.12.apresentacao.pdf` — apresentação gerada (17 slides)
- `disclaimer.md` — declaração de uso de IA
- `build_report.py` — script Python que chama o template de relatório
- `build.sh` — wrapper alternativo em Bash

As pastas `amaro/` e `gelson/` são fontes pré-merge; não são bibliografia e não são citadas individualmente.

## Gerar o PDF

O template de relatório está em:
<https://github.com/CatKinKitKat/mecc-report-template>

Clonar o template e indicar o caminho, se necessário:

```
git clone https://github.com/CatKinKitKat/mecc-report-template.git
MECC_REPORT_TEMPLATE=/caminho/para/mecc-report-template python3 build_report.py
```

Por omissão, `build_report.py` usa `../../Templates/mecc-report-template`.
Também aceita `--input`, `--output` e `--template`. Antes de compilar, verifica o
sistema operativo e os comandos necessários: Linux/TeX Live, macOS/MacTeX ou
Windows/MiKTeX. `xelatex`, `latexmk`, `biber` e `pandoc` têm de estar no `PATH`;
no Windows, também é necessário Bash (por exemplo, Git for Windows).
  
## Gerar a apresentação
  
O template de slides está em:
<https://github.com/CatKinKitKat/mecc-beamer-template>
  
```
../../Templates/mecc-beamer-template/build-presentation.sh presentation.md "TPDE.2627.GRUPO.12.apresentacao.pdf"
```
  
O output segue a nomenclatura do enunciado (`TPDE.2627.GRUPO.12.Y.Z`) e ficou com 16 slides (limite: 20).
  
## Integração com o Gelson

Adicionar os achados dele em `amaro/findings.md`, `gelson/findings.md` e `group_report.md`.
Novas fontes devem entrar em `main.bib` e ser citadas com chaves Pandoc (`@chave`).
python3 build_report.py

The report PDF is written as `TPDE.2627.GRUPO.12.relatorio.pdf` by default.
