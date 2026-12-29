"""xQc deck v2: framed footage on a charcoal stage, voice tile on the right, typewriter dividers.
Order and directions from the author's dictation of 2026-12-21 (content/drafts/dictation/xqc-raw.md).
Usage: python3 build_v2.py <out.html>   (media referenced relatively from html/)"""
import json, sys, os, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay as RP

M = "media/xqc/"
TPL = "/home/leandro-machado/Documents/projects/blog/.claude/skills/video/template.html"

CSS = """<style>
:root{--serif:"Liberation Serif","DejaVu Serif",serif}
.deck{background:#151515}
.slide.doc{padding:0;color:#ededea;background:radial-gradient(ellipse 80% 75% at 42% 46%,#2b2b2b 0%,#1a1a1a 62%,#111 100%)}
/* stage: the framed area that replaces full-bleed footage */
.doc .frame{position:absolute;left:90px;top:118px;width:1500px;height:844px;border-radius:18px;overflow:hidden;background:#000;
  border:1px solid #3a3a3a;box-shadow:0 30px 90px rgba(0,0,0,.55)}
.doc .frame video{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;transform:none!important;transition:opacity .3s}
.doc .frame>img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}
.doc .src{position:absolute;left:92px;top:984px;font:400 21px var(--font);color:#8b8b86;letter-spacing:.2px}
.doc .cap{position:absolute;left:840px;top:880px;transform:translateX(-50%);max-width:1300px;text-align:center;font:500 34px/1.25 var(--font);color:#fff;background:rgba(0,0,0,.7);padding:8px 20px;border-radius:8px}
.doc .cap:empty{display:none}
/* voice tile: stands in for the camera */
.doc .vt{position:absolute;left:1650px;top:420px;width:200px;height:200px;border-radius:22px;overflow:hidden;border:1px solid #3a3a3a;
  box-shadow:0 20px 60px rgba(0,0,0,.5);animation:vfloat 7s ease-in-out infinite alternate}
.doc .vt img{width:100%;height:100%;display:block;animation:vbreathe 9s ease-in-out infinite alternate}
@keyframes vfloat{0%{transform:translateY(-7px) rotate(-.6deg)}100%{transform:translateY(7px) rotate(.6deg)}}
@keyframes vbreathe{0%{transform:scale(1)}100%{transform:scale(1.06)}}
@keyframes vw{0%,100%{transform:scaleY(.35)}50%{transform:scaleY(2.6)}}
/* text slides */
.doc .ttl{position:absolute;left:90px;top:118px;width:1500px;height:844px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:30px}
.doc .ttl h1{font:400 104px/1.08 var(--serif);letter-spacing:-1.5px;color:#f4f4f0}
.doc .ttl .k{font:400 26px var(--font);color:#8b8b86;letter-spacing:.5px}
.doc .ttl p{font:400 30px/1.4 var(--font);color:#a4a49f;max-width:1100px}
.doc .lit{display:inline-block;margin:0 .14em}
.doc .lit[data-step]:not(.on){opacity:.22;transform:none}
/* typewriter divider: whole screen, no tile */
.doc .tw{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:400 124px var(--serif);color:#f4f4f0;letter-spacing:-1px}
.doc .tw .car{display:inline-block;width:5px;height:118px;background:#f4f4f0;margin-left:10px;vertical-align:-14px;animation:twb 1s steps(1) infinite}
@keyframes twb{50%{opacity:0}}
/* stills (tweets, frames): float on the stage, slow drift + step zooms */
.doc .pane{position:absolute;left:90px;top:118px;width:1500px;height:844px;overflow:hidden;border-radius:18px}
.doc .shot{position:absolute;transform-origin:50% 50%;transition:transform .75s cubic-bezier(.45,0,.2,1),opacity .35s}
.doc .shot img{display:block;width:100%;border-radius:16px;box-shadow:0 26px 80px rgba(0,0,0,.6);border:1px solid #333}
.doc .pt{position:absolute;left:170px;top:800px;width:1340px;padding:16px 26px;border-radius:12px;background:rgba(12,12,12,.9);border:1px solid #3a3a3a;font:400 31px/1.35 var(--font);color:#fff;box-shadow:0 16px 50px rgba(0,0,0,.6);z-index:3}
.doc .pt .car{display:inline-block;width:3px;height:30px;background:#fff;margin-left:4px;vertical-align:-5px;animation:twb 1s steps(1) infinite}
.doc .drift{animation:drift 14s ease-out both}
@keyframes drift{from{scale:1}to{scale:1.05}}
.doc .plan{position:absolute;left:880px;top:300px;width:560px;padding:44px 48px;border-radius:18px;background:#222;border:1px solid #3a3a3a;box-shadow:0 26px 80px rgba(0,0,0,.5)}
.doc .plan b{display:block;font:400 30px var(--font);color:#a4a49f}
.doc .plan h2{font:400 84px var(--serif);color:#fff;margin:14px 0 6px}
.doc .plan i{font-style:normal;font:400 40px var(--serif);color:#d8d8d2}
.doc .fontes{position:absolute;left:160px;top:120px;right:160px;font:400 25px/1.6 var(--font);color:#c9c9c4}
.doc .fontes h2{font:400 64px var(--serif);color:#fff;margin-bottom:24px}
/* replay scene, shrunk into the stage */
.slide.doc>.rp{inset:auto;left:90px;top:118px;width:1920px;height:1080px;transform:scale(.78125);transform-origin:0 0;border-radius:23px;border:1px solid #3a3a3a}
#say{position:fixed;left:50%;top:14px;transform:translateX(-50%);max-width:80vw;font:italic 20px/1.35 var(--font);color:#111;background:#f2c14e;padding:8px 14px;border-radius:6px;display:none;z-index:9}
body.pv #say{display:block}
</style>"""

JS = """<div id="say"></div>
<script>
function cue(v){const cs=JSON.parse(v.dataset.cues||'[]'),c=v.closest('.slide').querySelector('.cap');if(!c)return;
  let t='';for(const [at,tx] of cs) if(v.currentTime>=at) t=tx; c.textContent=t}
document.querySelectorAll('video').forEach(v=>{v.addEventListener('timeupdate',()=>cue(v))});
function typeIn(el){if(el._t)clearInterval(el._t);const tx=el.dataset.text,by=Math.max(1,Math.ceil(tx.length/50));let n=0;el.innerHTML='<span></span><i class="car"></i>';
  const sp=el.firstChild;el._t=setInterval(()=>{n+=by;sp.textContent=tx.slice(0,n);if(n>=tx.length)clearInterval(el._t)},32)}
function zoomTo(s,st){s.querySelectorAll('[data-z]').forEach(e=>{const z=JSON.parse(e.dataset.z);let k=null;
  for(const n of Object.keys(z)) if(+n<=st&&(k===null||+n>+k)) k=n;
  if(k===null){e.style.transform='';return} const [sc,ox,oy]=z[k];e.style.transformOrigin=ox+'% '+oy+'%';e.style.transform='scale('+sc+')'})}
addEventListener('step',({detail:{s,st}})=>{
  const a=activeVid(s,st),c=s.querySelector('.cap');if(a)cue(a);else if(c)c.textContent='';
  s.querySelectorAll('[data-text]').forEach(e=>{if((+e.dataset.step||0)===st)typeIn(e)});
  s.querySelectorAll('.drift').forEach(d=>{d.style.animation='none';void d.offsetWidth;d.style.animation=''});
  zoomTo(s,st);
  const el=st?s.querySelector(`[data-step="${st}"][data-say]`):s;
  say.textContent=(el&&el.dataset.say)||'';
});
let pvT=null;
function pvNext(){clearTimeout(pvT);if(!document.body.classList.contains('pv'))return;
  const s=document.querySelector('.slide.cur'),st=+(document.getElementById('hud').textContent.match(/passo (\\d+)/)||[0,0])[1];
  const a=activeVid(s,st),el=st?s.querySelector(`[data-step="${st}"]`):s;
  const nar=((el&&el.dataset.say)||'').split(' ').length/3.3;
  const d=a?Math.max(Math.min(a.duration||4,7),nar):s.querySelector('.rp')?+(el&&el.dataset.dur)||1:Math.max(+(el&&el.dataset.dur)||2,nar);
  pvT=setTimeout(()=>{go(1);pvNext()},d*1000)}
addEventListener('keydown',e=>{if(e.key==='p'||e.key==='P'){document.body.classList.toggle('pv');pvNext()}});
</script>"""

TILE = f'<div class="vt"><img src="{M}canal.jpg" alt="Canal do Machado"></div>'
E = H.escape


def v(name, step=None, out=None, cues=None):
    a = f' data-step="{step}"' if step else ''
    a += f' data-out="{out}"' if out else ''
    a += f" data-cues='{json.dumps(cues, ensure_ascii=False)}'" if cues else ''
    return f'<video src="{M}{name}.mp4" preload="auto" playsinline{a}></video>'


def slide(body, say='', dur=None, src=None, tile=True, marks=''):
    d = f' data-dur="{dur}"' if dur else ''
    s = f'<div class="src">{src}</div>' if src else ''
    return f'<section class="slide doc" data-say="{E(say)}"{d}>{body}{marks}{s}{TILE if tile else ""}<div class="cap"></div></section>'


def clip(*vs, say='', src=None, marks=''):
    return slide(f'<div class="frame">{"".join(vs)}</div>', say=say, src=src, marks=marks)


def mark(step, say, dur=3):
    return f'<i data-step="{step}" data-dur="{dur}" data-say="{E(say)}"></i>'


def shot(img, x, y, w, z=None, step=None, drift=True):
    """A still on the stage (coords inside the 1500x844 pane). z = {step: [scale, origin x%, origin y%]}."""
    a = f' data-step="{step}"' if step else ''
    a += f" data-z='{json.dumps(z)}'" if z else ''
    inner = f'<img src="{M}{img}">'
    if drift:
        inner = f'<div class="drift">{inner}</div>'
    return f'<div class="shot" style="left:{x}px;top:{y}px;width:{w}px"{a}>{inner}</div>'


def stills(*shots, say='', src=None, marks='', extra=''):
    return slide(f'<div class="pane">{"".join(shots)}</div>{extra}', say=say, src=src, marks=marks)


def pt(text, step=None, out=None, top=None):
    """Portuguese translation of on-screen English, typed in when its step arrives."""
    a = f' data-step="{step}"' if step else ''
    a += f' data-out="{out}"' if out else ''
    st = f' style="top:{top}px"' if top else ''
    return f'<div class="pt" data-text="{E(text)}"{a}{st}></div>'


def divider(text, say=''):
    return slide(f'<div class="tw" data-text="{E(text)}"></div>', say=say, dur=1.6, tile=False)


S = []
YT1 = 'xQc · "xQc Tries Vibe Coding a Roblox Game #1" (YouTube)'
# --- abertura
S.append(clip(v("c01_roll"), v("c02_knight", step=1),
              say="Olha só: foi assim que esse streamer ensinou o Claude um movimento no jogo dele.",
              src="xQc · stream, via @alexmichael (X)", marks=mark(1, "E alguns momentos depois, olha o que aconteceu.")))
S.append(slide('<div class="ttl"><h1>Ele não sabia programar<br>e criou 9 jogos numa sessão</h1>'
               '<div class="k">9 protótipos de jogo em uma sessão · contagem de @Codez_byVidu (X), 17 dez 2026</div></div>', dur=4))
S.append(slide('<div class="ttl"><div class="k">o streamer canadense</div><h1>Félix Lengyel, o xQc</h1>'
               '<h1 style="font-size:76px"><span class="lit" data-step="1" data-dur="2">Muito dinheiro.</span>'
               '<span class="lit" data-step="2" data-dur="2">Muita criatividade.</span>'
               '<span class="lit" data-step="3" data-dur="2">Zero código.</span></h1></div>',
               say="O streamer canadense Félix Lengyel, o xQc, viralizou no Twitter e na Twitch porque decidiu criar os próprios jogos ao vivo sem saber programar."))
# --- como tudo começou
S.append(divider("Como tudo começou"))
S.append(stills(shot("tw/t02_ultra.png", 60, 30, 560, z={"1": [1, 50, 50]}),
                say="Ele contratou um plano do Claude, o Ultra.", src="@drahirt (X), 8 dez 2026",
                extra='<div class="plan" data-step="1" data-dur="2" style="top:200px"><b>Claude Code</b><h2>Plano Ultra</h2><i>US$ 100/mês</i></div>' + pt("xQc usa o plano ULTRA do Claude Code pela primeira vez pra fazer o primeiro jogo dele de Roblox, e ele constrói uma cidade insana inspirada em GTA e Rob Run.", top=640)))
S.append(clip(v("c03_studio"), say="[narra por cima] ele começando: instala, abre o Roblox Studio.", src=YT1))
S.append(clip(v("c04_city"), say="[narra por cima] o mundo que o Claude vai criando com os prompts dele.", src=YT1))
S.append(clip(v("c05_holycook"), say="[narra por cima] a reação.", src=YT1))
S.append(stills(shot("tw/t01_invincible.png", 380, 20, 740, z={"1": [1.75, 50, 12]}),
                say="11 de dezembro. Ele tuíta: I feel invincible.", src="@xQc (X), 11 dez 2026",
                marks=mark(1, "Como um maestro na orquestra. Cada swarm parece mandar gente pra guerra.") + pt("Com todos esses tokens de IA e o Claude do meu lado, com todos os discípulos dele, eu me sinto invencível, como um maestro na orquestra. Tô gastando demais com prompts inúteis, mas NÃO CONSIGO PARAR. CADA \"SWARM\" PARECE QUE TÔ MANDANDO GENTE PRA GUERRA. POR QUE É TÃO BOM?", top=690)))
# --- como ele fez
S.append(divider("Como ele fez os jogos"))
S.append(clip(v("c06_swarm"), say="Ele fez basicamente gritando com o Claude. Falando como se desse ordens pra alguém.",
              src="xQc · stream, via @ScarletKc (X)"))
AREAS = ["Main", "Island", "Functionality", "Cars", "Graphics"]
X = {"title": "xqc — VIBESLOP", "clock": "", "tabs": AREAS, "chunks": [
    [{"k": "tab", "i": k} for k in range(5)],
    [{"k": "user", "s": "swarm it", "zoom": True}],
    [{"k": "agent", "s": f"agent {n:02d} · {AREAS[n % 5]} · working", "fast": True} for n in range(1, 11)],
    [{"k": "agent", "s": f"agent {n:02d} · {AREAS[n % 5]} · working", "fast": True} for n in range(11, 53)]
    + [{"k": "agent", "s": "agent 53 · Graphics · working", "zoom": True}],
    [{"k": "user", "s": "do the git thing, I don't know what it is", "zoom": True}]]}
R1 = RP.replay_slide(X, ["Ele dividiu as abas como departamentos do jogo: main, ilha, funcionalidades, carros, gráficos. E pedia relatório de progresso.",
                         "Swarm it: chamar muitos agentes ao mesmo tempo pra uma tarefa difícil.", "Um agente vira dez.",
                         "Ele chegou a ter 53 subagentes rodando ao mesmo tempo.",
                         "E quando aparece o Git: faz a coisa do git aí, eu não sei o que é."])
PT1 = (pt("Abas: Principal · Ilha · Funcionalidades · Carros · Gráficos", out=1) + pt("\"swarm it\": manda um enxame de agentes", step=1, out=2)
       + pt("agente 01 · Ilha · trabalhando ... agente 10", step=2, out=3) + pt("53 agentes trabalhando ao mesmo tempo", step=3, out=4)
       + pt("\"faz a coisa do git aí, eu não sei o que é\"", step=4))
S.append(R1.replace('<div class="cap">', PT1 + '<div class="src">simulação · abas e falas do xQc relatadas do stream</div>' + TILE + '<div class="cap">'))
S.append(clip(v("c07_crash", cues=[[2, "53 agentes trabalhando."], [15, "Opa, opa, opa, opa."], [19, "Não. Para!"]], out=1),
              f'<img src="{M}c07_usage.jpg" data-step="1" data-z=\'{json.dumps({"2": [2.6, 41, 85], "3": [2.6, 8, 43]})}\' style="transition:transform 1.1s cubic-bezier(.45,0,.2,1),opacity .45s">',
              say="E assim os agentes foram criando o código. E rapidamente ele chegou num problema.", src="xQc Clips (YouTube)",
              marks=mark(1, "A cota foi acabando.", 2) + mark(2, "Approaching weekly usage limit.") + mark(3, "US$ 4.887 gastos, de um limite de US$ 10.000 por mês.") + pt("Chegando no limite semanal de uso", step=2, out=3) + pt("Gasto total: US$ 4.887 de um limite de US$ 10.000/mês", step=3)))
# --- presente da OpenAI
S.append(divider("Presente da OpenAI"))
S.append(stills(shot("tw/t03_astra.png", 390, 10, 720, z={"1": [1.7, 50, 12], "2": [1.7, 50, 90]}),
                say="O chat falou pra ele testar o GPT-6.3 Astra.", src="@dummerspast39 (X), 12 dez 2026",
                marks=mark(1, "Ele pede pro próprio Claude instalar o Codex pra testar o Astra.") + mark(2, "E faz um teste cego: Astra contra o Claude.") + pt("> ser o xQc > dia 3 fazendo vibe coding de um jogo de Roblox > pedir pro Claude instalar o Codex pra testar o GPT-6.3 Astra", out=2) + pt("> pedir pro Claude montar um teste cego: Astra contra um gerador 3D > o Claude diz que 9 agentes do Astra estão trabalhando e 2 já terminaram", step=2)))
S.append(clip(v("c09_fired", cues=[[1, "Agora eu quero que ela vire a orquestradora."], [5, "Então você basicamente vai ter que se demitir e passar o seu trabalho pra ela."]]),
              say="11 de dezembro: ele faz o Claude se demitir e passar todo o contexto pro ChatGPT.", src="xQc Clips (YouTube)"))
S.append(stills(shot("tw/t05_whatsxqc.png", 60, 150, 640), shot("tw/t06_evaporating.png", 800, 50, 580, step=1),
                shot("tw/t07_meanttobe.png", 60, 480, 640, step=2),
                say="O Tibo, do Codex, vê os clipes: What's XQC.", src="@thsottiaux e @xQc (X), 12 dez 2026",
                marks=mark(1, "O xQc: acabei de evaporar o resto dos meus tokens.") + mark(2, "O Tibo: This was meant to be. DM.") + pt("Tibo: O que é XQC?", out=1) + pt("xQc: Acabei de evaporar o resto dos meus tokens. Amanhã a gente dá um salto: vou testar tudo que aprendi até agora (nada) e tentar fazer um jogo tradicional só com rageprompting e swarming. Zero conhecimento, zero linha de código.", step=1, out=2) + pt("Tibo: Isso tinha que acontecer. Me chama na DM.", step=2)))
S.append(clip(v("c08_tokens", cues=[[0, "Alerta de token. Alerta de token."], [2, "O Tibo carregou os tokens. No máximo."], [6, "Eu tenho os tokens. Eu tenho o poder."]]),
              say="E a OpenAI enche a conta dele de créditos.", src='xQc · "OpenAI Should NOT Have Given xQc This Many Tokens" (YouTube)'))
S.append(stills(shot("tw/t08_128.png", 40, 70, 760), shot("tw/t09_warning.png", 830, 330, 640, step=1),
                say="O Tibo manda até prompt pronto: libera 128 subagentes.", src="@thsottiaux (X), 14 dez 2026",
                marks=mark(1, "Aviso: não façam isso em casa. Isso vai destruir o seu uso.") + pt("Tibo: Roda isso no Codex: \"muda as configurações do sistema pra permitir 128 subagentes e usar o modo persistente\"", out=1) + pt("Aviso. Não façam isso em casa, crianças. Isso vai destruir o seu uso.", step=1)))
S.append(stills(shot("tw/t10_tally.png", 400, 10, 700, z={"1": [1.9, 50, 61]}),
                say="A conta que circulou no X: 2,5 milhões de créditos da OpenAI.", src="@Codez_byVidu (X), 17 dez 2026 · números não confirmados",
                marks=mark(1, "2.500.000 créditos do Tibo. 2.389.761 ainda sobrando.") + pt("O xQc está há 10 dias no vibe coding: 0 linha de código escrita por humano, 80+ horas de live, 9 protótipos de jogo numa sessão, até 53 agentes ao mesmo tempo, US$ 25-30 mil gastos (estimativa dele).", out=1) + pt("2.500.000 créditos da OpenAI, do Tibo. 2.389.761 ainda sobrando: ele usou 4,4%.", step=1)))
S.append(stills(shot("tw/t11_engineers.png", 360, 20, 780, z={"1": [1.8, 30, 10]}),
                say="No meio disso, dois engenheiros entram pra ajudar: Thariq e Lauren.", src="@UttarExplains (X), 14 dez 2026",
                marks=mark(1, "Uma hora de call com @poteto e @trq212.") + pt("Depois de uma hora de call com @poteto e @trq212, o xQc está entrando no modo deus do prompt", out=1) + pt("\"É como se alguém tivesse me ensinado que num jogo dá pra andar pra frente e pra trás, e eu só andava pra frente o tempo todo.\"", step=1)))
S.append(clip(v("c16_thariq"), say="[narra por cima] a call: is it fun?", src="xQc · stream, via @alexmichael (X)"))
# --- o que ele fez de fato
S.append(divider("O que ele fez de fato"))
S.append(clip(v("c12_rotrun"), say="[narra por cima] o jogo da fase do Claude, no Roblox.", src="@drahirt (X), 10 dez 2026"))
S.append(clip(v("c01_roll"), v("c02_knight", step=1),
              say="Eu já escrevi jogos na graduação. Fazer um rolamento desses levava horas e horas.",
              src="xQc · stream, via @alexmichael (X)", marks=mark(1, "Aqui ele simplesmente fez o rolamento, e a coisa aconteceu.")))
S.append(clip(v("c10_mocap", cues=[[2, "Esse sou eu."], [5, "Eu vou ser o personagem."], [10, "Eu falo o movimento, e esse é o movimento que eu faço."]]),
              say="Ou aqui, ele usa a roupa de captura pra mostrar como devem ser os movimentos do personagem.", src="xQc Clips (YouTube)"))
S.append(clip(v("c15_pingfun"), say="[narra por cima] ele joga, assiste e dá feedback.", src="@ChumBucketDrama (X), 15 dez 2026"))
S.append(clip(v("c13_horror"), v("c14_anime", step=1), say="[narra por cima] as possibilidades são infinitas.",
              src="@xQc_dailyy e @drahirt (X), 16 dez 2026", marks=mark(1, "Muita gente usa IA e fica nadando no raso.")))
# --- como eu fiz esse vídeo
S.append(divider("Como eu fiz esse vídeo"))
EV = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "session.json")))[:53]
EV[0]["zoom"] = True; EV[16]["zoom"] = True; EV[32]["zoom"] = True; EV[52]["zoom"] = True
for e in EV[1:16] + EV[17:32] + EV[33:52]: e["fast"] = True
ts = lambda t: int(t[:2]) * 3600 + int(t[3:5]) * 60 + int(t[6:8])
for p, e in zip(EV, EV[1:]):
    if ts(e["t"]) - ts(p["t"]) > 15: e["gap"] = ts(e["t"]) - ts(p["t"])
R = {"title": "claude — ~/Documents/projects/blog", "clock": EV[0]["t"][:5],
     "chunks": [[], [EV[0]], EV[1:17], EV[17:33], EV[33:52], [EV[52]]]}
R2 = RP.replay_slide(R, ["Eu fiz esse vídeo usando IA também.",
                         "Eu pedi: busca a história pra mim. Eu não preciso olhar o Twitter.",
                         "Ele foi lá e buscou os posts.",
                         "Achei 60 posts, tô começando a montar isso.",
                         "Abriu as threads longas, uma por uma.",
                         "E assim foi. Eu não escrevi uma linha de código."])
PT2 = (pt("Você consegue usar o Chrome MCP pra ler as threads do Twitter sobre o xQc usando o Codex pra criar jogos? Quero um relatório curto: por quê, motivos, como ele vem usando, o que ele fez, consequências. Vou fazer um vídeo sobre como as pessoas não precisam saber programar pra usar o Claude Code.", step=1, out=2)
       + pt("Buscando no X: \"xqc codex game\", \"xqc claude\"...", step=2, out=3)
       + pt("Juntei ~60 posts até agora (fase Claude: 8 a 11 dez; fase Codex: 12 a 20 dez). Agora vou abrir as threads longas pra pegar a história inteira.", step=3, out=4)
       + pt("Li as threads de resumo dos dias 1 a 4. Agora: a thread dos \"5 truques\", o post do Tibo e os posts com comentários.", step=4, out=5)
       + pt("Li uns 70 posts na sua sessão logada do X, de 8 a 20 de dezembro, mais os tweets do próprio xQc.", step=5))
S.append(R2.replace('<div class="cap">', PT2 + '<div class="src">sessão real do autor · 21 dez 2026, 11:44–11:50 · replay do log do Claude Code</div>' + TILE + '<div class="cap">'))
# --- poréns e fechamento
S.append(slide('<div class="ttl"><div class="k">os poréns</div><h1 style="font-size:84px">'
               '<span class="lit" data-step="1" data-dur="2">Muita grana.</span>'
               '<span class="lit" data-step="2" data-dur="2">Crédito de marketing.</span><br>'
               '<span class="lit" data-step="3" data-dur="2">Não é a realidade da maioria.</span></h1></div>',
               say="Claro que tem vários poréns nesse vídeo."))
S.append(slide('<div class="ttl"><h1>Se ele chegou lá gritando,<br>você chega falando.</h1>'
               '<p data-step="1" data-dur="4" data-say="A IA te dá uma liberdade que as pessoas nunca tiveram na vida.">A IA te dá uma liberdade que as pessoas nunca tiveram na vida.</p></div>',
               say="Se ele chegou lá gritando, você consegue chegar lá falando.", dur=4))

t = open(TPL).read()
page = (t.replace('{{TITLE}}', 'Ele não sabia programar e criou 9 jogos')
        .replace('{{SLIDES}}', '\n'.join(S)).replace('</head>', RP.CSS + CSS + '</head>')
        .replace('<div class="hud"', RP.JS + JS + '<div class="hud"'))
open(sys.argv[1], 'w').write(page)
print(len(S), 'slides')
