// Recorte de páginas reais (manchete, documento). Uso: node paginas.mjs <pasta> nome=url[@@texto a centralizar e marcar de amarelo] ...
import {createRequire} from 'module';
const {chromium}=createRequire('/home/leandro-machado/Documents/projects/blog/tools/voiceover/x.js')('playwright-core');
const [out,...a]=process.argv.slice(2), b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
await Promise.all([0,1,2].map(async w=>{for(let i=w;i<a.length;i+=3){const k=a[i].indexOf('='),n=a[i].slice(0,k),[u,t]=a[i].slice(k+1).split('@@'),p=await b.newPage({viewport:{width:1200,height:676},deviceScaleFactor:1.6});
 try{await p.goto(u,{waitUntil:'domcontentloaded',timeout:30000}); await p.waitForTimeout(4000);
  await p.evaluate(t=>{document.querySelectorAll('*').forEach(e=>{const s=getComputedStyle(e);if((s.position=='fixed'||s.position=='sticky')&&e.tagName!='BODY')e.style.display='none'});
   const w=document.createTreeWalker(document.body,4);let x,e=document.querySelector('h1');if(t)while(x=w.nextNode())if(x.data.includes(t)&&x.parentElement.offsetHeight){const r=document.createRange(),i=x.data.indexOf(t);r.setStart(x,i);r.setEnd(x,i+t.length);e=document.createElement('mark');e.style.cssText='background:#ffe45c;color:inherit;box-shadow:0 0 0 4px #ffe45c';r.surroundContents(e);break}
   e&&scrollTo(0,e.getBoundingClientRect().top+scrollY-(t?200:120))},t);
  await p.waitForTimeout(600); await p.screenshot({path:`${out}/${n}.jpg`,type:'jpeg',quality:88}); console.log(n,await p.evaluate(()=>!!document.querySelector('mark[style]'))?'marcado':'SEM MARCA')}catch(x){console.log(n,'FAIL',x.message.slice(0,80))} await p.close()}}));
await b.close();
