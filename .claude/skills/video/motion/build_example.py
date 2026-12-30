"""Full example of the "motion" style (default since 2026-12-30): the opening of "400 mil sessões" plus the bar race.
Copy to the scratchpad, swap the scenes, keep the helpers (W, sl, ch), then run from the repo root:
  python3 <copy>.py "html/<Title>.html" "<Title>"
W(text, start, gap) = words that rise in one by one; sl(body, source) = one scene; ch(n, (line1, line2), svg) = part screen.
One step (data-step) = one thing the author says. The motion starts when the step does, so sync the step to the word."""
import base64, os, sys
OUT, TITLE = sys.argv[1], sys.argv[2]
V = '.claude/skills/video/'
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
LOGO = 'data:image/jpeg;base64,' + b64('html/media/xqc/canal.jpg')
tile="%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='112'%3E%3Crect x='8' y='8' width='144' height='96' rx='9' fill='%23292929'/%3E%3Crect x='22' y='28' width='{a}' height='9' rx='4' fill='%23666'/%3E%3Crect x='22' y='48' width='{b}' height='9' rx='4' fill='%23555'/%3E%3Crect x='22' y='68' width='{c}' height='9' rx='4' fill='%23555'/%3E%3C/svg%3E".format(a=70,b=108,c=46)
css = ("@font-face{font-family:Brico;src:url(data:font/ttf;base64,%s);font-weight:200 800;font-stretch:75%% 100%%}\n" % b64(V + 'photo/fonts/BricolageGrotesque.ttf')
       + open(V + 'motion/motion.css', encoding='utf-8').read().replace('TILE', tile))
W=lambda t,d0=0,g=.12:' '.join(f'<span class="w" style="--d:{d0+i*g:.2f}">{w}</span>' for i,w in enumerate(t.split()))
logo=f'<img class="lg" src="{LOGO}" alt="Canal do Machado">'
n=[0]
def sl(b,src='',steps=0):
    n[0]+=1
    f='<svg width="0" height="0" style="position:absolute"><filter id="whip" x="-50%" width="200%"><feGaussianBlur stdDeviation="40 0"/></filter><filter id="whip2" x="-50%" width="200%"><feGaussianBlur stdDeviation="8 0"/></filter></svg>' if n[0]==1 else ''
    return f'<section class="slide ab">{f}{b}{f"<div class=sr>{src}</div>" if src else ""}{logo}</section>'
A='Anthropic, jun 2026 · sessões com sucesso verificado'
code='\n'.join(['import { Client } from "./api"','const res = await fetch(url, opts)','if (!res.ok) throw new Error(res.status)','export async function sync(id: string) {','  const rows = await db.query(sql, [id])','  return rows.map(r => normalize(r))','}','useEffect(() => { load() }, [deps])','type Props = { items: Item[] }','git rebase --onto main feature','docker compose up -d --build','npx tsc --noEmit && npm test'])
S=[]
S.append(sl(f'''<div class="p wall"></div><div class="p shade"></div><div class="p B cnt"></div>
<div class="p B sub" data-out="1">{W("sessões do Claude Code",4.4)}</div><div class="p B sub y" data-step="1">só as que mexem em código</div>'''))
S.append(sl(f'''<div class="p zm1"><div class="p rul"></div><div class="p tk" style="left:120px" data-out="3">0%</div><div class="p tk" style="right:120px" data-out="3">100% das sessões</div>
<div class="p mkr" data-step="1" style="--to:34"><i style="top:330px;height:235px"></i><b class="B" style="left:22px;top:300px;font-size:190px"></b><span class="p B" style="left:345px;top:352px;font-size:88px;font-weight:600">software</span></div>
<div class="p mkr" data-step="2" style="--to:29;color:#cfcfc9"><i style="top:565px;height:235px"></i><b class="B" style="right:22px;top:640px;font-size:190px"></b><span class="p B" style="right:-330px;top:715px;font-size:88px;font-weight:600">outra área</span></div>
<div class="p sgm" data-step="3" style="left:{120+29*16.8:.0f}px;top:552px;width:84px;height:26px;background:#f2c14e"></div></div>
<div class="p B y up" data-step="3" style="left:1050px;top:478px;padding:0 24px;background:#0d0d0d;font-size:180px">só 5 pontos</div>''',A))
S.append(sl(f'<div class="p win2 in"><div class="p code">{code.replace("<","&lt;")}</div></div>'))
S.append(sl('<div class="p win2"><div class="p ln" style="top:250px;font-size:104px">&gt; <span class="ty q1">cria um </span><span class="ty q2">faz uma </span><span class="car2"></span></div></div>'))
S.append(sl('''<div class="p win2"><div class="p ln" style="top:110px;color:#b5b5af">&gt; soma os gastos de dezembro</div><div class="p ln w" style="--d:.25;top:225px;font-size:92px;color:#57c98a">✓ R$ 12.480</div></div>
<div class="p err" data-step="1" style="left:270px;top:610px;font:600 92px/1.5 var(--mono);color:#ff6b57;white-space:pre"><span style="font-size:52px">o certo era </span>R$ 1<u style="text-underline-offset:14px">4.2</u>80</div>''','exemplo ilustrativo'))
S.append(sl(f'<div class="p B drift" style="left:120px;top:330px;font-size:240px">{W("Esse vídeo",0,.18)}<br><span class="y">{W("é pra você.",.45,.18)}</span></div>'))
def ch(k,t,pic): S.append(sl(f'<div class="p B num y in">{k}</div><div class="p B ph">{W(t[0],.15,.1)}<br>{W(t[1],.4,.1)}</div><svg class="p pic" viewBox="0 0 620 560" fill="none">{pic}</svg>'))
ch(1,('Como mediram','o sucesso'),''.join(f'<g transform="translate({x*210+20},{y*230+60})"><rect class="pk" style="--d:{.2+i*.08:.2f}" width="170" height="170" rx="24" fill="#262626"/><path class="dr" pathLength="1" style="--d:{.9+i*.18:.2f}" d="M42 90L75 122L130 55" stroke="#f2c14e" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/></g>' for i,(y,x) in enumerate((y,x) for y in(0,1) for x in(0,1,2))))
P=[(250,90),(350,110),(180,190),(300,200),(420,200),(230,300),(350,300),(280,400),(400,410),(170,390)]
ch(2,('O que separou','as pessoas'),''.join(f'<circle class="mvv" cx="{x}" cy="{y}" r="38" fill="#8d8d88" style="--c:{"#f2c14e" if i in(1,4,6) else "#8d8d88"};--x:{150 if i in(1,4,6) else -130}px;--yy:{0}px"/>' for i,(x,y) in enumerate(P)))
ch(3,('Entender o problema,','na prática'),'<path class="kn" stroke-width="22" stroke-linecap="round" d="M20 280 C200 20 330 560 230 300 C130 60 520 60 380 320 C260 520 160 180 560 280"/>')
bl=[(150,20,320,520,'#1f1f1f'),(180,420,260,90,'#8d8d88'),(180,300,120,100,'#f2c14e'),(320,300,120,100,'#8d8d88'),(180,130,260,150,'#cfcfc9'),(180,60,150,46,'#f2c14e')]
ch(4,('Quem nunca programou','e construiu'),''.join(f'<rect class="fall" style="--d:{.35+i*.2:.2f}" x="{x}" y="{y}" width="{w}" height="{q}" rx="{34 if i==0 else 14}" fill="{c}" {'stroke="#8d8d88" stroke-width="6"' if i==0 else ""}/>' for i,(x,y,w,q,c) in enumerate(bl)))
g=sorted(((x,y) for x in range(7) for y in range(6)),key=lambda p:(abs(p[0]-3)+abs(p[1]-3),p))
ch(5,('A filosofia','dos builders'),''.join(f'<rect class="pk" style="--d:{.2 if i==0 else .9+i*.035:.2f}" x="{x*88+5}" y="{y*88+15}" width="70" height="70" rx="12" fill="{"#f2c14e" if i==0 else "#8a6a2c"}"/>' for i,(x,y) in enumerate(g)))

# bar race: the smaller bar is copied onto the bigger one to show how many times it fits
words=lambda t:''.join(f'<span style="--i:{i}">{w}</span>' for i,w in enumerate(t.split()))
sec=f'''<section class="slide mv" id="mv">
<div class="st"><div class="h tA">{words("A profissão")}</div><div class="h tB" style="color:#f2c14e">{words("Conhecer o assunto")}</div>
<div class="l l1 a">Outra área</div><div class="l l2 a">Software</div><div class="l l1 b no">Novato</div><div class="l l2 b2 no">Expert</div>
<div class="r r1"><b></b></div><div class="r r2"><b></b></div>
<div class="brk"></div><div class="plus">+5<small>pontos</small></div>
<div class="cp1">1×</div><div class="cp2">2×</div><div class="dbl">2×</div>
<div class="sr">Sessões com sucesso verificado · Anthropic, jun 2026</div></div>
<img class="lg" src="{LOGO}" alt="Canal do Machado">
{''.join(f'<i data-step="{n}" data-sfx="{s}" hidden></i>' for n,s in ((1,"pop"),(2,"tick"),(3,"pop"),(4,"tick"),(5,"pop")))}</section>'''
S.append(sec)
js = '''<script>addEventListener('step',({detail:{s,st}})=>s.querySelectorAll('.zm1').forEach(e=>e.classList.toggle('zz',st>=3)))
addEventListener('step',({detail:{s,st}})=>{if(s.id!=='mv')return;const q=c=>s.querySelector(c),B=st>1;
  for(let k=0;k<6;k++)s.classList.toggle('s'+k,k===st);
  const A=q('.tA'),H=q('.tB');A.className='h tA '+(st===0?'in':st===2?'gone':B?'off':'');H.className='h tB '+(st===2?'in':B?'':'off');
  const set=(e,v,c)=>{e.style.setProperty('--w',v);e.style.setProperty('--n',v);e.style.setProperty('--c',c);e.classList.toggle('z',!v)};
  const go=()=>{set(q('.r1'),B?15:29,B?'#f2c14e':'#f4f4f0');set(q('.r2'),B?(st>2?33:0):34,B?'#f2c14e':'#f4f4f0')};
  if(st===0){for(const c of['.r1','.r2']){const e=q(c);e.style.transition='none';set(e,0,'#f4f4f0');void e.offsetWidth;e.style.transition=''}}
  go();
  s.querySelectorAll('.a').forEach(e=>e.classList.toggle('no',B));q('.b').classList.toggle('no',!B);q('.b2').classList.toggle('no',st<3)});
</script>'''
t = open(V + 'template.html', encoding='utf-8').read()
t = t.replace('{{TITLE}}', TITLE).replace('{{SLIDES}}', '\n'.join(S)).replace('</head>', '<style>' + css + '</style></head>', 1)
i = t.index('<script>')
open(OUT, 'w', encoding='utf-8').write(t[:i] + js + '\n' + t[i:])
print(OUT, len(S), 'slides')
