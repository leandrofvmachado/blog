# Progressão por Área — Como Saber Que "Terminei"

> Complemento ao Checklist de Treino. Use isto para decidir quando uma área está pronta e marcar "Resolvido / Dominado" na tabela de Registro, em vez de "Resolvido" só porque um problema saiu certo uma vez.

---

## Como usar o calendário

> Ajustado para o plano real de ~2 semanas (vaga de automation engineer, sem OA, entrevista técnica ao vivo) — ver conversa "Calendário". Não avance de área sem completar os 5 steps abaixo. Se travar no Step 3 ou 4 repetidamente, volte para o Step 2 com um problema mais simples do mesmo padrão — não pule para a próxima área para "fugir".

```
Dias 1–4  — Hashmap / Hash Set, Sliding Window (coding base)
Dias 5–7  — Automação com Playwright: arquitetura, fixtures/estado, paralelização/config
Dias 8–10 — Automação com Playwright: flaky tests, testes de API, framework no papel
Dias 11–14— Simulação + revisão cruzada (misturar tudo sem avisar qual é qual)
```

> Pilha, Árvore/Grafo, Two Pointers/Binary Search e Heap/Top-K ficam como **reconhecimento, não domínio** neste ciclo de 2 semanas (foi a troca combinada: OOD e árvores saíram para dar lugar a Playwright). Use os steps 1-6 abaixo se sobrar tempo ou em um ciclo futuro mais longo.

---

## 1. Hashmap / Hash Set

1. **Reconhecimento:** dado um enunciado novo, você identifica em <30s que é hashmap (conta, agrupa, busca par/duplicata) sem precisar do Checklist 0 escrito na sua frente.
2. **Guiado:** resolve 2 problemas clássicos (ex.: Two Sum, Group Anagrams) com a IA dando dicas mínimas quando travar.
3. **Independente:** resolve 2 problemas do mesmo padrão **sem nenhuma dica**, incluindo pelo menos um que exija hashmap com valor composto (lista, tupla, contador) e não só presença/ausência.
4. **Sob tempo:** resolve 1 problema novo do padrão em até 20 min, do enunciado ao código funcionando, com autorrevisão (Checklist 4) feita por você mesmo, sem a IA apontar.
5. **Ensinar de volta:** explica em 2-3 frases, sem olhar o código, por que a complexidade é O(n) e não O(n²) — se você usa "porque hashmap é O(1)" sem explicar o motivo, ainda não está pronto.

**Critério de "dominado":** os 5 steps feitos, com pelo menos 1 problema no Step 3 que você errou na primeira tentativa mas corrigiu sozinho.
**Já feitos**: LC 242, LC 128, [LC247](https://leetcode.com/problems/longest-consecutive-sequence/submissions/2110092984/),
**Sentimento**: olha, consegui fazer a solução do LC247 lembrando(eu já tinha tentado resolver antes) em meia hora e precisei de ajuda para acessar os dados do set(in e not in) e para resolver o(n))iterar sobre set). Contando isso, eu consegui resolver em < 30 min.

---

## 2. Sliding Window

1. **Reconhecimento:** identifica "contíguo" no enunciado e já nomeia o trio padrão (`start`, estrutura da janela, resposta acumulada) antes de escrever qualquer linha.
2. **Guiado:** resolve 1 problema de janela fixa e 1 de janela variável (tamanhos diferentes pedem lógicas diferentes — não deixe isso implícito).
3. **Independente:** resolve 1 problema sem dica onde a condição de "janela inválida" não é óbvia (ex.: no máximo K zeros, não só "sem repetição").
4. **Sob tempo:** 1 problema novo em até 20 min, sem sobrescrever a variável de resposta (checklist 2 — sempre `max()`/`min()`, nunca atribuição direta).
5. **Ensinar de volta:** explica por que `start` nunca anda para trás e o que quebraria no algoritmo se andasse.

**Critério de "dominado":** os 5 steps, e você consegue montar a tabela de rastreio manual (Checklist 3) para um exemplo novo em menos de 3 minutos.

**Já feitos**: LC 3, LC 49

---

## 3. Pilha (Stack) e Monotonic Stack

1. **Reconhecimento:** identifica "próximo maior/menor", parênteses/aninhamento ou "desfazer última ação" como candidato a pilha, e decide se é pilha simples ou monotonic.
2. **Guiado:** resolve Valid Parentheses (pilha simples) e Daily Temperatures ou similar (monotonic) com apoio.
3. **Independente:** resolve 1 problema de monotonic stack **sem confundir a direção** (crescente vs decrescente) — esse foi seu ponto de trava anterior, então teste isso especificamente.
4. **Sob tempo:** 1 problema novo em até 20-25 min (monotonic stack costuma levar mais tempo que hashmap/sliding window — é normal).
5. **Ensinar de volta:** explica o edge case de pilha vazia (o que ficou pendente no Daily Temperatures) e mostra que resolveu, não só que evitou.

**Critério de "dominado":** os 5 steps, com o edge case de pilha vazia explicitamente testado e correto — essa é a lacuna aberta no seu registro, feche ela antes de marcar como pronto.

	**Já feitos**: 20 e LC 1047, LC 150, 739

---

## 4. Árvore / Grafo (BFS / DFS)

1. **Reconhecimento:** identifica estrutura hierárquica/caminhos e decide BFS vs DFS justificando a escolha (BFS = nível/distância mínima; DFS = explorar caminho completo/ backtracking), não por hábito.
2. **Guiado:** resolve 1 problema de BFS (ex.: nível da árvore, distância mínima) e 1 de DFS (ex.: caminho, soma de caminho) com apoio.
3. **Independente:** resolve 1 problema sem dica que exija estado entre chamadas recursivas (ex.: passar acumulado como parâmetro, não variável global).
4. **Sob tempo:** 1 problema novo em até 25 min, incluindo escrever a condição de parada corretamente na primeira tentativa.
5. **Ensinar de volta:** explica a diferença de espaço entre BFS (fila, O(largura)) e DFS (pilha de recursão, O(altura)) para o problema que você resolveu.

**Critério de "dominado":** os 5 steps, e você resolveu pelo menos um BFS e um DFS sem trocar a estrutura de dados errada (fila vs pilha) na primeira tentativa.

---

## 5. Two Pointers / Binary Search

1. **Reconhecimento:** identifica entrada ordenada (ou ordenável sem perder a resposta) e escolhe entre two pointers (percorrer) e binary search (buscar valor/condição).
2. **Guiado:** resolve 1 problema clássico de two pointers (ex.: par que soma X em array ordenado) e 1 de binary search em espaço de resposta (não só busca de valor exato).
3. **Independente:** resolve 1 problema sem dica onde os dois ponteiros se movem em velocidades ou condições diferentes (não é sempre "um de cada lado, aproxima").
4. **Sob tempo:** 1 problema de binary search em até 20 min, sem erro de off-by-one no `low`/`high`/`mid`.
5. **Ensinar de volta:** explica por que a condição de parada do binary search garante terminação (o que evita loop infinito).

**Critério de "dominado":** os 5 steps, com pelo menos um binary search "não óbvio" (busca em espaço de resposta, não em array) resolvido sem dica.

---

## 6. Heap / Top-K

1. **Reconhecimento:** identifica "K maiores/menores" ou "os K melhores" e decide entre heap de tamanho K e sort parcial, justificando por Big-O qual é melhor no caso.
2. **Guiado:** resolve 1 problema de heap (ex.: K maiores elementos) com apoio, prestando atenção em min-heap vs max-heap conforme o objetivo.
3. **Independente:** resolve 1 problema sem dica que exija heap com objeto composto (ex.: heap de tuplas, ordenando por um critério secundário).
4. **Sob tempo:** 1 problema novo em até 20-25 min.
5. **Ensinar de volta:** explica por que manter um heap de tamanho K dá O(n log k) e por que isso é melhor que ordenar tudo (O(n log n)) quando K é pequeno.

**Critério de "dominado":** os 5 steps completos.

---

## 7. Automação com Playwright

> Alinhado aos dias 5–10 do calendário: arquitetura → fixtures/estado → paralelização/config → flaky tests → testes de API.

1. **Reconhecimento:** dado um projeto ou requisito novo, você separa mentalmente em camadas (`pages/`, `tests/`, `fixtures/`, `utils/`) e decide se um caso é E2E, integração ou API antes de escrever qualquer teste — sem precisar consultar exemplo.
2. **Guiado (arquitetura + estado):** implementa 1 Page Object (encapsulando `page.locator`, sem lógica de asserção dentro da page) e 1 fixture com setup/teardown que isola dados de teste por execução (ex.: `conftest.py` se pytest-playwright, ou fixture nativa).
3. **Independente (config + paralelização):** configura `playwright.config` do zero — retries, captura de trace/screenshot em falha, execução em múltiplos browsers/contexts — sem olhar um exemplo pronto, só a documentação.
4. **Sob tempo (flaky tests):** dado um teste flaky (fornecido pela IA ou seu), diagnostica em até 15 min se a causa é wait implícito insuficiente, network idle, timing de animação ou seletor frágil — e corrige com a estratégia certa para cada causa (não só "adicionar sleep").
5. **Ensinar de volta (framework + API):** desenha no papel/quadro um framework de testes completo (camadas, test data, paralelização, relatórios) E explica como testes de API via `request` context do Playwright se encaixam na pirâmide de testes (o que vai em unit/integração/E2E e por quê).

**Critério de "dominado":** os 5 steps feitos, com o Step 4 resolvido sem recorrer a `sleep()` fixo como solução — se a correção final ainda usa `time.sleep`, o padrão não está consolidado, só "mascarado".

---

## Semana 7 — Revisão cruzada (teste real de domínio)

Esta semana só existe para expor o que você "sabe fazer guiado" mas não reconhece sozinho.

1. Peça à IA 4-5 problemas/cenários **sem dizer o padrão**, misturando hashmap, sliding window e Playwright (as 3 áreas realmente trabalhadas neste ciclo) em ordem aleatória.
2. Para código, comece pelo Checklist 0 (reconhecimento de padrão); para Playwright, comece identificando a camada/causa antes de qualquer correção.
3. Cronometre: se o reconhecimento levar mais de 1 minuto, isso é sinal de que a área não está tão consolidada quanto a tabela sugere — volte para o Step 3 daquela área.
4. Resolva pelo menos 1 item de cada uma das 3 áreas nesta rodada misturada.
5. Atualize o Registro: só marque uma área como "Dominado" (em vez de "Resolvido") se ela passou por esta rodada cruzada sem precisar de dica de reconhecimento.

---

## Ajuste na tabela de Registro

Sugestão de coluna extra para o seu Registro de problemas já treinados:

|Área|Step atual (1-5)|Dominado? (S/N)|Data prevista revisão cruzada|
|---|---|---|---|
|Hashmap||||
|Sliding Window||||
|Pilha / Monotonic||||
|Árvore/Grafo||||
|Two Pointers/Binary Search||||
|Heap/Top-K||||
|Automação Playwright||||

Isso separa "resolvi um problema" de "domino o padrão" — que é a pergunta que você fez.