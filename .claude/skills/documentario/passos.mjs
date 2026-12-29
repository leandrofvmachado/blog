// Fotografa todo passo do deck e monta folhas de 24. Uso: node passos.mjs <pasta do filme>
import {createRequire} from 'module'; import {readFileSync,mkdirSync} from 'fs'; import {pathToFileURL} from 'url'; import {execFileSync} from 'child_process';
const {chromium}=createRequire('/home/leandro-machado/Documents/projects/blog/tools/voiceover/x.js')('playwright-core');
const D=process.argv[2],N=4,tl=JSON.parse(readFileSync(D+'/timeline.json')),U=pathToFileURL(readFileSync(D+'/deck.txt','utf8')).href; mkdirSync(D+'/st',{recursive:true});
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
await Promise.all([...Array(N).keys()].map(async w=>{const p=await b.newPage({viewport:{width:960,height:540}});
 p.on('pageerror',e=>console.log('ERRO',e.message)); await p.goto(U,{waitUntil:'load'});
 if(!w){const h=await p.evaluate(()=>slides.map(maxStep)),q=[];tl.forEach(e=>q[e.slide-1]=e.step);console.log('passos batem:',JSON.stringify(h)==JSON.stringify(q))}
 const a=Math.floor(tl.length*w/N),z=Math.floor(tl.length*(w+1)/N);
 for(let i=0;i<z;i++){if(i)await p.evaluate(()=>go(1));if(i<a)continue;await p.waitForTimeout(1900);await p.screenshot({path:`${D}/st/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:80})}}));
await b.close();
execFileSync('ffmpeg',['-nostdin','-y','-v','error','-start_number','0','-i',D+'/st/%03d.jpg','-frames:v',String(tl.length),'-vf','scale=480:-2,tile=4x6',D+'/st/folha-%d.jpg']);
