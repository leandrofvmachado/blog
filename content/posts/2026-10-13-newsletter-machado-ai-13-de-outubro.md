---
title: "Newsletter Machado AI - 13 de outubro"
date: 2026-10-13
slug: newsletter-machado-ai-13-de-outubro
---
## Como criar bons agentes

### O que é um agente?

O chat serve para responder perguntas e o agente para resolver problemas. Simples assim.

Pense no agente como um funcionário. A diferença é que ele pode ser um estagiário ou um sênior. Nesse post vou te ajudar a configurar um bom agente.

### Modelo, prompt, ferramentas, loop, memória e contexto

Esses são os 6 ingredientes que formam um agente.

O **modelo é o cérebro**: ele vai comandar o ambiente de trabalho. Exemplo: quando você configura o Claude Code para usar o Sonnet, você entrega ao modelo a capacidade de mexer em diferentes coisas para alcançar o resultado.

As outras partes são:
- **loop**: definição da tarefa. Onde você quer chegar, o objetivo.
- **prompt**: informações que você passa ao agente para que ele possa entender como chegar ao objetivo, é o mapa.
- **memória**: tudo que precisa ser passado ao modelo sobre preferências e guardrails.
- **ferramentas**: como mexer no computador e ferramentas externas, como MCPs.
- **contexto**: o acúmulo da conversa com o modelo, do prompt, memória, loop e instruções de como acessar as ferramentas.

Para fazer bons agentes rodando localmente, vamos focar em como melhorar o loop e o prompt. Também vamos falar sobre memória e como usá-la a longo prazo.

### Um ingrediente não técnico

Como as IAs são muito boas em receber informação desestruturada e trabalhar em cima disso, existe uma tentação de entregar de qualquer jeito a tarefa.

Mas, **disciplina aos fundamentos é o que diferencia os bons dos mais ou menos**.

E a grande dificuldade de tornar-se excelente em algo é manter-se perseverante naquilo que é tedioso, aquilo que se parece muito básico quando você já alcançou um certo nível.

### Uma palavra sobre o modelo

A decisão do modelo é simples: o mais "fraco" que consegue fazer sua tarefa. Para a imensa maioria das tarefas, o Sonnet é o modelo mais indicado. O paralelo do GPT é o Sol.

Se você precisa de algo a mais pode subir para o Opus ou o Astra.

É isso. Haiku e Luna são reservados a subagentes e tarefas muito simples.

### Prompt e loop: o que separa os homens dos meninos

Vou definir em 4 partes: objetivo, contexto necessário, restrições e verificação.

#### objetivo

Clareza naquilo que você deseja que seja feito. Os modelos trabalham melhor se você tangibiliza a sua entrega. 

Exemplos bons:
- Crie uma tela para a feature de pagamento. *O entregável é a tela*.
- Conserte o bug ABC-123. *O entregável é o bug consertado.*

Exemplos não tão bons:
- Faça uma pesquisa sobre as tendências de conteúdos consumidos no último mês sobre finanças. *E é para entregar o quê? Uma lista, um email, um excel? Uma mensagem no whatsapp?*
- Quero criar um sistema de monitoramento de câmeras para minha casa. *Os modelos andam tão autônomos que provavelmente ele vai te entregar alguma coisa totalmente diferente do que você imaginou e gastar uns dólares sem te perguntar nada a mais. Para esses casos criaram o **modo planejamento**.* 

**contexto necessário**

As entregas são melhores quando têm referências. Para criar boas telas, você precisa colar boas telas para o agente. Se existe algum fluxo de correção de bugs ou criação de features, você precisa informá-lo.

Você precisa se responder à pergunta: "será que o agente vai precisar chutar alguma coisa para terminar a tarefa?". Se sim, tá faltando contexto.

#### restrições

Para muitos casos, informar o que você não quer que o agente faça é importante.

Agentes são especialistas em tomar decisões sem questionar e criam um monte de porcaria sem permissão. Coloque limites no que ele pode decidir sozinho e no que ele deve perguntar.

Isso geralmente vai na memória, mas pode ser colocado no prompt ou nas skills também.

#### verificações

Se a IA puder verificar que não errou em nada, ótimo, deixe claro como essa verificação é feita. Se ela precisar que você verifique coisas como telas ou outras partes sensíveis, saiba que você vai precisar ficar em cima para que o resultado seja bom.

Mas em resumo, pense até o limite que a IA pode ir sozinha sem te interromper e deixe claro como ela pode verificar etapas. Aqui a ideia de loop fica bem clara. 

![Diagrama do loop do agente: faz, testa e descobre falhas, voltando a fazer](/loop-faz-testa-descobre-falhas.png)

### Uma palavra sobre skills

Vou falar mais sobre skills em outro post, mas skills são basicamente arquivos que encapsulam todo esse prompt que falei. Você pode montar ou pedir para o Claude montar para você uma skill que mostra como tal coisa é feita.

O comum é montar uma árvore de skills, na qual uma skill orquestra o trabalho e vai chamando assim que necessário.

### Gerenciamento de contexto

Como eu falei no começo, contexto é a soma da conversa + prompt + loop + memória + mcp/ferramentas.

E uma das coisas a se preocupar em sessões de trabalho é o aumento do contexto. Quando o contexto chega perto do limite, o modelo pode começar a se perder. 

O seguinte comando adiciona uma barra embaixo com o contexto:

`/statusline show model name and context percentage with a progress bar`

![Terminal do Claude Code com a barra de status mostrando modelo, porcentagem de contexto e branch](/statusline-contexto.png)

#### distinção entre tarefas

Divida a tarefa em partes e quando uma etapa acabar, use o /compact para compactar aquela conversa ou o /clear caso você possa começar de novo.

Geralmente eu faço o planejamento em uma sessão, /clear e peço para a sessão limpa executar o plano.

#### subagentes

Uma outra arquitetura é assumir que o agente atual é o orquestrador que vai enviar subagentes para fazer tarefas específicas.

Esse assume a tarefa de coordenação (pode até usar um modelo mais capaz) e cria subagentes com modelos mais baratos para executar tarefas com escopo bem claro.

### Uso de longo prazo

Mesmo com tudo isso, você perceberá que os agentes te interrompem sem parar.

As interrupções são oportunidades de mudarmos uma das duas coisas:
- **skill**: talvez ele esteja te interrompendo **pois não tem informação necessária para cumprir aquela tarefa naquele contexto**
- **CLAUDE.md**: arquivo que fica no projeto que informa as regras que o agente deve seguir para cumprir todos seus objetivos naquele repo e informações relevantes.

Ainda há a memória do usuário que pode levar coisas como:
1. formato de resposta
2. preferência de linguagem
3. formato de perguntas

Em resumo, coisas pessoais que podem melhorar sua experiência no uso.

### Conclusão

Essas tarefas são o fundamento de tudo. Elas vão elevar o jogo de cada um, mesmo que você já use bastante os agentes no seu dia a dia.

Os agentes são absolutamente poderosos e podem ser estagiários ou sêniores a depender de como lidamos com eles.
