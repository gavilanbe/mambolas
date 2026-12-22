// uso: node tools/prueba.mjs guion.js  (el guion exporta async (J)=>{})
import {createRequire} from 'module';import {pathToFileURL} from 'url';import fs from 'fs';import path from 'path';
const req=createRequire(process.env.PUP||'/Users/nahuelgavilanbernal/dev/sideprojects/nahu-gavi-siesta/package.json');const pup=req('puppeteer-core');
const b=await pup.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new',args:['--mute-audio','--allow-file-access-from-files']});
const p=await b.newPage();await p.setViewport({width:720,height:480});const err=[];p.on('pageerror',e=>{err.push(e.stack||e.message)});p.on('console',m=>{if(m.type()==='error')err.push(m.text())});
await p.goto(pathToFileURL(path.resolve('dist/mambolas.html')).href);
try{await p.waitForFunction('window.LISTO===true',{timeout:20000})}catch(e){console.log('NO ARRANCA',err.join('\n'));process.exit(1)}
await p.evaluate(()=>{MANUAL=true;MUDO=true});
const J={p,err,ev:(f,...a)=>p.evaluate(f,...a),pasos:n=>p.evaluate(n=>{for(let i=0;i<n;i++)paso();pinta()},n),foto:async n=>{const d=await p.evaluate(()=>{pinta();const c=document.createElement('canvas');c.width=720;c.height=480;const x=c.getContext('2d');x.imageSmoothingEnabled=false;x.drawImage(buf,0,0,720,480);return c.toDataURL()});fs.writeFileSync(`shots/${n}.png`,Buffer.from(d.split(',')[1],'base64'))}};
const t=setTimeout(()=>{console.log('TIEMPO',err.slice(0,3));process.exit(2)},+(process.env.TOPE||90)*1000);
try{await (await import(pathToFileURL(path.resolve(process.argv[2])).href)).default(J)}catch(e){console.log('FALLO',e.message)}
console.log('errores:',err.length,[...new Set(err)].slice(0,6).join('\n---\n'));clearTimeout(t);process.exit(0);
