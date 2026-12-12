"""Exemplo completo do estilo "misto" (aprovado em 2026-12-06): o vídeo "Aprender a aprender".
Fotos como respiro (split, 1-2 frases) + cenas desenhadas em SVG escuro com animação própria
(bonecos de palito, esteira, balde, carro, grafo do mapa mental em canvas).
Copie para o scratchpad, troque os slides e rode:
  python3 -I build_example.py <pasta-das-imagens> <slides.html>
A pasta tem <nome>.jpg por foto e cred.json ({nome: [url, autor, alt]}). Depois monte com o template.html."""
"""Exemplo completo do estilo "foto": o vídeo "Tecnologias das quais eu sou ateu".
Copie para o scratchpad, troque os slides e rode:
  python3 -I build_example.py <pasta-das-imagens> <slides.html>
A pasta tem <nome>.jpg para cada foto e cred.json ({nome: [url, autor, alt]}).
Depois monte com o template.html (ver SKILL.md)."""
import sys, json, base64, html, os

IMG, OUT = sys.argv[1], sys.argv[2]
HERE_MIXED = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'photo')
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
names = sorted(f[:-4] for f in os.listdir(IMG) if f.endswith('.jpg') and not f.startswith('hl_'))  # hl_ = manchetes, entram como <img>

css = ("@font-face{font-family:Brico;src:url(data:font/ttf;base64,%s)}"
       "@font-face{font-family:ISerif;font-style:italic;src:url(data:font/ttf;base64,%s)}\n"
       % (b64(HERE + '/fonts/BricolageGrotesque.ttf'), b64(HERE + '/fonts/InstrumentSerif-Italic.ttf')))
# cada foto entra uma vez no CSS (.p-nome) e é reusada em qualquer slide
css += ''.join(f".p-{k}{{background-image:url(data:image/jpeg;base64,{b64(f'{IMG}/{k}.jpg')})}}\n" for k in names)
css += open(HERE + '/photo.css').read()

# ---------- peças ----------
def letters(t):
    # palavras não quebram no meio; a quebra entre palavras deixa o título caber na coluna
    out, i = [], 0
    for w in t.split(' '):
        out.append('<span class="wd">' + ''.join(f'<span class="l"><span style="--i:{i+j}">{html.escape(c)}</span></span>' for j, c in enumerate(w)) + '</span>')
        i += len(w) + 1
    return ' '.join(out)
def ttl(t, **st):
    s = ';'.join(f'{k.replace("_", "-")}:{v}' for k, v in st.items())
    return f'<div class="ttl" style="{s}">{letters(t)}</div>'
def ph(k, kb=1, step=None, out=None, cls=''):
    a = (f' data-step="{step}"' if step else '') + (f' data-out="{out}"' if out else '')
    return f'<div class="ph p-{k} kb{kb} {cls}"{a}></div>'
def ln(t, s, out=None):
    return f'<div class="ln" data-step="{s}"' + (f' data-out="{out}"' if out else '') + f'><span>{t}</span></div>'
def stack(*lines):
    """lines = (texto, passo); cada frase some quando a próxima entra."""
    h = ''
    for n, (t, s) in enumerate(lines):
        h += ln(t, s, lines[n + 1][1] if n + 1 < len(lines) else None)
    return f'<div class="stack">{h}</div>'
def stamp(t, c, s):
    return f'<div class="stamp {c}" data-step="{s}">{t}</div>'
def card(img, s, out, r, **pos):
    st = ';'.join(f'{k}:{v}' for k, v in pos.items())
    return f'<div class="card" data-step="{s}" data-out="{out}" style="--r:{r}deg;rotate:{r}deg;{st}"><img src="data:image/jpeg;base64,{b64(f"{IMG}/{img}.jpg")}"></div>'
def chip(t, s, out=None, **pos):
    st = ';'.join(f'{k.replace("_", "-")}:{v}' for k, v in pos.items())
    return f'<div class="chip" data-step="{s}"' + (f' data-out="{out}"' if out else '') + f' style="{st}">{t}</div>'
def chips(items, s, out=None):
    return f'<div class="chips" data-step="{s}"' + (f' data-out="{out}"' if out else '') + '>' + ''.join(f'<div class="chip" style="--i:{i}">{t}</div>' for i, t in enumerate(items)) + '</div>'
SPLIT = True  # True: texto à esquerda, foto num quadro à direita. False: foto em tela cheia.
def slide(*parts, shade=True):
    if SPLIT:
        return '<section class="slide split"><div class="frame">' + parts[0] + '</div><div class="grain"></div>' + ''.join(parts[1:]) + '</section>'
    return '<section class="slide">' + parts[0] + ('<div class="shade"></div>' if shade else '') + '<div class="grain"></div>' + ''.join(parts[1:]) + '</section>'


css += """
:root{--ac:#7fb2ff}
.slide.dk.cur{display:block}
.kick2{position:absolute;left:160px;top:120px;font:italic 60px ISerif;opacity:.8}
.rules{position:absolute;left:160px;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;gap:34px}
.rule{font-weight:800;font-stretch:75%;font-size:130px;text-transform:uppercase;letter-spacing:-2px;line-height:1}
/* fronteira */
.front{position:absolute;left:160px;right:160px;top:330px;height:170px;border-radius:20px;overflow:hidden;background:#2a2a2e}
.front .auto{position:absolute;right:0;top:0;bottom:0;background:var(--ac);transition:width 1.6s cubic-bezier(.3,.8,.3,1)}
.flab{position:absolute;top:540px;font:italic 58px ISerif}
.big2{position:absolute;left:160px;font-weight:800;font-stretch:75%;text-transform:uppercase;letter-spacing:-2px;line-height:1}
/* tabela problema x forma */
.tbl{position:absolute;left:140px;right:140px;top:170px;display:grid;grid-template-columns:360px 1fr 1fr;row-gap:26px;column-gap:40px;align-items:center}
.tbl .h{font:italic 56px ISerif;opacity:.85}
.tbl .a{font-weight:800;font-stretch:75%;font-size:84px;text-transform:uppercase;letter-spacing:-1px}
.tbl .c{font:40px/1.2 Brico;padding:22px 28px;border-radius:16px;background:#1d1d21}
.tbl .p{border-left:10px solid var(--yes)}.tbl .f{border-left:10px solid var(--mid)}
.tbl .r{display:contents}
/* definição digitada */
.def{position:absolute;left:200px;right:200px;top:300px;font:italic 104px/1.15 ISerif}
.def .ch{opacity:0}
.def.on .ch{animation:typ .01s linear forwards;animation-delay:calc(var(--i)*32ms)}
@keyframes typ{to{opacity:1}}
.src{position:absolute;left:200px;bottom:150px;font:34px Brico;opacity:.7}
.todo{position:absolute;left:200px;bottom:130px;font:30px Brico;border:3px dashed #666;color:#aaa;padding:12px 24px;border-radius:12px}
/* diagramas */
svg.dg{position:absolute;inset:0;width:1920px;height:1080px}
svg.dg text{font-family:Brico;fill:var(--ink)}
svg.dg [data-step]:not(.on){transform:none}
.node rect{fill:#1d1d21;stroke:#55555c;stroke-width:3}
.node.new rect{stroke:var(--mid);stroke-width:5}
.node.ai rect{fill:var(--ac);stroke:var(--ac)}.node.ai text{fill:#0c0c0e}
.node.dim{opacity:.25!important;transition:opacity 1s}
.node.hl rect{stroke:var(--yes);stroke-width:6}
.lnk{stroke:#8a8a90;stroke-width:4;fill:none}
.lnk.ac{stroke:var(--ac);stroke-width:6}
.hull{fill:rgba(255,178,30,.07);stroke:var(--mid);stroke-width:4;stroke-dasharray:14 12}
/* duas colunas */
.two{position:absolute;inset:0;display:grid;grid-template-columns:1fr 1fr}
.two>div{display:flex;flex-direction:column;justify-content:center;padding:0 120px;gap:20px}
.two>div+div{border-left:4px solid #333}
.two em{font:italic 64px ISerif;opacity:.85}
.two b{font-weight:800;font-stretch:75%;font-size:150px;text-transform:uppercase;letter-spacing:-3px;line-height:.95}
.list{position:absolute;left:140px;top:300px;width:720px;display:flex;flex-direction:column;gap:46px}
.list .it{font:44px/1.25 Brico}
.list .it b{display:block;font-weight:800;font-stretch:80%;font-size:66px;text-transform:uppercase;line-height:1;margin-bottom:10px}
.split .kick{width:520px;font-size:50px;top:200px;line-height:1.1}
.cap{position:absolute;left:0;right:0;text-align:center;font:italic 60px ISerif}
"""

def node(x, y, t, cls='', step=None, out=None, w=None, fs=40):
    w = w or (len(t) * fs * 0.58 + 70)
    a = (f' data-step="{step}"' if step else '') + (f' data-out="{out}"' if out else '')
    return (f'<g class="node {cls}"{a}><rect x="{x-w/2:.0f}" y="{y-42}" width="{w:.0f}" height="84" rx="18"/>'
            f'<text x="{x}" y="{y+14}" text-anchor="middle" font-size="{fs}">{t}</text></g>')
def link(x1, y1, x2, y2, step, cls=''):
    return f'<path class="lnk draw {cls}" pathLength="1" data-step="{step}" d="M{x1} {y1} L{x2} {y2}"/>'
def dark(*parts):
    return '<section class="slide dk"><div class="grain"></div>' + ''.join(parts) + '</section>'



# ---------- ritmo: tudo mais curto ----------
css += """
[data-step],[data-out]{transition:opacity .25s ease,transform .25s ease}
.slide.cur{animation:fadein .3s ease}
.ph[data-step]{transition:opacity .5s ease!important}
.split.cur .frame{animation:frame-in .55s cubic-bezier(.2,.9,.2,1)}
.ln>span{transition:transform .45s cubic-bezier(.2,.9,.2,1)}
.cur .ttl .l>span{animation:up .5s cubic-bezier(.2,.9,.2,1) forwards;animation-delay:calc(var(--i)*22ms + .1s)}
.def.on .ch{animation-delay:calc(var(--i)*22ms)}
/* cenas */
svg.dg .fig{fill:none;stroke-width:7;stroke-linecap:round;stroke-linejoin:round}
svg.dg .fig .hd{fill:#0c0c0e}
.lbl{font-family:ISerif!important;font-style:italic}
.cap2{font-family:Brico;font-weight:800;font-stretch:75%;text-transform:uppercase}
@keyframes mL{from{transform:translateX(-900px)}to{transform:none}}
@keyframes mR{from{transform:translateX(900px)}to{transform:none}}
.on>.mL{animation:mL 1s cubic-bezier(.2,.8,.2,1) both}
.on>.mR{animation:mR 1s cubic-bezier(.2,.8,.2,1) both}
.on .fly{animation:fly .8s cubic-bezier(.3,.7,.3,1) both;animation-delay:var(--d,0s)}
@keyframes fly{from{transform:translate(var(--fx),var(--fy));opacity:0}25%{opacity:1}to{transform:none;opacity:1}}
.ham{animation:ham .6s ease-in-out infinite}
@keyframes ham{0%,100%{transform:rotate(-40deg)}55%{transform:rotate(8deg)}}
.spk{animation:spk .6s linear infinite;animation-delay:var(--d)}
@keyframes spk{0%,50%{opacity:0;transform:none}55%{opacity:1}100%{opacity:0;transform:translate(var(--sx),var(--sy))}}
.on .suck{animation:suck .9s cubic-bezier(.6,0,.4,1) forwards;animation-delay:var(--d)}
@keyframes suck{to{transform:translate(var(--dx),var(--dy));opacity:0}}
.on .late{animation:late .4s ease both;animation-delay:var(--d,.9s)}
@keyframes late{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:none}}
.spin{animation:spin 1s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.belt{animation:belt linear infinite}
@keyframes belt{to{transform:translateX(-1920px)}}
.blink{animation:blink var(--t) ease-in-out infinite alternate;animation-delay:var(--d)}
@keyframes blink{to{opacity:.12}}
.swing{animation:swing 2.2s ease-in-out infinite alternate}
@keyframes swing{from{transform:translateX(-300px)}to{transform:translateX(300px)}}
.flick{animation:flick 2.4s steps(1) infinite;animation-delay:var(--d)}
@keyframes flick{0%{opacity:1}33%{opacity:.25}66%{opacity:.6}}
.cx{position:absolute;left:180px;font:600 40px Brico;padding:12px 30px;border-radius:999px;border:3px solid var(--ink);color:var(--ink);transition:transform 1s cubic-bezier(.3,.8,.3,1),background .6s,color .6s,border-color .6s;white-space:nowrap}
.cx.mvd{transform:translateX(var(--dx));background:var(--ac);color:#0c0c0e;border-color:var(--ac)}
.bnc{animation:bnc 2.4s ease-in infinite;animation-delay:var(--d)}
@keyframes bnc{0%{transform:translate(0,0);opacity:0}10%{opacity:1}40%{transform:translate(0,330px)}70%{transform:translate(var(--sx),420px);opacity:1}100%{transform:translate(var(--sx),520px);opacity:0}}
.on .drop{animation:drop .7s cubic-bezier(.5,0,.7,1.4) both;animation-delay:var(--d)}
@keyframes drop{from{transform:translateY(-600px);opacity:0}30%{opacity:1}to{transform:none;opacity:1}}
.on .fall{animation:fall 1s ease-in forwards}
@keyframes fall{to{transform:translateY(320px);opacity:0}}
.cyc4{opacity:0;animation:cyc4 3.2s steps(1) infinite;animation-delay:var(--d)}
@keyframes cyc4{0%{opacity:1}25%,100%{opacity:0}}
.on .old{animation:old .3s ease 1.1s forwards}
@keyframes old{to{opacity:.0}}
.on .strk{stroke-dasharray:1;stroke-dashoffset:1;animation:strk .35s ease .6s forwards}
@keyframes strk{to{stroke-dashoffset:0}}
.on .nw{animation:nw .5s cubic-bezier(.2,.8,.2,1) 1.2s both}
@keyframes nw{from{opacity:0;transform:translateX(-60px)}to{opacity:1;transform:none}}
.on .dr{stroke-dasharray:1;stroke-dashoffset:1;animation:strk .6s ease forwards;animation-delay:var(--d,0s)}
.thru{animation:thru 2.6s ease-in infinite;animation-delay:var(--d)}
@keyframes thru{0%{transform:translateY(0);opacity:0}10%{opacity:1}100%{transform:translateY(900px);opacity:0}}
.road{animation:road .5s linear infinite}
@keyframes road{to{stroke-dashoffset:-120}}
.drift{animation:drift 5s ease-in-out infinite}
@keyframes drift{0%,100%{transform:none}25%{transform:translateY(-95px)}50%{transform:none}75%{transform:translateY(85px)}}
.cdn{opacity:0;animation:cdn 5s ease-in-out infinite}
@keyframes cdn{0%,12%{opacity:0}20%,32%{opacity:1}40%,100%{opacity:0}}
.cup{opacity:0;animation:cup 5s ease-in-out infinite}
@keyframes cup{0%,62%{opacity:0}70%,82%{opacity:1}90%,100%{opacity:0}}
.wipe{position:absolute;left:0;top:0;bottom:0;width:100%;background:var(--mid);transform-origin:right;animation:wipe .7s cubic-bezier(.7,0,.3,1) .1s both}
@keyframes wipe{from{transform:scaleX(1)}to{transform:scaleX(0)}}
.on .fillup{transform-box:fill-box;transform-origin:bottom;animation:fillup 3s ease-out both}
@keyframes fillup{from{transform:scaleY(0)}to{transform:scaleY(1)}}
"""

INK = 'var(--ink)'
def fig(x, y, col=INK, armor=None, sword=None, s=1, arms=True, cls='', st=''):
    """Boneco de palito com os pés em (x, y)."""
    a = (f'<line x1="0" y1="-112" x2="-34" y2="-76"/><line x1="0" y1="-112" x2="34" y2="-76"/>' if arms else '')
    ar = f'<rect x="-17" y="-128" width="34" height="58" rx="7" fill="{armor}" stroke="none"/>' if armor else ''
    sw = f'<line x1="34" y1="-76" x2="70" y2="-170" stroke="{sword}" stroke-width="6"/>' if sword else ''
    return (f'<g class="fig {cls}" style="stroke:{col};{st}" transform="translate({x} {y}) scale({s})">'
            f'<circle class="hd" cx="0" cy="-152" r="22"/><line x1="0" y1="-130" x2="0" y2="-60"/>{a}'
            f'<line x1="0" y1="-60" x2="-24" y2="0"/><line x1="0" y1="-60" x2="24" y2="0"/>{ar}{sw}</g>')
def tx(x, y, t, fs=44, col=INK, cls='lbl', anchor='middle', extra=''):
    return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" style="fill:{col}" {extra}>{t}</text>'
def scene(kick, svg, more=''):
    return dark(f'<div class="kick2">{kick}</div>' if kick else '', '<svg class="dg" viewBox="0 0 1920 1080">' + svg + '</svg>', more)
BLU, AMB, RED, GRN, GRY = 'var(--ac)', 'var(--mid)', 'var(--no)', 'var(--yes)', '#55555c'

S = []
# 1 abertura (foto)
S.append(slide(ph('library'), '<div class="kick">a habilidade que sobra na era da IA</div>', ttl('aprender a aprender')))
# 2 idade média (foto, respiro)
S.append(slide(ph('armor', 1) + ph('knights', 2, 1), '<div class="kick">imagina que você é general</div>', ttl('idade média')))

# 3 guerra com bonecos
G = 820
mine = [220, 340, 460, 580, 700]
enemy = [1240, 1360, 1480, 1600, 1720]
v = f'<line x1="80" y1="{G}" x2="1840" y2="{G}" stroke="#333" stroke-width="4"/>'
v += '<g data-step="1" data-out="3"><g class="mL">' + ''.join(fig(x, G, armor=BLU) for x in mine) + '</g></g>'
v += '<g data-step="1" data-out="3">' + tx(460, 900, 'seu exército') + '</g>'
v += '<g data-step="2"><g class="mR">' + ''.join(fig(x, G, col='#ff8a7a', armor=AMB, sword='#ddd', s=1.15) for x in enemy) + '</g></g>'
v += '<g data-step="2">' + tx(1480, 900, 'o vizinho: armadura melhor', col=AMB) + '</g>'
v += '<g data-step="3" data-out="4">' + ''.join(f'<g transform="rotate(-90 {x} {G-6})">' + fig(x, G - 6, col=GRY, armor='#333', s=.62) + '</g>' for x in mine)
v += tx(460, 620, 'derrota certa', 64, RED, 'cap2') + '</g>'
v += '<g data-step="4">' + ''.join(fig(x, G, armor=BLU) for x in mine) + '</g>'
# ferreiro
bx, ax = 905, 1010
v += f'<g data-step="4">' + fig(bx, G, arms=False)
v += f'<line x1="{bx}" y1="{G-112}" x2="{bx-34}" y2="{G-76}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
v += f'<path d="M{ax-50} {G-38} H{ax+55} L{ax+38} {G-22} H{ax+18} V{G} H{ax-18} V{G-22} H{ax-35} Z" fill="#8a8a90"/>'
v += f'<g class="ham" style="transform-origin:{bx}px {G-112}px"><line x1="{bx}" y1="{G-112}" x2="{ax}" y2="{G-60}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><rect x="{ax-14}" y="{G-80}" width="30" height="40" rx="4" fill="{INK}"/></g>'
for i, (sx, sy) in enumerate([(60, -70), (-50, -80), (90, -30), (20, -110), (-80, -40), (110, -90)]):
    v += f'<circle class="spk" cx="{ax}" cy="{G-40}" r="5" fill="{AMB}" style="--sx:{sx}px;--sy:{sy}px;--d:{i*.1:.1f}s"/>'
v += tx(bx + 50, 900, 'o ferreiro') + '</g>'
# armas e armaduras novas voando da bigorna
v += '<g data-step="5">'
for i, x in enumerate(mine):
    v += (f'<g class="fly" style="--fx:{ax-x}px;--fy:40px;--d:{i*.12:.2f}s"><rect x="{x-19}" y="{G-130}" width="38" height="62" rx="7" fill="{AMB}"/>'
          f'<line x1="{x+34}" y1="{G-76}" x2="{x+72}" y2="{G-176}" stroke="#eee" stroke-width="7" stroke-linecap="round"/></g>')
v += tx(460, 590, 'armas novas, armaduras novas', 48, AMB) + '</g>'
v += '<g data-step="6">' + tx(960, 330, 'ferreiro que só sabe fazer o mesmo: condenado', 64) + '</g>'
S.append(scene('o general e o ferreiro', v))

# 4 um time inteiro vira uma assinatura
pos = [(200 + c * 130, 380 + r * 190) for r in range(3) for c in range(4)]
cols = [INK] * 10 + [AMB, BLU]
LX, LY = 1290, 470
v = '<g data-step="1" data-out="2">' + ''.join(fig(x, y, col=c, s=.62) for (x, y), c in zip(pos, cols))
v += tx(395, 860, '10 devs + <tspan style="fill:var(--mid)">produto</tspan> + <tspan style="fill:var(--ac)">design</tspan>') + '</g>'
v += '<g data-step="2">' + ''.join(f'<g class="suck" style="--dx:{LX-x}px;--dy:{LY-y+60}px;--d:{i*.04:.2f}s">' + fig(x, y, col=c, s=.62) + '</g>' for i, ((x, y), c) in enumerate(zip(pos, cols)))
v += f'<g class="late" style="--d:.8s"><rect x="{LX-200}" y="{LY-150}" width="400" height="250" rx="16" fill="#1d1d21" stroke="{INK}" stroke-width="6"/>'
v += f'<path d="M{LX-250} {LY+110} H{LX+250} L{LX+215} {LY+150} H{LX-215} Z" fill="{INK}"/>'
v += tx(LX, LY - 40, 'Claude · GPT · Gemini', 40, INK, 'cap2') + tx(LX, LY + 40, '1 assinatura', 52, AMB) + '</g></g>'
# horas de edição
v += f'<g data-step="3"><rect x="840" y="760" width="300" height="150" rx="14" fill="none" stroke="{INK}" stroke-width="5"/>'
v += ''.join(f'<rect x="{856+i*48}" y="772" width="28" height="18" fill="{INK}"/><rect x="{856+i*48}" y="882" width="28" height="18" fill="{INK}"/>' for i in range(6))
v += f'<circle cx="990" cy="836" r="32" fill="none" stroke="{AMB}" stroke-width="5"/><line class="spin" x1="990" y1="836" x2="990" y2="810" stroke="{AMB}" stroke-width="5" style="transform-origin:990px 836px"/>'
v += tx(990, 970, 'horas de edição de vídeo', 40) + '</g>'
# canal dark
v += f'<g data-step="4"><rect x="1360" y="760" width="300" height="150" rx="30" fill="{RED}"/><path d="M1490 800 L1545 835 L1490 870 Z" fill="#fff"/>'
v += f'<circle cx="1730" cy="800" r="30" fill="#0c0c0e" stroke="{INK}" stroke-width="5" stroke-dasharray="8 8"/><line x1="1730" y1="830" x2="1730" y2="890" stroke="{INK}" stroke-width="5"/>'
v += tx(1560, 970, 'um canal dark, sozinho', 40) + '</g>'
S.append(scene('um time inteiro', v))

# 5 tudo muda mais rápido (esteira)
labels = ['ferramenta', 'técnica', 'profissão', 'sistema', 'processo', 'cargo']
def track(dur, step=None, out=None):
    a = (f' data-step="{step}"' if step else '') + (f' data-out="{out}"' if out else '')
    g = f'<g{a}><g class="belt" style="animation-duration:{dur}s">'
    for k in range(12):
        x = 40 + k * 320
        c = [BLU, AMB, INK][k % 3]
        g += f'<rect x="{x}" y="470" width="270" height="110" rx="16" fill="none" stroke="{c}" stroke-width="5"/>' + tx(x + 135, 538, labels[k % 6], 40, c, 'cap2')
    return g + '</g></g>'
v = '<rect x="0" y="440" width="1920" height="170" fill="#141417"/>' + track(16, out=1) + track(6, 1, 2) + track(2.2, 2)
v += '<g data-out="1">' + tx(160, 330, 'antes', 80, INK, 'cap2', 'start') + '</g>'
v += '<g data-step="1" data-out="2">' + tx(160, 330, 'há alguns anos', 80, AMB, 'cap2', 'start') + '</g>'
v += '<g data-step="2">' + tx(160, 330, 'agora', 80, RED, 'cap2', 'start') + '</g>'
v += '<g data-step="3">' + tx(960, 800, 'agentes fazendo o que só times faziam', 60) + '</g>'
S.append(scene('tudo muda mais rápido', v))

# 6 incerteza radical: três painéis vivos
v = ''
v += '<g data-step="1">' + tx(380, 300, 'sistemas?', 80, INK, 'cap2')
for i in range(3):
    x, y = 220 + i * 40, 400 + i * 50
    v += f'<g class="flick" style="--d:{i*.8:.1f}s"><rect x="{x}" y="{y}" width="260" height="200" rx="12" fill="#1d1d21" stroke="{INK}" stroke-width="4"/><rect x="{x}" y="{y}" width="260" height="34" rx="12" fill="{GRY}"/></g>'
v += tx(430, 640, '?', 120, AMB, 'cap2') + '</g>'
v += '<g data-step="2">' + tx(960, 300, 'pessoas?', 80, INK, 'cap2')
for r in range(3):
    for c in range(4):
        k = r * 4 + c
        v += f'<g class="blink" style="--t:{1.2+(k*7%5)*.35:.2f}s;--d:{(k*3%7)*.2:.1f}s">' + fig(840 + c * 80, 470 + r * 150, s=.5) + '</g>'
v += '</g>'
v += '<g data-step="3">' + tx(1540, 300, 'que nível de produto?', 64, INK, 'cap2')
v += f'<rect x="1240" y="600" width="600" height="24" rx="12" fill="#2a2a2e"/>' + ''.join(f'<line x1="{1240+i*100}" y1="640" x2="{1240+i*100}" y2="660" stroke="{GRY}" stroke-width="4"/>' for i in range(7))
v += f'<g class="swing" style="transform-box:fill-box"><path d="M1540 590 L1515 545 L1565 545 Z" fill="{AMB}"/></g>'
v += tx(1240, 720, '−', 60, GRY) + tx(1840, 720, '+', 60, GRY) + '</g>'
S.append(scene('incerteza radical', v))

# 7 a fronteira, com tarefas atravessando
chips = [('código', 1), ('edição de vídeo', 2), ('canal de YouTube', 3)]
ch = ''
for i, (t, n) in enumerate(chips):
    w = len(t) * 22 + 66
    ch += f'<div class="cx" data-mv="{n}" style="top:{440+i*92}px;--dx:{1740-180-w}px">{t}</div>'
S.append(dark('<div class="kick2">a fronteira</div>',
    '<div class="front" style="top:220px;height:150px"><div class="auto" data-ws="22,38,54,70" style="width:22%"></div></div>',
    '<div class="flab" style="left:170px;top:372px">humano</div><div class="flab" style="right:170px;top:372px">automatizável</div>', ch,
    '<div class="ln" data-step="4" style="position:absolute;left:160px;top:760px"><span>ninguém sabe qual arma vai importar</span></div>',
    '<div class="big2" data-step="5" style="top:870px;font-size:130px;color:var(--mid)">aprender a aprender rápido</div>'))

# 8 desconforto (foto)
S.append(slide(ph('climb'), ttl('desconforto'), stack(('não é técnica: é disposição', 1), ('não se acomodar', 2))))

# 9 zona de conforto
v = f'<circle cx="560" cy="560" r="300" fill="rgba(127,178,255,.06)" stroke="{BLU}" stroke-width="4" stroke-dasharray="14 12"/>' + tx(560, 330, 'conforto', 52, BLU)
v += '<g data-out="2">' + fig(560, 760, s=.95) + '</g>'
v += '<g data-step="1" data-out="2">'
for i, sx in enumerate([-260, 240, -200, 280]):
    v += f'<rect class="bnc" x="530" y="200" width="60" height="60" rx="8" fill="{AMB}" style="--sx:{sx}px;--d:{i*.6:.1f}s"/>'
v += tx(560, 960, '100% confortável: não gruda', 52, RED) + '</g>'
v += tx(1400, 330, 'desconforto', 52, AMB)
v += '<g data-step="2"><g class="fly" style="--fx:-840px;--fy:0px">' + fig(1400, 760, s=.95) + '</g>'
for i in range(5):
    v += f'<rect class="drop" x="1500" y="{700-i*66}" width="60" height="60" rx="8" fill="{AMB}" style="--d:{.8+i*.35:.2f}s"/>'
v += f'<line x1="1380" y1="575" x2="1366" y2="555" stroke="{INK}" stroke-width="4"/><line x1="1420" y1="575" x2="1434" y2="555" stroke="{INK}" stroke-width="4"/>'
v += tx(1450, 960, 'gruda e vira habilidade', 52, GRN) + '</g>'
S.append(scene('', v))

# 10 você não é o que você faz (foto)
S.append(slide(ph('hands'), ttl('você não é o que você faz'), stack(('sua profissão não te define', 1))))

# 11 o crachá cai, sobra resolver problemas
YX, YY = 700, 860
v = fig(YX, YY, s=1.6)
cy = YY - int(1.6 * 120)
badge = f'<rect x="{YX-95}" y="{cy-10}" width="190" height="64" rx="10" fill="{AMB}"/>'
names = ['dev', 'marketing', 'conteúdo', 'vendas']
cyc = ''.join(f'<text class="cyc4 cap2" x="{YX}" y="{cy+36}" text-anchor="middle" font-size="40" style="fill:#0c0c0e;--d:{i*.8:.1f}s">{n}</text>' for i, n in enumerate(names))
v += f'<g data-out="1">{badge}{cyc}</g>'
v += f'<g data-step="1"><g class="fall">{badge}' + tx(YX, cy + 36, 'crachá', 40, '#0c0c0e', 'cap2') + '</g></g>'
v += '<g data-step="2">' + tx(YX, YY - 330, 'resolve problemas', 70, AMB, 'cap2') + '</g>'
v += '<g data-step="3">' + fig(1450, YY, col='#cfcfcf', s=1.3)
v += f'<path class="dr" pathLength="1" d="M{YX+150} {YY-170} L1330 {YY-170}" stroke="{INK}" stroke-width="6" fill="none"/><path d="M1330 {YY-190} L1360 {YY-170} L1330 {YY-150} Z" fill="{INK}"/>'
v += tx(1450, YY + 70, 'quem te contrata', 44) + '</g>'
cloud = f'<g data-step="3" data-out="4"><ellipse cx="1450" cy="{YY-390}" rx="150" ry="70" fill="{RED}"/>' + tx(1450, YY - 375, 'problema', 46, '#fff', 'cap2') + '</g>'
v += cloud + f'<g data-step="4"><circle cx="1450" cy="{YY-390}" r="70" fill="{GRN}"/><path d="M1415 {YY-392} L1442 {YY-365} L1490 {YY-418}" stroke="#0c0c0e" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
S.append(scene('', v))

# 12 o problema fica, a forma muda
rows = [('software', 'código à mão', 'código com IA', 'software que resolve'),
        ('marketing', 'jeito antigo', 'com IA', 'conhecer e comprar'),
        ('conteúdo', 'jeito antigo', 'com IA', 'alcançar e ensinar'),
        ('vendas', 'jeito antigo', 'com IA', 'vender, gerar receita')]
v = tx(620, 170, 'a forma muda', 50, AMB) + tx(1500, 170, 'o problema fica', 50, GRN)
for i, (a, o, n, p) in enumerate(rows, 1):
    y = 120 + i * 190
    v += f'<g data-step="{i}">' + tx(140, y + 16, a, 64, INK, 'cap2', 'start')
    v += f'<g class="old"><rect x="480" y="{y-45}" width="300" height="90" rx="14" fill="#1d1d21" stroke="{GRY}" stroke-width="4"/>' + tx(630, y + 13, o, 36, '#aaa', 'cap2') + '</g>'
    v += f'<line class="strk" pathLength="1" x1="490" y1="{y}" x2="770" y2="{y}" stroke="{RED}" stroke-width="6"/>'
    v += f'<g class="nw"><rect x="480" y="{y-45}" width="300" height="90" rx="14" fill="{BLU}"/>' + tx(630, y + 13, n, 36, '#0c0c0e', 'cap2') + '</g>'
    v += f'<line x1="800" y1="{y}" x2="1150" y2="{y}" stroke="{GRY}" stroke-width="4" stroke-dasharray="10 10"/>'
    v += f'<circle cx="1210" cy="{y}" r="50" fill="none" stroke="{GRN}" stroke-width="6"/><circle cx="1210" cy="{y}" r="24" fill="{GRN}"/>'
    v += tx(1290, y + 14, p, 42, INK, 'lbl', 'start') + '</g>'
S.append(scene('', v))

# 13 parte 2 (transição)
S.append(dark('<div style="position:absolute;left:160px;top:330px;overflow:hidden;padding:0 10px">'
    '<div class="big2" style="position:static;font-size:260px">parte 2</div><div class="wipe"></div></div>'
    '<div class="ln" style="position:absolute;left:170px;top:640px;font-size:90px"><span>aprender, de fato</span></div>'))

# 14-16 definição, mapa mental, as duas coisas (do v1)
# 9 definição
d = '“Uma mudança de longo prazo no comportamento ou nas associações mentais, como resultado da experiência.”'
S.append(dark('<div class="kick2">o que é aprender</div>',
    '<div class="def" data-step="1">' + ''.join(f'<span class="ch" style="--i:{i}">{html.escape(c)}</span>' for i, c in enumerate(d)) + '</div>',
    '<div class="src" data-step="1">Jeanne Ellis Ormrod · Encyclopedia of the Sciences of Learning (Springer, 2012)</div>'))
S.append(dark('<div class="kick2">um mapa mental</div>', '<canvas id="mm" width="1920" height="1080" style="position:absolute;inset:0"></canvas>'
    + ''.join(f'<i data-step="{k}" hidden></i>' for k in range(1, 5)) + '<script>' + open(os.path.join(HERE_MIXED, 'mm.js')).read() + '</script>'))
# 11 as duas coisas
S.append(dark('<div class="two"><div data-step="1"><em>não terceirize</em><b>o pensa&shy;mento</b></div>'
    '<div data-step="2"><em>terceirize</em><b class="mid" style="color:var(--ac)">a execução</b></div></div>'))

# 17 a pirâmide (que não é bem assim)
v = ''
bands = [('ler', '10%'), ('ouvir', '20%'), ('ver', '30%'), ('…', ''), ('explicar', '90%')]
for k, (t, p) in enumerate(bands):
    y0, y1 = 220 + k * 140, 220 + (k + 1) * 140
    w0, w1 = 120 + k * 150, 120 + (k + 1) * 150
    v += (f'<g data-step="{k+1}"><path d="M{960-w0} {y0} H{960+w0} L{960+w1} {y1-10} H{960-w1} Z" fill="{[GRY,GRY,GRY,"#333",AMB][k]}"/>'
          + tx(960, y0 + 82, (t + '  ' + p).strip(), 48, '#0c0c0e' if k == 4 else INK, 'cap2') + '</g>')
v += f'<g data-step="6"><line x1="560" y1="230" x2="1360" y2="910" stroke="{RED}" stroke-width="14" stroke-linecap="round"/><line x1="1360" y1="230" x2="560" y2="910" stroke="{RED}" stroke-width="14" stroke-linecap="round"/>'
v += tx(960, 1010, 'não é bem assim', 64, RED, 'cap2') + '</g>'
S.append(scene('a pirâmide de Glasser', v))

# 18 a escada do pensamento
stairs = [('decorar um telefone', 'baixo'), ('seguir o manual da torneira', ''), ('analisar um livro a fundo', ''),
          ('juntar dois livros', ''), ('referências e analogias', 'alto')]
v = ''
for k, (t, lv) in enumerate(stairs):
    x, y = 180 + k * 330, 900 - k * 140
    v += f'<g data-step="{k+1}"><rect x="{x}" y="{y}" width="330" height="{1080-y}" fill="{"#1d1d21" if k < 4 else "#2a2410"}" stroke="{GRY if k < 4 else AMB}" stroke-width="4"/>'
    v += tx(x + 165, y + 70, t, 30, INK if k < 4 else AMB, 'lbl') + '</g>'
    v += f'<g data-step="{k+1}"' + (f' data-out="{k+2}"' if k < 4 else '') + '>' + fig(x + 165, y, s=.8) + '</g>'
v += '<g data-step="1">' + tx(345, 1060, 'pensamento de baixo nível', 28, GRY) + '</g>'
v += '<g data-step="5">' + tx(1440, 400, 'pensamento de alto nível', 48, AMB, 'lbl', 'end') + '</g>'
S.append(scene('baixo nível → alto nível', v))

# 19 você pensa (foto, respiro)
S.append(slide(ph('think'), ttl('quem pensa é você'), stack(('a IA te ajuda a pensar', 1))))

# 20 quatro jeitos de usar a IA sem terceirizar o pensamento
v = ''
cards = [(140, 200, 'monte hipóteses', 'a IA procura os furos'), (1000, 200, 'peça definições', 'você mesmo analisa'),
         (140, 620, 'explique com suas palavras', 'a IA diz o que falta'), (1000, 620, 'maneje a carga', 'você escolhe o próximo passo')]
for k, (x, y, t, sub) in enumerate(cards, 1):
    v += f'<g data-step="{k}"><rect x="{x}" y="{y}" width="780" height="360" rx="22" fill="#141417" stroke="#333" stroke-width="3"/>'
    v += tx(x + 40, y + 70, t, 50, INK, 'cap2', 'start') + tx(x + 40, y + 125, sub, 40, '#aaa', 'lbl', 'start')
    bx, by = x + 40, y + 170
    if k == 1:
        v += f'<rect x="{bx}" y="{by}" width="700" height="140" rx="14" fill="{BLU}"/>' + tx(bx + 30, by + 85, 'minha hipótese', 44, '#0c0c0e', 'cap2', 'start')
        v += ''.join(f'<circle class="drop" cx="{bx+430+i*80}" cy="{by+70}" r="22" fill="#0c0c0e" stroke="{RED}" stroke-width="5" style="--d:{.5+i*.35:.2f}s"/>' for i in range(3))
    if k == 2:
        v += f'<rect x="{bx}" y="{by}" width="700" height="140" rx="14" fill="#1d1d21" stroke="{GRY}" stroke-width="3"/>' + tx(bx + 30, by + 85, '“definição: …”', 44, '#aaa', 'lbl', 'start')
        v += f'<g class="fly" style="--fx:200px;--fy:0px;--d:.4s"><circle cx="{bx+540}" cy="{by+60}" r="42" fill="none" stroke="{AMB}" stroke-width="8"/><line x1="{bx+570}" y1="{by+90}" x2="{bx+620}" y2="{by+135}" stroke="{AMB}" stroke-width="10" stroke-linecap="round"/></g>'
    if k == 3:
        for i, (it, ok) in enumerate([('conceito', 1), ('exemplo', 1), ('o porquê', 0)]):
            yy = by + 20 + i * 48
            col = GRN if ok else RED
            v += f'<g class="late" style="--d:{.3+i*.4:.1f}s"><rect x="{bx}" y="{yy}" width="32" height="32" rx="6" fill="none" stroke="{col}" stroke-width="4"/>'
            v += (f'<path d="M{bx+6} {yy+16} L{bx+14} {yy+25} L{bx+27} {yy+7}" stroke="{col}" stroke-width="5" fill="none"/>' if ok else tx(bx + 16, yy + 27, '?', 32, col, 'cap2'))
            v += tx(bx + 50, yy + 27, it, 36, INK if ok else RED, 'lbl', 'start') + '</g>'
    if k == 4:
        for i in range(8):
            hl = i == 2
            v += f'<rect class="late" x="{bx+i*88}" y="{by+40}" width="74" height="74" rx="12" fill="{AMB if hl else "#2a2a2e"}" style="--d:{.2+i*.08:.2f}s"/>'
S.append(scene('sem terceirizar o pensamento', v))

# 21 o exemplo da criptografia
topics = ['simétrica', 'assimétrica', 'hash', 'RSA', 'AES', 'TLS', 'assinatura', 'chaves']
v = f'<rect x="140" y="230" width="900" height="100" rx="50" fill="{BLU}"/>' + tx(590, 295, '“o que é criptografia? como começo?”', 40, '#0c0c0e', 'lbl')
v += '<g data-step="1">' + tx(140, 410, 'a IA responde 8 temas', 44, '#aaa', 'lbl', 'start')
for i, t in enumerate(topics):
    x, y = 140 + (i % 4) * 420, 450 + (i // 4) * 130
    v += f'<g class="late" style="--d:{.1+i*.12:.2f}s"><rect x="{x}" y="{y}" width="380" height="100" rx="16" fill="#1d1d21" stroke="{GRY}" stroke-width="3"/>' + tx(x + 190, y + 64, t, 42, INK, 'cap2') + '</g>'
v += '</g>'
v += '<g data-step="2">'
for i, t in enumerate(topics):
    x, y = 140 + (i % 4) * 420, 450 + (i // 4) * 130
    if t == 'RSA':
        v += f'<rect x="{x-6}" y="{y-6}" width="392" height="112" rx="20" fill="none" stroke="{AMB}" stroke-width="8"/>'
    else:
        v += f'<rect x="{x-2}" y="{y-2}" width="384" height="104" rx="16" fill="#0c0c0e" opacity=".8"/>'
v += f'<rect x="980" y="760" width="800" height="100" rx="50" fill="{BLU}"/>' + tx(1380, 825, '“só o RSA, por hoje”', 44, '#0c0c0e', 'lbl') + '</g>'
v += '<g data-step="3">' + tx(960, 960, 'pouco a pouco. quem guia é você.', 60, AMB) + '</g>'
S.append(scene('manejar a carga', v))

# 22 o balde furado
def bucket(x, holes):
    b = f'<path d="M{x-150} 420 L{x-110} 820 H{x+110} L{x+150} 420" fill="none" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
    if holes:
        b += ''.join(f'<circle cx="{x+dx}" cy="{yy}" r="9" fill="{RED}"/>' for dx, yy in [(-60, 815), (0, 818), (60, 815), (-125, 700)])
    return b
v = ''
v += '<g data-step="1">' + bucket(560, True) + tx(560, 300, 'memorização mecânica', 52, INK, 'cap2')
for i in range(4):
    v += f'<circle class="thru" cx="{540+i*14}" cy="440" r="14" fill="{BLU}" style="--d:{i*.6:.1f}s"/>'
v += f'<rect x="440" y="790" width="240" height="22" fill="{BLU}" opacity=".5"/>' + tx(560, 960, 'enche e vaza', 52, RED) + '</g>'
v += '<g data-step="2">' + bucket(1360, False) + tx(1360, 300, 'pensa, organiza, conecta', 52, INK, 'cap2')
v += f'<clipPath id="bk"><path d="M1214 424 L1252 816 H1468 L1506 424 Z"/></clipPath><g clip-path="url(#bk)"><rect class="fillup" x="1200" y="420" width="320" height="400" fill="{BLU}"/></g>'
v += tx(1360, 960, 'fica', 52, GRN) + '</g>'
v += f'<g data-step="3"><path class="dr" pathLength="1" d="M1530 620 C 1680 620, 1700 520, 1760 480" stroke="{AMB}" stroke-width="6" fill="none"/>' + tx(1760, 440, 'vira habilidade', 48, AMB) + '</g>'
S.append(scene('', v))

# 23 Feynman (foto)
S.append(slide(ph('feynman', 1), ttl('técnica de Feynman'), stack(('explique para uma criança de 5 anos', 1))))

# 24 o teste de Feynman
v = fig(260, 880, s=1.3) + fig(1000, 900, col=AMB, s=.6)
v += f'<path d="M380 260 H1080 Q1110 260 1110 290 V500 Q1110 530 1080 530 H460 L360 640 L410 530 H380 Q350 530 350 500 V290 Q350 260 380 260 Z" fill="#1d1d21" stroke="{INK}" stroke-width="5"/>'
v += '<g data-step="1" data-out="3">' + tx(730, 380, 'heurística · paradigma', 50, '#aaa', 'cap2') + tx(730, 450, 'ortogonal · sinergia', 50, '#aaa', 'cap2') + '</g>'
v += '<g data-step="3"><g class="late" style="--d:0s">' + tx(730, 395, 'do jeito mais simples', 58, GRN) + tx(730, 465, 'sem jargão', 46, INK) + '</g></g>'
v += '<g data-step="3">' + tx(1000, 960, 'criança de 5 anos', 36, AMB) + '</g>'
v += '<g data-step="2">'
for i in range(6):
    x = 1180 + i * 105
    v += (f'<rect x="{x}" y="700" width="90" height="70" rx="8" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="10 8"/>' if i == 3
          else f'<rect x="{x}" y="700" width="90" height="70" rx="8" fill="{BLU}"/>')
v += tx(1180 + 3 * 105 + 45, 830, 'lacuna', 50, RED) + '</g>'
v += f'<g data-step="4"><rect class="drop" x="{1180+3*105}" y="700" width="90" height="70" rx="8" fill="{GRN}" style="--d:.6s"/>'
v += tx(1500, 600, 'explicou simples: ficou', 50, GRN) + '</g>'
S.append(scene('o teste', v))

# 22 terceirize a execução (foto)
S.append(slide(ph('steer'), ttl('terceirize a execução'), stack(('você analisa e guia', 1))))

# 23 o volante: a IA dirige, você corrige
v = '<rect x="0" y="360" width="1920" height="360" fill="#1d1d21"/>'
v += f'<line x1="0" y1="370" x2="1920" y2="370" stroke="{INK}" stroke-width="5"/><line x1="0" y1="710" x2="1920" y2="710" stroke="{INK}" stroke-width="5"/>'
v += f'<line class="road" x1="0" y1="540" x2="1920" y2="540" stroke="{AMB}" stroke-width="6" stroke-dasharray="60 60"/>'
car = (f'<rect x="830" y="495" width="240" height="90" rx="22" fill="{BLU}"/><rect x="990" y="508" width="50" height="64" rx="8" fill="#0c0c0e" opacity=".5"/>'
       + tx(915, 555, 'IA', 46, '#0c0c0e', 'cap2'))
arrows = (f'<g class="cdn"><path d="M1130 470 V560 M1105 535 L1130 565 L1155 535" stroke="{GRN}" stroke-width="8" fill="none" stroke-linecap="round"/></g>'
          f'<g class="cup"><path d="M1130 610 V520 M1105 545 L1130 515 L1155 545" stroke="{GRN}" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
v += f'<g class="drift">{car}<g data-step="2">{arrows}</g></g>'
v += '<g data-step="1">' + tx(960, 820, 'a IA executa', 56, BLU) + '</g>'
v += '<g data-step="2">' + tx(960, 900, 'você esterça para manter a linha', 56, GRN) + '</g>'
v += '<g data-step="3">' + tx(960, 270, 'automações · planilhas · vídeos · código', 54, INK, 'cap2') + '</g>'
v += '<g data-step="4">' + tx(960, 1000, 'e espera muito dela', 48, AMB) + '</g>'
S.append(scene('', v))

# 24 o loop (do v1)
# 16 o loop (etapas ilustrativas)
st = ['briefing', 'roteiro', 'vídeo', 'anúncios']
xs = [640, 900, 1160, 1420]
lp = '<svg class="dg" viewBox="0 0 1920 1080">'
lp += node(260, 500, 'input', 'new', 1, w=240) + node(1720, 500, 'campanha', 'hl', 1, w=270)
lp += f'<text data-step="1" x="260" y="590" text-anchor="middle" font-size="32" style="fill:#aaa;font-style:italic;font-family:ISerif">“campanha com o vídeo X”</text>'
for i, (x, s) in enumerate(zip(xs, st)):
    lp += node(x, 500, s, step=1, w=220, fs=36)
    lp += f'<g data-step="1" data-out="4"><circle cx="{x}" cy="640" r="26" fill="none" stroke="var(--ink)" stroke-width="4"/><text x="{x}" y="700" text-anchor="middle" font-size="30">você</text></g>'
    lp += node(x, 500, 'IA', 'ai', 2 if i in (1, 2) else 3, w=220, fs=40)
lp += link(380, 500, 520, 500, 1) + link(1540, 500, 1585, 500, 1)
lp += '<path class="lnk draw ac" pathLength="1" data-step="4" d="M260 380 C 700 200, 1280 200, 1720 380"/>'
lp += '<text data-step="4" x="990" y="195" text-anchor="middle" font-size="46" style="fill:var(--ac);font-style:italic;font-family:ISerif">de ponta a ponta</text>'
lp += '<text data-step="5" x="960" y="860" text-anchor="middle" font-size="56" style="font-style:italic;font-family:ISerif">você analisa como ela pensou</text>'
lp += '</svg>'
S.append(dark('<div class="kick2">o loop</div>', lp))

# 25 fecho (foto)
S.append(slide(ph('campfire'), ttl('aprenda rápido'), stack(('pense você', 1), ('a IA executa', 2))))
# 26 créditos
cred = json.load(open(IMG + '/cred.json'))
S.append('<section class="slide"><div class="credit"><div style="font-size:56px;font-weight:800">Créditos</div><div>Fotos do Unsplash: '
         + ', '.join(sorted({html.escape(c[1]) for k, c in cred.items() if k != 'feynman'})) + '.</div>'
         '<div>Definição: J. E. Ormrod, Encyclopedia of the Sciences of Learning, Springer, 2012.</div>'
         '<div>Richard Feynman (1959): Wikimedia Commons, domínio público.</div></div></section>')

js = """<script>addEventListener('step',e=>{const {s,st}=e.detail;
s.querySelectorAll('[data-ws]').forEach(el=>{const w=el.dataset.ws.split(',');el.style.width=w[Math.min(st,w.length-1)]+'%'});
s.querySelectorAll('[data-mv]').forEach(el=>el.classList.toggle('mvd',st>=+el.dataset.mv));})</script>"""
open(OUT, 'w').write(f'<style>{css}</style>\n' + '\n'.join(S) + js)
