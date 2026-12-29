// Posts do X em PNG + texto. Uso: node posts.mjs <pasta> nome=id ...   (3 por vez: em paralelo maior o embed falha)
import {createRequire} from 'module'; import {appendFileSync} from 'fs';
const {chromium}=createRequire('/home/leandro-machado/Documents/projects/blog/tools/voiceover/x.js')('playwright-core');
const [out,...a]=process.argv.slice(2), E=a.map(x=>x.split('=')), b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
await Promise.all([0,1,2].map(async w=>{for(let i=w;i<E.length;i+=3){const [n,id]=E[i],p=await b.newPage({viewport:{width:620,height:1400},deviceScaleFactor:2.5});
 try{await p.goto(`https://platform.twitter.com/embed/Tweet.html?id=${id}&theme=dark&dnt=true&hideThread=true&lang=pt`,{waitUntil:'load',timeout:30000});
  const e=await p.waitForSelector('article',{timeout:12000}); await p.waitForTimeout(3500); await e.screenshot({path:`${out}/${n}.png`});
  appendFileSync(out+'/textos.txt',`${n} ${id} | ${(await e.innerText()).replace(/\s+/g,' ').slice(0,420)}${await p.$('video')?' [VID]':''}\n`)}catch(x){appendFileSync(out+'/textos.txt',`${n} ${id} FAIL ${x.message.slice(0,60)}\n`)} await p.close()}}));
await b.close();
