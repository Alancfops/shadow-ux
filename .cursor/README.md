# Configuração Cursor (projeto)

**Entrada do Agent (projeto):** `AGENTS.md` — obriga a seguir `rules/cursor-ecosystem-pattern.mdc` ao criar ou alterar qualquer recurso em `.cursor/`.

Hierarquia para **evitar redundância**: regra com `globs` injeta contexto ao trabalhar em `docs/**/*.md`; comandos e agentes **apontam** para ficheiros em vez de copiar listas longas.

| Tipo | Caminho | Função |
|------|---------|--------|
| **AGENTS** | `AGENTS.md` | Briefing global do Agent; obrigação de seguir `cursor-ecosystem-pattern` ao mudar `.cursor/`. |
| **Rule** | `rules/*.mdc` | Requisitos persistentes; `ux-documento-academico-abnt` = estrutura 1–7 + ABNT. |
| **Agent** | `agents/*.md` | Papel + remissões; sem duplicar a regra. |
| **Skill (projeto)** | `skills/<nome>/SKILL.md` | Workflow técnico pontual (ex.: build DOCX). |
| **Command** | `commands/*.md` | Prompt curto do `/nome-do-ficheiro`; encadeia rule + agent + skill. |
| **Meta‑regra** | `rules/cursor-ecosystem-pattern.mdc` | Padrão para criar/editar qualquer item acima sem redundância. |

**Ordem de leitura sugerida ao usar `/gerar`:** `commands/gerar.md` → `agents/documentador.md` → `rules/ux-documento-academico-abnt.mdc` → `skills/build-docx-academico/SKILL.md`.

**Após o Documentador entregar texto:** comando `/revisar` → `commands/revisar.md` → `agents/revisor.md` (mesma regra ABNT/UX que no `/gerar`).

Ao **criar** novos agents/commands/skills/rules, seguir `rules/cursor-ecosystem-pattern.mdc`.

Nota: comandos são Markdown; o nome do ficheiro (ex.: `gerar.md`) define `/gerar`. Documentação oficial: [Cursor — Rules](https://docs.cursor.com/context/rules) e documentação de *slash commands* no site Cursor.
