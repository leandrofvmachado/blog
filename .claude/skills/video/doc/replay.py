"""Replay scene: a desktop + terminal that plays a session chunk by chunk (one chunk per deck step).
replay_slide(data, say, rec) -> <section>. data = {title, clock, tabs?, chunks: [[event,...],...], says: [...]}
event = {k: user|text|tool|agent, s, n?, t?, tok?, zoom?}.  Chunk 0 plays when the slide opens."""
import json, html

CSS = """<style>
.rp{position:absolute;inset:0;overflow:hidden;background:#0d1117}
.rp .cam{position:absolute;inset:0;transform-origin:0 0;transition:transform .9s cubic-bezier(.45,0,.2,1)}
.rp .desk{position:absolute;inset:0;background:radial-gradient(circle at 70% 30%,#25324a,#0d1117 70%)}
.rp .bar{position:absolute;left:0;right:0;top:0;height:40px;background:#000;color:#ddd;font:600 20px var(--font);display:flex;align-items:center;justify-content:space-between;padding:0 24px}
.rp .w{position:absolute;left:150px;top:90px;width:1620px;height:900px;background:#14161b;border-radius:14px;box-shadow:0 30px 80px rgba(0,0,0,.6);overflow:hidden;border:1px solid #2c2f36}
.rp .tb{height:52px;background:#1d2026;display:flex;align-items:center;gap:10px;padding:0 18px;color:#9aa0a6;font:500 20px var(--font)}
.rp .tb .d{width:15px;height:15px;border-radius:50%;background:#ff5f57}.rp .tb .d:nth-child(2){background:#febc2e}.rp .tb .d:nth-child(3){background:#28c840}
.rp .tb .ti{margin-left:16px}
.rp .tabs{display:flex;gap:4px;background:#1d2026;padding:0 14px}
.rp .tab{font:500 22px var(--mono);color:#9aa0a6;background:#252931;padding:10px 22px;border-radius:8px 8px 0 0;transform:translateY(40px);opacity:0;transition:.35s}
.rp .tab.on{transform:none;opacity:1}.rp .tab.hot{background:#14161b;color:#fff}
.rp .log{position:absolute;left:0;right:0;top:52px;bottom:70px;overflow:hidden;padding:20px 34px;font:24px/1.5 var(--mono);color:#e6e6e6}
.rp .tabs~.log{top:104px}
.rp .in{transition:transform .25s}
.rp .ln{white-space:pre-wrap;word-break:break-all;margin:0 0 6px}
.rp .u{background:#262a33;border-left:4px solid #d97757;padding:10px 16px;margin:14px 0;color:#fff}
.rp .u:before{content:"> ";color:#d97757}
.rp .x:before{content:"● ";color:#fff}
.rp .tl:before{content:"● ";color:#3fb950}.rp .tl b{color:#3fb950;font-weight:700}.rp .tl .r{display:block;color:#7d8590;padding-left:30px}
.rp .agl:before{content:"◆ ";color:#58a6ff}.rp .agl{color:#c9d1d9}
.rp .car{display:inline-block;width:12px;height:26px;background:#d97757;vertical-align:-4px;animation:rpb 1s steps(1) infinite}
@keyframes rpb{50%{opacity:0}}
.rp .st{position:absolute;left:0;right:0;bottom:0;height:70px;border-top:1px solid #2c2f36;display:flex;align-items:center;gap:16px;padding:0 34px;font:22px var(--mono);color:#d97757}
.rp .st i{font-style:normal;color:#7d8590}
.rp .cur{position:absolute;left:1500px;top:1000px;width:34px;transition:left .7s cubic-bezier(.45,0,.2,1),top .7s cubic-bezier(.45,0,.2,1);z-index:5}
.rp .rip{position:absolute;width:20px;height:20px;border-radius:50%;border:3px solid #fff;transform:translate(-50%,-50%) scale(.2);opacity:0;z-index:4}
.rp .rip.go{animation:rpr .5s ease-out}
@keyframes rpr{0%{opacity:1;transform:translate(-50%,-50%) scale(.2)}100%{opacity:0;transform:translate(-50%,-50%) scale(2.5)}}
.rp .gap{margin-left:auto;color:#f2c14e;font-weight:700}
.rp .hl{outline:3px solid #f2c14e;outline-offset:6px;border-radius:4px;transition:outline-color .3s}
</style>"""

JS = r"""<script>
// Replay engine. Each .rp slide: chunk st plays on step st; going back re-renders earlier chunks instantly.
(()=>{
const W=ms=>new Promise(r=>setTimeout(r,ms));
const short=s=>s.replace(/^cd \S+ && /,'').replace(/\/tmp\/\S*\//g,'');
function line(e){const d=document.createElement('div');d.className='ln '+({user:'u',text:'x',tool:'tl',agent:'agl'}[e.k]);return d}
function fill(d,e){if(e.k==='tool'){d.innerHTML=`<b>${e.n}</b>(${esc(short(e.s))})<span class="r">⎿ ok</span>`}else d.textContent=e.k==='user'?e.s:e.s}
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function cam(r,el,z){const c=r.querySelector('.cam');if(!el){c.style.transform='';return}
  // measure on screen, then undo the camera's current (possibly mid-move) transform to get stage coords
  const b=r.getBoundingClientRect(),k=b.width/r.offsetWidth||1,  // deck scale x any frame scale around the scene
    a=el.getBoundingClientRect(),m=new DOMMatrix(getComputedStyle(c).transform).inverse(),
    p=m.transformPoint(new DOMPoint((a.left+a.width/2-b.left)/k,(a.top+a.height/2-b.top)/k)),cx=p.x,cy=p.y,ww=a.width/k/new DOMMatrix(getComputedStyle(c).transform).a;
  z=Math.min(z,1760/ww);  // a long line still fits on screen
  c.style.transform=`translate(${960-cx*z}px,${540-cy*z}px) scale(${z})`}
function scroll(r){const l=r.querySelector('.log'),i=l.firstChild,over=i.scrollHeight-(l.clientHeight-40);i.style.transform=over>0?`translateY(${-over}px)`:''}
function status(r,e,run){const s=r.querySelector('.st');if(e.tok)s.dataset.tok=e.tok;if(e.t)r.querySelector('.clk').textContent=e.t.slice(0,5);
  const t=+(s.dataset.tok||0);const g=r.dataset.gap?`<span class="gap">⏩ +${r.dataset.gap}s</span>`:'';
  s.innerHTML=(run?`<span class="sp">✻</span> Working… <i>(↓ ${(t/1000).toFixed(1)}k tokens)</i>`:`<i>? for shortcuts</i>`)+g}
async function play(r,ch,live,tok){
  const log=r.querySelector('.log .in'),cur=r.querySelector('.cur'),rip=r.querySelector('.rip');
  for(const e of ch){ if(tok.dead) return;
    if(e.k==='tab'){const t=r.querySelectorAll('.tab')[e.i];t.classList.add('on');if(live)await W(350);continue}
    const d=line(e);log.appendChild(d);
    if(e.k==='user'&&live){ // cursor to the input, click, type
      cam(r,null);cur.style.left='900px';cur.style.top='955px';await W(450);
      rip.style.left='910px';rip.style.top='960px';rip.classList.remove('go');void rip.offsetWidth;rip.classList.add('go');await W(150);
      if(e.zoom){scroll(r);cam(r,d,1.7)}
      const sp=e.s.length>160?4:1;
      for(let k=0;k<=e.s.length;k+=sp){if(tok.dead)return;d.innerHTML=esc(e.s.slice(0,k))+'<span class="car"></span>';scroll(r);await W(28)}
      d.textContent=e.s; await W(150);
    } else if(e.k==='text'&&live){const w=e.s.split(' ');for(let k=1;k<=w.length;k++){if(tok.dead)return;d.textContent=w.slice(0,k).join(' ');scroll(r);await W(45)}}
    else fill(d,e);
    status(r,e,true);scroll(r);
    if(live&&e.gap){r.dataset.gap=e.gap;status(r,{},true);clearTimeout(r.gt);r.gt=setTimeout(()=>{r.dataset.gap='';},1800)}
    if(live){ if(e.zoom&&e.k!=='user'){d.classList.add('hl');cam(r,d,1.8);await W(1500);d.classList.remove('hl');cam(r,null);await W(250)}
      else if(e.zoom){await W(600);cam(r,null);await W(250)} else await W(e.fast?110:260) }
  }
  if(live&&!tok.dead) status(r,{},false);
}
let tok={};
const spin=['✻','✶','✳','✢'];setInterval(()=>document.querySelectorAll('.rp .sp').forEach(s=>s.textContent=spin[(spin.indexOf(s.textContent)+1)%4]),180);
addEventListener('step',({detail:{s,st}})=>{
  const r=s.querySelector('.rp');if(!r)return;tok.dead=1;tok={};
  const D=JSON.parse(r.querySelector('script').textContent);
  r.querySelector('.log .in').innerHTML='';r.querySelectorAll('.tab').forEach(t=>t.classList.remove('on'));cam(r,null);
  const c=r.querySelector('.cam');c.style.transition='none';
  D.chunks.slice(0,st).forEach(ch=>play(r,ch,false,tok));
  r.querySelector('.st').dataset.tok=0;D.chunks.slice(0,st).flat().forEach(e=>status(r,e,false));
  void c.offsetWidth;c.style.transition='';
  if(D.chunks[st]) play(r,D.chunks[st],true,tok);
});
})();
</script>"""

CURSOR = '<svg class="cur" viewBox="0 0 24 24"><path d="M3 2l7 19 2.5-7.5L20 11z" fill="#fff" stroke="#000" stroke-width="1.5"/></svg><div class="rip"></div>'


def dur(ch):
    """Seconds a chunk takes to play live (for preview auto-advance)."""
    t = 0
    for e in ch:
        if e['k'] == 'tab': t += .35
        elif e['k'] == 'user': t += .9 + len(e['s']) / (4 if len(e['s']) > 160 else 1) * .028 + (.85 if e.get('zoom') else 0)
        elif e['k'] == 'text': t += len(e['s'].split()) * .045 + (1.75 if e.get('zoom') else .26)
        else: t += 1.75 if e.get('zoom') else (.11 if e.get('fast') else .26)
    return round(t + .2, 1)


def replay_slide(D, says, rec=None, src=None):
    tabs = ''
    if D.get('tabs'):
        tabs = '<div class="tabs">' + ''.join(f'<div class="tab{" hot" if k == 0 else ""}">{t}</div>' for k, t in enumerate(D['tabs'])) + '</div>'
    marks = ''.join(f'<i data-step="{k}" data-dur="{dur(ch)}" data-say="{html.escape(says[k])}"></i>' for k, ch in enumerate(D['chunks']) if k)
    badge = (f'<div class="rec">{rec}</div>' if rec else '') + (f'<div class="src">{src}</div>' if src else '')
    js = json.dumps(D, ensure_ascii=False).replace("</", "<\\/")
    return (f'<section class="slide doc" data-say="{html.escape(says[0])}" data-dur="{dur(D["chunks"][0])}"><div class="rp">'
            f'<script type="application/json">{js}</script>'
            f'<div class="cam"><div class="desk"></div><div class="bar"><span>Terminal</span><span class="clk">{D["clock"]}</span></div>'
            f'<div class="w"><div class="tb"><span class="d"></span><span class="d"></span><span class="d"></span><span class="ti">{D["title"]}</span></div>'
            f'{tabs}<div class="log"><div class="in"></div></div><div class="st" data-tok="0"><i>? for shortcuts</i></div></div>{CURSOR}</div>'
            f'</div>{marks}{badge}<div class="cap"></div></section>')
