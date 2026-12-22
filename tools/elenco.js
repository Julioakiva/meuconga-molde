// Folha do elenco: todos os personagens 3D do canal, com nome, e uma fileira de expressões.
// Uso: node tools/elenco.js saida.jpg
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');const R=path.join(__dirname,'..');
const b64=f=>fs.readFileSync(path.join(R,'fontes',f)).toString('base64');
(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERRO',e.message));
const fl=fs.readdirSync(path.join(R,'fontes')).find(f=>/^lilita.*woff2$/.test(f)),so=fs.readdirSync(path.join(R,'fontes')).find(f=>/^sora.*(700|800|variable|wght).*woff2$/i.test(f))||fs.readdirSync(path.join(R,'fontes')).find(f=>/^sora.*woff2$/i.test(f));
await p.setContent(`<!doctype html><style>@font-face{font-family:L;src:url(data:font/woff2;base64,${b64(fl)})}@font-face{font-family:S;font-weight:100 900;src:url(data:font/woff2;base64,${b64(so)})}</style><canvas id=c width=2160 height=3840></canvas>`);
await p.addScriptTag({path:path.join(R,'elenco/elenco3d.js')});
const u=await p.evaluate(async()=>{await Promise.all([document.fonts.load('40px L'),document.fonts.load('700 20px S')]);const P=ELENCO3D,c=document.getElementById('c'),g=c.getContext('2d');g.scale(2,2);
const LUZ={amb:[.66,.61,.58],sol:[[-.5,-.62,.6],[.62,.54,.42]],contra:[[.8,-.35],[1,.8,.5],.6]};
const G=g.createLinearGradient(0,0,0,1920);G.addColorStop(0,'#f6d9a0');G.addColorStop(.7,'#e9a765');G.addColorStop(1,'#c9733f');g.fillStyle=G;g.fillRect(0,0,1080,1920);
g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';const tit=(t,x,y,s,cor)=>{g.font=s+'px L';g.lineWidth=s*.2;g.strokeStyle='#3a1a10';g.strokeText(t,x,y);g.fillStyle=cor;g.fillText(t,x,y)};
tit('NOSSO ELENCO',540,84,92,'#ffd34d');
const nomes=[],nome=(...a)=>nomes.push(a),escreve=(t,x,y)=>{let z=28;g.font=z+'px L';while(g.measureText(t).width>172){z--;g.font=z+'px L'}const w=g.measureText(t).width+30;g.fillStyle='#7a2a1c';g.beginPath();g.roundRect(x-w/2,y-21,w,42,16);g.fill();g.fillStyle='#fff4dc';g.fillText(t,x,y+1)};
const z=(n,t,g2,o={})=>({n,t,g:g2,...o});
const F=[[z('ze','SEU ZÉ',['-chapeu','malandro']),z('exu','EXU',[{g:'leva',lado:-1,p:[-130,540,150],d:[.70,.46,.4],n:[.05,.15,1],f:'segura',c:.42,peito:.6},{cara:'digno'}],{mao:{e:'chave'}}),z('velho','PRETO VELHO',['peito1','calmo']),z('mae','MÃE DE SANTO',['abre','sorri']),z('dirigente','DIRIGENTE',['explica','calmo'])],
[z('ela','A MOÇA',['peito','feliz']),z('eu','O RAPAZ',['aceno','feliz']),z('dona','A DONA DA VELA',['pensa','duvida']),z('vovo','A VOVÓ',['espera','feliz']),z('filho','O FILHO',['festa','rindo'])],
[z('garcom','O GARÇOM',['-explica','sorri']),z('doutor','O DOUTOR',['cintura','calmo']),z('amiga','A AMIGA',['ombros','duvida']),z('amigo','O AMIGO',['duas','preocupado']),z('viz','A VIZINHA',['cintura','oh'])]];
F.forEach((L,r)=>{const y=[540,944,1358][r],e=.372;L.forEach((a,i)=>{const x=116+i*212;g.fillStyle='rgba(70,24,8,.22)';g.beginPath();g.ellipse(x+6,y-1,74,13,0,0,Math.PI*2);g.fill();P.desenha(g,[{n:a.n,x,y,e,larg:300,f:P.filme('el'+a.n,2,[[0,a.g]],{sem:r*7+i,calma:.5,semPisca:1}),t:1,mao:a.mao}],LUZ);nome(a.t,x,y+34)})});
tit('AS EXPRESSÕES',540,1482,54,'#fff4dc');
['feliz','oh','medo','triste','fechado'].forEach((k,i)=>{const x=116+i*212,y=1640;g.save();g.beginPath();g.roundRect(x-98,y-100,196,212,26);g.clip();g.fillStyle=['#2f8f8a','#e0a92e','#3f4f8f','#6a5a8a','#c2541c'][i];g.fillRect(x-98,y-100,196,212);P.desenha(g,[{n:'ela',x,y:y+735*.62-2,e:.62,larg:170,f:P.filme('ex'+k,2,[[0,[k==='medo'?'recua':k==='fechado'?'reza':'espera',k,{q:[0,0,0],tr:[0,0,0],qr:[0,0,0],cab:[k==='triste'?.16:k==='fechado'?.10:0,0,[.07,-.04,0,.10,0][i]],olhar:k==='triste'?[0,.7]:[0,0]}]]],{sem:3,calma:.3,semPisca:1}),t:1}],LUZ);g.restore();nome(['ALEGRIA','SURPRESA','MEDO','TRISTEZA','FÉ'][i],x,y+140)});
nomes.forEach(a=>escreve(...a));g.font='700 25px S';g.fillStyle='#fff4dc';g.fillText('@meuconga',540,1872);return c.toDataURL('image/jpeg',.9)});
fs.writeFileSync(process.argv[2],Buffer.from(u.split(',')[1],'base64'));console.log(process.argv[2]);await b.close()})();
