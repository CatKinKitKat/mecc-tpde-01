# TPDE 2026/2027 — Grupo 12

## Documentos

O relatório e a apresentação são escritos diretamente em LaTeX. O conteúdo de `group_report.md` foi transcrito para `report/chapters/`; `presentation.md` foi transcrito para `beamer/slides/`. Os Markdown permanecem como fontes originais de referência, mas não fazem parte do fluxo de compilação.

- `report/main.tex` — documento principal do relatório.
- `report/chapters/*.tex` — capítulos e anexos do relatório.
- `report/main.bib` — bibliografia do relatório.
- `beamer/main.tex` — documento principal da apresentação.
- `beamer/slides/*.tex` — secções/slides da apresentação.
- `beamer/main.bib` — bibliografia da apresentação.
- `TPDE.2627.GRUPO.12.relatorio.pdf` e `TPDE.2627.GRUPO.12.apresentacao.pdf` — PDFs atuais na raiz do projeto.

As pastas `report/` e `beamer/` contêm cópias autónomas dos respetivos templates LaTeX, incluindo fontes, recursos gráficos e licença. Não dependem dos repositórios de templates externos nem de Python ou Pandoc.

## Compilar o relatório

A partir de `report/`, com XeLaTeX e Biber instalados:

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
biber main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

Os anexos são incluídos depois da bibliografia em `report/main.tex`.

## Compilar a apresentação

A partir de `beamer/`:

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
biber main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

## Conteúdo do trabalho

- `group_report.md` e `presentation.md` são as versões Markdown existentes, a transcrever manualmente para as estruturas LaTeX.
- `main.bib` na raiz é a bibliografia de referência do grupo; foram copiadas versões para cada documento LaTeX.
- `amaro/`, `gelson/` e os restantes ficheiros de recon continuam a guardar as fontes e notas de trabalho.
- Os PDFs na raiz são os entregáveis atuais; os PDFs de compilação `main.pdf` dentro das pastas LaTeX são ignorados pelo Git.
