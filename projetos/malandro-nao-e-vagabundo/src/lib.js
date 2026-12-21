'use strict';
/* ============ base ============ */
const W=1080,H=1920,FPS=30,DUR=60,BPM=100,BEAT=60/BPM; // 1 tempo = 0,6s
const LITE=location.search.includes('lite');
const cv=document.getElementById('c');const g=cv.getContext('2d');
const AS=window.ASSETS;const CAPS=AS.caps;const VO_AT=AS.voAt;const SALVE=AS.salve;
const bt=n=>n*BEAT; // tempo n -> segundos

/* ---------- utilidades ---------- */
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lerp=(a,b,t)=>a+(b-a)*t;
const prog=(t,a,b)=>clamp((t-a)/(b-a));
const TAU=Math.PI*2;
const sstep=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*(3-2*t)};
function cbez(x1,y1,x2,y2){ // cubic-bezier como no CSS
  const A=(a,b)=>1-3*b+3*a,B=(a,b)=>3*b-6*a,C=a=>3*a;
  const bz=(t,a,b)=>((A(a,b)*t+B(a,b))*t+C(a))*t,d=(t,a,b)=>3*A(a,b)*t*t+2*B(a,b)*t+C(a);
  return x=>{if(x<=0)return 0;if(x>=1)return 1;let t=x;for(let i=0;i<8;i++){const e=bz(t,x1,x2)-x,s=d(t,x1,x2);if(Math.abs(e)<1e-5)break;if(Math.abs(s)<1e-6)break;t-=e/s}t=clamp(t);return bz(t,y1,y2)};
}
const E={
  enter:cbez(.16,1,.3,1),      // entra rápido e assenta
  pop:cbez(.34,1.56,.64,1),    // passa do ponto e volta (marca do vídeo)
  exit:cbez(.7,0,.84,0),       // sai acelerando
  move:cbez(.65,0,.35,1),      // muda de lugar
  out:t=>1-Math.pow(1-t,3),in:t=>t*t*t,
  io:t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,
  sine:t=>-(Math.cos(Math.PI*t)-1)/2,
};
const bump=(t,a,b,c)=>t<a||t>c?0:(t<b?E.sine(prog(t,a,b)):1-E.sine(prog(t,b,c)));
function hash(n){const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)}
function noise1(x){const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return lerp(hash(i),hash(i+1),u)*2-1}
const pulse=(t,k=9)=>{const p=((t%BEAT)+BEAT)%BEAT;return Math.exp(-p*k)}; // batida do samba
function hexRgb(h){h=h.replace('#','');return [parseInt(h.slice(0,2),16),parseInt(h.slice(2,4),16),parseInt(h.slice(4,6),16)]}
const rgba=(h,a)=>{const [r,gg,b]=hexRgb(h);return `rgba(${r},${gg},${b},${a})`};
function mk(w,h){const c=document.createElement('canvas');c.width=Math.max(1,Math.round(w));c.height=Math.max(1,Math.round(h));return c}
function scalarKF(list,t,ease=E.io){
  if(t<=list[0][0])return list[0][1];
  for(let i=0;i<list.length-1;i++){const [t0,a]=list[i],[t1,b]=list[i+1];if(t<=t1)return lerp(a,b,(list[i+1][2]||ease)(prog(t,t0,t1)))}
  return list[list.length-1][1];
}
function fillKF(list){let prev={};return list.map(([t,o,e])=>{prev={...prev,...o};return [t,prev,e]})}
function objKF(list,t){ // [t,{...},ease opcional do trecho que chega neste ponto]
  if(t<=list[0][0])return {...list[0][1]};
  for(let i=0;i<list.length-1;i++){const [t0,a]=list[i],[t1,b,e]=list[i+1];if(t<=t1){const p=(e||E.io)(prog(t,t0,t1));const o={};for(const k in b)o[k]=lerp(a[k]!==undefined?a[k]:b[k],b[k],p);return o}}
  return {...list[list.length-1][1]};
}
function rr(x,y,w,h,r){g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath()}

/* ---------- paleta (vem do tema: Lapa à noite, terno branco, gravata vermelha) ---------- */
const COL={
  night:'#120d0b',night2:'#1e1512',cream:'#f2e6cc',creamHi:'#fff7e6',straw:'#efe1bd',
  red:'#c4262a',redDeep:'#7d1216',gold:'#f3b23f',goldHi:'#ffd884',amber:'#ff9f3a',
  lime:'#c6f24e',ink:'#0a3a26',stone:'#2a2422'
};

/* ---------- câmera e registro de layout ---------- */
function withCam(cam,fn){ // cam = {cx,cy,k,rot}: ponto do mundo no centro da tela
  g.save();g.translate(W/2,H/2);if(cam.rot)g.rotate(cam.rot);g.scale(cam.k,cam.k);g.translate(-cam.cx,-cam.cy);fn();g.restore();
}
let LAYOUT=[];
function claim(id,kind,x,y,w,h){
  const m=g.getTransform(),P=[[x,y],[x+w,y],[x,y+h],[x+w,y+h]].map(([a,c])=>[m.a*a+m.c*c+m.e,m.b*a+m.d*c+m.f]);
  const xs=P.map(p=>p[0]),ys=P.map(p=>p[1]);LAYOUT.push({id,kind,x:Math.min(...xs),y:Math.min(...ys),w:Math.max(...xs)-Math.min(...xs),h:Math.max(...ys)-Math.min(...ys)});
}
function claimScreen(id,kind,x,y,w,h){g.save();g.setTransform(1,0,0,1,0,0);claim(id,kind,x,y,w,h);g.restore()}

/* ---------- texto ---------- */
function font(w,s){g.font=`${w} ${s}px Sora`}
function spacing(px){if(g.letterSpacing!==undefined)g.letterSpacing=px+'px'}
// palavra grande com entrada "pop"; devolve a largura
function popWord(txt,x,y,size,t0,t,{w=800,col=COL.cream,align='center',out=1e9,shadow=0,id=null,rot=0,alpha=1,pill=null}={}){
  const p=prog(t,t0,t0+.45);if(p<=0)return 0;const q=1-prog(t,out,out+.25);if(q<=0)return 0;
  font(w,size);spacing(-size*.03);const tw=g.measureText(txt).width;
  g.save();g.translate(x,y+(1-E.enter(p))*size*.35);g.rotate(rot);const s=lerp(.6,1,E.pop(p))*(1-.15*(1-q));g.scale(s,s);
  g.globalAlpha=clamp(p*3)*q*alpha;g.textAlign=align;g.textBaseline='middle';
  if(pill){const ax0=align==='center'?-tw/2:align==='right'?-tw:0;rr(ax0-size*.38,-size*.68,tw+size*.76,size*1.36,size*.3);g.fillStyle=pill;g.fill()}
  if(shadow){g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=shadow;g.shadowOffsetY=shadow*.3}
  g.fillStyle=col;g.fillText(txt,0,0);g.restore();spacing(0);
  if(id&&alpha*q>.05){const ax=align==='center'?x-tw/2:align==='right'?x-tw:x;claim(id,'text',ax,y-size*.55,tw,size*1.1)}
  return tw;
}

/* ---------- grão de filme ---------- */
function makeGrain(){const arr=[];for(let k=0;k<4;k++){const c=mk(540,960),x=c.getContext('2d');const id=x.createImageData(540,960);
  for(let i=0;i<id.data.length;i+=4){const v=hash(i*.0137+k*91.7)*255;id.data[i]=id.data[i+1]=id.data[i+2]=v;id.data[i+3]=255}x.putImageData(id,0,0);arr.push(c)}return arr}
function dotSprite(hex,size=256,core=0){const c=mk(size,size),x=c.getContext('2d');const gr=x.createRadialGradient(size/2,size/2,0,size/2,size/2,size/2);
  gr.addColorStop(0,rgba(hex,1));if(core)gr.addColorStop(core,rgba(hex,.85));gr.addColorStop(.45,rgba(hex,.32));gr.addColorStop(1,rgba(hex,0));x.fillStyle=gr;x.fillRect(0,0,size,size);return c}
const SP={};
function glowAt(sp,x,y,r,a,op='lighter'){if(a<=.003)return;g.save();g.globalCompositeOperation=op;g.globalAlpha=Math.min(1,a);g.drawImage(sp,x-r,y-r,r*2,r*2);g.restore()}

/* ---------- legendas (estilo da série @meuconga) ---------- */
function capWindows(){
  return CAPS.map((c,i)=>{const s=c.words[0].t-.12;const last=c.words[c.words.length-1].e;const next=CAPS[i+1]?CAPS[i+1].words[0].t-.12:1e9;
    return {c,s,e:Math.min(next,last+1.0)}});
}
let CW=null;
function layoutCap(c,size,maxW){
  const words=c.words.map(w=>{font(w.hl?800:600,size);return {...w,wd:g.measureText(w.w).width}});
  const sp=size*.3;const lines=[];let cur=[],lw=0;
  words.forEach(w=>{const add=(cur.length?sp:0)+w.wd;if(cur.length&&lw+add>maxW){lines.push({ws:cur,w:lw});cur=[w];lw=w.wd}else{cur.push(w);lw+=add}});
  if(cur.length)lines.push({ws:cur,w:lw});return {lines,sp};
}
let CAP_Y=1415; // cada plano pode mover a legenda (definido em render)
function drawCaptions(t){
  if(!CW)CW=capWindows();
  for(const cw of CW){
    if(t<cw.s||t>cw.e)continue;
    const c=cw.c;const size=74,lh=98,maxW=820;const {lines,sp}=layoutCap(c,size,maxW);
    const outP=prog(t,cw.e-.2,cw.e);const y0=CAP_Y-(lines.length-1)*lh/2-outP*24;
    g.save();g.textBaseline='middle';g.textAlign='left';
    lines.forEach((ln,li)=>{
      let x=540-ln.w/2;const y=y0+li*lh;
      claim('legenda','text',x-14,y-size*.62,ln.w+28,size*1.24);
      ln.ws.forEach(w=>{
        const p=prog(t,w.t-.07,w.t+.2);if(p<=0){x+=w.wd+sp;return}
        const a=E.out(p)*(1-outP);const dy=(1-E.out(p))*30;
        font(w.hl?800:600,size);
        const cx=x+w.wd/2;g.save();g.translate(cx,y+dy);
        if(w.hl){const pop=1+.22*(1-E.pop(p));g.scale(pop,pop)}
        g.globalAlpha=a;let fill='#fff8ec';
        if(w.hl==='lime'){ // a palavra nasce clara; o marcador verde passa e ela vira tinta escura só onde ele já cobriu
          const mp=E.out(prog(t,w.t,w.t+.3));
          g.shadowColor='rgba(0,0,0,.75)';g.shadowBlur=20;g.shadowOffsetY=3;g.fillStyle='#fff8ec';g.fillText(w.w,-w.wd/2,0);g.shadowBlur=0;g.shadowOffsetY=0;
          if(mp>0){const pw=(w.wd+28)*mp;rr(-w.wd/2-14,-size*.62,pw,size*1.24,14);g.fillStyle=COL.lime;g.fill();
            g.save();g.beginPath();g.rect(-w.wd/2-14,-size*.7,pw,size*1.4);g.clip();g.fillStyle=COL.ink;g.fillText(w.w,-w.wd/2,0);g.restore()}
          g.restore();x+=w.wd+sp;return;
        } else if(w.hl==='red'){rr(-w.wd/2-14,-size*.62,w.wd+28,size*1.24,14);g.fillStyle='rgba(22,8,6,.9)';g.fill();
          fill='#ff6b5b';g.shadowColor='rgba(255,40,20,.5)';g.shadowBlur=16}
        else if(w.hl==='gold'){fill=COL.goldHi;g.shadowColor='rgba(120,60,0,.9)';g.shadowBlur=26}
        else if(w.hl==='strike'){fill='#ff5a4a';g.shadowColor='rgba(0,0,0,.7)';g.shadowBlur=18}
        else{g.shadowColor='rgba(0,0,0,.75)';g.shadowBlur=20;g.shadowOffsetY=3}
        g.fillStyle=fill;g.fillText(w.w,-w.wd/2,0);g.shadowBlur=0;g.shadowOffsetY=0;
        if(w.hl==='strike'){const sp2=E.out(prog(t,w.t+.15,w.t+.5));g.strokeStyle='#ff5a4a';g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(-w.wd/2-10,4);g.lineTo(-w.wd/2-10+(w.wd+20)*sp2,4);g.stroke()}
        g.restore();x+=w.wd+sp;
      });
    });
    g.restore();
  }
}
/* ---------- marca do canal ---------- */
function drawHandle(t,a=1){
  if(a<=0)return;const p=E.enter(prog(t,.2,.8));g.save();g.globalAlpha=a*p;font(700,34);const tw=g.measureText('@meuconga').width;
  const w=tw+56,h=58,x=540-w/2,y=176+(1-p)*-20;rr(x,y,w,h,29);g.fillStyle='rgba(10,8,7,.55)';g.fill();g.strokeStyle=rgba(COL.lime,.55);g.lineWidth=2;g.stroke();
  g.fillStyle=COL.lime;g.textAlign='center';g.textBaseline='middle';g.fillText('@meuconga',540,y+h/2+1);g.restore();if(a*p>.05)claimScreen('marca','text',x,y,w,h);
}
