// Desenha todos os quadros da página e grava o vídeo (sem som), dividindo o trabalho entre vários navegadores.
// Uso: node tools/render.js trabalho/<nome>/index.html saida.mp4 [processos=4] [--cenas 3,7]
// O vídeo é feito em partes (uma ou mais por cena), guardadas em <pasta da saída>/partes. Com --cenas, só essas cenas são refeitas.
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');const fs=require('fs');
const arg=process.argv.slice(2),ci=arg.indexOf('--cenas'),SO=ci>=0?arg.splice(ci,2)[1].split(',').map(Number):null;
const html=path.resolve(arg[0]),out=path.resolve(arg[1]),WK=+(arg[2]||4),dir=path.dirname(out),pd=path.join(dir,'partes'),ficha=path.join(pd,'partes.json'),TAM=30;
const ffmpeg=a=>new Promise((res,rej)=>{const c=spawn('ffmpeg',['-v','error','-y',...a],{stdio:['ignore','inherit','inherit']});c.on('close',k=>k?rej(new Error('ffmpeg parou com erro '+k)):res())});
const abre=async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERRO na página:',e.message));
  await p.goto('file://'+html+'?render');await p.waitForFunction('window.READY',null,{timeout:900000});return {b,p}};
(async()=>{const t0=Date.now(),seg=()=>Math.round((Date.now()-t0)/1000);const pgs=Array.from({length:WK},abre),um=await pgs[0]; // abrem todos juntos: nos estilos antigos, só carregar a página leva mais de um minuto
  const {N,leve,cenas}=await um.p.evaluate(()=>({N:window.FRAMES,leve:window.ASSETS.visual==='papel',cenas:(window.FOLHA||[]).map(s=>[s.n,Math.ceil((s.t0-1e-6)*30)])})); // o grão do papel pesa: arquivo mais leve para subir pelo celular
  if(!cenas.length)cenas.push([1,0]);
  const partes=[];cenas.forEach(([n,a],i)=>{const z=i<cenas.length-1?cenas[i+1][1]:N,k=Math.max(1,Math.round((z-a)/TAM));for(let j=0;j<k;j++){const f0=a+Math.round((z-a)*j/k),f1=a+Math.round((z-a)*(j+1)/k);partes.push({n,f0,f1,arq:`c${String(n).padStart(2,'0')}-${String(f0).padStart(5,'0')}-${f1}.mp4`})}});
  let velho={custo:{}};try{velho=JSON.parse(fs.readFileSync(ficha))}catch(e){}
  if(!SO)fs.rmSync(pd,{recursive:true,force:true});fs.mkdirSync(pd,{recursive:true});
  const custo=velho.custo||{},falta=partes.filter(q=>!SO||SO.includes(q.n)||!fs.existsSync(path.join(pd,q.arq))),total=falta.reduce((s,q)=>s+q.f1-q.f0,0);
  falta.sort((a,b)=>((custo[a.n]||0)-(custo[b.n]||0))||a.f0-b.f0); // tira do fim da fila: as cenas mais pesadas vão primeiro
  let feitos=0,ult=0;const gasto={};
  await Promise.all(pgs.map(async pg=>{const {b,p}=await pg;
    while(falta.length){const q=falta.pop(),ini=Date.now(),tmp=path.join(pd,'_'+q.arq);
      const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-r','30','-threads','1',tmp],{stdio:['pipe','inherit','inherit']});
      for(let f=q.f0;f<q.f1;f++){const d=await p.evaluate(t=>{renderFrame(t);return document.getElementById('c').toDataURL('image/jpeg',.94)},f/30);
        if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
        feitos++;const pc=Math.floor(feitos/total*10);if(pc>ult){ult=pc;console.log(`   vídeo ${pc*10}%  (${seg()}s)`)}}
      ff.stdin.end();await new Promise(r=>ff.on('close',r));fs.renameSync(tmp,path.join(pd,q.arq));const g=gasto[q.n]||(gasto[q.n]=[0,0]);g[0]+=Date.now()-ini;g[1]+=q.f1-q.f0}
    await b.close()}));
  for(const n in gasto)custo[n]=Math.round(gasto[n][0]/gasto[n][1]);
  const usa=new Set(partes.map(q=>q.arq));for(const f of fs.readdirSync(pd))if(f.endsWith('.mp4')&&!usa.has(f))fs.unlinkSync(path.join(pd,f)); // sobras de tempos antigos
  fs.writeFileSync(ficha,JSON.stringify({N,custo}));const lista=path.join(pd,'lista.txt');fs.writeFileSync(lista,partes.map(q=>`file '${q.arq}'`).join('\n'));
  const teto=Math.min(12000,Math.floor(64e6*8/(N/30)/1000-260)); // o arquivo com som fica abaixo de 70 MB (limite do TikTok no Android: 72 MB)
  await ffmpeg(['-f','concat','-safe','0','-i',lista,'-c:v','libx264','-preset','medium',...(leve?['-crf','23','-maxrate','8500k','-bufsize','17M']:['-crf','20','-maxrate',teto+'k','-bufsize',2*teto+'k']),'-pix_fmt','yuv420p','-r','30','-frames:v',String(N),'-movflags','+faststart',out]);
  console.log(`   vídeo pronto: ${total} de ${N} quadros desenhados em ${seg()}s`)})().catch(e=>{console.error(e);process.exit(1)});
