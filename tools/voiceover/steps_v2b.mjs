import {chromium} from 'playwright-core'; import {readFileSync,mkdirSync} from 'fs'; import {pathToFileURL} from 'url';
const D='out/ia-2026-v2', N=4, tl=JSON.parse(readFileSync(D+'/timeline.json')); mkdirSync(D+'/st',{recursive:true});
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const U=pathToFileURL('../../html/A evolução da IA em 2026 - v2.html').href;
await Promise.all([...Array(N).keys()].map(async w=>{const p=await b.newPage({viewport:{width:960,height:540}});
 p.on('pageerror',e=>console.log('ERR',e.message)); await p.goto(U,{waitUntil:'load'});
 if(!w){const have=await p.evaluate(()=>slides.map(maxStep)); const want=[];tl.forEach(e=>want[e.slide-1]=e.step); console.log('passos batem:',JSON.stringify(have)==JSON.stringify(want));}
 const W=[5,7,30,64,75,128,214,215,216].filter((_,i)=>i%N==w), a=0, z=tl.length;
 for(let i=0;i<z;i++){ if(i)await p.evaluate(()=>go(1)); if(!W.includes(i))continue; await p.waitForTimeout(1300); await p.screenshot({path:`${D}/st/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:80}); }}));
await b.close();
