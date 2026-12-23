// exporta a mixagem e as partes (voz, música+efeitos) para medir
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERRO',e.message));p.on('console',m=>{const t=m.text();if(!/GPU stall/.test(t))console.log('[página]',t)});
await p.goto('file://'+path.resolve(process.argv[2])+'?render&lite');await p.waitForFunction('window.READY',null,{timeout:120000});
const ev=await p.evaluate(()=>BARRO.eventos().map(e=>[+e[0].toFixed(2),e[1],e[2]]).sort((a,b)=>a[0]-b[0]));fs.writeFileSync(process.argv[3]+'-eventos.json',JSON.stringify(ev));console.log(ev.length,'sons;',ev.filter(e=>!(e[0]>=0)).length,'com tempo inválido');
for(const m of (process.argv[4]||'tudo,music').split(',')){const d=await p.evaluate(m=>exportAudio(m==='tudo'?'':m),m);fs.writeFileSync(process.argv[3]+'-'+m+'.wav',Buffer.from(d,'base64'));console.log(m,'ok')}
await b.close()})();
