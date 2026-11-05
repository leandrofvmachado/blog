---
tags: [estudar, agents-production]
---
# Agentes em produção: referências para estudo

## Status
**Material bruto, não revisado. A maior parte vai ser removida na revisão do autor.** A base deve ficar
enxuta: muitas referências, pouco texto. Quem editar este arquivo: não expanda os resumos, não transforme
isto em texto corrido, e apague o que o autor não confirmar. Entrada que sobreviver à revisão vira
referência curta dentro do assunto certo (`arquitetura-de-agentes.md`, `agentes-long-running.md`,
`evals-de-prompt.md`), e este arquivo deixa de existir.

Origem: pesquisa de 2/11/2026 (janela: nov/2025 a nov/2026). Relatório completo, citações literais e
log de leitura ficam fora do git: `content/research/production-agents-lessons/` (`report.md`,
`notes.md`). Todos os números abaixo são **autodeclarados pelas empresas**, sem verificação independente.

## Padrões (hipótese do assistente, não confirmada pelo autor)
- **Menos ferramentas, mais largas.** R9, R11; R15 curva as ferramentas por tarefa.
- **Subagentes hierárquicos falham; tarefas paralelas e independentes funcionam.** R5, R6, R11 contra R1, R2.
- **Esqueleto fixo com nós de agente.** R15. Verificador de outro modelo: R1.
- **Execução durável (Temporal).** R7, R8.
- **Ambiente e contexto contam mais que modelo.** R4, R6, R8, R11.
- **Avaliar a trajetória, não a resposta final.** R16; produção real antes de eval: R5.
- **Estado em arquivos, não em mensagens.** R3, R4, R18.
- **Parar de verdade: o stop deve cancelar timers.** R22.
- **Contraponto "sem humano no loop":** R4 funcionou com muito andaime; R23 falhou.

## Referências
Colunas: lido = completo / parcial. Tipo: 1ª mão = relato do próprio time.

| # | Fonte | Data | Tipo | Em uma linha | Lido |
|---|---|---|---|---|---|
| R1 | [Shopify, agentic harness](https://shopify.engineering/building-an-agentic-harness-that-outlasts-the-model) | 2026-07-29 | 1ª mão | Caçadores em paralelo + verificador de outro modelo; testes como oráculo; generalistas deram ruído. | completo |
| R2 | [Anthropic, harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps) | 2026-03-24 | 1ª mão | Planner/gerador/avaliador; "context anxiety"; reset de contexto em vez de compactação. | parcial |
| R3 | [Anthropic, effective harnesses](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) | ~2025-11-28 (data do HN) | 1ª mão | Falhas: tentar tudo de uma vez e declarar pronto cedo; arquivo de progresso + git. | parcial |
| R4 | [OpenAI, harness engineering](https://openai.com/index/harness-engineering/) | 2026-02-11 | 1ª mão | 0 linhas manuais, ~1,5 mil PRs; AGENTS.md como índice; limpeza contínua do "AI slop". | completo |
| R5 | [PostHog, 8 learnings](https://posthog.com/blog/8-learnings-from-1-year-of-agents-posthog-ai) | 2025-11-25 | 1ª mão | Loop único vence grafo e subagentes; sem frameworks; revisar traces reais. | completo |
| R6 | [PostHog, 38 things](https://posthog.com/newsletter/building-ai-products) | 2026-10-12 (data na página) | 1ª mão | Confiabilidade > capacidade; falhas de agente são falhas de contexto; harness não é fosso. | parcial (~25/38) |
| R7 | [PostHog, cloud agents runtime](https://posthog.com/blog/cloud-agents-runtime) | 2026-10-08 | 1ª mão | Runs longos sobre Temporal; nada importante só no sandbox. | parcial |
| R8 | [Cursor, cloud agents](https://cursor.com/blog/cloud-agent-lessons) | ~2026-06-02 (resumo de busca) | 1ª mão | Ambiente é o produto; Temporal levou de "um 9" a dois 9s; harness encolhe com o modelo. | completo |
| R9 | [Vercel, removemos 80% das ferramentas](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools) | 2025-12-22 | 1ª mão | Agente de SQL com 1 ferramenta bash: 80%→100% em 5 consultas; só funcionou com camada semântica boa. | completo |
| R10 | [Vercel, o que aprendemos](https://vercel.com/blog/what-we-learned-building-agents-at-vercel) | 2025-11-06 | 1ª mão, promocional | Trabalho de baixa carga cognitiva e alta repetição; triagem de leads e de abuso com aprovação humana. | completo |
| R11 | [Microsoft, Azure SRE Agent](https://techcommunity.microsoft.com/blog/appsonazureblog/context-engineering-lessons-from-building-azure-sre-agent/4481200) | 2025-12-26 | 1ª mão | De 100+ ferramentas e 50+ subagentes para 5 ferramentas; >4 handoffs quase sempre falham. | completo |
| R12 | [Microsoft, multiagente Parte 2](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/global-enterprise-multi-agent-systems-in-production-release-and-operations-part-/4564916) | sem data | guia de fornecedor | Promover só a versão testada; avaliar agente, ferramentas e resultado; clientes não citados. | parcial |
| R13 | [Microsoft, Foundry 10 lessons](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/building-production-ready-ai-agents-in-microsoft-foundry-10-lessons-learned/4544174) | 2026-08-24 | genérico | Cenário hipotético, sem métricas. **Candidato forte a remoção.** | parcial |
| R14 | [Stripe, Minions parte 1](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents) | 2026-02-09 | 1ª mão | +1.000 PRs/semana só de agentes, revisados por humanos; ~400 ferramentas MCP. | completo |
| R15 | [Stripe, Minions parte 2](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2) | 2026-02-19 | 1ª mão | "Blueprints" (nós de código + nós de agente); devbox isolada; no máx. 2 rodadas de CI. | completo |
| R16 | [Google Cloud, eval lessons](https://cloud.google.com/blog/topics/developers-practitioners/four-eval-engineering-lessons) | 2026-10-16 | 1ª mão | LLM-juiz reprovou 3 de 11 que os logs mostravam aprovados; live + plan-only lado a lado. | completo |
| R17 | [Google, 5 lessons](https://developers.googleblog.com/production-ready-ai-agents-5-lessons-from-refactoring-a-monolith/) | 2026-04-21 | demo de fornecedor | Desmonte de um agente de vendas de demonstração; sem métricas. **Candidato a remoção.** | completo |
| R18 | [Google Cloud, agent teamwork](https://cloud.google.com/blog/topics/developers-practitioners/what-we-learned-about-agent-teamwork) | 2026-07-16 | experimento (hackathon) | Agentes colaboram melhor por arquivos que por mensagens; um "filme" era arquivo de 94 bytes. | completo |
| R19 | [Uber, MCP Gateway](https://www.uber.com/us/en/blog/designing-mcp-gateway/) | 2026-10-01 | 1ª mão (infra) | 800+ servidores MCP e 5.000+ ferramentas; "o difícil não é a IA, é a infraestrutura em volta". | quase todo |
| R20 | [Brex, CrabTrap](https://www.brex.com/journal/building-crabtrap-open-source) · [HN](https://news.ycombinator.com/item?id=47850212) | 2026-04-21 | 1ª mão + comentários | Proxy HTTP: regras estáticas e depois LLM-juiz (<3% das requisições); HN: juiz probabilístico é frágil. | completo |
| R21 | [JetBrains × Netflix](https://blog.jetbrains.com/ai/2026/10/how-netflix-made-ai-coding-agents-more-efficient/) | 2026-10 (caminho da URL) | história de cliente | Code intelligence no agente: ~20–30% mais eficiente em benchmark interno. | parcial |
| R22 | [Frantzen, Substack](https://www.mfrantzen.com/p/running-the-swarm-agents-fail-the) | 2026-10-29 | 1ª mão, indivíduo | 4,5 meses com enxame de agentes; o stop não cancelava timers; 2% das mudanças repetiam lições. | introdução |
| R23 | [HumanLayer, Why Software Factories Fail](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md) | 2026-07 (HN 07-23) | opinião, viés de fornecedor | "Lights-off" desde jul/2025, reescrita após ~3 incidentes; o próprio autor diz que não prova. | parcial |
| R24 | [MMC, State of Agentic AI](https://mmc.vc/research/state-of-agentic-ai-founders-edition/) | 2025-11 (HN) | pesquisa de VC | Startups começam pequeno e fácil de verificar; 52% constroem infra própria. | introdução |
| R25 | [Cursor, self-driving codebases](https://cursor.com/blog/self-driving-codebases) | sem data | pesquisa | Projeto de navegador com milhares de agentes; baixa prioridade. | parcial |

## Não lido ou não verificado
- Uber, [AutoClean](https://www.uber.com/us/en/blog/ai-code-cleanup/), software factory e identidade de agentes: bloqueados (HTTP 406). Números que apareceram em resumo de busca (">70% dos PRs de agentes", "P99 < 40 ms") **não conferidos**.
- Netflix, agente de inferência causal (HTTP 403); Cursor, harness e long-running agents; Google, "agent teamwork" lido, resto da série não.
- Brian Bassett, série de 52 ensaios sobre agentes governados (só cartão do X); incidente da TV4 (HN, agente apagou material editado).
- Fora da janela, não usado: Anthropic, sistema multiagente de pesquisa (jun/2025).
- LinkedIn: busca sem sinal útil. Substack e X: poucos resultados relevantes.

## Conexões
- `arquitetura-de-agentes.md`: padrões 1–3 alimentam a escolha de arquitetura.
- `agentes-long-running.md`: R3, R7, R8, R22.
- `evals-de-prompt.md` e `prompt-e-contexto-de-agentes.md`: R16, R5, R4.

## Em aberto
- Quais referências o autor quer manter; o resto sai.
- Os padrões acima são síntese minha; o autor decide quais viram tese.
