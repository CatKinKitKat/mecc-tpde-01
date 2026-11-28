#!/usr/bin/env python3
"""Convert a Markdown report to PDF with Amaro's mecc-report-template.

Defaults:
  input  = group_report.md
  output = group_report.pdf
  template = $MECC_REPORT_TEMPLATE, or ../../Templates/mecc-report-template
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

TEMPLATE_URL = "https://github.com/CatKinKitKat/mecc-report-template.git"
SCRIPT_DIR = Path(__file__).resolve().parent


def find_template(explicit: str | None) -> Path | None:
    candidates: list[Path] = []
    if explicit:
        candidates.append(Path(explicit).expanduser())
    env = os.environ.get("MECC_REPORT_TEMPLATE")
    if env:
        candidates.append(Path(env).expanduser())
    candidates.extend(
        [
            SCRIPT_DIR.parent.parent / "Templates" / "mecc-report-template",
            SCRIPT_DIR / "mecc-report-template",
            Path.cwd() / "mecc-report-template",
        ]
    )
    for candidate in candidates:
        if (candidate / "build-report.sh").is_file():
            return candidate.resolve()
    return None


def resolve_from_script(value: str) -> Path:
    path = Path(value).expanduser()
    return path if path.is_absolute() else (SCRIPT_DIR / path).resolve()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="group_report.md", help="Markdown source")
    parser.add_argument("--output", default="group_report.pdf", help="PDF destination")
    parser.add_argument("--template", default=None, help="Path to mecc-report-template")
    args = parser.parse_args()

    source = resolve_from_script(args.input)
    target = resolve_from_script(args.output)

    if not source.is_file():
        print(f"erro: ficheiro de entrada nao encontrado: {source}", file=sys.stderr)
        return 1

    template = find_template(args.template)
    if template is None:
        print("erro: mecc-report-template nao encontrado.", file=sys.stderr)
        print(f"Clonar {TEMPLATE_URL} e definir MECC_REPORT_TEMPLATE.", file=sys.stderr)
        return 1

    build_script = template / "build-report.sh"
    print(f"Template: {template}")
    print(f"Input:    {source}")
    print(f"Output:   {target}")
    return subprocess.run([str(build_script), str(source), str(target)], check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
