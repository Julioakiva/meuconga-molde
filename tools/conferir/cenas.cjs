// Salva o começo e o fim de cada cena de uma página, para mede.py e salto.py.  Uso: node cenas.cjs index.html cenas.json
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(process.argv[2])+'?render');await p.waitForFunction('window.READY',null,{timeout:120000});
const r=await p.evaluate(()=>{renderFrame(0);return FOLHA.map(f=>[f.n,f.t0,f.t1])});fs.writeFileSync(process.argv[3],JSON.stringify(r));console.log(r.length,'cenas');await b.close()})();
