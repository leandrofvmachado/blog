---
title: "Como economizar tokens e diminuir a conta do Claude"
date: 2026-10-22
slug: como-economizar-tokens-e-diminuir-a-conta-do-claude
---
Há diversas ferramentas que prometem economia de tokens no uso das ferramentas de IA. Duas questões emergem disso:

1. as promessas são cumpridas?
2. a economia de tokens gera economia na conta?

Esse post vai analisar diversas ferramentas para dar um veredito e te guiar no uso de skills e softwares que prometem ganhos. Além disso, vou falar sobre algumas estratégias.

### Resumo

Das 3 ferramentas citadas, o Ponytail vale a pena para sessões de código (10% de economia), o Caveman para mais fluidez na conversa e o RTK não vale a pena.

Além das ferramentas, duas estratégias atemporais no fim do artigo.

### Análise

As análises focam tanto em diminuição de custo quanto em degradação da qualidade, já que de nada adianta ficar mais barato e pior. Os testes do Caveman, RTK e Ponytail são feitos pela JetBrains. As outras eu assumi baseado em primeiros princípios.


### Ferramentas

Antes de falar sobre ferramentas, um disclaimer: pode ser que a ferramenta fique obsoleta com a evolução tanto dos modelos como dos harnesses (Claude Code/Codex). Então esse artigo não é uma bala de prata que resolve todos os problemas, mas tem que ser revisto constantemente, já que skills sem uso te fazem gastar mais tokens no longo prazo.
#### [Caveman](https://github.com/JuliusBrussee/caveman)

**Recomendação**: vale a pena usar, mas não pelo custo.
**Promessa**: cortar 65% dos tokens. 1.4 a 2.4 mais barato (o que seria algo entre 29 a 58%).
**Diminui custo?**: Não, mas leia abaixo para mais detalhes.
**Compromete qualidade?**: não.
**Como funciona**: Os output tokens (tokens que a IA gera) são dominados por prosa e código. Também tem um pouco de comandos e geração de texto estruturado.

![Diagrama com output tokens no topo, ligado a quatro categorias: código, prosa, texto estruturado e comandos](/output-tokens-categorias.png)

O caveman ataca principalmente os **tokens de prosa**. A conversa no custo é relevante por duas razões

1. toda a prosa gerada é enviada para o modelo em cada interação (o que chamamos contexto)
2. os tokens de output custam 5x mais que os tokens de input.

Esse é o exemplo do repositório do [github](https://github.com/JuliusBrussee/caveman).

![Comparação do repositório do Caveman: o agente normal explica um problema de re-render em React com 63 tokens, e o agente Caveman dá a mesma correção com 20 tokens](/caveman-exemplo-react-tokens.png)

A premissa é ótima, porém no teste da [Jetbrains](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/), aconteceram duas coisas distintas. O custo por tarefa realmente caiu 10% (mediana), mas o custo do experimento inteiro ficou 11% mais caro com o caveman por causa de uma tarefa que custou 33 centavos sem a skill e 8 dólares com a skill.

O teste não cobre todas as possibilidades, mas ele é **suficiente para saber que a qualidade não degradou** (as tarefas não pioraram), o que já é grande coisa. Agora sobre custo não dá para cravar com absoluta certeza que vai diminuir.

Porém, **eu recomendo o uso**. Principalmente para sessões com muita troca de mensagens com o Claude, já que ele faz o **Gerenciamento da carga cognitiva**: ao fazer tarefas difíceis e exploratórias, **o modelo tem dificuldade de conversar da forma como um humano conversa**, que é dividindo os pontos como um humano divide, para ajudar o outro a entender. Além disso, ele tende a acumular um monte de perguntas e contextos novos em cima de várias sentenças que não adicionam em nada no entendimento. A skill ajuda a tirar isso.

**Para tarefas que são mais focadas em código e leitura de comandos para ferramentas**, a recomendação é neutra, já que não dá para esperar que o custo diminua.

##### Instalação

`npx skills add JuliusBrussee/caveman -g`

### [RTK](https://github.com/rtk-ai/rtk)

**Recomendação**: não usar.
**Promessa**: 60 a 90% de economia em comandos que Claude Code/Codex dão na máquina.
**Diminui custo?**: Provavelmente não.
**Compromete qualidade?**: não.
**Como funciona**: Diferente do caveman, esse mexe nos input tokens. Esses são em média 5x mais baratos, mas em conversas longas são os que tendem a aumentar custo, já que existe um efeito bola de neve aqui, principalmente na parte dinâmica. O cache amortiza, mas não elimina.

![Diagrama com input tokens divididos em estático (definições de ferramentas e system prompt) e dinâmico (resultados das ferramentas, chamadas para ferramentas e prosa)](/input-tokens-estatico-dinamico.png)

Toda iteração que é reenviada ao modelo, ou temos nova prosa ou novos resultados das ferramentas (chamadas para ferramentas são pequenas geralmente).

Os resultados das ferramentas tendem a dominar e é aí que o RTK atua.

![Dois fluxos: sem RTK, o resultado do git volta sem filtro para o Claude; com RTK, ele passa pelo RTK e volta filtrado](/fluxo-claude-com-e-sem-rtk.png)

A premissa é ótima, mas nos testes da [JetBrains](https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings/), o resultado não foi tão bom. 
- Sonnet em low effort ficou 7.6% mais caro
- Sonnet em high effort deu na mesma

Uma das razões é que caso investiguemos os resultados das ferramentas, temos essa distribuição:

![Diagrama das chamadas para ferramentas: as internas (Read e Grep) não estão disponíveis ao RTK, e apenas parte das externas está](/chamadas-ferramentas-internas-externas-rtk.png)

Somente uma parcela dos tokens está disponível. Algo em torno de até 20% dos caracteres gerados pelas chamadas. Com isso, a ferramenta fica limitada no que ela pode fazer. 
#### Ponytail

**Recomendação**: usar.
**Promessa**: -53% code -41% time -26% cost -45% tokens
**Diminui custo?**: Sim, mas os testes iniciais apontam para 10% de diminuição de custo.
**Como funciona**: Ponytail é uma skill que força o modelo a escrever menos código (em alguns casos). Para escrever o código, o modelo precisa responder algumas perguntas. Uma ilustração para exemplificar.

![Escada de três degraus: "isso realmente precisa existir?", "já tem algo disponível?" e "faça do jeito mínimo"](/escada-perguntas-ponytail.png)

Os modelos têm uma tendência a escolher o caminho mais longo em certas tarefas de código. O exemplo mais clássico é que ao construir um seletor de data, o modelo tende a escrever do zero, quando ele poderia simplesmente instalar um já existente da internet.

Para tarefas intensivas de código parece ser algo que ajuda a economizar de fato.

Tem duas formas de instalá-lo: um por meio de uma skill e outra por meio de um hook no início da sessão. **Só o hook funcionou**. A skill não foi ativada em nenhuma sessão. É só seguir o passo a passo [aqui](https://github.com/dietrichgebert/ponytail#install).

## Estratégias

As ferramentas são boas, mas estratégias são mais importantes que elas. E o mais importante: elas provavelmente nunca serão desbancadas por mudanças de modelos e harnesses. 

### Filtros

![Meme com a frase "Se eu não comprar nada o desconto é maior", assinada por Julius](/meme-julius-desconto.png)

Basicamente é isso. **Certas coisas não valem a pena ser implementadas**. Essa forma de pensar pode ser aplicada tanto a funcionalidades dentro de um sistema como a apps. 

Algumas questões relevantes a se ter antes de começar algo:
1. **eu tenho algum diferencial nessa área**? qualquer um com IA pode fazer o que eu fiz?
2. essa feature/sistema pode ser **incorporada pelo modelo ou concorrente facilmente**?

Além disso, eu sempre penso que vertical > horizontal. Vale mais a pena eu me dedicar a 50 projetos dentro da mesma área de expertise, me aprofundando em algo do que 20 projetos espalhados que não têm correlação nenhuma. Quanto mais vertical, menos concorrência.

Construir não é mais um desafio. Construir conhecimento profundo sobre algo complexo ainda é.

### Compactar

Você precisa estar compactando constantemente as conversas.

A real é que antes de começar, o ideal é dar um passo atrás, identificar as etapas da tarefa para usar um desses caminhos:

1. faz uma etapa, compacta, faz uma etapa, compacta. *Ex: pesquisa profunda e criação de código.*
2. lança subagentes. Essa, na teoria, gasta mais tokens pois todo novo subagente recarrega todo contexto estático, mas pode ser útil em tarefas com pesquisas em paralelo, por exemplo, pois também é necessário lidar com a ameaça de *context rot*.

## Vídeos para ver enquanto a IA trabalha

<iframe src="https://www.youtube.com/embed/6blxNeyvc-Q" title="YouTube video player" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

Essa é uma das maiores mudanças na história dos modelos em relação à geração de vídeos. Agora finalmente o trabalho do editor de vídeo deve mudar e não voltará nunca a ser como era.
