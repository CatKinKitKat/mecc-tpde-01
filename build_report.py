#!/usr/bin/env python3
"""Convert a Markdown report to PDF with Amaro's mecc-report-template.

Defaults:
  input  = group_report.md
  output = TPDE.2627.GRUPO.12.relatorio.pdf
  template = $MECC_REPORT_TEMPLATE, or ../../Templates/mecc-report-template
"""
from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


TEX_DISTRIBUTIONS = {
    "Linux": "TeX Live",
    "Darwin": "MacTeX",
    "Windows": "MiKTeX",
}
BUILD_TOOLS = ("xelatex", "latexmk", "biber", "pandoc")


def tex_distribution_for(system: str | None = None) -> str:
    system = system or platform.system()
    try:
        return TEX_DISTRIBUTIONS[system]
    except KeyError as exc:
        supported = ", ".join(TEX_DISTRIBUTIONS)
        raise ValueError(f"Unsupported operating system '{system}'. Supported: {supported}.") from exc


def check_build_requirements(
    system: str | None = None, which=shutil.which
) -> tuple[str, list[str]]:
    system = system or platform.system()
    distribution = tex_distribution_for(system)
    required: list[str] = list(BUILD_TOOLS)
    if system == "Windows":
        required.append("bash")
    missing = [command for command in required if which(command) is None]
    return distribution, missing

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
    parser.add_argument("--output", default="TPDE.2627.GRUPO.12.relatorio.pdf", help="PDF destination")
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

    system = platform.system()
    try:
        distribution, missing = check_build_requirements(system)
    except ValueError as exc:
        print(f"erro: {exc}", file=sys.stderr)
        return 1
    platform_name = "macOS" if system == "Darwin" else system
    print(f"Platform: {platform_name} ({distribution})")
    if missing:
        print(f"erro: ferramentas em falta: {', '.join(missing)}", file=sys.stderr)
        print(
            f"Instale {distribution} e os comandos listados acima; "
            "no Windows, use Bash (por exemplo, Git for Windows).",
            file=sys.stderr,
        )
        return 1

    build_script = template / "build-report.sh"
    command = [str(build_script), str(source), str(target)]
    if system == "Windows":
        command.insert(0, shutil.which("bash") or "bash")
    print(f"Template: {template}")
    print(f"Input:    {source}")
    print(f"Output:   {target}")
    return subprocess.run(command, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
