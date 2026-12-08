# TPDE Grupo 12 — relatório LaTeX

Relatório do Grupo 12 transcrito de `../group_report.md` para os ficheiros LaTeX deste diretório. `group_report.md` permanece como fonte de referência; não integra o processo de compilação.

## Compilar

Requisitos: XeLaTeX, Biber e pacotes TeX Live usados por `main.tex`.

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
biber main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

Executar nesta pasta. O PDF final está em `../TPDE.2627.GRUPO.12.relatorio.pdf`.

## Estrutura

- `main.tex`: capa, folha de rosto, resumos, índice, bibliografia e ordem dos capítulos/anexos.
- `chapters/01-resumo-executivo.tex` a `04-conclusao.tex`: transcrição do corpo do relatório.
- `chapters/anexos.tex`: transcrição dos dez anexos.
- `frontmatter/abstracts.tex`: resumo e abstract.
- `main.bib`: bibliografia do relatório.
- `fonts/`, `resources/`, `NORMAS.md`: fonte licenciada, logótipo e referência das normas IPBeja.

O documento usa LaTeX diretamente; não requer Python, Pandoc nem scripts de geração. O template evita classes e macros personalizadas e usa XeLaTeX/Biber.
