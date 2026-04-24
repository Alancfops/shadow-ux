#!/usr/bin/env python3
"""
Gera docs/documentacao-completa.docx a partir de docs/modelo_final.md usando Pandoc.

Execute na raiz do repositorio (recomendado com venv ativo em scripts/.venv):
  python scripts/build_docx.py

Requisito: Pandoc instalado e disponivel no PATH (https://pandoc.org).
O processo roda com cwd=docs/ para resolver imagens com caminhos relativos (ex.: ../assets/).
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
MD_FILE = DOCS_DIR / "modelo_final.md"
OUT_FILE = DOCS_DIR / "documentacao-completa.docx"


def main() -> int:
    if not MD_FILE.is_file():
        print(f"Erro: arquivo nao encontrado: {MD_FILE}", file=sys.stderr)
        return 1
    pandoc = shutil.which("pandoc")
    if not pandoc:
        print(
            "Erro: 'pandoc' nao encontrado no PATH. Instale o Pandoc: https://pandoc.org/installing.html",
            file=sys.stderr,
        )
        return 1
    cmd = [
        pandoc,
        str(MD_FILE.name),
        "-o",
        str(OUT_FILE.name),
        "--standalone",
    ]
    try:
        subprocess.run(cmd, cwd=DOCS_DIR, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Erro ao executar Pandoc (codigo {e.returncode}).", file=sys.stderr)
        return e.returncode or 1
    print(f"Gerado: {OUT_FILE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
