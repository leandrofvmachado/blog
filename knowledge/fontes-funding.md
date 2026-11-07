# Fontes de funding (funding-radar)

Lista editável. A skill `funding-radar` lê este arquivo; mexa aqui, não na skill.
Janela padrão: últimos 7 dias até ontem. Status conferido na 1ª execução (2026-11-07), com o ambiente "blog" (rede liberada para estes hosts).

## Corte mínimo por região
| Região | Rodada mínima |
|---|---|
| EUA | US$ 5 mi |
| Europa, Israel, Índia | US$ 3 mi |
| Brasil e América Latina | US$ 1 mi (ou R$ 5 mi) |

## 1. Agregadores (para achar rodadas, nunca para o valor ou o problema)
| Fonte | URL | Status |
|---|---|---|
| Crunchbase News, seção AI e "biggest rounds" semanal | https://news.crunchbase.com/sections/ai/ | bloqueia (HTTP 403) |
| AI Funding, lista ao vivo | https://aifunding.me/deals | ok; **melhor ponto de partida**: lista por semana, e cada `aifunding.me/companies/<slug>` traz o link da fonte original. Os totais divergem entre páginas do site |
| TechCrunch Venture | https://techcrunch.com/category/venture/ | ok; poucas rodadas por semana, artigos leem bem |

## 2. Brasil e América Latina
| Fonte | URL | Status |
|---|---|---|
| Startups.com.br, rodadas | https://startups.com.br/negocios/rodada-de-investimento/ | ok; conferir data de cada artigo (a lista mistura semanas) |
| Neofeed | https://neofeed.com.br/ | testar; pode ter paywall |
| Brazil Journal | https://braziljournal.com/ | testar |
| Bloomberg Línea, "Rodadas da semana" | https://www.bloomberglinea.com.br/startups/ | ok; sai no sábado e cobre a semana |
| Startupi | https://startupi.com.br/ | testar |
| LatamList | https://latamlist.com/ | ok |
| Sling Hub (dados mensais) | https://slinghub.io/ | testar; contexto, não rodada a rodada |
| Distrito (relatórios) | https://distrito.me/ | contexto; relatórios periódicos |
| LAVCA (relatórios) | https://www.lavca.org/research/ | contexto; dados trimestrais pagos |

## 3. Outros polos
| Fonte | URL | Status |
|---|---|---|
| tech.eu (Europa, por setor) | https://funding.tech.eu/sectors/ai | HTTP 429; artigos em tech.eu bloqueados pela rede |
| Sifted (Europa) | https://sifted.eu/ | testar; paywall parcial |
| Inc42 funding report semanal (Índia) | https://inc42.com/buzz/ | testar |
| Entrackr (Índia) | https://entrackr.com/ | testar |
| Ctech / Calcalist (Israel) | https://www.calcalistech.com/ctechnews/category/5211 | ok |

## 4. Tese do investidor líder (fonte primária do problema)
Abrir só para as rodadas da semana em que o fundo liderou.
| Fundo | Onde ficam as teses |
|---|---|
| a16z | https://a16z.com/news-content/ |
| Sequoia | https://sequoiacap.com/stories/ |
| Index Ventures | https://www.indexventures.com/perspectives/ |
| Lightspeed | https://lsvp.com/stories/ |
| General Catalyst | https://www.generalcatalyst.com/stories |
| Accel | https://www.accel.com/noteworthies |
| Y Combinator (Launch YC) | https://www.ycombinator.com/launches |
| Kaszek (LatAm) | https://www.kaszek.com/ |
| Canary (Brasil) | https://canary.com.br/ |
| monashees (Brasil) | https://www.monashees.com/ |

## Fora
- Listicles ("top 20 AI startups"), sites de ranking com score próprio, posts de LinkedIn sem link para o anúncio.

## Hosts de fonte original ainda bloqueados (1ª execução)
siliconangle.com, techfundingnews.com, medcitynews.com, tech.eu, pomegra.io, en.wowtale.net, startupdaily.net. theinformation.com tem paywall.
PR Newswire (www.prnewswire.com) lê bem e é a fonte primária de muitos anúncios.
