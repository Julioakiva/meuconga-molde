'use strict';
/* ============ base: tela, tempo, curvas, cores, texto ============ */
const W=1080,H=1920,FPS=30;
const LITE=location.search.includes('lite');
const cv=document.getElementById('c');const g=cv.getContext('2d');
const AS=window.ASSETS;const CAPS=AS.caps;const SC=AS.cenas;const DUR=AS.dur;
const BPM=AS.bpm||120,BEAT=60/BPM;

const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lerp=(a,b,t)=>a+(b-a)*t;
const prog=(t,a,b)=>clamp((t-a)/(b-a));
const TAU=Math.PI*2;
const sstep=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*(3-2*t)};
function cbez(x1,y1,x2,y2){
  const A=(a,b)=>1-3*b+3*a,B=(a,b)=>3*b-6*a,C=a=>3*a;
  const bz=(t,a,b)=>((A(a,b)*t+B(a,b))*t+C(a))*t,d=(t,a,b)=>3*A(a,b)*t*t+2*B(a,b)*t+C(a);
  return x=>{if(x<=0)return 0;if(x>=1)return 1;let t=x;for(let i=0;i<8;i++){const e=bz(t,x1,x2)-x,s=d(t,x1,x2);if(Math.abs(e)<1e-5)break;if(Math.abs(s)<1e-6)break;t-=e/s}t=clamp(t);return bz(t,y1,y2)};
}
const E={
  enter:cbez(.16,1,.3,1),pop:cbez(.34,1.56,.64,1),exit:cbez(.7,0,.84,0),move:cbez(.65,0,.35,1),
  out:t=>1-Math.pow(1-t,3),in:t=>t*t*t,io:t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,
  sine:t=>-(Math.cos(Math.PI*t)-1)/2,
};
const bump=(t,a,b,c)=>t<a||t>c?0:(t<b?E.sine(prog(t,a,b)):1-E.sine(prog(t,b,c)));
function hash(n){const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)}
function noise1(x){const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return lerp(hash(i),hash(i+1),u)*2-1}
const pulse=(t,k=9)=>{const p=((t%BEAT)+BEAT)%BEAT;return Math.exp(-p*k)}; // batida da música
function hexRgb(h){h=h.replace('#','');return [parseInt(h.slice(0,2),16),parseInt(h.slice(2,4),16),parseInt(h.slice(4,6),16)]}
const rgba=(h,a)=>{const [r,gg,b]=hexRgb(h);return `rgba(${r},${gg},${b},${a})`};
function mk(w,h){const c=document.createElement('canvas');c.width=Math.max(1,Math.round(w));c.height=Math.max(1,Math.round(h));return c}
function scalarKF(list,t,ease=E.io){
  if(t<=list[0][0])return list[0][1];
  for(let i=0;i<list.length-1;i++){const [t0,a]=list[i],[t1,b]=list[i+1];if(t<=t1)return lerp(a,b,(list[i+1][2]||ease)(prog(t,t0,t1)))}
  return list[list.length-1][1];
}
function rr(x,y,w,h,r){g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath()}

/* ---------- cores: as fixas do canal + as do personagem do vídeo ---------- */
const COL=Object.assign({
  fundo0:'#04130d',fundo1:'#08291c',fundo2:'#03170f', // degradê do fundo (cima, meio, baixo)
  luz1:'#22c07f',luz2:'#c6f24e',                      // luzes desfocadas
  ouro:'#ffd27a',vermelho:'#ff5a4a',
  creme:'#fff8ec',lime:'#c6f24e',ink:'#0a3a26',       // marca do canal (não mudam)
},AS.cores||{});

/* ---------- registro de layout (para o teste de colisão de textos) ---------- */
let LAYOUT=[];
function claim(id,kind,x,y,w,h){
  const m=g.getTransform(),P=[[x,y],[x+w,y],[x,y+h],[x+w,y+h]].map(([a,c])=>[m.a*a+m.c*c+m.e,m.b*a+m.d*c+m.f]);
  const xs=P.map(p=>p[0]),ys=P.map(p=>p[1]);LAYOUT.push({id,kind,x:Math.min(...xs),y:Math.min(...ys),w:Math.max(...xs)-Math.min(...xs),h:Math.max(...ys)-Math.min(...ys)});
}
function claimScreen(id,kind,x,y,w,h){g.save();g.setTransform(1,0,0,1,0,0);claim(id,kind,x,y,w,h);g.restore()}

/* ---------- texto ---------- */
function font(w,s){g.font=`${w} ${s}px Sora`}
function spacing(px){if(g.letterSpacing!==undefined)g.letterSpacing=px+'px'}
// maior tamanho de fonte (até max) em que o texto cabe na largura
function fitSize(txt,w,maxW,max,min=30){font(w,max);spacing(-max*.03);const tw=g.measureText(txt).width;spacing(0);return Math.max(min,Math.min(max,Math.floor(max*maxW/Math.max(1,tw))))}
// palavra grande com entrada "pop"
function popWord(txt,x,y,size,t0,t,{w=800,col=COL.creme,align='center',out=1e9,shadow=0,id=null,rot=0,alpha=1,pill=null,glow=null}={}){
  const p=prog(t,t0,t0+.45);if(p<=0)return 0;const q=1-prog(t,out,out+.25);if(q<=0)return 0;
  font(w,size);spacing(-size*.03);const tw=g.measureText(txt).width;
  g.save();g.translate(x,y+(1-E.enter(p))*size*.35);g.rotate(rot);const s=lerp(.6,1,E.pop(p))*(1-.15*(1-q));g.scale(s,s);
  g.globalAlpha=clamp(p*3)*q*alpha;g.textAlign=align;g.textBaseline='middle';
  if(pill){const ax0=align==='center'?-tw/2:align==='right'?-tw:0;rr(ax0-size*.38,-size*.68,tw+size*.76,size*1.36,size*.3);g.fillStyle=pill;g.fill()}
  if(glow){g.shadowColor=glow;g.shadowBlur=size*.4}else if(shadow){g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=shadow;g.shadowOffsetY=shadow*.3}
  g.fillStyle=col;g.fillText(txt,0,0);g.restore();spacing(0);
  if(id&&alpha*q>.05){const ax=align==='center'?x-tw/2:align==='right'?x-tw:x;claim(id,'text',ax,y-size*.55,tw,size*1.1)}
  return tw;
}

/* ---------- sprites ---------- */
function dotSprite(hex,size=256,core=0){const c=mk(size,size),x=c.getContext('2d');const gr=x.createRadialGradient(size/2,size/2,0,size/2,size/2,size/2);
  gr.addColorStop(0,rgba(hex,1));if(core)gr.addColorStop(core,rgba(hex,.85));gr.addColorStop(.45,rgba(hex,.32));gr.addColorStop(1,rgba(hex,0));x.fillStyle=gr;x.fillRect(0,0,size,size);return c}
function ringSprite(hex,size=700,r=230,lw=90,blur=55){const c=mk(size,size),x=c.getContext('2d');x.filter=`blur(${blur}px)`;x.strokeStyle=hex;x.lineWidth=lw;
  x.beginPath();x.arc(size/2,size/2,r,0,TAU);x.stroke();return c}
function makeGrain(){const arr=[];for(let k=0;k<4;k++){const c=mk(540,960),x=c.getContext('2d');const id=x.createImageData(540,960);
  for(let i=0;i<id.data.length;i+=4){const v=hash(i*.0137+k*91.7)*255;id.data[i]=id.data[i+1]=id.data[i+2]=v;id.data[i+3]=255}x.putImageData(id,0,0);arr.push(c)}return arr}
const SP={};
function glowAt(sp,x,y,r,a,op='lighter'){if(a<=.003)return;g.save();g.globalCompositeOperation=op;g.globalAlpha=Math.min(1,a);g.drawImage(sp,x-r,y-r,r*2,r*2);g.restore()}
