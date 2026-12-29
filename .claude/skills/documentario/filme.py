"""Motor do documentário: um roteiro.py vira deck HTML + narração (Piper pt-BR, local) + timeline exata.
  cd tools/voiceover && .venv/bin/python ../../.claude/skills/documentario/filme.py out/<slug>
O roteiro.py define TITULO, MIDIA (pasta em html/media/), TRILHA [(mp3, 'texto do divisor' ou 0)] e chama os helpers abaixo."""
import hashlib, html, json, math, os, re, sys, wave
import numpy as np, soundfile as sf
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(AQUI + '/../../..'); D = os.path.abspath(sys.argv[1])
_ex = open(ROOT + '/.claude/skills/video/doc/build_example.py').read()
CSS = _ex.split('CSS = """')[1].split('"""')[0]; JS = _ex.split('JS = """')[1].split('"""')[0].replace('\\\\d', '\\d')
E = html.escape
CSS = CSS.replace('</style>', '''
.doc .tl{position:absolute;left:0;top:0;width:860px;height:844px;overflow:hidden;border-radius:18px}
.doc .tl .shot img{border:0;border-radius:14px}
.doc .shot[data-out].off{opacity:0}
.doc .ptr{position:absolute;left:990px;width:610px;font:400 46px/1.3 var(--serif);color:#f4f4f0;border-left:3px solid #d97757;padding-left:34px}
.doc .ptr .car{display:inline-block;width:3px;height:40px;background:#fff;margin-left:4px;vertical-align:-6px;animation:twb 1s steps(1) infinite}
.doc .kb{position:absolute;inset:0;animation:drift 14s ease-out both}.doc .kb img{width:100%;height:100%;object-fit:cover}
.doc .frame video{object-fit:cover}.doc .frame .shot{left:0;top:0;width:1500px}.doc .frame .shot img{border:0;border-radius:0}
.doc .leg{position:absolute;left:0;right:0;bottom:0;padding:130px 60px 40px;background:linear-gradient(transparent,rgba(0,0,0,.8));font:400 74px/1.1 var(--serif);color:#fff}
.doc .leg.fala{font-size:46px;line-height:1.25}
.doc .leg small{display:block;font:400 30px var(--font);color:#d0d0ca;margin-top:12px}
@font-face{font-family:Inter;src:url(media/ia2026/logo/inter.ttf);font-weight:100 900}
.doc .gr{position:absolute;left:90px;top:118px;width:1500px;height:844px;background:#fff;border-radius:18px;color:#202124;overflow:hidden;font-family:Inter;box-shadow:0 30px 90px rgba(0,0,0,.55)}
.doc .gr .t{position:absolute;left:56px;top:36px;font:500 30px Inter}.doc .gr .u{position:absolute;right:56px;top:42px;font:400 22px Inter;color:#5f6368}
.doc .gr .v{position:absolute;left:56px;top:78px;font:400 92px/1.15 Inter;letter-spacing:-3px}.doc .gr .v small{font-size:46px;letter-spacing:-1px;color:#5f6368}
.doc .gr .ch{position:absolute;left:56px;top:196px;display:flex;gap:16px;align-items:center;font:400 26px Inter;color:#5f6368}
.doc .gr .ch b{font-weight:600;padding:7px 18px;border-radius:12px;color:#137333;background:#e6f4ea}.doc .gr .ch b.dn{color:#a50e0e;background:#fce8e6}
.doc .gr svg{position:absolute;left:0;top:0;width:1500px;height:844px}.doc .gr .ax{font:400 22px Inter;fill:#5f6368}
.doc .gr .mk{opacity:0;transition:opacity .4s}.doc .gr .mk.on{opacity:1}.doc .gr .mk text{font:600 26px Inter;fill:#202124}
.doc .gr .halo{transform-box:fill-box;transform-origin:center;animation:halo 1.8s ease-out infinite}@keyframes halo{from{transform:scale(1);opacity:.45}to{transform:scale(3.4);opacity:0}}
</style>''')
JS = JS.replace('  zoomTo(s,st);', "  zoomTo(s,st);s.querySelectorAll('.kb').forEach(d=>{if(st===0){d.style.animation='none';void d.offsetWidth;d.style.animation=''}});", 1)
JS = JS.replace('</script>', '''
function grafico(e,st){if(!e.g)e.g=JSON.parse(e.dataset.g);const g=e.g,n=g.v.length,q=c=>e.querySelector(c),N=x=>Math.round(x).toLocaleString('pt-BR');
  const X=i=>150+i*1230/(n-1),Y=y=>750-(y-g.lo)/(g.hi-g.lo)*450,ate=g.c[Math.min(st,g.c.length-1)],de=st?g.c[Math.min(st,g.c.length)-1]:0;
  const des=p=>{const f=de+(ate-de)*(p<.5?2*p*p:1-2*(1-p)*(1-p)),i=Math.floor(f),y=i+1<n?g.v[i]+(g.v[i+1]-g.v[i])*(f-i):g.v[i],r=(y/g.v[g.b]-1)*100,cai=r<0,cor=g.cor||(cai?'#d93025':'#188038');
    let d='M'+X(0)+' '+Y(g.v[0]);for(let k=1;k<=i;k++)d+='L'+X(k).toFixed(1)+' '+Y(g.v[k]).toFixed(1);d+='L'+X(f).toFixed(1)+' '+Y(y).toFixed(1);
    q('.ln').setAttribute('d',d);q('.ln').setAttribute('stroke',cor);q('.ar').setAttribute('d',d+'L'+X(f).toFixed(1)+' 750L150 750Z');e.querySelectorAll('stop').forEach(o=>o.setAttribute('stop-color',cor));
    e.querySelectorAll('.pt,.halo').forEach(o=>{o.setAttribute('cx',X(f));o.setAttribute('cy',Y(y));o.setAttribute('fill',cor)});
    q('.v').innerHTML=(g.pre?'<small>'+g.pre+' </small>':'')+N(y)+(g.suf?'<small> '+g.suf+'</small>':'');
    q('.ch').style.opacity=f>g.b?1:0;q('.ch b').className=cai?'dn':'';q('.ch b').textContent=(cai?'↓ ':'↑ ')+N(Math.abs(r))+'%';q('.ch i').textContent=g.l[Math.round(f)];
    e.querySelectorAll('.mk').forEach(m=>m.classList.toggle('on',+m.dataset.p<=st&&+m.dataset.i<=f+.01))};
  clearInterval(e.tm);let k=0;const T=ate===de?1:Math.round(g.dur/33);des(ate===de?1:0);if(T>1)e.tm=setInterval(()=>{k++;des(Math.min(1,k/T));if(k>=T)clearInterval(e.tm)},33)}
addEventListener('step',({detail:{s,st}})=>s.querySelectorAll('.gr[data-g]').forEach(e=>grafico(e,st)));
</script>''')
S = []; MIDIA = TITULO = ''; TRILHA = []

# ---------- peças de tela. step = passo em que entra, out = passo em que sai (0 = sempre)
def at(step, out): return (f' data-step="{step}" data-sfx="pop"' if step else '') + (f' data-out="{out}"' if out else '')
def sl(body, *nar, src='', tile=True):
    """Um slide. Uma fala por passo: nar[0] na entrada, nar[1] no passo 1..."""
    have = {int(x) for x in re.findall(r'data-step="(\d+)"', body)}; assert not have or max(have) < len(nar), (max(have), nar)
    body += ''.join(f'<i data-step="{k}" hidden></i>' for k in range(1, len(nar)) if k not in have)
    logo = f'<div class="vt"><img src="media/xqc/canal.jpg"></div>' if tile else ''
    S.append((f'<section class="slide doc">{body}<div class="src">{src}</div>{logo}<div class="cap"></div></section>', nar))
def _arq(n):
    p = f'{ROOT}/html/media/{MIDIA}/{n}'; assert os.path.exists(p), 'falta ' + p; return f'media/{MIDIA}/{n}'
def vid(n, step=0, out=0): return f'<video src="{_arq(n + ".mp4")}" preload="auto" playsinline muted loop{at(step, out)}></video>'
def pic(n, step=0, out=0, pos='50% 50%'): return f'<div class="kb"{at(step, out)}><img src="{_arq(n + ".jpg")}" style="object-position:{pos}"></div>'
def pag(n, step=0, out=0, z=None):
    """Página real (paginas.mjs), com zoom por passo: z={'1': [escala, x%, y%]}."""
    return f'<div class="shot"{at(step, out)}' + (f" data-z='{json.dumps(z)}'" if z else '') + f'><img src="{_arq(n + ".jpg")}"></div>'
def leg(t, sub='', step=0, out=0): return f'<div class="leg"{at(step, out)}>{t}{f"<small>{sub}</small>" if sub else ""}</div>'
def fala(quem, t, step=0, out=0):
    """Legenda da voz original de alguém. O nar desse passo é '@arquivo' (html/media/<MIDIA>/arquivo.wav, 22050 Hz mono)."""
    return f'<div class="leg fala"{at(step, out)}>{t}<small>{quem}</small></div>'
def frame(*x): return f'<div class="frame">{"".join(x)}</div>'
def tw(n, step=0, out=0, z=None):
    im = Image.open(f'{ROOT}/html/' + _arq(f'tw/{n}.png')); w = min(700, 830 * im.width / im.height); h = w * im.height / im.width
    z = z and {k: [min(v[0], 850 / w), 50 if w > 600 else v[1], v[2]] for k, v in z.items()}
    return (f'<div class="shot" style="left:{(860-w)/2:.0f}px;top:{(844-h)/2:.0f}px;width:{w:.0f}px"{at(step, out)}'
            + (f" data-z='{json.dumps(z)}'" if z else '') + f'><img src="{_arq(f"tw/{n}.png")}"></div>')
def ptr(t, step=0, out=0, top=300): return f'<div class="ptr" style="top:{top}px" data-text="{E(t)}"{at(step, out)}></div>'
def post(n, quem, *nar, txt=(), z=None, extra=''):
    """Post do X à esquerda, tradução digitada à direita: txt=[(texto, step, out)]."""
    sl(f'<div class="pane"><div class="tl">{tw(n, z=z)}</div></div>' + ''.join(ptr(*t) for t in txt), *nar, src=quem + ' (X)' + extra)
def divisor(t, nar): sl(f'<div class="tw" data-text="{E(t)}"></div>', nar, tile=False)
def titulo(t, k, nar): sl(f'<div class="ttl"><div class="k">{k}</div><h1>{t}</h1></div>', nar)
def linha(t, sub, pts, cortes, marcas, *nar, src='', cor='', pre='', suf='', base=0, dur=2100):
    """Gráfico de linha estilo Google Finance: valor grande contando, variação ao vivo, linha que se desenha.
    pts=[(rótulo, valor)]; cortes=[último índice visível em cada passo]; marcas=[(índice, texto, passo, dy)], dy<0 = acima.
    base = índice de onde a variação % é medida; pre/suf = 'US$', 'mil'; cor vazia = verde se subiu, vermelho se caiu."""
    v = [p[1] for p in pts]; lo, hi = min(v), max(v); q = 10 ** math.floor(math.log10(hi - lo)); lo = math.floor((lo - .1 * (hi - lo)) / q) * q; hi = math.ceil(hi / q) * q
    X = lambda i: 150 + i * 1230 / (len(pts) - 1); Y = lambda y: 750 - (y - lo) / (hi - lo) * 450; g = ''; y = lo
    while y <= hi + 1e-9:
        g += f'<line x1="150" x2="1380" y1="{Y(y):.0f}" y2="{Y(y):.0f}" stroke="#e8eaed" stroke-width="1.5"/><text x="132" y="{Y(y)+8:.0f}" text-anchor="end" class="ax">{f"{y:,.0f}".replace(",", ".")}</text>'; y += q
    n = max(1, len(pts) // 6)
    g += ''.join(f'<text x="{X(i):.0f}" y="796" text-anchor="middle" class="ax">{p[0]}</text>' for i, p in enumerate(pts) if i % n == 0)
    g += f'<line x1="150" x2="1380" y1="{Y(v[base]):.0f}" y2="{Y(v[base]):.0f}" stroke="#9aa0a6" stroke-width="2" stroke-dasharray="3 8"/>'
    i_ = f'g{len(S)}'; g += f'<defs><linearGradient id="{i_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-opacity=".26"/><stop offset="1" stop-opacity="0"/></linearGradient></defs>'
    g += f'<path class="ar" fill="url(#{i_})"/><path class="ln" fill="none" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><circle class="halo" r="11"/><circle class="pt" r="11" stroke="#fff" stroke-width="4"/>'
    for i, tx, st, dy in marcas:
        w = len(tx) * 15 + 44; x = min(max(X(i) - w / 2, 156), 1470 - w); yy = Y(v[i]) + (-84 if dy < 0 else 34)
        g += f'<g class="mk" data-p="{st}" data-i="{i}"><circle cx="{X(i):.0f}" cy="{Y(v[i]):.0f}" r="8" fill="#202124" stroke="#fff" stroke-width="3"/><rect x="{x:.0f}" y="{yy:.0f}" width="{w}" height="50" rx="25" fill="#fff" stroke="#dadce0" stroke-width="2"/><text x="{x+w/2:.0f}" y="{yy+34:.0f}" text-anchor="middle">{tx}</text></g>'
    som_ = ''.join(f'<i hidden{at(k, 0)}></i>' for k in range(1, len(cortes)) if cortes[k] > cortes[k - 1] or any(m[2] == k for m in marcas))
    d = E(json.dumps(dict(v=v, l=[p[0] for p in pts], c=list(cortes), lo=lo, hi=hi, b=base, pre=pre, suf=suf, cor=cor, dur=dur)))
    sl(f'<div class="gr" data-g="{d}"><div class="t">{t}</div><div class="u">{sub}</div><div class="v"></div><div class="ch"><b></b><span>de {pts[base][0]} a <i style="font-style:normal"></i></span></div><svg viewBox="0 0 1500 844">{g}</svg></div>{som_}', *nar, src=src)

exec(compile(open(D + '/roteiro.py').read(), D + '/roteiro.py', 'exec'))

# ---------- narração. DIGA (no roteiro) = [("Nome", "grafia para a voz")], somada a say.json
SAY = globals().get('DIGA', []) + json.load(open(AQUI + '/say.json')); NUM = 'zero um dois três quatro cinco seis sete oito nove'.split()
def falado(t):
    t = re.sub(r'GPT-(\d)\.(\d)', lambda m: f'gê pê tê {NUM[int(m[1])]} ponto {NUM[int(m[2])]}', t)
    for a, b in SAY: t = t.replace(a, b)
    return re.sub(r'(\d)\.(\d)', lambda m: f'{NUM[int(m[1])]} ponto {NUM[int(m[2])]}', t)
VOZ, RITMO, SR = 'cadu', .97, 22050; os.makedirs(D + '/lines', exist_ok=True); _v = None
def voz(n):
    global _v
    if n[0] == '@':
        a, sr = sf.read(f'{ROOT}/html/media/{MIDIA}/{n[1:]}.wav', dtype='float32'); assert sr == SR and a.ndim == 1, n; return a
    f = f"{D}/lines/{hashlib.md5((VOZ + str(RITMO) + falado(n)).encode()).hexdigest()[:12]}.wav"
    if not os.path.exists(f):
        from piper import PiperVoice, SynthesisConfig
        _v = _v or PiperVoice.load(f'{ROOT}/tools/voiceover/models/pt_BR-{VOZ}-medium.onnx')
        with wave.open(f, 'wb') as w: _v.synthesize_wav(falado(n), w, syn_config=SynthesisConfig(length_scale=RITMO))
    a, sr = sf.read(f, dtype='float32'); assert sr == SR
    alto = np.where(np.abs(a) > .01)[0]; return a[max(0, alto[0] - 550):alto[-1] + 1700]
som = [np.zeros(int(.3 * SR), 'float32')]; t = .3; tl = []
for i, (h, nar) in enumerate(S, 1):
    for st, n in enumerate(nar):
        a = voz(n); fx = re.findall(rf'data-step="{st}" data-sfx="(\w+)"', h) if st else []
        tl.append({'slide': i, 'step': st, 't': 0 if not tl else round(t - .15, 2), 'text': n, **({'sfx': fx[0]} if fx else {})})
        gap = np.zeros(int((.55 if st == len(nar) - 1 else .28) * SR), 'float32'); som += [a, gap]; t += (len(a) + len(gap)) / SR
som.append(np.zeros(2 * SR, 'float32')); sf.write(D + '/voice_raw.wav', np.concatenate(som), SR)
json.dump(tl, open(D + '/timeline.json', 'w'), ensure_ascii=False, indent=1)
pg = open(ROOT + '/.claude/skills/video/template.html').read().replace('{{TITLE}}', TITULO).replace('{{SLIDES}}', '\n'.join(h for h, _ in S))
deck = f'{ROOT}/html/{TITULO}.html'; open(deck, 'w').write(pg.replace('</head>', CSS + '</head>').replace('<div class="hud"', JS + '<div class="hud"'))
ini = {e['text']: e['t'] for e in tl}; div = {re.search(r'data-text="([^"]*)"', h)[1]: nar[0] for h, nar in S if 'class="tw"' in h}
open(D + '/trilha.txt', 'w').write(''.join(f'{f}@{0 if not q else int(ini[div[E(q)]])}\n' for f, q in TRILHA)); open(D + '/deck.txt', 'w').write(deck)
mm = lambda s: f'{int(s)//60:02d}:{int(s)%60:02d}'
open(D + '/capitulos.txt', 'w').write('00:00 Abertura\n' + ''.join(f'{mm(ini[n])} {html.unescape(d)}\n' for d, n in div.items()))
print(f'{len(S)} slides, {len(tl)} passos, {mm(t)}; trocas > 9 s:', [(e['slide'], e['step'], round(b['t'] - e['t'], 1)) for e, b in zip(tl, tl[1:]) if b['t'] - e['t'] > 9])
