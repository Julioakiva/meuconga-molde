// Folha de cenas do visual "barro": uma imagem parada por cena, com número, segundo e a frase falada.
// Uso: node tools/folha.js index.html folha.jpg ["título"] [--so 3,7] [--col 4] [--larg 380] [--capa capa.jpg]
//      node tools/folha.js index.html --capa capa.jpg     -> só a capa (a cena "capa" do pacote; se ele não tiver, o primeiro quadro)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const A=process.argv.slice(2),op=n=>{const i=A.indexOf(n);return i<0?null:A[i+1]};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERRO na página:',e.message));p.on('console',m=>{if(m.type()==='warning'||m.type()==='error')console.log('aviso:',m.text().slice(0,200))});
await p.goto('file://'+path.resolve(A[0])+'?render');await p.waitForFunction('window.READY',null,{timeout:900000});
if(op('--capa')){const d=await p.evaluate(()=>{render(0);if(typeof BARRO!=='undefined'&&BARRO.fotoCapa)BARRO.fotoCapa();return document.getElementById('c').toDataURL('image/jpeg',.93)});fs.writeFileSync(op('--capa'),Buffer.from(d.split(',')[1],'base64'))}
if(A[1].startsWith('--')){await b.close();return}
const r=await p.evaluate(async({tit,so,col,larg})=>{await Promise.all(['400','600','800'].map(w=>document.fonts.load(w+' 20px Sora')));const F=(render(0),window.FOLHA).filter(f=>!so||so.includes(f.n)),cw=larg,ch=Math.round(larg*16/9),tx=104,m=14,cab=tit?92:0,rows=Math.ceil(F.length/col),S=document.createElement('canvas');S.width=col*(cw+m)+m;S.height=cab+rows*(ch+tx+m)+m;const x=S.getContext('2d');x.imageSmoothingQuality='high';x.fillStyle='#17141c';x.fillRect(0,0,S.width,S.height);
  if(tit){x.fillStyle='#ffd34d';x.font='800 42px Sora';x.textBaseline='middle';x.fillText(tit,m+4,52)}
  F.forEach((f,i)=>{render(f.t);const X=m+(i%col)*(cw+m),Y=cab+Math.floor(i/col)*(ch+tx+m);x.drawImage(document.getElementById('c'),X,Y,cw,ch);x.fillStyle='#ffd34d';x.font='800 26px Sora';x.textBaseline='alphabetic';x.fillText(String(f.n),X+4,Y+ch+32);x.fillStyle='#a79fb5';x.font='600 19px Sora';x.fillText(f.t0.toFixed(0)+'s a '+f.t1.toFixed(0)+'s',X+44,Y+ch+31);x.fillStyle='#f3edf7';x.font='400 20px Sora';
    const ws=(f.fala||f.nota||'(sem fala: só tambor e relógio)').split(' ');let l='',n=0;ws.forEach((w,j)=>{const z=l?l+' '+w:w;if(x.measureText(z).width>cw-8&&l){if(n<2)x.fillText(l,X+4,Y+ch+60+n*26);n++;l=w}else l=z});if(n<2)x.fillText(l,X+4,Y+ch+60+n*26)});
  return {folha:S.toDataURL('image/jpeg',.88)}},{tit:A[2]&&!A[2].startsWith('--')?A[2]:null,so:op('--so')?op('--so').split(',').map(Number):null,col:+(op('--col')||4),larg:+(op('--larg')||380)});
fs.writeFileSync(A[1],Buffer.from(r.folha.split(',')[1],'base64'));await b.close()})();
