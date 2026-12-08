# TPDE Grupo 12 — apresentação Beamer

Apresentação do Grupo 12 transcrita de `../presentation.md` para `slides/content.tex`. O Markdown permanece como fonte de referência, mas não integra a compilação.

## Compilar

Requisitos: XeLaTeX, Biber e pacotes TeX Live usados por `main.tex`.

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
biber main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

Executar nesta pasta. O PDF final está em `../TPDE.2627.GRUPO.12.apresentacao.pdf`.

## Estrutura

- `main.tex`: capa, índice, bibliografia e configuração Beamer 16:9.
- `slides/content.tex`: slides transcritos da apresentação Markdown.
- `main.bib`: fontes citadas nos slides.
- `fonts/`, `resources/`, `LICENCE`: fonte EB Garamond, logótipos e licença.

O documento é LaTeX puro e usa apenas XeLaTeX/Biber para compilar; não requer Python, Pandoc nem scripts de geração. O PDF final contém 18 páginas, incluindo capa, índice e referências.
