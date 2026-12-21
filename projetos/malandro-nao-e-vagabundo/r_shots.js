const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('console',m=>{if(!m.text().startsWith('[')||1)console.log('LOG',m.text())});p.on('pageerror',e=>console.log('ERR',e.message));
const lite=process.argv[3]==='lite';require('fs').mkdirSync(__dirname+'/shots',{recursive:true});
await p.goto('file://'+__dirname+'/index.html?render'+(lite?'&lite':''));await p.waitForFunction('window.READY',null,{timeout:600000});
const ts=(process.argv[2]||'1').split(',').map(Number);
for(const t of ts){const t0=Date.now();const d=await p.evaluate(t=>{renderFrame(t);return document.getElementById('c').toDataURL('image/jpeg',.85)},t);
require('fs').writeFileSync(`${__dirname}/shots/f_${t}.jpg`,Buffer.from(d.split(',')[1],'base64'));console.log(t,Date.now()-t0,'ms')}
await b.close()})();
