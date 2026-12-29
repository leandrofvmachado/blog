(function(){
const cv=document.getElementById('mm'),cx=cv.getContext('2d'),slide=cv.closest('.slide');
let seed=11;const R=()=>(seed=(seed*16807)%2147483647)/2147483647;
const C=[[430,340],[860,250],[1320,300],[1580,640],[1100,760],[580,770]];
const N=[];C.forEach((c,ci)=>{const n=4+(ci%2);for(let k=0;k<n;k++){const a=R()*6.283,r=70+R()*80;N.push({x:c[0]+Math.cos(a)*r,y:c[1]+Math.sin(a)*r*.8,c:ci,ph:R()*6.283})}});
N.map((_,i)=>i).sort(()=>R()-.5).forEach((i,k)=>N[i].t0=.1+k*.055);
const E=[];C.forEach((c,ci)=>{const m=N.filter(n=>n.c===ci);for(let k=1;k<m.length;k++){let b=m[0],bd=1e9;for(let j=0;j<k;j++){const d=Math.hypot(m[k].x-m[j].x,m[k].y-m[j].y);if(d<bd){bd=d;b=m[j]}}E.push({a:b,b:m[k],c:ci})}});
E.sort(()=>R()-.5).forEach((e,k)=>e.t0=1.7+k*(2.6/E.length));
const M=C.map((c,ci)=>{const m=N.filter(n=>n.c===ci);return{x:m.reduce((s,n)=>s+n.x,0)/m.length,y:m.reduce((s,n)=>s+n.y,0)/m.length,t0:4.7+ci*.3}});
const A=[[0,1],[1,2],[2,3],[3,4],[4,5],[5,0],[1,4]].map(([a,b],k)=>({a:M[a],b:M[b],t0:6.7+k*.35}));
const S=[];for(let k=0;k<12;k++){const m=M[k%6],a=R()*6.283;S.push({x:m.x+Math.cos(a)*(140+R()*40),y:m.y+Math.sin(a)*(110+R()*30),m,t0:8.6+k*.1})}
const ez=x=>x<=0?0:x>=1?1:1-Math.pow(1-x,3);
const INK='244,241,234',AMB='255,178,30',BLU='127,178,255';
let start=null;
let cur=0;addEventListener('step',e=>{if(e.detail.s===slide){if(e.detail.st===0)start=performance.now();cur=e.detail.st}});
function pos(n,t){const q=ez((t-M[n.c].t0)/.8),dx=Math.sin(t*.7+n.ph)*4,dy=Math.cos(t*.6+n.ph)*4;return[n.x+(M[n.c].x-n.x)*q+dx*(1-q),n.y+(M[n.c].y-n.y)*q+dy*(1-q),q]}
function line(x1,y1,x2,y2,p,col,a,w,arrow,r2){if(p<=0)return;const L=Math.hypot(x2-x1,y2-y1),ux=(x2-x1)/L,uy=(y2-y1)/L;const sx=x1+ux*(arrow?r2:0),sy=y1+uy*(arrow?r2:0),ex=x2-ux*(arrow?r2+4:0),ey=y2-uy*(arrow?r2+4:0);const tx=sx+(ex-sx)*p,ty=sy+(ey-sy)*p;cx.strokeStyle=`rgba(${col},${a})`;cx.lineWidth=w;cx.beginPath();cx.moveTo(sx,sy);cx.lineTo(tx,ty);cx.stroke();if(arrow){cx.fillStyle=`rgba(${col},${a})`;cx.beginPath();cx.moveTo(tx,ty);cx.lineTo(tx-ux*22-uy*11,ty-uy*22+ux*11);cx.lineTo(tx-ux*22+uy*11,ty-uy*22-ux*11);cx.fill()}}
function dot(x,y,r,col,a){cx.fillStyle=`rgba(${col},${a})`;cx.beginPath();cx.arc(x,y,r,0,6.283);cx.fill()}
function draw(t){cx.clearRect(0,0,1920,1080);cx.lineCap='round';
 for(const e of E){const[ax,ay]=pos(e.a,t),[bx,by]=pos(e.b,t);const f=1-ez((t-M[e.c].t0)/.6);line(ax,ay,bx,by,ez((t-e.t0)/.45),'138,138,144',.9*f,4)}
 for(const n of N){const[x,y,q]=pos(n,t);const a=ez((t-n.t0)/.4)*(1-ez((t-M[n.c].t0-.6)/.3));if(a>0)dot(x,y,11,INK,a)}
 for(const s of S){line(s.m.x,s.m.y,s.x,s.y,ez((t-s.t0-.15)/.4),'138,138,144',.7,3);dot(s.x,s.y,8,INK,ez((t-s.t0)/.4))}
 for(const ar of A)line(ar.a.x,ar.a.y,ar.b.x,ar.b.y,ez((t-ar.t0)/.6),BLU,.95,5,true,34);
 if(cur>=3){const a=M[0],b=M[1];cx.strokeStyle='rgba(255,178,30,.9)';cx.lineWidth=12;cx.beginPath();cx.moveTo(a.x,a.y);cx.lineTo(b.x,b.y);cx.stroke()}
 cx.font='italic 52px ISerif';cx.textAlign='center';cx.fillStyle='rgba(244,241,234,1)';
 if(cur>=1)cx.fillText('marketing',M[0].x,M[0].y+90);
 if(cur>=2)cx.fillText('vendas',M[1].x,M[1].y-60);
 if(cur>=4){cx.font='italic 60px ISerif';cx.fillText('um assunto puxa o outro',960,1010)}
 for(const m of M){const g=ez((t-m.t0-.5)/.6);if(g<=0)continue;let r=12+18*g;if(t>10.2)r+=3*Math.sin((t-10.2)*2.2);dot(m.x,m.y,r,AMB,1);cx.strokeStyle=`rgba(${AMB},${.35*g})`;cx.lineWidth=3;cx.beginPath();cx.arc(m.x,m.y,r+12,0,6.283);cx.stroke()}
}
(function loop(){if(start!==null&&slide.classList.contains('cur'))draw((performance.now()-start)/1000);requestAnimationFrame(loop)})();
})();
