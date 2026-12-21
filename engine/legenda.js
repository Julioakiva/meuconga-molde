/* ============ legendas palavra por palavra (estilo @meuconga) + marca ============ */
function capWindows(){
  return CAPS.map((c,i)=>{const s=c.words[0].t-.12;const last=c.words[c.words.length-1].e;const next=CAPS[i+1]?CAPS[i+1].words[0].t-.12:1e9;
    const end=c.fim!=null?Math.min(c.fim,last+1.0):last+1.0;return {c,s,e:Math.min(next,end)}});
}
let CW=null;
function layoutCap(c,size,maxW){
  const words=c.words.map(w=>{font(w.hl?800:600,size);return {...w,wd:g.measureText(w.w).width}});
  const sp=size*.3;const lines=[];let cur=[],lw=0;
  words.forEach(w=>{const add=(cur.length?sp:0)+w.wd;if(cur.length&&lw+add>maxW){lines.push({ws:cur,w:lw});cur=[w];lw=w.wd}else{cur.push(w);lw+=add}});
  if(cur.length)lines.push({ws:cur,w:lw});return {lines,sp};
}
let CAP_Y=1415; // cada cena pode mudar (definido no render)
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
        g.globalAlpha=a;let fill=COL.creme;
        if(w.hl==='lime'){ // nasce clara; o marcador verde passa e ela vira tinta escura só onde ele já cobriu
          const mp=E.out(prog(t,w.t,w.t+.3));
          g.shadowColor='rgba(0,0,0,.75)';g.shadowBlur=20;g.shadowOffsetY=3;g.fillStyle=COL.creme;g.fillText(w.w,-w.wd/2,0);g.shadowBlur=0;g.shadowOffsetY=0;
          if(mp>0){const pw=(w.wd+28)*mp;rr(-w.wd/2-14,-size*.62,pw,size*1.24,14);g.fillStyle=COL.lime;g.fill();
            g.save();g.beginPath();g.rect(-w.wd/2-14,-size*.7,pw,size*1.4);g.clip();g.fillStyle=COL.ink;g.fillText(w.w,-w.wd/2,0);g.restore()}
          g.restore();x+=w.wd+sp;return;
        } else if(w.hl==='red'){fill=COL.vermelho;g.shadowColor='rgba(120,0,0,.9)';g.shadowBlur=26}
        else if(w.hl==='gold'){fill=COL.ouro;g.shadowColor='rgba(120,60,0,.9)';g.shadowBlur=26}
        else if(w.hl==='strike'){fill=COL.vermelho;g.shadowColor='rgba(0,0,0,.7)';g.shadowBlur=18}
        else{g.shadowColor='rgba(0,0,0,.75)';g.shadowBlur=20;g.shadowOffsetY=3}
        g.fillStyle=fill;g.fillText(w.w,-w.wd/2,0);g.shadowBlur=0;g.shadowOffsetY=0;
        if(w.hl==='strike'){const sp2=E.out(prog(t,w.t+.15,w.t+.5));g.strokeStyle=COL.vermelho;g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(-w.wd/2-10,4);g.lineTo(-w.wd/2-10+(w.wd+20)*sp2,4);g.stroke()}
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
