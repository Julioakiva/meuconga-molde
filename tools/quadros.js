// Folha de conferência: 3 quadros por cena numa imagem só (+ capa).  Uso: node tools/quadros.js index.html folha.jpg [capa.jpg]
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERRO na página:',e.message));
await p.goto('file://'+path.resolve(process.argv[2])+'?render');await p.waitForFunction('window.READY',null,{timeout:900000});
const r=await p.evaluate(()=>{const SCs=window.ASSETS.cenas,D=window.ASSETS.dur;const ts=[];
  SCs.forEach(s=>{const a=s.t0+.45,z=s.tipo==='final'?D-.15:s.t1-.3,m=s.tipo==='final'?s.voFim:(s.t0+s.t1)/2;[a,m,z].forEach(t=>ts.push(Math.max(0,Math.min(D-.05,t))))});
  const cols=6,tw=270,th=480,rows=Math.ceil(ts.length/cols);const sh=document.createElement('canvas');sh.width=cols*tw;sh.height=rows*th;const x=sh.getContext('2d');x.fillStyle='#111';x.fillRect(0,0,sh.width,sh.height);
  ts.forEach((t,i)=>{renderFrame(t);const cx=(i%cols)*tw,cy=Math.floor(i/cols)*th;x.drawImage(document.getElementById('c'),cx,cy,tw,th);x.fillStyle='rgba(0,0,0,.6)';x.fillRect(cx,cy,92,30);x.fillStyle='#c6f24e';x.font='700 20px sans-serif';x.fillText(t.toFixed(1)+'s',cx+8,cy+22)});
  const sheet=sh.toDataURL('image/jpeg',.85);
  const g0=SCs[0];const tc=g0.tipo==='papel'?g0.t1-.25:g0.tipo==='gancho'&&g0.t_palavra!=null?Math.min(g0.t1-.1,(g0.riscar?g0.t_risco:g0.t_palavra)+.6):Math.min(D-.1,1.5);renderFrame(tc);
  return {sheet,capa:document.getElementById('c').toDataURL('image/jpeg',.92)}});
fs.writeFileSync(process.argv[3],Buffer.from(r.sheet.split(',')[1],'base64'));if(process.argv[4])fs.writeFileSync(process.argv[4],Buffer.from(r.capa.split(',')[1],'base64'));
await b.close()})();
