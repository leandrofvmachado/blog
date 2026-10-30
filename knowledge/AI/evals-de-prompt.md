---
tags: [estudar, prompt-engineering]
---
# Evals de prompt

## Tese
Hipótese minha (do assistente), a confirmar pelo autor: prompt em produção se mantém com **eval**, não
com opinião. Versionar prompt como código, mudar uma variável por vez contra uma linha de base, e tratar
o LLM-juiz como uma previsão a calibrar, não como verdade.

## Status
Hipótese. Pesquisa de 30/10/2026 (ago a out de 2026), lida nas páginas originais. O autor ainda não
testou. Relatório completo: `content/research/prompt-engineering-2026q4/report.md` (fora do git).

## Evidências
- **25/08/2026, GitHub Blog, "How to evaluate LLMs before production"** (varredura de segredos, equipe
  da Microsoft/GitHub). Começar pela decisão de produto: precisão como métrica principal, recall como
  restrição de segurança, latência/custo/confiabilidade como limites. Eval offline como teste de
  integração, repetido a cada mudança de prompt, modelo, entrada ou lógica; registrar prompt, modelo,
  versão do dataset e configuração. Mudar uma variável principal por vez. "Um modelo mais forte pode
  render mais com um prompt mais simples." Rótulos de produção são sinais, não verdade (alerta dispensado
  não é falso positivo). Juiz LLM para triagem, com revisão humana; versionar o prompt do juiz. Resultado
  relatado: 95% menos falsos positivos no dataset offline, com recall dentro do limite. Fonte: github.blog/ai-and-ml/llms/how-to-evaluate-llms-before-production/
- **09/09/2026, Databricks com a Zepto, "Evaluation-First AI Agents".** Dois ciclos (desenvolvimento e
  produção) ligados por um portão de qualidade. Dataset de referência foi de 500 para 5.247 exemplos e a
  diferença de acurácia entre dev e produção caiu de 8 para 0,4 pontos. Regressão pega antes do release:
  acurácia de intenção de ~92,1% para ~87,4% ao adicionar cancelamento; voltou a ~94,2% com otimização
  de prompt e dados. Não otimizar uma métrica só: +5 pontos de intenção custaram +133% de latência e
  −0,4 de CSAT; uma nota composta deu +3 pontos, +17% de latência e +0,2 de CSAT. Juízes calibrados para
  80 a 90% de concordância com humanos. Amostragem estratificada de produção (18 a 20%) achou 9x mais
  casos de borda que a uniforme. Texto de fornecedor, números dos próprios autores. Fonte: databricks.com/blog/evaluation-first-ai-agents-how-zepto-scales-customer-support-databricks-and-mlflow
- **15/10/2026, LangChain, "The Most Common Questions About Agent Evals".** Começar com um
  comportamento, 10 a 20 exemplos tirados de traces e uma linha de base; cada falha vira exemplo novo.
  Evaluator de código onde der, juiz LLM onde não der, revisão humana para checar os dois. Juiz: comparar
  com notas humanas, perguntas estreitas, escala binária ou categorias em vez de 1 a 10. Avaliar também
  o caminho (chamadas de ferramenta) e o estado final, não só a resposta; conversas por thread. Um juiz
  especializado igualou os rótulos humanos por US$ 0,34 contra US$ 28,17 do Claude Sonnet 4.6 (um teste,
  feito por parceiro da LangChain). Fonte: langchain.com/blog/common-questions-about-agent-evals

## Conexões
- [[prompt-e-contexto-de-agentes]]: podar prompt exige eval; trocar de modelo exige rodar de novo.
- [[agentes-long-running]]: avaliar trajetória e estado final, não só a última mensagem.
- [[preco-de-inferencia]]: nota composta de qualidade, latência e custo; juiz mais barato.

## Em aberto
- Todas as fontes de eval são de empresas que vendem ferramenta (Databricks, LangChain) ou de equipe
  de produto (GitHub). Não conferi os números.
- Como o autor avaliaria os próprios prompts (skills deste repo, por exemplo)? Pergunta dele a responder.
