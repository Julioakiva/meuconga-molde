const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log('LOG',m.text()));
await p.goto('file://'+__dirname+'/index.html?render&lite');await p.waitForFunction('window.READY',null,{timeout:900000});
const t0=Date.now();const d=await p.evaluate(m=>exportAudio(m),process.argv[2]||'');require('fs').writeFileSync(process.argv[3]||'audio.wav',Buffer.from(d,'base64'));console.log('audio ms',Date.now()-t0);await b.close()})();
