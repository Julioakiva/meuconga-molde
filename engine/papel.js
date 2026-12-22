/* ============ visual "papel": colagem recortada, animada quadro a quadro (12 poses por segundo) ============
   Kit de peças. As cenas ficam em papel-cenas.js. Ligado por "visual": "papel" na receita. */
const PAPEL=(()=>{
const C={creme:'#efe3c8',branco:'#fbf6e9',tinta:'#17110f',verm:'#d33c20',most:'#e6ab3c',azul:'#17324f',noite:'#0f1c2e',luz:'#a9cdf2',ceu:'#3f86a8'};
const QPS=12,PAD=64;
let q=0,boil=0,ult=-1,grava=null,mudo=false,sem=7;          // q: tempo da pose; boil: variante do tremido; grava: coleta os sons sem desenhar
const IMG={},FT={},TEX=[],CENA={};
const rnd=()=>{sem=sem+0x6D2B79F5|0;let t=Math.imul(sem^sem>>>15,1|sem);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const semente=n=>{sem=(Math.imul(n|0,7919)+13)|0};
const hs=t=>{let h=7;for(const c of String(t))h=Math.imul(h,31)+c.charCodeAt(0)|0;return h};
const novo=(w=W,h=H)=>{const c=mk(w,h),k=c.getContext('2d',{willReadFrequently:true});k.imageSmoothingQuality='high';return [c,k]};
const limpo=s=>s.normalize('NFKD').toLowerCase().replace(/[^a-z0-9]/g,'');
// tempo em que a voz fala uma palavra da cena (pelo começo dela); n = qual ocorrência
const PAL=SC.map((s,i)=>CAPS.filter(c=>c.scene===i).flatMap(c=>c.words));
const fala=(s,p,n=1)=>{const a=limpo(p);let k=0;for(const w of PAL[SC.indexOf(s)])if(limpo(w.w).startsWith(a)&&++k===n)return w.t;console.warn('papel: palavra não encontrada',s.cena,p);return s.t0+.4};
const on=t=>q>=t-1e-6,P=(t,d=.25)=>prog(q,t,t+d);
const som=(t,k,v=1)=>{if(grava)grava.push([t,k,v])};

/* ---------- papel ---------- */
function texturas(){for(let n=0;n<3;n++){semente(99+n);const [c,k]=novo(),d=k.createImageData(W,H),p=d.data;for(let i=0;i<p.length;i+=4){const v=128+(rnd()-.5)*44;p[i]=p[i+1]=p[i+2]=v;p[i+3]=255}k.putImageData(d,0,0);
  semente(500);for(let i=0;i<2600;i++){const x=rnd()*W+n*3,y=rnd()*H+n*2,a=rnd()*6.28,l=8+rnd()*34;k.strokeStyle=rnd()<.5?'rgba(255,255,255,.16)':'rgba(0,0,0,.13)';k.lineWidth=.6+rnd();k.beginPath();k.moveTo(x,y);k.quadraticCurveTo(x+Math.cos(a)*l*.5+(rnd()-.5)*8,y+Math.sin(a)*l*.5+(rnd()-.5)*8,x+Math.cos(a)*l,y+Math.sin(a)*l);k.stroke()}
  for(let i=0;i<26;i++){const x=rnd()*W,y=rnd()*H,r=140+rnd()*320,G=k.createRadialGradient(x,y,0,x,y,r);G.addColorStop(0,rnd()<.5?'rgba(255,255,255,.07)':'rgba(0,0,0,.08)');G.addColorStop(1,'rgba(0,0,0,0)');k.fillStyle=G;k.fillRect(0,0,W,H)}TEX.push(c)}}
const corta=(ps,j,passo=46)=>{const o=[];ps.forEach((a,i)=>{const b=ps[(i+1)%ps.length],n=Math.max(1,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/passo));for(let k=0;k<n;k++)o.push([a[0]+(b[0]-a[0])*k/n+(k?(rnd()-.5)*j*2:0),a[1]+(b[1]-a[1])*k/n+(k?(rnd()-.5)*j*2:0)])});return o};
const trilho=(k,ps)=>{k.beginPath();ps.forEach(([x,y],i)=>i?k.lineTo(x,y):k.moveTo(x,y));k.closePath()};
const curva=(f,n=40)=>Array.from({length:n},(_,i)=>f(i/n));
const ret=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h]];
const retR=(x,y,w,h,r)=>[[x+w-r,y+r,-90],[x+w-r,y+h-r,0],[x+r,y+h-r,90],[x+r,y+r,180]].flatMap(([a,b,o])=>[0,22,45,68,90].map(d=>{const z=(o+d)*Math.PI/180;return [a+Math.cos(z)*r,b+Math.sin(z)*r]}));
const bola=(r,n=44)=>curva(u=>[Math.cos(u*TAU)*r,Math.sin(u*TAU)*r],n);
const fundo=cor=>{if(grava)return;g.fillStyle=cor;g.fillRect(-60,-60,W+120,H+120)};
const brilho=(x,y,r,cor)=>{if(grava)return;const G=g.createRadialGradient(x,y,20,x,y,r);G.addColorStop(0,cor);G.addColorStop(1,cor.replace(/[\d.]+\)$/,'0)'));g.fillStyle=G;g.fillRect(-60,-60,W+120,H+120)};
function papel(ps,cor,{x=0,y=0,a=0,e=1,ey=1,s=1,j=2,borda=null,dentro=null,n=0}={}){
  if(grava||e<=0||ey<=0)return;semente(hs(cor)+ps.length*97+n*13+boil*101);const c=corta(ps,j);g.save();g.translate(x,y);g.rotate(a);g.scale(e,e*ey);
  if(s){g.save();g.shadowColor='rgba(0,0,0,.42)';g.shadowBlur=22*s;g.shadowOffsetX=7*s;g.shadowOffsetY=13*s;g.fillStyle=borda||cor;trilho(g,c);g.fill();g.restore()}
  if(borda){g.fillStyle=g.strokeStyle=borda;g.lineWidth=14;g.lineJoin='round';trilho(g,c);g.fill();g.stroke()}
  g.fillStyle=cor;trilho(g,c);g.fill();if(dentro){g.save();trilho(g,c);g.clip();dentro();g.restore()}
  g.lineWidth=2.5;g.strokeStyle='rgba(255,255,255,.22)';trilho(g,c);g.stroke();g.restore()}

/* ---------- foto recortada, impressa em retícula (fica guardada pronta) ---------- */
// veste: {cor,bolas,polis} pinta uma roupa de papel por baixo da retícula; janela: [x0,y0,x1,y1] corta um quadro da foto
function sprite(nome,o){const id=nome+JSON.stringify(o);if(FT[id])return FT[id];let im=IMG[nome];if(!im)throw new Error('falta recortes/'+nome+'.webp em "imagens"');
  let {k,corte=1,topo=0,tinta=[23,17,15],papelCor='#f7efdc',cel=11,cont=[20,205],gama=.9,borda=14,veste=null,janela=null}=o;
  if(janela){const [a,b,c,d]=janela,[z,zk]=novo(c-a,d-b);zk.drawImage(im,-a,-b);im=z;corte=1;topo=0}
  const w=Math.ceil(im.width*k)+PAD*2,h=Math.ceil(im.height*k*(corte-topo))+PAD*2,[f,u]=novo(w,h);u.drawImage(im,0,im.height*topo,im.width,im.height*(corte-topo),PAD,PAD,im.width*k,im.height*k*(corte-topo));
  const d=u.getImageData(0,0,w,h),p=d.data,[m,mc]=novo(w,h),md=mc.createImageData(w,h),mp=md.data,R=hexRgb(papelCor),ca=Math.cos(.785)*TAU/cel,sa=Math.sin(.785)*TAU/cel;
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=(y*w+x)*4,al=clamp((p[i+3]/255-.42)/.16);mp[i]=R[0];mp[i+1]=R[1];mp[i+2]=R[2];mp[i+3]=al*255;if(!al){p[i+3]=0;continue}
    const L=Math.pow(clamp((.299*p[i]+.587*p[i+1]+.114*p[i+2]-cont[0])/(cont[1]-cont[0])),gama),s=(Math.cos(x*ca+y*sa)+Math.cos(-x*sa+y*ca))/4+.5;p[i]=tinta[0];p[i+1]=tinta[1];p[i+2]=tinta[2];p[i+3]=255*clamp((s-L)*cel*.8+.5)*al}
  u.putImageData(d,0,0);mc.putImageData(md,0,0);
  if(veste){mc.globalCompositeOperation='source-atop';veste.polis.forEach(ps=>{const z=ps.map(([a,b])=>[PAD+a*k,PAD+(b-im.height*topo)*k]);mc.save();trilho(mc,z);mc.fillStyle=veste.cor;mc.fill();
    if(veste.bolas){mc.clip();mc.fillStyle=veste.bolas;for(let y=0,l=0;y<h;y+=34,l++)for(let x=(l%2)*20;x<w;x+=40){mc.beginPath();mc.arc(x,y,5.5,0,7);mc.fill()}}mc.restore()})}
  const [c,t]=novo(w,h);
  if(borda){const [b,bk]=novo(w,h);for(let i=0;i<24;i++)bk.drawImage(m,borda*Math.cos(i/24*TAU),borda*Math.sin(i/24*TAU));bk.globalCompositeOperation='source-in';bk.fillStyle=C.branco;bk.fillRect(0,0,w,h);t.save();t.shadowColor='rgba(0,0,0,.45)';t.shadowBlur=24;t.shadowOffsetX=8;t.shadowOffsetY=12;t.drawImage(b,0,0);t.restore()}
  t.drawImage(m,0,0);t.drawImage(f,0,0);return FT[id]={c,w,h}}
function foto(nome,o,{x,y,a=0,e=1,ey=1}){if(grava||LITE)return;const s=sprite(nome,o);g.save();g.translate(x,y);g.rotate(a);g.scale(e,e*ey);g.drawImage(s.c,-s.w/2,-s.h+PAD);g.restore()}

/* ---------- letras e tiras ---------- */
const LG={};const larg=t=>{if(LG[t]==null){g.font='400 100px Anton';LG[t]=g.measureText(t).width}return LG[t]};
const cabe=(t,l,max)=>Math.min(max,100*l/larg(t));
const reg=(id,x,y,w,h)=>{if(!mudo&&!grava)claim(id,'text',x,y,w,h)};
function letras(t,x,y,tam,cor,{al='left',s=1,giro=1.5,p=1,forca=1.5,conta=true}={}){if(grava)return;semente(hs(t));g.save();g.font=`400 ${tam}px Anton`;g.textBaseline='alphabetic';
  const ws=[...t].map(c=>g.measureText(c).width),w=ws.reduce((a,b)=>a+b,0),X0=al==='center'?x-w/2:al==='right'?x-w:x,mx=X0+w/2,my=y-tam*.42,k=lerp(Math.max(1.05,Math.min(forca,1050/w)),1,E.out(p)); // não sai da tela ao bater
  g.translate(mx,my);g.rotate((1-p)*.10);g.scale(k,k);g.translate(-mx,-my);let X=X0;
  [...t].forEach((c,i)=>{const r=(rnd()-.5)*giro*2,dy=(rnd()-.5)*tam*.035,br=(hash(i*3.7+boil*17.3+t.length)-.5)*.55;g.save();g.translate(X+ws[i]/2,y+dy);g.rotate((r+br)*Math.PI/180);
    if(s){g.shadowColor='rgba(0,0,0,.4)';g.shadowBlur=tam*.06*(1+2*(1-p));g.shadowOffsetX=tam*.02;g.shadowOffsetY=tam*.045*(1+3*(1-p))}g.fillStyle=cor;g.textAlign='center';g.fillText(c,0,0);g.restore();X+=ws[i]});
  if(p>=1&&conta)reg('letras:'+t,X0,y-tam*.87,w,tam*.9);g.restore()}
function tira(t,x,y,tam,cp,ct,a=0,{p=1,conta=true,s=1}={}){if(grava)return;const w=larg(t)*tam/100+tam*.8,h=tam*1.5,k=lerp(Math.max(1.05,Math.min(1.5,1050/w)),1,E.out(p)),r=a+(1-p)*.12;papel(ret(-w/2,-h/2,w,h),cp,{x,y,a:r,e:k,j:3,s:s*(1+(1-p)),n:hs(t)});
  g.save();g.translate(x,y);g.rotate(r);g.scale(k,k);g.font=`400 ${tam}px Anton`;g.textAlign='center';g.textBaseline='middle';g.fillStyle=ct;g.fillText(t,0,tam*.04);if(conta&&p>=1)reg('tira:'+t,-w/2,-h/2,w,h);g.restore()}
// batem na mesa no tempo t0 e já deixam marcado o som
const L=(t,x,y,l,max,cor,t0,o={})=>{som(t0,'letra');if(on(t0))letras(t,x,y,cabe(t,l,max),cor,{...o,p:P(t0)})};
const F=(t,x,y,tam,cp,ct,a,t0,o={})=>{som(t0,'tapa');if(on(t0))tira(t,x,y,tam,cp,ct,a,{...o,p:P(t0,.22)})};
const N=(n,cor,x,y,tam,t0)=>{som(t0,'num');if(on(t0))letras(n,x,y,tam,cor,{al:'center',giro:.8,s:1.1,p:P(t0,.28),forca:1.7})};
// um risco de fita preta
const fita=(x,y,r,a,cor,t0)=>{som(t0,'risco');if(!on(t0))return;const p=E.out(P(t0,.16));papel([[-r,-r*.11],[-r+2*r*p,-r*(.11+.04*p)],[-r+2.02*r*p,r*.10],[-r*.98,r*.14]],cor,{x,y,a,j:3,n:a*100|0})};

/* ---------- objetos ---------- */
const MAO=[[-62,-300],[-105,-90],[-150,60],[-160,152],[-122,160],[-88,42],[-84,70],[-94,234],[-50,242],[-36,60],[-28,270],[18,272],[15,56],[62,234],[102,220],[68,20],[80,-58],[160,12],[196,88],[230,62],[190,-52],[112,-170],[80,-300],[150,-2100],[-160,-2100]];
const VESTIDO=[[-62,0],[-135,22],[-222,150],[-152,190],[-116,128],[-96,330],[-190,620],[-262,900],[-130,922],[0,906],[130,922],[262,900],[190,620],[96,330],[116,128],[152,190],[222,150],[135,22],[62,0],[34,46],[0,58],[-34,46]];
const CAMISETA=[[-70,0],[-150,26],[-260,170],[-186,236],[-140,186],[-146,520],[146,520],[140,186],[186,236],[260,170],[150,26],[70,0],[36,34],[0,44],[-36,34]];
const ESTRELA=[[0,-9],[3,-3],[9,0],[3,3],[0,9],[-3,3],[-9,0],[-3,-3]];
const mao=(x,y,a,e,cor=C.tinta)=>papel(MAO,cor,{x,y,a,e});
const vestido=(x,y,a,e)=>papel(VESTIDO,C.branco,{x,y,a,e,dentro:()=>{g.strokeStyle='rgba(23,17,15,.22)';g.lineWidth=6;[[-60,340,-150,890],[-20,340,-50,890],[20,340,60,890],[60,340,160,890]].forEach(([a,b,c,d])=>{g.beginPath();g.moveTo(a,b);g.quadraticCurveTo(a,(b+d)/2,c,d);g.stroke()});g.fillStyle='rgba(23,17,15,.12)';g.fillRect(-130,318,260,20)}});
const estrelas=(id,n,x0,y0,x1,y1)=>{if(grava)return;semente(id*77);const v=[];for(let i=0;i<n;i++)v.push([x0+rnd()*(x1-x0),y0+rnd()*(y1-y0),.6+rnd()]);v.forEach(([x,y,e],i)=>papel(ESTRELA,C.creme,{x,y,e:e*(.82+.3*hash(i+boil*7.7+id)),s:0,j:.4,n:i}))};
const balao=(w,h)=>curva(u=>{const a=u*TAU,c=Math.cos(a),s=Math.sin(a);return [Math.sign(c)*Math.pow(Math.abs(c),.55)*w/2,Math.sign(s)*Math.pow(Math.abs(s),.55)*h/2]},36);
const celular=(x,y,a,e,aceso=1)=>papel(retR(-172,-330,344,660,48),C.tinta,{x,y,a,e,j:.6,borda:C.branco,dentro:()=>{const G=g.createLinearGradient(0,-300,0,300);G.addColorStop(0,aceso?'#e6f1ff':'#2a2f37');G.addColorStop(1,aceso?'#8fbdf0':'#1b1f26');g.fillStyle=G;g.beginPath();g.roundRect(-150,-304,300,608,26);g.fill();if(!aceso)return;g.fillStyle='rgba(23,50,79,.88)';[[-122,-262,60,60],[-46,-250,150,18],[-46,-220,100,14],[-122,-180,244,150],[-122,-2,60,60],[-46,10,150,18],[-46,40,80,14],[-122,80,244,180]].forEach(r=>g.fillRect(...r))}});
const lua=(x,y,r)=>papel(bola(r),C.creme,{x,y,j:2.4,dentro:()=>{g.fillStyle='rgba(23,17,15,.16)';for(let v=-r,l=0;v<r;v+=11,l++)for(let u=-r;u<r;u+=11){const z=clamp((u*.6+v*.8)/r+.55)*4.6;if(z>.5){g.beginPath();g.arc(u+(l%2)*5.5,v,z,0,7);g.fill()}}}});
const atabaque=(x,y,e,a=0,ey=1)=>{papel([[-175,0],[-190,90],[-172,380],[-112,760],[112,760],[172,380],[190,90],[175,0]],C.verm,{x,y,e,a,ey,dentro:()=>{g.fillStyle=C.tinta;g.fillRect(-220,96,440,26);g.fillRect(-220,430,440,26);g.fillStyle=C.creme;for(let i=0;i<7;i++){g.beginPath();g.moveTo(-196+i*56,428);g.lineTo(-168+i*56,300);g.lineTo(-140+i*56,428);g.fill()}g.strokeStyle=C.creme;g.lineWidth=7;g.beginPath();for(let i=0;i<13;i++)g.lineTo(-192+i*32,i%2?122:262);g.stroke()}});papel(curva(u=>[Math.cos(u*TAU)*184,Math.sin(u*TAU)*46],40),C.branco,{x,y,e,a,s:.4})};
const vela=(x,y,e,f=1)=>{papel(ret(-42,0,84,330),C.branco,{x,y,e});if(f>0){const t=(hash(boil*3.3+Math.floor(q*6))-.5)*.12;papel([[0,-150],[34,-70],[40,-26],[22,0],[-22,0],[-40,-26],[-30,-76]],C.most,{x,y:y-8*e,e:e*f,a:t,s:.3});papel([[0,-88],[16,-40],[12,-8],[-12,-8],[-16,-40]],C.verm,{x,y:y-8*e,e:e*f,a:t*1.4,s:0})}};
const casa=(x,y,e,cp,ct,k)=>{papel(ret(-150,-210,300,220),cp,{x,y,e,n:k});papel([[-200,-200],[0,-370],[200,-200]],ct,{x,y,e,n:k});papel(ret(-96,-140,72,76),C.most,{x,y,e,s:.2,n:k});papel(ret(28,-130,78,140),C.tinta,{x,y,e,s:.2,n:k})};

/* ---------- legenda em tira de papel ---------- */
let JAN=null;
function legendas(){if(!JAN)JAN=capWindows();for(const {c,s,e} of JAN){if(c.fora||q<s||q>=e)continue;const t=c.words.map(w=>w.w).join(' '),sc=SC[c.scene],tam=Math.min(64,64*900/(larg(t)*.64+50)),y=sc.legenda_y||1590,p=P(s,.17),w=larg(t)*tam/100+tam*.8,h=tam*1.5,k=lerp(1.3,1,E.out(p)),a=(hash(hs(t)%997)-.5)*.03;
  papel(ret(-w/2,-h/2,w,h),C.branco,{x:540,y,a,e:k,j:3,n:hs(t)});g.save();g.translate(540,y);g.rotate(a);g.scale(k,k);g.font=`400 ${tam}px Anton`;g.textBaseline='middle';g.textAlign='left';let X=-larg(t)*tam/200;c.words.forEach((v,i)=>{const z=v.w+(i<c.words.length-1?' ':'');g.fillStyle=v.hl?C.verm:C.tinta;g.fillText(z,X,tam*.04);X+=g.measureText(z).width});reg('legenda',-w/2,-h/2,w,h);g.restore()}}

/* ---------- quadro ---------- */
function cena(s,em){const guarda=q;if(em!=null)q=em;const k=1+.028*E.sine(prog(q,s.t0,s.t1));g.save();g.translate(540,900);g.scale(k,k);g.translate(-540,-900);(CENA[s.cena]||(()=>{throw new Error('cena de papel não existe: '+s.cena)}))(s);g.restore();q=guarda}
const LADO=[[1,0],[0,1],[-1,0],[0,-1]];
function render(t){const passo=Math.floor(t*QPS+1e-4);if(passo===ult)return;ult=passo;q=passo/QPS;boil=Math.floor(passo/2)%3;LAYOUT=[];
  g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';
  const i=sceneAt(q),s=SC[i],p=i?prog(q,s.t0-1/QPS,s.t0+.28):1;g.save();g.translate((hash(passo*1.7)-.5)*2.2,(hash(passo*2.9)-.5)*2.2);
  if(p<1){mudo=true;cena(SC[i-1],s.t0-1/QPS);mudo=false;const [lx,ly]=LADO[i%4],d=1-E.out(p);g.save();g.translate(lx*d*(W+80),ly*d*(H+80)); // a folha nova entra por cima, com a borda rasgada
    const borda=f=>{semente(i*31);const o=[],A=[[-20,-20],[W+20,-20],[W+20,H+20],[-20,H+20]];A.forEach((a,n)=>{const b=A[(n+1)%4],m=Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/16);let v=0;for(let z=0;z<m;z++){v=v*.8+(rnd()-.5)*9;const u=z/m,nx=(b[1]-a[1])/Math.hypot(b[0]-a[0],b[1]-a[1]),ny=-(b[0]-a[0])/Math.hypot(b[0]-a[0],b[1]-a[1]);o.push([a[0]+(b[0]-a[0])*u+nx*(v+f),a[1]+(b[1]-a[1])*u+ny*(v+f)])}});return o};
    g.save();g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=40;g.fillStyle=C.branco;trilho(g,borda(14));g.fill();g.restore();trilho(g,borda(0));g.clip();cena(s);g.restore()}
  else cena(s);
  if(i<SC.length-1)tira('@meuconga',540,150,34,C.branco,C.tinta,.012,{s:.5});
  legendas();g.restore();
  g.save();g.globalCompositeOperation='soft-light';g.globalAlpha=.85;g.drawImage(TEX[boil]||TEX[0],0,0);g.restore();
  const V=g.createRadialGradient(540,900,620,540,960,1250);V.addColorStop(0,'rgba(0,0,0,0)');V.addColorStop(1,`rgba(0,0,0,${.28+.03*hash(passo)})`);g.fillStyle=V;g.fillRect(0,0,W,H)}
async function init(){await document.fonts.load('100px Anton');if(LITE){const [c]=novo(4,4);TEX.push(c,c,c)}else{texturas();for(const [n,src] of Object.entries(AS.imagens||{}))IMG[n]=await loadImg(src)}}
// sons da cena: roda a cena sem desenhar, só anotando o que bate e quando
function eventos(s){const g0=q;grava=[];q=s.t1;try{CENA[s.cena](s)}finally{q=g0}const r=grava;grava=null;return r.sort((a,b)=>a[0]-b[0])}
return {C,CENA,init,render,eventos,k:{get q(){return q},get boil(){return boil},gravando:()=>!!grava,fala,on,P,som,rnd,semente,fundo,brilho,papel,foto,letras,tira,cabe,larg,reg,L,F,N,fita,ret,bola,mao,vestido,CAMISETA,estrelas,balao,celular,lua,atabaque,vela,casa}};
})();
