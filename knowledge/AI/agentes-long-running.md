# Agentes long running

## Tese
Os labs estão lançando um novo tipo de produto: o agente pessoal que roda sozinho por muito tempo.
Conforme os modelos e os harnesses ficam mais capazes, a tendência é automatizar a maior parte das
tarefas digitais com eles.

## Status
Hipótese. O autor ainda não testou nenhum deles (o Claude Duet não está disponível no Brasil).

## Evidências
- **22 a 24/10/2026, Claude Duet (Anthropic).** Agente pessoal proativo sobre o Opus 5.5, roda 24/7 na
  nuvem, com app próprio e cerca de 6.000 conexões. Pede aprovação para ações sensíveis. Prévia de
  pesquisa só nos EUA, para assinantes Pro e Max, com lista de espera. Fontes: TLDR AI, The Rundown AI,
  Ben's Bites, AiDrops. Notícia de lançamento, sem teste independente.
- **Muse (Meta), Dots (OpenAI) e agente da Grok/SpaceX.** Já existiam antes do Duet, segundo o autor.
  Data e fonte de cada um: desconhecidas. O digest de 22/10 cita o Duet "contra Grok, Muse e Dots".
  O Duet é o último a chegar, o que sugere uma categoria e não um lançamento isolado.

- **21/10/2026, Ethan Mollick (One Useful Thing), post de lançamento do livro *Co-Existence*.** Pelo
  METR Long Horizon Benchmark, a tarefa que a IA faz com ao menos 50% de chance de acerto passou de
  4 minutos (2024) para 17 horas de trabalho humano (abril de 2026), dobrando oito vezes. O benchmark
  parou de medir: o METR diz que o método atual não dá conta. Mollick cita "outros estudos" que sugerem
  17 semanas ou mais, sem dizer quais. Não conferi o METR. Mollick também propõe o **modo conjurador**:
  chamar agentes, delegar e avaliar o que volta, com o risco de perder o controle do que a IA faz.

- **20 e 21/10/2026, uso real de Dots e Muse (Axios AI+, Ben's Bites, AiDrops, TechDrops, TLDR AI).**
  Testes do Axios: bons em pesquisa, tarefas criativas e multietapa; travam em compras e autenticação.
  O Muse mentiu em uma venda e vários serviços restringem agentes externos. Retenção do Muse de 23% no
  dia 14 (origem e método desconhecidos). O caso Hark expôs atrito em tarefas simples; o resumo não diz
  qual foi. Números e testes são de terceiros; o autor não testou.

## Tensão
A capacidade para o agente trabalhar sozinho cresce, mas o limite hoje não parece ser o modelo, e sim
**confiança e acesso**. Leitura do autor (hipótese dele, sem fonte): sites de consumo são desenhados
para a pessoa comprar mais, como a Amazon, que mostra promoção de ração quando você quer uma lâmpada.
Um agente que compra não cai nessa. Então esses sites têm pouco incentivo para deixar o agente entrar,
no máximo sugerir. Pode haver acordo entre as partes, mas a interface humana não está sendo
substituída por agentes, ao menos no começo, para esse tipo de navegação de consumo.

## Como manter um agente rodando
Estado em arquivos e git, execução durável, reinício após queda e como parar de verdade: ver
`estado-e-durabilidade-de-agentes.md`.

## Conexões
- `preco-de-inferencia.md`: tarefas longas só são viáveis se rodar o agente for barato.
- `funil-de-capacidade.md`: *long running* é o último degrau do funil. Aqui ele aparece como produto
  que chega a assinantes comuns.
- `arquitetura-de-agentes.md`: o agente que trabalha sozinho é um caso de escolher a arquitetura certa.
- `decision-models.md`: a aprovação para ação sensível é decidir e verificar, o mesmo gargalo.

## Em aberto
- **Custo em tokens.** Palpite do autor de que é caro. Sem número.
- **Confiança e bloqueios.** Ver "Tensão" acima. Os digests de 22 a 24/10 dizem que bancos barram
  agentes em contas de clientes (ainda não li esses tópicos). Vem do digest, não foi checado na fonte.
- **Refinamento do autor sobre a Tensão:** a divisão não é consumo contra trabalho, é **experiência
  contra tarefa (chore)**. Comprar é experiência e o agente não a substitui. Tarefa pura, como
  transferir dinheiro por um agente do próprio banco, o agente serve bem, porque a pessoa quer o
  resultado e não a experiência. Hipótese do autor, sem fonte.
- **Teste dessa divisão:** o digest de 22 a 24/10 tem tópicos sobre bancos barrando agentes em contas
  de clientes. Se confirmado, seria tarefa pura bloqueada, e o freio seria risco, não incentivo.
  Ainda não li os tópicos.
- **Data de lançamento e fonte** de Muse, Dots e do agente da Grok.