# Arquitetura de agentes

## Tese
A definir. O autor ainda vai revisitar este assunto antes de fechar a tese.

Ponto de partida, nas palavras do autor (16/10/2026): o foco é aprender a **analisar a situação para
escolher a arquitetura de agentes certa para cada caso**. A primeira coisa a olhar é a necessidade de
orquestração e processo: se a tarefa exige um plano estrito, feito em código, por auditoria, órgão
externo ou necessidade de demonstrar que o processo foi seguido.

## Status
Rascunho, não revisado. Só registra o que ficou em aberto.

## Evidências
- **Fonte:** Anthropic, *Building Effective AI Agents: Architecture Patterns and Implementation
  Frameworks* (PDF, 29 páginas, sem data de publicação no documento). Lido pelo autor e conferido contra
  o resumo dele em 16/10/2026. Guia do fornecedor, sem teste independente.

## Conexões
- `decision-models.md`: escolher a arquitetura é decidir e rotear. Hipótese do assistente, ainda não
  validada: pode ser o mesmo gargalo.
- `specialist-vs-generalist.md`: when to split into specialists, based on context growth.
- `agentic-where-to-start.md`: where to start with agents.
- `single-agent-pattern.md`: one loop is strong and the place to start: easier context, easier to improve, trust in the model.
- `hierarchical-agents-pattern.md`: hierarchy probably only works limited to one level, because of context handoff.
- `generator-evaluator-pattern.md`: one agent produces, an independent one checks; needs clear criteria.
- `swarm-pattern.md`: peer agents, no manager; thinly documented, structure added around them.
- `parallel-workflow-pattern.md`: independent tasks in parallel, to speed up work; no handoff between workers.
- `sequential-workflow-pattern.md`: fixed skeleton with free agents in the unstructured steps; evaluate each node by context and freedom.

## Em aberto
- **Controle alto: workflow em código ou agente único?** O PDF diz que controle alto leva a *agente único
  ou workflow sequencial*, porque um agente único com critérios claros é mais fácil de auditar do que um
  multiagente. O resumo do autor só citava workflow em código. Falta decidir qual vai na tese.
- **Lacunas do resumo do autor, a incorporar:**
  - Evaluator-optimizer (gerador + avaliador em ciclos; critérios claros; custa mais tokens).
  - Restrições como terceira pergunta (custo em tokens, tempo até o mercado, evolução de longo prazo).
  - Skills como camada transversal, não como degrau da escada.
  - Agente único também serve a problemas abertos; testar agente único com skills antes de multiagente.
  - Variantes de paralelo (*sectioning*, *voting*) e híbridos.
- **Números do PDF a tratar com desconfiança:** multiagente superando agente único em 90,2% (pesquisa
  interna da Anthropic); 10 a 15 vezes mais tokens (sem fonte); enxame levemente melhor que supervisor
  (benchmark inicial).
