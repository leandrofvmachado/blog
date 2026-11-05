# Lente editorial: como olhar a newsletter semanal

Base de conhecimento viva. Registra o que o autor decidiu em conversa sobre *como escolher temas*.
Cada decisão vem com o motivo. Só entra aqui o que o autor disse ou confirmou.

## O objetivo de longo prazo
Um post é bom quando ajuda a pessoa a **ser mais produtiva com agentes de IA** e, com isso,
**crescer no trabalho, nos estudos e no empreendedorismo**.

É um jogo de longo prazo: o conteúdo pode afetar profundamente a vida das pessoas. A pergunta
não é "o que dá para fazer hoje?", e sim "o que muda a trajetória de quem lê?".

## O que conta como "levar a uma ação"
- **Não é dar um comando.** Checklist, teste de 15 minutos e "faça X" são só uma forma de ação.
- **Clareza que muda comportamento também conta.** Entender para onde a tecnologia vai muda como
  a pessoa usa os agentes hoje. Exemplo: o funil do Karpathy mostra que, no último degrau, os labs
  rodam agentes por semanas (*long running*). Ver isso muda como a pessoa pensa objetivos,
  verificação e delegação.
- Escolher o filtro "isso leva a uma ação?" de forma literal ("dá para fazer algo?") empobrece
  a leitura. O critério é o efeito na produtividade e no crescimento da pessoa.

## Erros já cometidos (não repetir)
1. **Escolher a notícia primeiro e inventar a ação depois.** A ação tem que vir do que o autor
   quer defender, não ser encaixada.
2. **Descartar "retrato de mundo" por não ter passo concreto.** Um retrato pode dar clareza
   estratégica, que é valiosa.
3. **Tratar ação como comando.** Ver acima.
4. **Avançar etapas sem alinhar.** O autor quer ir passo a passo, uma coisa por vez, em diálogo.

## Frentes de crescimento
Trabalho, estudos e empreendedorismo (como dito pelo autor).
- "Estudos" é uma frente nova em relação à constituição (que fala em trabalho CLT, negócio e vida pessoal).
- Não foi dito se "vida pessoal" sai ou continua. Tratar como não resolvido.

## Como o autor olha os assuntos (confirmado por ele em 2026-10-16)
1. **Desconfia e depois verifica.** O que sobrevive à checagem é o que vale. A *promessa* de algo também chama atenção.
2. **Estrutura em vez de vitrine.** Roteadores, o gargalo de decidir e verificar e o jeito de modelar
   agentes pesam mais que lançamento de modelo.
   - Motivo: Opus e Astra já são tão bons que um modelo novo parecido não muda o resultado de ninguém a ponto de
     merecer análise extensa. Modelo novo **entra como atualização de uma recomendação** (lista de modelos
     que o autor mantém), não como post próprio.
3. **Agregar, conectar e relacionar vale MUITO mais que fios soltos.** O interessante é o fio entre as
   notícias (tese), mais que cada notícia. Karpathy (para onde vai), Gavin Baker (como a pilha muda),
   times de agentes (o custo disso).
4. **Horizonte longo.** O que muda como a pessoa pensa e trabalha com agentes, não o que ela faz na semana que vem.

## A escada de produtividade e o funil do Karpathy (confirmado pelo autor em 2026-10-17)
- **O funil é uma análise do Karpathy, não uma receita.** Texto completo lido (tweet retomado de abril):
  quatro grupos (cerca de 6 bi quase sem contato; 1 a 2 bi casuais no plano grátis; cerca de 20 mi em uso
  profissional de modelos de fronteira em matemática e código; cerca de 5 mil com acesso interno a sistemas
  de fronteira). Três fatores: ambição e horizonte do problema, irregularidade da capacidade (pica onde é
  digital, verificável e rende dinheiro) e acesso. A ideia de "subir" não está no texto.
- **A escada é o enquadramento do autor.** Ele pode usar o funil como níveis na escada de produtividade
  para ajudar o público: o que dá para fazer em cada nível e como chegar ao próximo. Isso diz mais sobre
  como o autor vê IA e trabalho do que sobre o post do Karpathy.
- **Vídeo como exemplo (observação do autor, sem fonte):** programar à mão perdeu espaço, mas editores
  seguem editando vídeo e não existe um "vibe edit", mesmo com o Motion do Claude e a evolução dos modelos.
  Leitura possível: área menos verificável avança mais devagar em trabalho real. É hipótese, não foi verificada.

## Método para toda notícia (dito pelo autor)
Um **assunto** é uma entrada do mindmap (schema) que o autor vai formando nesta base de conhecimento.
1. Lembrar do meu schema.
2. Entender o fato novo.
3. Encaixá-lo no schema.
4. Julgar a relevância.

Consequência: a relevância se julga **depois** do encaixe, pelo que a notícia faz com o schema
(reforça, estende, contradiz ou cria um nó novo).

**Direção do fluxo (corrigido pelo autor):** o planejamento **começa pela notícia**. De cada notícia
se olha o mindmap (passo 1 é consultá-lo, não partir dele). É esperado que muitas vezes **nada seja útil**.
Nesse caso o fluxo inverte: busca-se no mindmap um assunto sobre o qual falar com as pessoas.
- Modo principal: notícia → mindmap → relevância.
- Modo de reserva: mindmap → tema para falar (quando a semana não trouxe nada útil).

## Onde mora o conhecimento
Dentro do repo do blog, em `knowledge/AI/`. Estrutura: **AI → assuntos → conhecimento**. O mindmap
é formado aos poucos, a partir do que o autor discute a cada semana (decidido em 2026-10-16).

## Tamanho da base
O autor quer a base **enxuta**: poucas linhas e muitas referências, não muito texto de onde é difícil tirar
conhecimento (dito em 2026-11-02). Material bruto de pesquisa entra marcado com a tag `estudar`, é
revisado pelo autor e a maior parte é removida. Ao escrever em `knowledge/AI/`, prefira link e uma linha
a parágrafo.

## O que fica de fora
- **Mercado e regulação** (bolsas, IPO, balanços, FTC, leis, política): descartar. Decisão do autor em 2026-10-16.
- Pendente (precisa do modo "criar"): instruir o Sonnet do `newsletter-digest` a não incluir esses temas no JSON.

## Em aberto
- O filtro vale só para **agentes** ou para **IA em geral** (ex.: truque de prompt no chat)?
- Qual o papel da newsletter semanal: matéria-prima dos temas ou só termômetro?

## Casos analisados

### Semana de 12 a 16/10/2026: relevância segundo o autor
- **Muito importante:** *decision models* (afetam todo o landscape de IA); take do Karpathy ("interessantissimo");
  "SaaS morreu?"; a história do Gavin Baker (não está no `news.md`, pendente de contexto).
- **Importante:** times de agentes (levanta hipóteses de como modelar agentes).
- **Menos importante:** Gemini 4 Argon e Muse Wonder. O público adora take sobre modelo novo, mas
  o peso é menor para o autor.
- Lição: eu havia tratado decision models como "ponta solta, técnico demais". O autor considera o tema
  central. Avaliar relevância pelo impacto no landscape, não pela dificuldade técnica.

- **Como o autor reconheceu que decision models não eram hype:** "todo mundo tava falando" e a
  promessa é muito forte. Primeiro desconfiou, depois foi atrás e viu que era real.
- **Sinais para levantar a mão** (do Claude, ainda não validados pelo autor): vários atores independentes
  na mesma categoria em poucos dias; muda a arquitetura (uma peça nova) e o custo; evidência de quem não
  vende o produto; peça de infraestrutura mais que vitrine. Servem para apontar candidatos; quem decide é
  a verificação na fonte.
- **Gavin Baker / roteadores** (texto colado pelo autor): futuro híbrido de modelos abertos especializados
  e modelos de fronteira atrás de roteadores, o que reduz margem dos modelos e aumenta a demanda por
  computação. TLDR chama roteadores de nova primitiva da pilha de IA. Outro texto: com código barato o
  gargalo passa a ser decidir, verificar e coordenar; mais agentes não consertam coordenação fraca.
  Exemplo da Anthropic: workflows dinâmicos achavam mais detalhes, mas custavam bem mais que um agente só,
  e o modelo em execução não sabe do limite de gasto. Ben's Bites: dar a agentes de código um link de
  documentação subiu a conclusão de tarefas de 41% para 84%. Google Research: Harness² melhora prompts,
  ferramentas e memória sem mexer nos pesos.
- **Hipótese de tese condutora (a validar com o autor):** decision models, roteadores, times de agentes e
  Harness² são o mesmo assunto: decidir, verificar e coordenar viraram o gargalo.

### Semana de 12 a 16/10/2026: primeira leitura do Claude (`news.md`)
- **Funil do Karpathy:** passa, com novo ângulo: o que quem está no último degrau já faz
  (agentes *long running*) e o que dá para trazer disso para o uso de hoje.
- **Time de agentes vs. mais esforço de raciocínio:** passa (produtividade e custo de quem usa agentes).
- **Nadella / segurança de agentes:** só passa se o ângulo for "como delegar mais com confiança".
  Segurança em si não aumenta produtividade.
- **Meta Muse Wonder:** pode voltar. Active Focus e Active Memory são sobre agentes. Falta teste independente.

## Como trabalhar com o autor
- **Modo diálogo.** Uma coisa por vez, sem despejar plano completo nem lista de perguntas.
- Quando perguntar, uma pergunta só. Quando o autor corrigir, entender o que ele quis dizer antes de propor.
- Responder o que foi perguntado antes de avançar para a próxima etapa.
