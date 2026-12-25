const {chromium}=require('playwright');const fs=require('fs');(async()=>{const [,,html,lista,saida]=process.argv;const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERRO',e.message));
await p.goto('file://'+html+'?render&lite');await p.waitForFunction('window.READY',null,{timeout:60000});const L=JSON.parse(fs.readFileSync(lista));
console.log(await p.evaluate(()=>'duração '+DUR));
const d=await p.evaluate(async L=>{window.MEUS=L;return exportAudio('music')},L);fs.writeFileSync(saida,Buffer.from(d,'base64'));await b.close()})();
