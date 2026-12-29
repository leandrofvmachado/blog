import {chromium} from 'playwright-core';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const p=await b.newPage({viewport:{width:1100,height:900},deviceScaleFactor:2});
await p.goto('https://openrouter.ai/state-of-ai/2026',{waitUntil:'domcontentloaded',timeout:40000}); await p.waitForTimeout(4000);
const e=p.locator('p',{hasText:'in interactive roleplay, Claude Sonnet 4.5 still led spend'}).first(); await e.scrollIntoViewIfNeeded();
await e.evaluate(n=>{const s='in interactive roleplay, Claude Sonnet 4.5 still led spend at 17% more than a year after launch'; const w=document.createTreeWalker(n,4); let t; while(t=w.nextNode()){const i=t.data.indexOf(s); if(i>=0){const r=document.createRange(); r.setStart(t,i); r.setEnd(t,i+s.length); const m=document.createElement('mark'); m.style.background='#ffe27a'; m.style.color='inherit'; r.surroundContents(m); break}}});
await p.waitForTimeout(500); await e.screenshot({path:'../../html/media/ia2026/or_roleplay.png'}); console.log(await e.innerText()); await b.close();
