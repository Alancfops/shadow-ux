# /gerar

Comando para gerar documentação completa e o DOCX. **Não repetir** listas da regra ou da skill — apenas seguir os caminhos abaixo.

## Delegação

| Papel | Ficheiro |
|-------|----------|
| Tom e papel | Agente `.cursor/agents/documentador.md` |
| Estrutura 1–7, ABNT (conteúdo) | Regra `.cursor/rules/ux-documento-academico-abnt.mdc` |
| Pandoc, venv, `build_docx.py` | Skill `.cursor/skills/build-docx-academico/SKILL.md` |

## Passos

1. Ler e aplicar a **regra** ao `docs/modelo_final.md` (e coerência com `docs/PRD.md` e artefatos referenciados).
2. Build: executar o que a **skill** define (`python scripts/build_docx.py` com venv se usado; Pandoc obrigatório).
3. Confirmar `docs/modelo_final.md` e `docs/documentacao-completa.docx` + resumo breve.

## Restrições

- Não reinventar o pipeline DOCX; não recitar a estrutura 1–7 no chat se a regra já aplica.
