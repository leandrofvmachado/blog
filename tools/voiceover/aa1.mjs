import {chromium} from 'playwright-core';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const p=await b.newPage({viewport:{width:1500,height:1000},deviceScaleFactor:1});
const T=process.env.CLAUDE_JOB_DIR+'/tmp/';
for(const [n,u] of [['trends','https://artificialanalysis.ai/trends'],['models','https://artificialanalysis.ai/models?models=claude-opus-5-6%2Cgpt-6-3-astra']]){
 await p.goto(u,{waitUntil:'domcontentloaded',timeout:40000}); await p.waitForTimeout(6000);
 console.log(n,p.url(),await p.title()); console.log((await p.evaluate(()=>[...document.querySelectorAll('h1,h2,h3')].map(e=>e.innerText.trim()).filter(Boolean).slice(0,45).join(' | '))));
 console.log(await p.evaluate(()=>[...document.querySelectorAll('button,[role=combobox]')].map(e=>(e.innerText||e.getAttribute('aria-label')||'').trim().replace(/\s+/g,' ')).filter(x=>/model|select|open|weights|price|cost/i.test(x)).slice(0,30).join(' | ')));
 await p.screenshot({path:T+'aa_'+n+'.png'}); }
await b.close();
