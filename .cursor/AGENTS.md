# AGENTS — shadow-ux-agents

Instruções de projeto para o **Agent** do Cursor. Complementam as **rules** em `.cursor/rules/`; não substituem ficheiros normativos com `globs`.

## Obrigatório ao criar ou alterar recursos em `.cursor/`

Sempre que fores **criar ou editar** qualquer recurso dentro de `.cursor/` (nova **rule** `.mdc`, **agent** em `agents/`, **command** em `commands/`, **skill** em `skills/`, ou este `AGENTS.md`), segue integralmente:

**`.cursor/rules/cursor-ecosystem-pattern.mdc`**

Isso define hierarquia (rule = autoridade para conteúdo longo; agent = papel + remissões; skill = fluxo técnico; command = delegação curta), formatos e anti-padrões de redundância. Atualiza também `.cursor/README.md` quando entrar um fluxo ou tipo novo relevante.

## Ponteiros rápidos

| Tema | Onde |
|------|------|
| Índice da pasta `.cursor/` | `.cursor/README.md` |
| Documentação UX académica + ABNT | `.cursor/rules/ux-documento-academico-abnt.mdc` |
| Subagente documentação | `.cursor/agents/documentador.md` |
| Subagente revisão (pós‑Documentador) | `.cursor/agents/revisor.md` |
| Build DOCX | `.cursor/skills/build-docx-academico/SKILL.md` |
| Comando `/gerar` | `.cursor/commands/gerar.md` |
| Comando `/revisar` | `.cursor/commands/revisar.md` |

## Idioma

Conteúdo de documentação do utilizador em **português**, salvo nomes técnicos de ficheiros ou APIs.
