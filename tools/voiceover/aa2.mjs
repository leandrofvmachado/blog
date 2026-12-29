import {chromium} from 'playwright-core'; import {writeFileSync} from 'fs';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const T=process.env.CLAUDE_JOB_DIR+'/tmp/';
const go=async(n,u,hs)=>{const p=await b.newPage({viewport:{width:1500,height:1100}}); await p.goto(u,{waitUntil:'domcontentloaded',timeout:40000}); await p.waitForTimeout(5000);
 writeFileSync(T+n+'.html',await p.content());
 for(const [k,h] of Object.entries(hs)){ const e=p.locator('h2,h3',{hasText:h}).first(); try{await e.scrollIntoViewIfNeeded({timeout:5000}); await p.waitForTimeout(1500); await p.evaluate(y=>scrollBy(0,y),(await e.boundingBox()).y-80); await p.waitForTimeout(1500); await p.screenshot({path:T+'aa_'+k+'.png'});}catch(x){console.log(k,x.message.slice(0,80))}}
 await p.close();};
const m='gpt-5-2,claude-opus-4-6,gemini-3-1-pro-preview,kimi-k2-5,claude-opus-5-6,gpt-6-3-astra,claude-fable-5-2,kimi-k3-1-pro,deepseek-v4-pro'.split(',').join('%2C');
await Promise.all([go('trends','https://artificialanalysis.ai/trends',{prog:/Progress Index, Over Time/,own:/Open Weights vs. Proprietary/}),
 go('models','https://artificialanalysis.ai/models?models='+m,{ii:/^Artificial Analysis Intelligence Index$/,cost:/^Cost per Intelligence Index Task$/,price:/^Pricing: Cache Hit/,sc:/^Intelligence Index vs. Cost per Task$/})]);
await b.close();
