# PRD — Shadow Platinum (Companheiro Shinobi)

**Versão:** 1.0  
**Última atualização:** abril de 2026  
**Plataforma:** aplicativo móvel (React Native / Expo)

---

## 1. Resumo executivo

**Shadow Platinum** é um aplicativo companheiro para jogadores de *Sekiro: Shadows Die Twice* que buscam a **platina no PlayStation**. O produto centraliza checklists (chefes, itens colecionáveis, próteses), troféus e um **indicador único de progresso** na tela inicial, reduzindo troca de abas, planilhas e guias externos.

**Proposta de valor:** uma única interface temática (“sombria”, identidade *shinobi*) para acompanhar o que falta na jornada rumo à platina, com dicas contextuais onde o app oferece dados estáticos.

---

## 2. Problema e oportunidade

| Problema | Como o produto ajuda |
|----------|----------------------|
| Informação espalhada em wikis, vídeos e listas | Listas curadas no app com filtros e detalhes por item/chefe |
| Dificuldade de saber “quanto falta” no geral | Painel de **progresso da platina** (média agregada das categorias) |
| Esquecimento do que já foi feito | Checklists persistentes na sessão (estado da aplicação; ver limitações) |

---

## 3. Objetivos do produto

1. **Organizar** o que falta por categoria (chefes derrotados, itens coletados, troféus obtidos).
2. **Consultar** em um só lugar local do chefe, fraquezas, dicas de parry e dicas de troféus, quando disponíveis nos dados.
3. **Visualizar** percentuais por categoria e um indicador agregado na home.

**Objetivos não prioritários na versão atual:** monetização, comunidade, sincronização em nuvem entre dispositivos.

---

## 4. Público-alvo e personas

- **Jogador focado em platina:** quer checklist claro, percentuais e poucos passos até marcar progresso.
- **Jogador exploratório:** usa filtros e modais de detalhe para planejar rotas e entender chefes antes de enfrentar.

**Premissa:** familiaridade com *Sekiro* e com o ecossistema de troféus do PlayStation; o app não substitui o jogo nem a PSN.

---

## 5. Escopo funcional (MVP / estado atual)

### 5.1 Autenticação e entrada

- Redirecionamento da raiz para fluxo de login.
- Telas de **login** e **cadastro** com validação de formulário (ex.: e-mail, regras de senha).
- **Credenciais de demonstração (mock):** fluxo completo de UI sem backend real; sucesso leva à área principal com abas.

### 5.2 Navegação principal (abas)

- **Home:** cabeçalho da marca, barra de progresso da platina, cards por categoria (próteses, chefes, itens, troféus) com fração e percentual; atalhos para telas relevantes.
- **Chefes:** lista com local, fraquezas, dicas de parry, estado derrotado; filtros/abas e modal de detalhes.
- **Itens:** checklist por região e tipo (semente, conta, prótese).
- **Troféus:** lista com título, descrição, dica, raridade e obtido/não obtido.
- **Perfil:** dados de usuário (mock), avatar (galeria / remover), alterar senha e excluir conta como fluxos de interface (sem API).

### 5.3 Estado e dados

- Dados de conteúdo **estáticos** em TypeScript (listas iniciais).
- Estado de checklist em **Zustand** (chefes, itens, troféus), com ações de marcar/desmarcar por `id`.

### 5.4 Experiência visual

- Tema escuro e acentos dourados, alinhados à identidade “Shadow / Shinobi”.
- Ícones e componentes reutilizáveis (cards, barras de progresso, inputs, modais).

---

## 6. Requisitos funcionais (numerados)

| ID | Requisito | Prioridade |
|----|-----------|------------|
| RF-01 | Exibir progresso agregado da platina na home com base nas categorias configuradas | Alta |
| RF-02 | Permitir marcar chefes como derrotados e refletir na home | Alta |
| RF-03 | Permitir marcar itens como coletados, organizados por região/tipo | Alta |
| RF-04 | Permitir marcar troféus como obtidos | Alta |
| RF-05 | Exibir detalhes de chefes (incl. modal) conforme dados disponíveis | Média |
| RF-06 | Filtrar listas (chefes/troféus) quando a UI oferecer filtros | Média |
| RF-07 | Fluxo de login/cadastro com validação e transição para abas após sucesso (mock) | Média |
| RF-08 | Perfil com seleção de foto local e ações simuladas (senha, exclusão) | Baixa |

---

## 7. Requisitos não funcionais

| ID | Requisito | Nota |
|----|-----------|------|
| RNF-01 | **Performance:** listas devem permanecer utilizáveis em dispositivos alvo do Expo SDK em uso | Adequar testes a aparelhos reais |
| RNF-02 | **Manutenibilidade:** conteúdo e regras de progresso separados em camadas (`data/`, stores, hooks) | Facilita atualização de listas pós-patch do jogo |
| RNF-03 | **Acessibilidade:** contraste e tamanhos tocáveis consistentes com o tema | Evoluir com labels e tamanhos de fonte conforme necessidade |
| RNF-04 | **Privacidade (futuro):** se houver backend, política clara para credenciais e dados de progresso | Fora do escopo do mock atual |

---

## 8. Fora de escopo (versão atual)

- Backend real, contas reais, recuperação de senha por e-mail.
- Persistência do progresso entre sessões (AsyncStorage, banco, nuvem) — **comportamento esperado hoje:** estado volátil salvo em memória salvo evolução do projeto.
- Notificações push, achievements oficiais da PSN integrados, ou sincronização com a conta PlayStation.

Esses itens podem compor **backlog** de produto, não são garantidos pelo PRD da linha de base.

---

## 9. Métricas de sucesso (sugeridas)

Quando houver instrumentação ou feedback de usuários:

- **Engajamento:** sessões que incluem ao menos uma marcação de checklist por semana (proxy de utilidade).
- **Conclusão de tarefas:** usuários que atingem 100% em uma categoria ou no progresso agregado (proxy de “platina assistida”).
- **Qualidade:** taxa de erros/crash em builds de produção; tempo médio na home vs. telas de lista.

Para o estágio atual (projeto de estudo/portfolio), o sucesso pode ser avaliado por **completude do escopo MVP** e **clareza da experiência** em dispositivo real/emulador.

---

## 10. Dependências e riscos

- **Dependência de conteúdo:** listas e textos precisam acompanhar patches do jogo; erros nos dados afetam confiança.
- **Marca e IP:** uso inspirado em *Sekiro*; distribuição pública exige atenção a direitos autorais e diretrizes de lojas.
- **Mock de auth:** usuários reais podem esperar conta persistente — comunicar limitações ou implementar persistência mínima.

---

## 11. Roadmap sugerido (não compromissório)

1. **Curto prazo:** persistência local do progresso (ex.: AsyncStorage) e da preferência de avatar.
2. **Médio prazo:** opcional backend leve (conta + sync) se o produto evoluir além de demo.
3. **Longo prazo:** export/import de progresso, temas, ou suporte a outros jogos (novo PRD).

---

## 12. Glossário

| Termo | Significado |
|-------|-------------|
| Platina | Completar todos os troféus listados no jogo na PSN (uso comum na comunidade). |
| Progresso da platina | Indicador agregado no app (média dos percentuais das categorias configuradas). |
| Mock | Implementação simulada (ex.: login fixo) para desenvolvimento e demonstração sem servidor. |

---

## 13. Aprovação e revisão

Este documento descreve o **comportamento pretendido e observado** do aplicativo Shadow Platinum como produto. Alterações de escopo (novas telas, backend, lojas) devem atualizar este PRD e a documentação técnica associada.

**Dono do documento:** equipe / mantenedor do repositório.  
**Stakeholders sugeridos para revisão:** desenvolvimento, UX (se aplicável), qualidade.
