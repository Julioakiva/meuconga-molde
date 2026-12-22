// Gera o som do vídeo (narração + trilha + efeitos) num arquivo WAV.  Uso: node tools/audio.js index.html saida.wav [music|semtrilha]   (music = sem a voz; semtrilha = voz e efeitos, sem a música)
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERRO na página:',e.message));
await p.goto('file://'+path.resolve(process.argv[2])+'?render&lite');await p.waitForFunction('window.READY',null,{timeout:900000});
const t0=Date.now();const d=await p.evaluate(m=>exportAudio(m),process.argv[4]||'');require('fs').writeFileSync(process.argv[3],Buffer.from(d,'base64'));
console.log(`   som pronto em ${Math.round((Date.now()-t0)/1000)}s`);await b.close()})();
