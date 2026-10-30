# Decision models

## Tese
Hoje as LLMs fazem o trabalho de decidir e rotear, e isso é caro. Um modelo de decisão barateia essa
camada. O diferencial não é só responder, é responder **calibrado**: saber o que sabe e o que não sabe.
Com isso ele roteia e-mails, tickets de cliente e até a escolha de modelo (um "modo automático" em que
a pessoa não precisa saber se é Sonnet ou Opus). A camada de decisão vira uma peça própria da
arquitetura dos fluxos.

## Status
Hipótese. A evidência é de comportamento de mercado e de afirmações dos fornecedores, sem teste independente.

## Evidências
- **15/09/2026, TypeSafe AI:** lançou o Jev, uma classe de modelos que não geram texto, mas tomam decisões
  predefinidas. Promete 100x mais rápido e 400x mais barato, com boa calibração (promessa do fornecedor).
  Fonte: post do autor de 09/10/2026 (`content/posts/2026-10-09-newsletter-machado-ai-9-de-outubro.md`).
- **Método RLCD (TypeSafe):** treino que recompensa probabilidades honestas (dizer 90% e acertar 90%).
  Fonte: o mesmo post; documentação dos fornecedores, lida pelo autor.
- **Calibração é o centro:** o autor leu extensamente a documentação das ferramentas e a calibração
  aparece como ponto positivo no Jev e nos outros modelos. Ainda é afirmação do fornecedor.
- **Semana de 12 a 16/10/2026, reação das empresas:** Microsoft (Microsoft-Decision-1, no Foundry e no
  OpenRouter), Cloudflare (Clef-omni) e Perplexity (pplx-decider-v1.1-27b, Decision Index de 56,4 para
  61,56) lançaram modelos da mesma categoria em poucos dias. Fonte: TLDR AI e The Rundown AI, `news.md`.
  O número da Celeris é do próprio fornecedor, sem verificação independente.
- **Semana de 12 a 16/10/2026:** a TypeSafe AI captou US$ 870 milhões um mês após lançar o Jev (AiDrops).
- **Semana de 12 a 16/10/2026:** o Jev reduziu em 29,6% as chamadas de LLM de agentes (TLDR). Uma fonte só.
- **15/10/2026, Liquid AI:** lançou o d1-ultra, modelo de decisão multimodal (texto e/ou imagem mais uma ou
  mais perguntas; devolve probabilidade numa passada, sem gerar tokens), a US$ 0,042 por milhão de tokens de
  entrada, só na API da Liquid por enquanto (Vercel e OpenRouter "em breve"). A página não diz se os pesos
  são abertos; diz que foi construído sobre um modelo open-weight maior, com customizações próprias.
  Tipos de pergunta: sim/não (probabilidade de 0 a 1), escolha de um rótulo (probabilidade por rótulo) e
  posição numa escala. Usos citados pela Liquid: "detectar um defeito numa placa de circuito contra a
  especificação" (o exemplo do código é uma foto de placa de circuito numa linha de produção) e "checar um
  pedido de indenização contra a foto do cliente". Seguro não é mencionado como tal. Diz que treinou o
  modelo para probabilidades mais confiáveis (a maioria dos modelos de decisão é superconfiante), que
  supera o Jev 1.14 em 112 avaliações, com melhor calibração e acerto ao mesmo preço, e que supera os outros
  modelos de decisão no Artificial Analysis Decision Index por pelo menos 8 pontos. Os gráficos são imagens
  e a página não traz número de calibração, nem metodologia, nem replicação independente.
  Fontes: Liquid AI (blog do d1-ultra) e Runtimewire.
- **16/10/2026, Decision Index 0.3.2** (Space da comunidade, não oficial e sem afiliação com a TypeSafe,
  Hugging Face `multimodalart/jev-decision-index`): cerca de 175 entradas, a maioria modelos de 0,6B a 31B
  sobre bases abertas, muitos reproduzindo o Jev. Jev 1.14 (referência) tem 61,53, em 5º lugar; no topo,
  StartLux 27B (69,12), vLLM-SR d3 (66,26), linne-oak (65,61), Perplexity Decider v1.2 (65,55).
  O score principal ("Full") mede acerto corrigido pelo acaso (0 é chute, 100 é perfeito), em 37
  benchmarks públicos: 16 de múltipla escolha, 9 de sim/não, 8 de classificação, 2 de ranking, 1 de
  escolha de ferramenta e 1 de decisão estruturada. A calibração (erro de calibração em 10 faixas de
  confiança, e "respostas com 95% ou mais de confiança que estavam erradas") tem aba própria, nas duas
  partes do índice (texto e visão), e não entra no score principal. As últimas 38 linhas da tabela foram
  extraídas por resumo, então precisam de conferência.
- **16/10/2026, calibração no Decision Index (aba de texto, lida literalmente):** Jev 1.14 acerta 74,3% e
  declara 81,7% de confiança; erro de calibração de 8,0 pontos e 2,7% de respostas com 95% ou mais de
  confiança que estavam erradas. Melhor calibrados entre os lidos: Decider chat Qwen3.6-27B (2,1),
  Kev 27B (2,2), Xor 1.2 (2,4); Fastino e Cloudflare clef em 4,0. Pior caso: JADE, score 55,6, declara
  95% de confiança e acerta 71% (erro 23,8). Acerto e calibração não andam juntos: Surogate Rune tem
  score 57,4 e erro 12,0, enquanto Kev 27B tem 58,8 e 2,2. Só cerca de 10% do arquivo de dados do texto
  foi lido, então faltam StartLux, vLLM-SR d3, linne-oak, Perplexity (texto), Decider 31B e d1. Quem roda e se os resultados são
  independentes não ficou claro.
- **Experiência do autor:** no próprio emprego há trabalho de roteamento em que a decisão é cara.

## Conexões
- Fluxos sendo redesenhados com LLMs como decisoras. Os modelos de decisão podem ser uma das peças
  mais importantes dessa arquitetura.
- Hipótese do assistente, ainda não validada: pode ser o mesmo assunto de roteadores, times de agentes e
  Harness² (decidir, verificar e coordenar como gargalo). Ver `knowledge/lente-editorial.md`.

- `funil-de-capacidade`: hipótese do assistente, ainda não validada pelo autor. Se a capacidade cresce onde
  dá para verificar, decidir e verificar bem pode ser o que deixa agentes rodarem tarefas longas.

## Em aberto
- Calibração sem verificação independente: os números vêm dos fornecedores.
- O Decision Index mede calibração, mas fora do score principal, e quem produziu os números de cada
  entrante não ficou claro (a rodada parece ser do Space, com parte dos modelos e servidores vinda dos autores).
- Pela medida do índice, o Jev 1.14 está na faixa boa de calibração (erro 8,0, abaixo de 10), mas vários
  modelos pequenos e abertos estão melhor. A promessa de "boa calibração" se confirma só em parte.
- Falta a calibração por modelo dos principais da aba de texto (StartLux, vLLM-SR d3, Perplexity, Decider 31B, d1).
- O índice serve para comparar modelos. Para saber se um modelo serve para uma tarefa real, falta teste com
  dados próprios. Isto é hipótese do assistente, ainda não validada pelo autor.
- Custo: o corte de 29,6% nas chamadas vem de uma fonte só.
- Até onde vai: começa em roteamento de e-mails e tickets, e pode chegar à escolha automática de modelo
  dentro dos próprios laboratórios.
- Peso na vida pessoal: o autor acha menor, porque a pessoa tem pouca coisa para decidir em lote. Em
  empresas pesa muito.
