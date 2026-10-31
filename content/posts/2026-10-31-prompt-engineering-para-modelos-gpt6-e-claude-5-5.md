---
title: "Prompt engineering para modelos GPT6 e Claude 5.5"
date: 2026-10-31
slug: prompt-engineering-para-modelos-gpt6-e-claude-5-5
---
Apesar dos modelos terem avançado bastante, prompting ainda é um assunto relevante.

Os modelos mais novos são muito mais capazes. Eles precisam de muito menos instrução para completar tarefas complexas. 

Em vez de conversar com um estagiário, temos que tratar o modelo como um profissional sênior. 

Um estagiário geralmente recebe **receitas ou passo a passo**. Esse é um exemplo de como criar um changelog para sua aplicação que iria bem nos modelos antigos.

1. Execute `git log`.
2. Copie todas as mensagens de commit.
3. Ordene-as por tipo.
4. Escreva uma linha por commit.
5. Peça confirmação ao usuário antes de salvar.

Um funcionário sênior não precisa desse tipo de coisa. As instruções precisam focar mais no objetivo final da tarefa, seus limites e contexto e a forma do resultado.

- O público são os usuários finais, não desenvolvedores: sem hashes, sem nomes internos.
- Agrupe em Adicionado / Alterado / Corrigido. Mudanças que quebram compatibilidade vêm primeiro, marcadas como BREAKING.
- Ignore refatorações, CI e atualizações de dependências, a menos que os usuários consigam ver o efeito.
- Pronto = nova entrada em “Unreleased” no CHANGELOG.md.

Isso é útil tanto para o chat, como para agentes.

## Qualidade, custo e confiabilidade

Essas três características são altamente influenciadas pelo prompt.

Prompts que eram bons em outros modelos podem:

- **custar mais caro**: instruções desnecessárias levam o modelo a aumentar o número de turnos para terminar a tarefa, além do gasto do modelo receber mais instruções a cada interação (tokens de input).
- **ser menos autônomo**: o modelo para e pergunta muito mais que deveria

Isso precisa estar bem claro e o resto provavelmente é perfumaria:

1. **objetivo final**: quando a tarefa estará pronta? Quando o modelo deve parar?
2. **contexto**: informações relevantes que o modelo precisará para completar a tarefa.
3. **limites**: "só trabalhe com esses documentos anexados", "não coloque a seção XYZ no documento".
4. **formato de saída**: uma lista, slides, uma imagem, um relatório etc. Seja direto. 
5. **quando perguntar**: Esse é difícil de saber de primeira, mas a cada pergunta lembre o modelo de atualizar as instruções caso a pergunta seja desnecessária.

### Estrutura de um prompt

O prompt é formado por partes não editáveis:
1. **prompt do sistema**: é o prompt embutido de ferramentas como Claude Code/Codex. 
2. **descrição de ferramentas**: instrumentos disponíveis que o modelo pode usar.

e partes editáveis:
3. **arquivos de instrução**: skills e AGENTS.md ou similares.
4. **prompt do usuário**: a conversa que levamos com a IA.

Tudo isso somado se torna o contexto que é enviado para o modelo a cada turno.

## O que deve ir e não ir em cada coisa

### AGENTS.md

Esse arquivo é relevante para pessoas que criam código por meio de harness como Claude Code/Codex.

A função dele é informar aos agentes contexto (2) e limites (3). 

Ele fica na raiz dos repositórios e tem instruções como **visão geral do projeto, padrões utilizados, testes, como rodar o app, fluxo de PR, etc.** Esse arquivo garante que qualquer modelo vai conseguir trabalhar bem com o código.

### Skills

Repetiu = vira skill. Esse é o mantra.

Toda tarefa repetitiva e que carrega complexidade pode virar uma skill. Tanto no harness como no chat.

A regra aqui é a revelação progressiva. A skill, idealmente, deve ter vários links para documentações mais aprofundadas sobre os temas para não carregar contexto desnecessário.

A outra regra é o que eu já falei antes: **menos receita de bolo e mais contexto, limites, objetivos e forma do resultado**. 

### Prompt do usuário

Esse se divide em dois: trabalhos complexos e trabalhos simples.

Para trabalhos simples, qualquer coisa resolve.

Para trabalhos complexos, depende se você usa uma skill ou não.

Se você usa, provavelmente a maioria das coisas vai estar lá, então você só precisa colocar as especificidades da tarefa atual.

Se você não usa, aí lembre-se de colocar **contexto, limites, objetivo, forma do resultado e quando o modelo deve perguntar.** 

## Conclusão

Prompt mudou e provavelmente vai continuar mudando nos próximos modelos.

Não se engane, ainda é uma das alavancas que mais pode mudar os resultados na IA.