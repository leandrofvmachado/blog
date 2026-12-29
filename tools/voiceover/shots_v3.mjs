import {chromium} from 'playwright-core';
const T={'calendly': '2065295911677460584', 'g4': '2065771522145329191', 'tresdias': '2066703734818681147', 'mae': '2125784108844683275', 'radio': '2100608983492862201', 'primeagen': '2122053127130222881', 'maevale': '2123589569337815382'};
const out=process.argv[2]; const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
const E=Object.entries(T);for(let q=0;q<E.length;q+=2)await Promise.all(E.slice(q,q+2).map(async([n,id])=>{try{const p=await b.newPage({viewport:{width:620,height:1400},deviceScaleFactor:2.5});
 await p.goto(`https://platform.twitter.com/embed/Tweet.html?id=${id}&theme=dark&dnt=true&hideThread=true&lang=pt`,{waitUntil:'load',timeout:45000});
 const e=await p.waitForSelector('article',{timeout:15000}); await new Promise(r=>setTimeout(r,5000)); await e.screenshot({path:`${out}/${n}.png`}); const bb=await e.boundingBox(); console.log(n,Math.round(bb.width),Math.round(bb.height)); await p.close()}catch(x){console.log(n,'FAIL',x.message.slice(0,90))}}));
await b.close();
