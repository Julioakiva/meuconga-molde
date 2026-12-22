// Desenha todos os quadros da página e grava o vídeo (sem som), dividindo o trabalho entre vários navegadores.
// Uso: node tools/render.js trabalho/<nome>/index.html saida.mp4 [processos=3]
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');const fs=require('fs');
const html=path.resolve(process.argv[2]),out=path.resolve(process.argv[3]),WK=+(process.argv[4]||3),dir=path.dirname(out);
(async()=>{const b=await chromium.launch();const t0=Date.now();let feitos=0,N=0,ult=0;
await Promise.all(Array.from({length:WK},async(_,w)=>{
  const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERRO na página:',e.message));
  await p.goto('file://'+html+'?render');await p.waitForFunction('window.READY',null,{timeout:900000});
  N=await p.evaluate(()=>window.FRAMES);const leve=await p.evaluate(()=>window.ASSETS.visual==='papel'); // o grão do papel pesa: arquivo mais leve para subir pelo celular
  const a=Math.floor(N*w/WK),z=Math.floor(N*(w+1)/WK);
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium',...(leve?['-crf','23','-maxrate','8500k','-bufsize','17M']:['-crf','19','-maxrate','14M','-bufsize','28M']),'-pix_fmt','yuv420p','-r','30',path.join(dir,`seg${w}.mp4`)]);
  for(let f=a;f<z;f++){const d=await p.evaluate(t=>{renderFrame(t);return document.getElementById('c').toDataURL('image/jpeg',.94)},f/30);
    if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
    feitos++;const pc=Math.floor(feitos/N*10);if(pc>ult){ult=pc;console.log(`   vídeo ${pc*10}%  (${Math.round((Date.now()-t0)/1000)}s)`)}}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));}));
await b.close();
fs.writeFileSync(path.join(dir,'lista.txt'),Array.from({length:WK},(_,w)=>`file 'seg${w}.mp4'`).join('\n'));
await new Promise((res,rej)=>{const c=spawn('ffmpeg',['-v','error','-y','-f','concat','-safe','0','-i',path.join(dir,'lista.txt'),'-c','copy',out]);c.on('close',k=>k?rej(new Error('concat')):res())});
for(let w=0;w<WK;w++)fs.unlinkSync(path.join(dir,`seg${w}.mp4`));
console.log(`   vídeo pronto: ${N} quadros em ${Math.round((Date.now()-t0)/1000)}s`)})();
