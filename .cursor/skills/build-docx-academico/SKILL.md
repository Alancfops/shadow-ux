---
name: build-docx-academico
description: Builds academic/UX DOCX from Markdown via Pandoc and scripts/build_docx.py under scripts/.venv. Use when exporting documentacao-completa.docx, editing the build script, venv setup, or fixing Word/images — not for Markdown section content (see project rule).
---

# Build DOCX (academico / UX)

## Escopo

- **Este skill:** ferramentas (Pandoc, Python, caminhos, venv, troubleshooting).
- **Fora deste skill:** texto da capa, persona, jornada 5×6, fluxos — ver `.cursor/rules/ux-documento-academico-abnt.mdc` e `docs/modelo_final.md`.

## Pipeline

1. Entrada: `docs/modelo_final.md`.
2. Conversão: `scripts/build_docx.py` executa Pandoc com **`cwd=docs/`** (resolve `../assets/...`).
3. Saída: `docs/documentacao-completa.docx` (`--standalone`).
4. Requisito sistema: **Pandoc** no `PATH` (não vem do pip).

## venv em `scripts/.venv`

**Windows (raiz do repo):**

```text
python -m venv scripts/.venv
scripts\.venv\Scripts\activate
python -m pip install -U pip
python -m pip install -r scripts/requirements-docx.txt
python scripts/build_docx.py
```

**Linux / macOS:**

```text
python3 -m venv scripts/.venv
source scripts/.venv/bin/activate
python -m pip install -U pip
python -m pip install -r scripts/requirements-docx.txt
python scripts/build_docx.py
```

O script usa **stdlib**; `requirements-docx.txt` é para dependências futuras (ex.: `python-docx`).

## Pós-conversão no Word

Margens, fonte 12, 1,5, justificado, citações: tabela na **regra** `ux-documento-academico-abnt.mdc` — o Pandoc não aplica layout ABNT completo.

## Troubleshooting

| Problema | Ação |
|----------|------|
| `pandoc` não encontrado | Instalar Pandoc; `pandoc --version`. |
| Capa sem imagem | `cwd` deve ser `docs/` (o script já faz); conferir `assets/logo/logo_cesmac.png`. |
| Encoding | Salvar `modelo_final.md` como UTF-8. |

## Ficheiros

- `scripts/build_docx.py`, `scripts/requirements-docx.txt`, `scripts/generate-docx.ps1` (alternativa PowerShell).
