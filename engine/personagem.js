/* ============ personagens: imagem parada ou clipe, integrados com luz de cena ============ */
const CH={}; // id -> {img, fig, clips:{nome:{fr,fig}}, info}
// medidas a partir da transparência: caixa do corpo e meio dos pés (em px da imagem)
function alphaMetrics(srcs,w,h,ancoraX){
  const s=.25,cw=Math.ceil(w*s),chh=Math.ceil(h*s);const c=mk(cw,chh),x=c.getContext('2d',{willReadFrequently:true});
  const masks=srcs.map(src=>{x.clearRect(0,0,cw,chh);x.drawImage(src,0,0,cw,chh);const d=x.getImageData(0,0,cw,chh).data;const m=new Uint8Array(cw*chh);for(let i=0;i<m.length;i++)m[i]=d[i*4+3]>64?1:0;return m});
  const rows=new Int32Array(chh),cols=new Int32Array(cw);
  masks.forEach(m=>{for(let yy=0;yy<chh;yy++)for(let xx=0;xx<cw;xx++)if(m[yy*cw+xx]){rows[yy]++;cols[xx]++}});
  const need=2*masks.length;let y0=0,y1=chh-1,x0=0,x1=cw-1;
  while(y0<chh-1&&rows[y0]<need)y0++;while(y1>0&&rows[y1]<need)y1--;while(x0<cw-1&&cols[x0]<need)x0++;while(x1>0&&cols[x1]<need)x1--;
  // pés: faixa de baixo (3% da altura) da última fonte
  const m=masks[masks.length-1],band=Math.max(1,Math.round((y1-y0)*.03));let fx0=1e9,fx1=-1;
  for(let yy=y1-band;yy<=y1;yy++)for(let xx=x0;xx<=x1;xx++)if(m[yy*cw+xx]){fx0=Math.min(fx0,xx);fx1=Math.max(fx1,xx)}
  const bb=[x0/s,y0/s,(x1+1)/s,(y1+1)/s];const fx=ancoraX!=null?ancoraX:(fx1>=0?(fx0+fx1+1)/2/s:(bb[0]+bb[2])/2);
  return {bb,fx,fy:bb[3],h:bb[3]-bb[1],cx:(bb[0]+bb[2])/2};
}
async function loadClip(src){
  const v=document.createElement('video');v.muted=true;v.playsInline=true;v.preload='auto';v.src=src;
  await new Promise((r,j)=>{v.onloadeddata=r;v.onerror=j});
  const n=Math.floor(v.duration*24);const fr=[];
  for(let i=0;i<n;i++){v.currentTime=(i+.5)/24;await new Promise(r=>v.onseeked=r);fr.push(await createImageBitmap(v))}
  return fr;
}
async function loadChars(){
  for(const [id,P] of Object.entries(AS.personagens||{})){
    const C={info:P,clips:{}};
    if(P.imagem){C.img=await loadImg(P.imagem);C.fig=alphaMetrics([C.img],C.img.width,C.img.height,P.ancora_x)}
    for(const [nome,src] of Object.entries(P.clipes||{})){
      if(LITE){C.clips[nome]={fr:[],fig:null};continue}
      const fr=await loadClip(src);if(!fr.length)continue;const pick=[0,.25,.5,.75,1].map(q=>fr[Math.min(fr.length-1,Math.round(q*(fr.length-1)))]);
      C.clips[nome]={fr,fig:alphaMetrics(pick,fr[0].width,fr[0].height)};
      if(!C.img){C.img=fr[0];C.fig=C.clips[nome].fig}
    }
    if(LITE&&!C.img&&P.quadro){C.img=await loadImg(P.quadro);C.fig=alphaMetrics([C.img],C.img.width,C.img.height)}
    CH[id]=C;
  }
}
function shadowAt(x,y,rx,ry,a){if(a<=0)return;g.save();g.translate(x,y);g.scale(1,ry/rx);const gr=g.createRadialGradient(0,0,0,0,0,rx);gr.addColorStop(0,`rgba(0,0,0,${a})`);gr.addColorStop(.6,`rgba(0,0,0,${a*.5})`);gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.beginPath();g.arc(0,0,rx,0,TAU);g.fill();g.restore()}
/* st = {x,y: pés na tela; h: altura da figura em px; a; clipe; clipT (s); rot; sx; breathe; t;
         dark (0..1 escurece de baixo); warm/warmCol/lightX (luz quente de um lado); rim/rimCol (contorno de luz);
         aura/auraCol (brilho atrás do corpo); shadow (sombra no chão)} */
function drawChar(id,st){
  const C=CH[id];if(!C||!C.img)return null;
  let fig=C.fig,clip=null;
  if(st.clipe&&C.clips[st.clipe]&&C.clips[st.clipe].fr.length){clip=C.clips[st.clipe];fig=clip.fig}
  const k=st.h/fig.h;const b=st.breathe||0,tt=st.t||0;
  const sy=1+.008*b*Math.sin(TAU*tt/3.4),rot=(st.rot||0)+.005*b*Math.sin(TAU*tt/5.3);
  const bw=(fig.bb[2]-fig.bb[0])*k,bh=(fig.bb[3]-fig.bb[1])*k;
  const ext=Math.max(fig.fx-fig.bb[0],fig.bb[2]-fig.fx)*k*1.08+bh*Math.abs(rot)+40,by=Math.floor(st.y-bh*1.03)-40;
  // com clipe, a área de desenho cobre o quadro inteiro do clipe: braço levantado não é cortado
  let ex=ext,ey=by;if(clip){const f0=clip.fr[0];ex=Math.max(ex,Math.max(fig.fx,f0.width-fig.fx)*k*Math.abs(st.sx||1)+bh*Math.abs(rot)+40);ey=Math.min(ey,Math.floor(st.y-fig.fy*k*sy)-40)}
  const x0=Math.max(0,Math.floor(st.x-ex)),y0=Math.max(0,ey),x1=Math.min(W,Math.ceil(st.x+ex)),y1=Math.min(H,Math.ceil(st.y+40));if(x1<=x0||y1<=y0)return null;
  const w=x1-x0,h=y1-y0;
  const B=SP.fb,X=B.getContext('2d');X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='source-over';X.globalAlpha=1;X.filter='none';X.clearRect(0,0,w+2,h+2);
  X.translate(-x0,-y0);X.translate(st.x,st.y);if(rot)X.rotate(rot);X.scale(k*(st.sx||1),k*sy);X.translate(-fig.fx,-fig.fy);
  if(clip){const fr=clip.fr;const c=clamp((st.clipT||0)*24,0,fr.length-1.001);const i=Math.floor(c),f=c-i;X.drawImage(fr[i],0,0);
    if(f>.04&&fr[i+1]){X.globalAlpha=f;X.drawImage(fr[i+1],0,0);X.globalAlpha=1}}
  else X.drawImage(C.img,0,0);
  X.setTransform(1,0,0,1,-x0,-y0);X.globalCompositeOperation='source-atop';
  const top=st.y-st.h;
  if(st.dark){const gr=X.createLinearGradient(0,top,0,st.y);gr.addColorStop(0,`rgba(12,6,6,${st.dark*.25})`);gr.addColorStop(.55,`rgba(12,6,6,${st.dark*.5})`);gr.addColorStop(1,`rgba(8,4,4,${st.dark*.85})`);X.fillStyle=gr;X.fillRect(x0,y0,w,h)}
  if(st.warm){const lx=st.lightX||-1;const wg=X.createLinearGradient(st.x+lx*bw*.6,0,st.x-lx*bw*.4,0);wg.addColorStop(0,rgba(st.warmCol||'#ffb060',st.warm));wg.addColorStop(1,rgba(st.warmCol||'#ffb060',0));X.fillStyle=wg;X.fillRect(x0,y0,w,h)}
  X.globalCompositeOperation='source-over';X.setTransform(1,0,0,1,0,0);
  if(st.rim){const R=SP.rimF,RX=R.getContext('2d');RX.setTransform(1,0,0,1,0,0);RX.globalCompositeOperation='source-over';RX.globalAlpha=1;RX.clearRect(0,0,w+2,h+2);
    RX.drawImage(B,0,0,w,h,0,0,w,h);RX.globalCompositeOperation='source-in';RX.fillStyle=st.rimCol||'#ffb050';RX.fillRect(0,0,w,h);
    const off=Math.max(2.5,st.h*.0042),lx=st.lightX||-1;RX.globalCompositeOperation='destination-out';RX.drawImage(B,0,0,w,h,-lx*off,off*.55,w,h);
    X.globalCompositeOperation='source-atop';X.globalAlpha=clamp(st.rim);X.filter='blur(1.5px)';X.drawImage(R,0,0,w,h,0,0,w,h);X.filter='none';X.globalAlpha=1;X.globalCompositeOperation='source-over'}
  const a=st.a==null?1:st.a;
  // aura: silhueta colorida e desfocada atrás do corpo
  if(st.aura>0){const s4=.25,A1=SP.au1,A2=SP.au2,a1=A1.getContext('2d'),a2=A2.getContext('2d');const sw=Math.ceil(w*s4),sh=Math.ceil(h*s4);
    a1.globalCompositeOperation='source-over';a1.clearRect(0,0,A1.width,A1.height);a1.drawImage(B,0,0,w,h,0,0,sw,sh);a1.globalCompositeOperation='source-in';a1.fillStyle=st.auraCol||COL.luz1;a1.fillRect(0,0,sw,sh);
    a2.clearRect(0,0,A2.width,A2.height);a2.filter='blur(13px)';a2.drawImage(A1,0,0,sw,sh,20,20,sw,sh);a2.drawImage(A1,0,0,sw,sh,20,20,sw,sh);a2.filter='none';
    g.save();g.globalCompositeOperation='lighter';g.globalAlpha=clamp(st.aura*a);const sc=1.05;const cx=st.x,cy=st.y-st.h*.5;
    g.translate(cx,cy);g.scale(sc,sc);g.translate(-cx,-cy);g.drawImage(A2,0,0,sw+40,sh+40,x0-80,y0-80,(sw+40)/s4,(sh+40)/s4);g.restore()}
  if(st.shadow)shadowAt(st.x,st.y-4,bw*.42,bw*.07,st.shadow*a);
  g.save();g.globalAlpha=a;g.drawImage(B,0,0,w,h,x0,y0,w,h);g.restore();
  return {x0,y0,x1,y1,k,top,fig};
}
// ponto da imagem do personagem -> tela (fração da caixa do corpo: u=0 esquerda..1 direita, v=0 topo..1 pés)
function charPt(id,st,u,v){const C=CH[id];if(!C||!C.fig)return [st.x,st.y-st.h*(1-v)];const f=C.fig,k=st.h/f.h;return [st.x+(f.bb[0]+(f.bb[2]-f.bb[0])*u-f.fx)*k*(st.sx||1),st.y-(1-v)*st.h]}
