"""Exemplo completo do estilo "foto": o vídeo "Tecnologias das quais eu sou ateu".
Copie para o scratchpad, troque os slides e rode:
  python3 -I build_example.py <pasta-das-imagens> <slides.html>
A pasta tem <nome>.jpg para cada foto e cred.json ({nome: [url, autor, alt]}).
Depois monte com o template.html (ver SKILL.md)."""
import sys, json, base64, html, os

IMG, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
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

S = []
# 1 abertura: fotos se revezam sozinhas atrás do título
seq = ['watch', 'buds', 'echo', 'vrface', 'kindle2', 'keypad', 'vacuum2', 'airtag']
css += f".cyc{{opacity:0}}.cur .cyc{{animation:cyc {len(seq)*3}s linear infinite,kb1 {len(seq)*3}s linear infinite}}@keyframes cyc{{0%{{opacity:0}}4%{{opacity:1}}12.5%{{opacity:1}}17%{{opacity:0}}100%{{opacity:0}}}}\n"
cyc = ph(seq[0]) + ''.join(f'<div class="ph p-{k} cyc" style="animation-delay:{i*3}s"></div>' for i, k in enumerate(seq))
S.append(slide(cyc, '<div class="kick">tecnologias das quais eu sou</div>', ttl('ateu', font_size='420px', bottom='110px').replace('class="ttl"', 'class="ttl no"')))
# 2 regras
S.append('<section class="slide"><div class="grain"></div><div class="rules">'
         '<div class="rule" data-step="1">meu uso<em>e o meu gosto</em></div>'
         '<div class="rule" data-step="2">privacidade<span class="strike" style="--w:770px"></span><em>fica pra outro</em></div>'
         '<div class="rule" data-step="3">celular<span class="strike" style="--w:470px"></span><em>não tem como</em></div>'
         '<div class="rule" data-step="4" style="color:var(--mid)">discorda?<em style="opacity:1">comenta.</em></div></div></section>')
css += """.rules{position:absolute;left:160px;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;gap:30px}
.rule{font-weight:800;font-stretch:75%;font-size:120px;text-transform:uppercase;letter-spacing:-2px;line-height:1;position:relative;width:max-content}
.rule em{font:italic 400 56px ISerif;text-transform:none;letter-spacing:0;margin-left:30px;opacity:.75}
.strike{position:absolute;left:-10px;top:52%;height:12px;width:var(--w);background:var(--no);transform-origin:left;transform:scaleX(0);transition:transform .8s ease .5s}
.rule.on .strike{transform:scaleX(1)}
"""
# 3 smartwatch
def nt(s, c, ic, a, b, t, out=7):
    return f'<div class="nt" data-step="{s}" data-out="{out}"><i style="background:{c}">{ic}</i><div><b>{a}</b>{b}</div><small>{t}</small></div>'
S.append(slide(ph('watch') + ph('sleep', 2, 2, 3) + ph('watch2', 2, 3),
    '<svg class="bat" data-step="2" data-out="3" viewBox="0 0 220 100"><rect x="4" y="10" width="190" height="80" rx="16" fill="none" stroke="#f4f1ea" stroke-width="7"/><rect x="198" y="34" width="16" height="32" rx="5" fill="#f4f1ea"/><rect class="fill" x="16" y="22" width="166" height="56" rx="8"/></svg>',
    '<div class="notifs">' + nt(3, '#ffe600;color:#2d3277', 'ML', 'Mercado Livre', 'Oferta relâmpago pra você ⚡', 'agora') + nt(4, '#ea1d2c', 'if', 'iFood', 'Bateu a fome? Cupom de R$ 10', 'agora')
    + nt(5, '#ffe600;color:#2d3277', 'ML', 'Mercado Livre', 'Seu pacote está a caminho', '1 min') + nt(6, '#25d366', '✆', 'WhatsApp', 'Grupo da família: 47 mensagens', '2 min') + '</div>',
    ttl('smartwatch'),
    stack(('academia · sono · passos', 1), ('carregar… quando?', 2), ('e toda hora, uma notificação', 3), ('quase nunca é importante', 6), ('cardio e saúde: aí faz sentido', 7)),
    stamp('ateu', 'no', 8)))
# 4 casio
S.append(slide(ph('casio'), ttl('eu uso'), '<div class="lines">' + ln('um Casio normal', 1) + ln('sem notificação, sem carregador', 2) + '</div>', stamp('basta', 'yes', 3)))
# 5 fone sem fio
S.append(slide(ph('buds') + ph('bus', 2, 4, 5) + ph('anc', 1, 5),
    card('hl_rodgers', 2, 4, -4, right='420px', top='50px', width='900px'),
    card('hl_health', 3, 4, 3, right='90px', top='330px', width='760px'),
    chip('bem menos radiação que o celular', 3, 4, right='120px', top='270px'),
    '<div class="eq" data-step="5" data-out="6">' + ''.join(f'<span style="--i:{i}"></span>' for i in range(12)) + '</div>',
    ttl('fone sem fio'),
    stack(('Bluetooth do lado do cérebro?', 1), ('liberdade, e muito ônibus', 4), ('microfone + cancelamento de ruído', 5), ('silêncio = foco', 6)),
    stamp('queria ser ateu', 'mid', 7)))
# 6 alexa
S.append(slide(ph('echo') + ph('nursery', 2, 2, 3) + ph('echo', 1, 3),
    chips(['luz de cima: off', 'luz de banho: on', 'musiquinha de dormir', 'ruído branco'], 2, 3),
    card('hl_echo', 4, 5, 3, right='110px', top='70px', width='760px'),
    chip('2025: acabou a opção de não enviar gravações', 4, 5, right='90px', top='40px'),
    ttl('alexa'),
    stack(('música pras crianças', 1), ('tudo numa tacada só', 2), ('“Alexa?… ALEXA!”', 3), ('e ela fica ouvindo?', 4), ('não vale tanto a pena', 5)),
    stamp('um pouco ateu', 'mid', 6)))
# 7 aspirador
S.append(slide(ph('vacuum2') + ph('dog', 2, 2, 3) + ph('vacuum2', 1, 3),
    card('hl_romo', 4, 5, -3, right='110px', top='110px', width='900px'),
    chip('e ele mapeia a sua casa', 4, 5, right='140px', top='60px'),
    ttl('aspirador robô'),
    stack(('engasga no tapete', 1), ('o cachorro morre de medo', 2), ('pede disciplina todo dia', 3), ('e a privacidade…', 4), ('mas vale o que custa', 5)),
    stamp('a favor', 'yes', 6)))
# 8 fechadura
S.append(slide(ph('keypad') + ph('keypad', 1, 1, 2, 'glitch') + ph('dark_door', 2, 2, 3) + ph('key', 1, 3),
    ttl('fechadura digital'),
    stack(('e se hackearem?', 1), ('preso dentro de casa', 2), ('a chavezinha resolve', 3)),
    stamp('ateu', 'no', 4)))
# 9 rastreadores
S.append(slide(ph('airtag'),
    '<div class="radar" data-step="1" data-out="2">' + ''.join(f'<span style="--i:{i}"></span>' for i in range(3)) + '</div>',
    ttl('rastreadores'),
    stack(('o celular já é um rastreador', 1), ('chave perdida? nem tanto', 2), ('criança: aí talvez', 3)),
    stamp('ateu', 'no', 4)))
# 10 kindle
S.append(slide(ph('kindle2') + ph('shelf', 2, 5),
    '<div class="vs" data-step="2" data-out="4"><div class="card"><b>R$ 60</b><span>digital</span></div><div class="card"><b>R$ 60</b><span>físico, na estante</span></div></div>',
    chip('Platão inteiro: menos de R$ 10', 4, 5, right='120px', top='160px', font_size='60px'),
    ttl('kindle'),
    stack(('pagar e não ter', 1), ('mesmo preço?', 2), ('e se pararem de vender?', 3), ('mas o acesso…', 4), ('se eu puder: livro físico', 5)),
    stamp('ateu que não larga', 'mid', 6)))
# 11 óculos VR
S.append(slide(ph('vrface') + ph('cosmic', 2, 2, 3) + ph('matrix', 1, 3, 4) + ph('vrface', 2, 4, 5) + ph('cockpit', 1, 5),
    card('hl_vision', 4, 5, 3, right='110px', top='60px', width='760px'),
    ttl('óculos vr'),
    stack(('Ray-Ban Meta: até ok', 1), ('sair da realidade', 2), ('um passo pra Matrix?', 3), ('nem a Apple insistiu', 4), ('simulador: aí sim', 5)),
    stamp('ateuzão', 'no', 6)))
# 12 IA
S.append(slide(ph('servers') + ph('aiwave', 2, 2),
    chips(['privacidade', 'fim de empregos', 'terceirizar o pensar'], 1, 2),
    ttl('ia'),
    stack(('tem todos os problemas', 1), ('mas não tem volta', 2)),
    stamp('comprado', 'yes', 3)))
# 13 entrega
S.append(slide(ph('aisle') + ph('moto', 2, 2, 3) + ph('groceries', 1, 3, 4) + ph('boxes', 2, 4),
    chips(['iFood Mercado', 'Programe e Poupe', 'Mercado Livre', 'o açougue daqui'], 2, 3),
    ttl('entrega'),
    stack(('mercado? quase nunca', 1), ('tudo que dá, eu peço', 2), ('leite, bebida, fruta…', 3), ('tempo vale mais que promoção', 4)),
    stamp('muito comprado', 'yes', 5)))
# 14 tablet
S.append(slide(ph('pen') + ph('ipad', 2, 3),
    ttl('tablet'),
    stack(('escrita, mapa mental: faria sentido', 1), ('mas vivo no computador e no celular', 2), ('estudo perguntando pra IA', 3), ('ficou no meio do caminho', 4)),
    stamp('ateu', 'no', 5)))
# 15 placar
rows = [('no', 'ateu', [('watch', 'smartwatch'), ('keypad', 'fechadura'), ('airtag', 'rastreador'), ('vrface', 'óculos VR'), ('pen', 'tablet')]),
        ('mid', 'meio termo', [('buds', 'fone'), ('echo', 'Alexa'), ('kindle2', 'Kindle')]),
        ('yes', 'comprado', [('vacuum2', 'aspirador'), ('servers', 'IA'), ('moto', 'entrega')])]
b = ''.join(f'<div class="row" data-step="{i}"><div class="lab {c}">{lab}</div>' + ''.join(f'<div class="thumb p-{k}"><em>{t}</em></div>' for k, t in items) + '</div>' for i, (c, lab, items) in enumerate(rows, 1))
S.append('<section class="slide"><div class="grain"></div><div class="board">' + b + '<div class="ln" data-step="4" style="text-align:center;font-size:90px"><span>e o seu placar?</span></div></div></section>')
# 16 créditos
cred = json.load(open(IMG + '/cred.json'))
S.append('<section class="slide"><div class="credit"><div style="font-size:56px;font-weight:800">Créditos</div><div>Fotos do Unsplash: '
         + ', '.join(sorted({html.escape(c[1]) for c in cred.values()})) + '.</div>'
         '<div>Manchetes: The SportsRush (15/10/2024), Healthline (24/03/2019), TechCrunch (15/03/2025), Popular Science (21/02/2026), MacRumors (29/04/2026).</div></div></section>')
open(OUT, 'w').write(f'<style>{css}</style>\n' + '\n'.join(S))
