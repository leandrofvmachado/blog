# Estado e durabilidade de agentes de longa duração

## Estado
O agente longo perde o contexto (reset ou compactação), então "onde parei" fica em arquivos e git, não
em mensagens. Fontes (todas de 1ª mão, lidas só em parte): Anthropic, "Effective harnesses for
long-running agents" (arquivo de progresso + git); Google Cloud, "What we learned about agent
teamwork" (agentes coordenam melhor por arquivos que por mensagens; experimento de hackathon); PostHog,
"Cloud agents runtime" (nada importante só no sandbox).

Síntese do autor (não vem das fontes):
- **Dois arquivos com papéis diferentes.** O histórico só acrescenta (o que foi feito, o que falhou,
  por quê), como um log. O estado atual é sobrescrito (o que é verdade agora e o que vem a seguir).
- **O estado atual vence** quando os dois divergem. O agente age sobre ele; o histórico serve para
  auditar e recuperar.
- **Escrever o histórico primeiro, depois o estado.** Se uma queda deixar os dois fora de sincronia,
  o estado se reconstrói reprocessando o histórico. Isso é recuperação, não rotina.
- **Git** entrega histórico e volta atrás de graça: um commit por passo permite desfazer o último.
- **Risco:** o histórico cresce e o agente o relê inteiro, gastando contexto. Precisa de curadoria, não
  só de acréscimo. Frantzen (Substack, 29/10/2026, lido só na introdução) relata que 2% das mudanças
  repetiam lições; o resumo não diz mais que isso, então não é evidência sobre o tamanho do log.

## Durabilidade
Durabilidade não é autonomia: é a execução **continuar** apesar de queda, reinício ou deploy. Autonomia
para testar e terminar vem do ambiente e do harness.
- **Execução durável (Temporal).** O servidor guarda a execução; o worker volta e retoma do último
  passo. PostHog e Cursor usam (a Cursor diz que foi de "um 9" a dois 9s; autodeclarado).
- **Nuvem.** Os produtos desta categoria rodam lá (o Claude Duet roda 24/7), sem notebook que dorme.
- **Várias réplicas (Kubernetes ou equivalente).** Conhecimento geral, não vem das fontes: o
  orquestrador reinicia o processo, inclusive em outra máquina.

## Conexões
- `agentes-long-running.md`: o assunto geral (agentes que rodam sozinhos por muito tempo).
- `agentes-em-producao.md`: referências brutas (Anthropic, Google Cloud, PostHog, Cursor, Frantzen).
- `arquitetura-de-agentes.md`: escolher a arquitetura certa para o agente.
