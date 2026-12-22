// Rascunho do visual "colagem de papel" (9 cenas paradas). Uso: node rascunhos/antes-de-dormir/quadros.js [cenas, ex.: 0,3] [pasta de saída]
const {chromium}=require('playwright');const fs=require('fs');const S=__dirname+'/';const M=require('path').resolve(__dirname,'../..')+'/';const SAIDA=(process.argv[3]||'/tmp/quadros')+'/';fs.mkdirSync(SAIDA,{recursive:true});
const b=f=>fs.readFileSync(f).toString('base64');
const IM={mulher:S+'mulher.webp',homem:S+'homem.webp',velho:S+'velho.webp',velha:S+'velha.webp'};
function pagina(IMGS){
const W=1080,H=1920,C={creme:'#efe3c8',branco:'#fbf6e9',tinta:'#17110f',verm:'#d33c20',most:'#e6ab3c',azul:'#17324f',noite:'#0f1c2e',luz:'#a9cdf2'};
let sem=7;const rnd=()=>{sem=sem+0x6D2B79F5|0;let t=Math.imul(sem^sem>>>15,1|sem);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const semente=n=>{sem=n*7919+13};const lim=(x,a=0,b=1)=>x<a?a:x>b?b:x;
const novo=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';return [c,g]};
const cv=document.getElementById('c'),g=cv.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';
let TEX;
function textura(){const [c,k]=novo();const d=k.createImageData(W,H),p=d.data;for(let i=0;i<p.length;i+=4){const n=128+(rnd()-.5)*46;p[i]=p[i+1]=p[i+2]=n;p[i+3]=255}k.putImageData(d,0,0);
  for(let i=0;i<2600;i++){const x=rnd()*W,y=rnd()*H,a=rnd()*6.28,l=8+rnd()*34;k.strokeStyle=rnd()<.5?'rgba(255,255,255,.16)':'rgba(0,0,0,.13)';k.lineWidth=.6+rnd();k.beginPath();k.moveTo(x,y);k.quadraticCurveTo(x+Math.cos(a)*l*.5+(rnd()-.5)*8,y+Math.sin(a)*l*.5+(rnd()-.5)*8,x+Math.cos(a)*l,y+Math.sin(a)*l);k.stroke()}
  for(let i=0;i<26;i++){const x=rnd()*W,y=rnd()*H,r=140+rnd()*320,G=k.createRadialGradient(x,y,0,x,y,r),v=rnd()<.5;G.addColorStop(0,v?'rgba(255,255,255,.07)':'rgba(0,0,0,.08)');G.addColorStop(1,'rgba(0,0,0,0)');k.fillStyle=G;k.fillRect(0,0,W,H)}TEX=c}
const fundo=cor=>{g.globalAlpha=1;g.fillStyle=cor;g.fillRect(0,0,W,H)};
const acaba=()=>{g.save();g.globalCompositeOperation='soft-light';g.globalAlpha=.85;g.drawImage(TEX,0,0);g.restore();const V=g.createRadialGradient(540,900,620,540,960,1250);V.addColorStop(0,'rgba(0,0,0,0)');V.addColorStop(1,'rgba(0,0,0,.30)');g.fillStyle=V;g.fillRect(0,0,W,H)};
// contorno cortado à tesoura: divide as arestas e desloca de leve
const corta=(ps,j=2.4,passo=46)=>{const o=[];ps.forEach((a,i)=>{const b=ps[(i+1)%ps.length],n=Math.max(1,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/passo));for(let k=0;k<n;k++)o.push([a[0]+(b[0]-a[0])*k/n+(k?(rnd()-.5)*j*2:0),a[1]+(b[1]-a[1])*k/n+(k?(rnd()-.5)*j*2:0)])});return o};
const trilho=(k,ps)=>{k.beginPath();ps.forEach(([x,y],i)=>i?k.lineTo(x,y):k.moveTo(x,y));k.closePath()};
const curva=(f,n=40)=>Array.from({length:n},(_,i)=>f(i/n));
function papel(ps,cor,{x=0,y=0,a=0,e=1,s=1,j=2.4,borda=null,dentro=null}={}){const q=corta(ps,j);g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);
  if(s){g.save();g.shadowColor='rgba(0,0,0,.42)';g.shadowBlur=22*s;g.shadowOffsetX=7*s;g.shadowOffsetY=13*s;g.fillStyle=borda||cor;trilho(g,q);g.fill();g.restore()}
  if(borda){g.fillStyle=borda;g.strokeStyle=borda;g.lineWidth=14;g.lineJoin='round';trilho(g,q);g.fill();g.stroke()}
  g.fillStyle=cor;trilho(g,q);g.fill();if(dentro){g.save();trilho(g,q);g.clip();dentro();g.restore()}
  g.lineWidth=2.5;g.strokeStyle='rgba(255,255,255,.22)';trilho(g,q);g.stroke();g.restore()}
const ret=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h]];
const bola=(r,n=44)=>curva(u=>[Math.cos(u*6.2832)*r,Math.sin(u*6.2832)*r],n);
// foto recortada, impressa em retícula
function foto(im,{x,y,k,corte=1,tinta=[23,17,15],papelCor='#f7efdc',cel=11,cont=[20,205],gama=.9,a=0,borda=14,claro=false,topo=0}){
  const w=Math.ceil(im.width*k)+80,h=Math.ceil(im.height*k*(corte-topo))+80,[f,q]=novo(w,h);q.drawImage(im,0,im.height*topo,im.width,im.height*(corte-topo),40,40,im.width*k,im.height*k*(corte-topo));
  const d=q.getImageData(0,0,w,h),p=d.data,[m,mk]=novo(w,h),md=mk.createImageData(w,h),mp=md.data,R=papelCor.match(/\w\w/g).map(v=>parseInt(v,16)),ca=Math.cos(.785)*6.2832/cel,sa=Math.sin(.785)*6.2832/cel;
  for(let yy=0;yy<h;yy++)for(let xx=0;xx<w;xx++){const i=(yy*w+xx)*4,al=lim((p[i+3]/255-.42)/.16);mp[i]=R[0];mp[i+1]=R[1];mp[i+2]=R[2];mp[i+3]=al*255;if(!al){p[i+3]=0;continue}
    const L=Math.pow(lim((.299*p[i]+.587*p[i+1]+.114*p[i+2]-cont[0])/(cont[1]-cont[0])),gama),D=claro?L:1-L,s=(Math.cos(xx*ca+yy*sa)+Math.cos(-xx*sa+yy*ca))/4+.5;p[i]=tinta[0];p[i+1]=tinta[1];p[i+2]=tinta[2];p[i+3]=255*lim((s-(1-D))*cel*.8+.5)*al}
  q.putImageData(d,0,0);mk.putImageData(md,0,0);g.save();g.translate(x,y);g.rotate(a);const X=-w/2,Y=-h+40;
  if(borda){const [bo,bk]=novo(w,h);for(let i=0;i<24;i++)bk.drawImage(m,borda*Math.cos(i/24*6.283),borda*Math.sin(i/24*6.283));bk.globalCompositeOperation='source-in';bk.fillStyle=C.branco;bk.fillRect(0,0,w,h);g.save();g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=24;g.shadowOffsetX=8;g.shadowOffsetY=12;g.drawImage(bo,X,Y);g.restore()}
  g.drawImage(m,X,Y);g.drawImage(f,X,Y);g.restore()}
// letras recortadas, cada uma um pouco torta
function letras(t,x,y,tam,cor,{al='left',s=1,giro=1.6}={}){g.save();g.font=`400 ${tam}px Anton`;g.textBaseline='alphabetic';let w=[...t].reduce((a,c)=>a+g.measureText(c).width,0);let X=al==='center'?x-w/2:al==='right'?x-w:x;
  for(const c of t){const cw=g.measureText(c).width;g.save();g.translate(X+cw/2,y+(rnd()-.5)*tam*.035);g.rotate((rnd()-.5)*giro*2*Math.PI/180);if(s){g.shadowColor='rgba(0,0,0,.4)';g.shadowBlur=tam*.06;g.shadowOffsetX=tam*.02;g.shadowOffsetY=tam*.045}g.fillStyle=cor;g.textAlign='center';g.fillText(c,0,0);g.restore();X+=cw}g.restore();return w}
const cabe=(t,larg,max)=>{g.font='400 100px Anton';return Math.min(max,100*larg/g.measureText(t).width)};
function tira(t,x,y,tam,cp,ct,a=0){g.font=`400 ${tam}px Anton`;const w=g.measureText(t).width+tam*.8,h=tam*1.5;papel(ret(-w/2,-h/2,w,h),cp,{x,y,a,j:3});g.save();g.translate(x,y);g.rotate(a);g.font=`400 ${tam}px Anton`;g.textAlign='center';g.textBaseline='middle';g.fillStyle=ct;g.fillText(t,0,tam*.04);g.restore()}
const legenda=t=>tira(t,520,1545,58,C.branco,C.tinta,-.012);
function xis(x,y,r,cor=C.tinta){[[.78,1],[-.78,1]].forEach(([a])=>papel([[-r,-r*.11],[r,-r*.15],[r*1.02,r*.10],[-r*.98,r*.14]],cor,{x,y,a,j:4}))}
const numero=(n,cor,x,y,tam)=>letras(n,x,y,tam,cor,{al:'center',giro:1,s:1.2});
/* objetos de papel */
const mao=[[-62,-300],[-105,-90],[-150,60],[-160,152],[-122,160],[-88,42],[-84,70],[-94,234],[-50,242],[-36,60],[-28,270],[18,272],[15,56],[62,234],[102,220],[68,20],[80,-58],[160,12],[196,88],[230,62],[190,-52],[112,-170],[80,-300],[128,-1300],[-140,-1300]];
const vestido=[[-62,0],[-135,22],[-222,150],[-152,190],[-116,128],[-96,330],[-190,620],[-262,900],[-130,922],[0,906],[130,922],[262,900],[190,620],[96,330],[116,128],[152,190],[222,150],[135,22],[62,0],[34,46],[0,58],[-34,46]];
const balao=(w,h)=>[...curva(u=>{const a=u*6.2832,c=Math.cos(a),s=Math.sin(a);return [Math.sign(c)*Math.pow(Math.abs(c),.55)*w/2,Math.sign(s)*Math.pow(Math.abs(s),.55)*h/2]},36)];
const retR=(x,y,w,h,r)=>[[x+w-r,y+r,-90],[x+w-r,y+h-r,0],[x+r,y+h-r,90],[x+r,y+r,180]].flatMap(([a,b,o])=>[0,22,45,68,90].map(d=>{const z=(o+d)*Math.PI/180;return [a+Math.cos(z)*r,b+Math.sin(z)*r]}));
function celular(x,y,a,e){papel(retR(-172,-330,344,660,48),C.tinta,{x,y,a,e,j:.6,borda:C.branco,dentro:()=>{const G=g.createLinearGradient(0,-300,0,300);G.addColorStop(0,'#e6f1ff');G.addColorStop(1,'#8fbdf0');g.fillStyle=G;g.beginPath();g.roundRect(-150,-304,300,608,26);g.fill();g.fillStyle='rgba(23,50,79,.88)';[[-122,-262,60,60],[-46,-250,150,18],[-46,-220,100,14],[-122,-180,244,150],[-122,-2,60,60],[-46,10,150,18],[-46,40,80,14],[-122,80,244,180]].forEach(r=>g.fillRect(...r))}})}
function lua(x,y,r){papel(bola(r),C.creme,{x,y,j:3,dentro:()=>{g.fillStyle='rgba(23,17,15,.16)';for(let yy=-r;yy<r;yy+=11)for(let xx=-r;xx<r;xx+=11){const q=(xx*.6+yy*.8)/r+.55,z=lim(q)*4.6;if(z>.5){g.beginPath();g.arc(xx+((yy/11)%2?5.5:0),yy,z,0,7);g.fill()}}}})}
function atabaque(x,y,e,a=0){papel([[-175,0],[-190,90],[-172,380],[-112,760],[112,760],[172,380],[190,90],[175,0]],C.verm,{x,y,e,a,dentro:()=>{g.fillStyle=C.tinta;g.fillRect(-220,96,440,26);g.fillRect(-220,430,440,26);g.fillStyle=C.creme;for(let i=0;i<7;i++){g.beginPath();g.moveTo(-196+i*56,428);g.lineTo(-168+i*56,300);g.lineTo(-140+i*56,428);g.fill()}g.strokeStyle=C.creme;g.lineWidth=7;g.beginPath();for(let i=0;i<13;i++)g.lineTo(-192+i*32,i%2?122:262);g.stroke()}});papel(curva(u=>[Math.cos(u*6.2832)*184,Math.sin(u*6.2832)*46],40),C.branco,{x,y,e,a,s:.4})}
function vela(x,y,e){papel(ret(-42,0,84,330),C.branco,{x,y,e});papel([[0,-150],[34,-70],[40,-26],[22,0],[-22,0],[-40,-26],[-30,-76]],C.most,{x,y:y-8*e,e,s:.3});papel([[0,-88],[16,-40],[12,-8],[-12,-8],[-16,-40]],C.verm,{x,y:y-8*e,e,s:0})}
const nota=(t,x,y,a,cp=C.branco,ct=C.tinta,tam=76)=>tira(t,x,y,tam,cp,ct,a);
const I=IMGS.im;
const estrelas=(n,x0,y0,x1,y1)=>{for(let i=0;i<n;i++)papel([[0,-9],[3,-3],[9,0],[3,3],[0,9],[-3,3],[-9,0],[-3,-3]],C.creme,{x:x0+rnd()*(x1-x0),y:y0+rnd()*(y1-y0),e:.6+rnd(),s:0})};
const brilho=(x,y,r,cor)=>{const G=g.createRadialGradient(x,y,20,x,y,r);G.addColorStop(0,cor);G.addColorStop(1,cor.replace(/[\d.]+\)$/,'0)'));g.fillStyle=G;g.fillRect(0,0,W,H)};
const Q=[
()=>{fundo(C.azul);estrelas(9,60,60,1020,210);estrelas(5,700,600,1020,760);lua(858,420,128);
  papel(ret(400,840,460,980),C.most,{});papel([[860,840],[1004,900],[1004,1880],[860,1820]],C.verm,{});papel(bola(13,12),C.creme,{x:974,y:1370,s:.3});papel([[-20,1812],[1100,1802],[1100,1940],[-20,1940]],C.tinta,{});
  foto(I.mulher,{x:628,y:1830,k:1.05,cel:9});letras('VOLTOU',64,480,cabe('VOLTOU',600,290),C.creme);letras('DA GIRA?',64,735,cabe('DA GIRA?',600,260),C.most);tira('NÃO FAÇA ISSO ANTES DE DORMIR',500,1560,66,C.verm,C.branco,-.03)},
()=>{fundo(C.verm);numero('1',C.creme,205,1150,900);g.strokeStyle=C.tinta;g.lineWidth=9;g.beginPath();g.moveTo(-10,300);g.quadraticCurveTo(620,392,1090,262);g.stroke();
  papel(vestido,C.branco,{x:700,y:364,a:.05,e:.9,dentro:()=>{g.strokeStyle='rgba(23,17,15,.22)';g.lineWidth=6;[[-60,340,-150,890],[-20,340,-50,890],[20,340,60,890],[60,340,160,890]].forEach(([a,b,c,d])=>{g.beginPath();g.moveTo(a,b);g.quadraticCurveTo(a,(b+d)/2,c,d);g.stroke()});g.fillStyle='rgba(23,17,15,.12)';g.fillRect(-130,318,260,20)}});
  [[592,352],[808,340]].forEach(([x,y])=>papel(ret(-13,-44,26,96),C.most,{x,y,a:.05,s:.6}));letras('DEITAR COM A',70,1330,cabe('DEITAR COM A',900,128),C.creme);letras('ROUPA DA GIRA',70,1478,cabe('ROUPA DA GIRA',900,150),C.most);legenda('vai lavar separada da roupa da rua')},
()=>{fundo(C.most);numero('2',C.verm,235,930,780);foto(I.mulher,{x:716,y:1990,k:2.75,corte:.40,cel:12});papel(mao,C.tinta,{x:800,y:690,a:.22,e:1.12});letras('NEM',64,1210,cabe('NEM',360,190),C.tinta);letras('CAFUNÉ',64,1400,cabe('CAFUNÉ',400,160),C.tinta);legenda('a sua coroa ainda tá sensível')},
()=>{fundo(C.creme);numero('3',C.verm,225,890,740);foto(I.homem,{x:838,y:1990,k:2.12,corte:.50,cel:11});foto(I.mulher,{x:262,y:1990,k:2.2,corte:.49,cel:11});
  [[735,300,520,176,'O GUIA FALOU…',C.tinta,C.branco,72,-.05],[815,512,430,146,'ME CONTA!',C.azul,C.branco,64,.05],[600,700,370,136,'JURA?',C.most,C.tinta,66,-.04],[850,850,340,126,'VOU POSTAR',C.verm,C.branco,54,.06],[560,968,280,104,'AH, É?',C.tinta,C.branco,48,.03]].forEach(([x,y,w,h,t,cp,ct,z,a])=>{papel([[-20,h*.36],[-64,h*.92],[36,h*.40]],cp,{x,y,a,s:.5});papel(balao(w,h),cp,{x,y,a});g.save();g.translate(x,y);g.rotate(a);g.font=`400 ${z}px Anton`;g.fillStyle=ct;g.textAlign='center';g.textBaseline='middle';g.fillText(t,0,4);g.restore()});legenda('recado espalhado perde a força')},
()=>{fundo(C.tinta);numero('4','#66524a',215,860,800);brilho(520,1500,1000,'rgba(140,190,246,.72)');
  foto(I.mulher,{x:640,y:2010,k:2.55,corte:.42,cel:12,a:-.05,tinta:[14,26,44],papelCor:'#b9d6f5'});[['FOFOCA',604,1010,-.05,C.most,C.tinta,116],['NOTÍCIA RUIM',640,850,.045,C.branco,C.tinta,122],['BRIGA',590,650,-.07,C.verm,C.branco,150],['“VIU ISSO?”',670,478,.05,C.luz,C.tinta,96],['MAIS UM VÍDEO',600,346,-.03,C.creme,C.tinta,76]].forEach(([t,x,y,a,cp,ct,z])=>tira(t,x,y,z,cp,ct,a));celular(206,1390,-.16,.84);tira('é muito peso em cima da cabeça',560,1610,58,C.branco,C.tinta,-.012)},
()=>{fundo(C.noite);brilho(880,1170,760,'rgba(240,176,70,.62)');foto(I.mulher,{x:430,y:1960,k:2.35,corte:.53,cel:12,papelCor:'#f6e3b4'});papel([[-20,1700],[1100,1676],[1100,1940],[-20,1940]],C.tinta,{});vela(884,1282,1.28);letras('LARGA A TELA.',64,420,cabe('LARGA A TELA.',820,170),C.creme);letras('AGRADECE.',64,602,cabe('LARGA A TELA.',820,170),C.most);letras('DORME.',64,784,cabe('LARGA A TELA.',820,170),C.creme)},
()=>{fundo(C.most);atabaque(812,930,1.14,.07);letras('A GIRA',64,450,cabe('A GIRA',620,260),C.tinta);letras('NÃO ACABA',64,730,cabe('NÃO ACABA',900,230),C.verm);letras('QUANDO',64,1060,cabe('QUANDO',480,190),C.tinta);letras('O ATABAQUE',64,1232,cabe('O ATABAQUE',480,150),C.tinta);letras('PARA.',64,1440,cabe('PARA.',480,220),C.tinta)},
()=>{fundo(C.noite);estrelas(26,40,60,1040,200);estrelas(16,60,900,620,1240);lua(800,1080,190);
  papel([[-20,1500],[200,1440],[430,1490],[700,1430],[1100,1500],[1100,1940],[-20,1940]],C.azul,{});papel(ret(-190,-210,380,330),C.creme,{x:400,y:1600});papel([[-250,-200],[0,-400],[250,-200]],C.verm,{x:400,y:1600});brilho(330,1514,170,'rgba(240,176,70,.55)');papel(ret(-44,-130,88,92),C.most,{x:330,y:1600,s:.2});papel(ret(-46,-60,92,180),C.tinta,{x:500,y:1600,s:.2});
  letras('ELA ACABA',64,420,cabe('ELA ACABA',760,210),C.creme);letras('QUANDO VOCÊ',64,610,cabe('QUANDO VOCÊ',760,190),C.creme);letras('DEITA EM PAZ.',64,824,cabe('DEITA EM PAZ.',900,250),C.most)},
()=>{fundo(C.verm);letras('COMENTA',540,430,cabe('COMENTA',760,210),C.creme,{al:'center'});letras('AXÉ',540,850,cabe('AXÉ',640,360),C.most,{al:'center'});foto(I.homem,{x:760,y:1830,k:1.0,cel:9});foto(I.mulher,{x:330,y:1830,k:1.02,cel:9});papel([[-20,1640],[1100,1612],[1100,1940],[-20,1940]],C.tinta,{});tira('segue o @meuconga',540,1560,72,C.branco,C.tinta,-.02)},
];
window.total=Q.length;window.desenha=n=>{semente(n+3);g.setTransform(1,0,0,1,0,0);Q[n]();acaba()};
return document.fonts.load('100px Anton').then(()=>{semente(99);textura();window.PRONTO=true})}
const html=`<!DOCTYPE html><meta charset="utf-8"><style>@font-face{font-family:Anton;src:url(data:font/woff2;base64,${b(M+'fontes/anton-latin-400-normal.woff2')})}*{margin:0}canvas{display:block}</style><canvas id="c" width="1080" height="1920"></canvas><script>const carrega=s=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=j;i.src=s});(async()=>{const im={};for(const [k,v] of Object.entries(${JSON.stringify(Object.fromEntries(Object.entries(IM).map(([k,f])=>[k,'data:image/webp;base64,'+b(f)])))}))im[k]=await carrega(v);await (${pagina.toString()})({im})})().catch(e=>{window.ERRO=String(e.stack||e);window.PRONTO=true})</script>`;
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERRO',e.message));await p.setContent(html);await p.waitForFunction(()=>window.PRONTO);const er=await p.evaluate(()=>window.ERRO);if(er){console.log(er);process.exit(1)}
const n=await p.evaluate(()=>window.total),so=process.argv[2]?process.argv[2].split(',').map(Number):[...Array(n).keys()];for(const i of so){await p.evaluate(i=>window.desenha(i),i);await p.screenshot({path:`${SAIDA}q${i+1}.jpg`,type:'jpeg',quality:92})}await br.close();console.log('quadros:',so.length)})();
