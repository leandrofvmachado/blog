# Fontes de Reddit (audience-pulse)

Lista editável. A skill `audience-pulse` lê este arquivo quando a fonte é o Reddit; mexa aqui, não na skill.
Janela padrão: `top` da última semana (`t=week`). Posts por subreddit: ver coluna "Posts".
Humor e notícia ficam de fora em todos os subreddits (ver "Filtro de conteúdo").
Tamanhos conferidos em 2026-10-23 (inscritos).

## Subreddits

| Subreddit | Inscritos | Posts | Status |
|---|---|---|---|
| r/ChatGPT | 11,7 mi | 10 | ok |
| r/ClaudeAI | 1,2 mi | até 20 | ok |
| r/AI_Agents | 468 mil | todos com mais de 40 upvotes | ok |
| r/ClaudeCode | 461 mil | até 20 | ok |
| r/ChatGPTCoding | 407 mil | 10 | ok |
| r/claudeskills | 103 mil | até 10 | vitrine: fora do ranking de temas |

Vitrine = gente mostrando o próprio projeto; coleta, mas não conta no ranking de temas.

"Até 20" = os 20 primeiros do top da semana, depois do filtro de conteúdo. "Todos com mais de 40"
= todo post do top da semana com score > 40 (peça `limit=100`), sem teto de quantidade.

## Filtro de conteúdo

Ignorar posts de humor/meme e de notícia. O filtro roda na lista de posts, antes de abrir qualquer
post, então não gasta comentário nenhum:

1. Flair: descartar se contiver humor, meme, funny, joke, news, notícia (sem diferenciar maiúsculas).
2. Título/tipo: descartar o que for claramente piada, meme em imagem ou manchete de notícia sobre
   empresa/lançamento (link para veículo de imprensa). Na dúvida, manter.
3. Nos subreddits com "até 20", os descartados não contam: a lista é preenchida com os próximos do top.
4. Registrar no relatório quantos posts foram descartados por subreddit (humor / notícia).

## Deixados de fora

- Alarmistas / doom / hype de singularidade: r/singularity (4,0 mi), r/agi, r/AIDangers, r/ControlProblem.
- Removidos pelo autor: r/ArtificialInteligence, r/artificial, r/OpenAI, r/vibecoding, r/LocalLLaMA.
- Fora do foco: r/MachineLearning (pesquisa acadêmica), r/StableDiffusion (geração de imagem).
