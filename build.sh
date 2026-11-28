#!/usr/bin/env bash
# Gera group_report.pdf a partir de group_report.md com o template IPBeja.
# Uso: ./build.sh
# Sobrepõe o caminho do template com MECC_REPORT_TEMPLATE=/caminho/para/mecc-report-template
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATE="${MECC_REPORT_TEMPLATE:-$ROOT/../../Templates/mecc-report-template}"

if [ ! -x "$TEMPLATE/build-report.sh" ]; then
  echo "Template nao encontrado: $TEMPLATE" >&2
  echo "Clonar https://github.com/CatKinKitKat/mecc-report-template.git e definir MECC_REPORT_TEMPLATE." >&2
  exit 1
fi

"$TEMPLATE/build-report.sh" "$ROOT/group_report.md" "$ROOT/group_report.pdf"
