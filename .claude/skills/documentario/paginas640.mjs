import {createRequire} from 'module';import fs from 'fs';
const {chromium}=createRequire('/home/leandro-machado/Documents/projects/blog/tools/voiceover/x.js')('playwright-core');
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}),O=process.argv[2]+'/';
const L=fs.readFileSync(process.argv[3],'utf8').trim().split('\n').map(l=>l.split('@@'));
const uma=async([n,u,t])=>{const p=await b.newPage({viewport:{width:640,height:360},deviceScaleFactor:3});try{
await p.goto(u,{waitUntil:'domcontentloaded',timeout:30000});await p.waitForTimeout(4000);let ok;
for(let i=0;i<4;i++){ok=await p.evaluate(t=>{document.querySelectorAll('iframe,dialog,[id*=usercentrics],[id*=sp_message],[id*=cookie],body>[class*=consent],body>[class*=cookie]').forEach(e=>e.tagName!='BODY'&&e.tagName!='HTML'&&e.remove());document.documentElement.style.overflow=document.body.style.overflow='auto';document.querySelectorAll('*').forEach(e=>{const s=getComputedStyle(e);if((s.position=='fixed'||s.position=='sticky')&&e.tagName!='BODY')e.style.display='none'});let e=document.querySelector('mark[data-x]');
 if(!e){const w=document.createTreeWalker(document.body,4);let x;while(x=w.nextNode())if(x.data.includes(t)&&x.parentElement.getClientRects().length){const r=document.createRange(),k=x.data.indexOf(t);r.setStart(x,k);r.setEnd(x,k+t.length);e=document.createElement('mark');e.dataset.x=1;e.style.cssText='background:#ffe45c;color:#111;box-shadow:0 0 0 4px #ffe45c';r.surroundContents(e);break}}
 e&&e.scrollIntoView({block:'center',behavior:'instant'});return !!e},t);await p.waitForTimeout(1200)}
await p.screenshot({path:O+n+'.jpg',type:'jpeg',quality:88});console.log(n,ok?'ok':'SEM TRECHO')}catch(e){console.log(n,'ERRO',e.message.slice(0,80))}await p.close()};
while(L.length)await Promise.all(L.splice(0,4).map(uma));await b.close();
