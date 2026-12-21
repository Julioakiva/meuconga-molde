/* ============ o mundo: a calçada da Lapa à noite ============ */

/* ---------- calçada portuguesa: pedrinhas de verdade (Voronoi) ---------- */
function makePave(size,cell,kind,seed=1){
  const n=Math.round(size/cell),cs=size/n;
  const px=new Float32Array(n*n),py=new Float32Array(n*n),cr=new Float32Array(n*n*3);
  for(let j=0;j<n;j++)for(let i=0;i<n;i++){
    const k=j*n+i;px[k]=(i+.5+(hash(k*1.731+seed)-.5)*.78)*cs;py[k]=(j+.5+(hash(k*2.913+seed*1.3)-.5)*.78)*cs;
    let black=false;
    if(kind==='wave'){const u=px[k]/size,v=py[k]/size;black=Math.sin(TAU*(v*3+.32*Math.sin(TAU*u*2)))>0}
    else if(kind==='black')black=true;
    const vr=hash(k*5.17+seed*2.1)-.5,hu=hash(k*8.3+seed)-.5;
    if(black){cr[k*3]=46+vr*18;cr[k*3+1]=43+vr*16;cr[k*3+2]=42+vr*14}
    else{cr[k*3]=226+vr*22+hu*8;cr[k*3+1]=214+vr*22;cr[k*3+2]=190+vr*24-hu*10}
  }
  const c=mk(size,size),x=c.getContext('2d'),id=x.createImageData(size,size),d=id.data;
  for(let y=0;y<size;y++){const j0=Math.floor(y/cs);
    for(let xx=0;xx<size;xx++){const i0=Math.floor(xx/cs);let d1=1e9,d2=1e9,k1=0,ox1=0,oy1=0;
      for(let dj=-1;dj<=1;dj++)for(let di=-1;di<=1;di++){
        let i=i0+di,j=j0+dj,ox=0,oy=0;if(i<0){i+=n;ox=-size}else if(i>=n){i-=n;ox=size}if(j<0){j+=n;oy=-size}else if(j>=n){j-=n;oy=size}
        const k=j*n+i,ddx=px[k]+ox-xx,ddy=py[k]+oy-y,dd=ddx*ddx+ddy*ddy;
        if(dd<d1){d2=d1;d1=dd;k1=k;ox1=ddx;oy1=ddy}else if(dd<d2)d2=dd;}
      const e=Math.sqrt(d2)-Math.sqrt(d1);const r=Math.sqrt(d1)/(cs*.72);
      let sh=1-.3*r*r+.1*clamp((ox1+oy1)/cs,-1,1)+(hash(y*1031+xx*.7)-.5)*.05;
      const m=sstep(.6,2.1,e);const o=(y*size+xx)*4;
      d[o]=lerp(24,cr[k1*3]*sh,m);d[o+1]=lerp(21,cr[k1*3+1]*sh,m);d[o+2]=lerp(19,cr[k1*3+2]*sh,m);d[o+3]=255;
    }}
  x.putImageData(id,0,0);return c;
}
function mips(c){const out=[c];let cur=c;for(let i=0;i<3;i++){const n=mk(cur.width/2,cur.height/2),x=n.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(cur,0,0,n.width,n.height);out.push(n);cur=n}
  return out.map(m=>({c:m,p:g.createPattern(m,'repeat')}))}
const TILE=1024,TILE_M=3.0; // o ladrilho cobre 3m x 3m de calçada (pedrinhas de ~4cm)

/* ---------- câmera de rua (perspectiva real) ---------- */
// cam = {x, h (altura do olho, m), z, f (px), hy (linha do horizonte, px), cx (centro x px)}
const depthS=(cam,z)=>cam.f/Math.max(.05,z-cam.z);
function proj(cam,X,Y,Z){const s=depthS(cam,Z);return [cam.cx+(X-cam.x)*s,cam.hy+(cam.h-Y)*s,s]}
function drawFloor(cam,M,y0=0,y1=H){
  const top=Math.max(Math.ceil(cam.hy+1),y0|0);
  for(let y=top;y<y1;y++){
    const dy=y+.5-cam.hy;const z=cam.h*cam.f/dy;const s=cam.f/z;
    const a0=s*TILE_M/TILE;let lev=0;while(a0*(1<<lev)<.55&&lev<3)lev++;
    const a=a0*(1<<lev);const v=(z+cam.z)*TILE/TILE_M/(1<<lev);
    const P=M[lev].p;P.setTransform(new DOMMatrix([a,0,0,1,cam.cx-cam.x*s,y-v]));g.fillStyle=P;g.fillRect(0,y,W,1);
  }
}
// luz sobre o chão: ambiente escuro x poças de luz dos postes (multiplica a cor das pedras)
function lightFloor(cam,amb,lights,y0){
  const L=SP.lightC,x=L.getContext('2d');x.globalCompositeOperation='source-over';x.fillStyle=amb;x.fillRect(0,0,W,H);
  x.globalCompositeOperation='lighter';
  for(const l of lights){const d=l.z-cam.z;if(d<.3)continue;const [sx,sy,s]=proj(cam,l.x,0,l.z);const rx=l.r*s,ry=Math.max(4,l.r*s*cam.h/d);
    x.save();x.translate(sx,sy);x.scale(1,ry/rx);const gr=x.createRadialGradient(0,0,0,0,0,rx);gr.addColorStop(0,rgba(l.col,l.a));gr.addColorStop(.45,rgba(l.col,l.a*.45));gr.addColorStop(1,rgba(l.col,0));
    x.fillStyle=gr;x.beginPath();x.arc(0,0,rx,0,TAU);x.fill();x.restore()}
  g.save();g.globalCompositeOperation='multiply';const top=Math.max(0,Math.floor(y0));g.drawImage(L,0,top,W,H-top,0,top,W,H-top);g.restore();
  // névoa perto do horizonte
  // (só quando o chão vai longe: com parede perto, sem névoa)
  const fy0=Math.max(cam.hy,y0||0),fa=clamp(1-(fy0-cam.hy)/150);
  if(fa>0){const fg=g.createLinearGradient(0,fy0,0,fy0+260);fg.addColorStop(0,`rgba(30,18,14,${.95*fa})`);fg.addColorStop(1,'rgba(30,18,14,0)');g.fillStyle=fg;g.fillRect(0,fy0,W,260)}
}

/* ---------- fundo: Arcos da Lapa, sobrados e céu ---------- */
const BK={w:3200,h:1300,gy:1150,s:26}; // panorama pré-desenhado: 26 px por metro, chão em gy
function makeBackdrop(){
  const c=mk(BK.w,BK.h),x=c.getContext('2d'),m=BK.s,gy=BK.gy,cx=BK.w/2;
  const sky=x.createLinearGradient(0,0,0,gy);sky.addColorStop(0,'#07080d');sky.addColorStop(.55,'#141019');sky.addColorStop(.85,'#2c1a17');sky.addColorStop(1,'#4a2a1a');
  x.fillStyle=sky;x.fillRect(0,0,BK.w,BK.h);
  // estrelas fracas
  for(let i=0;i<160;i++){x.fillStyle=`rgba(255,240,220,${.15+hash(i*3.1)*.4})`;const r=.6+hash(i*7.7)*1.2;x.beginPath();x.arc(hash(i*1.3)*BK.w,hash(i*2.9)*gy*.55,r,0,TAU);x.fill()}
  // brilho da cidade no horizonte
  const cg=x.createRadialGradient(cx,gy,0,cx,gy,BK.w*.6);cg.addColorStop(0,'rgba(255,140,60,.35)');cg.addColorStop(1,'rgba(255,140,60,0)');x.fillStyle=cg;x.fillRect(0,0,BK.w,BK.h);
  // sobrados ao fundo (atrás dos arcos)
  const cols=['#2a2630','#33261f','#24302f','#3a2526','#2d2b22'];let bx=0,i=0;
  while(bx<BK.w){const bw=(6+hash(i*4.1)*4)*m,bh=(9+hash(i*2.3)*7)*m;x.fillStyle=cols[i%cols.length];x.fillRect(bx,gy-bh,bw-2,bh);
    for(let r=0;r<3;r++)for(let k=0;k<3;k++){const wx=bx+bw*(.18+k*.28),wy=gy-bh+bh*(.18+r*.27);if(wy>gy-1.5*m)continue;const on=hash(i*31+r*7+k)>.45;
      x.fillStyle=on?`rgba(255,${170+hash(i+r+k)*50|0},90,.85)`:'rgba(10,8,10,.8)';x.fillRect(wx,wy,bw*.12,bh*.14)}
    bx+=bw;i++}
  // Arcos da Lapa (duas fileiras de arcos, creme iluminado de baixo)
  const H1=10.5*m,H2=6*m,span=6.4*m,pier=1.6*m,top=gy-H1-H2-1.2*m;
  const ag=x.createLinearGradient(0,top,0,gy);ag.addColorStop(0,'#9c8d78');ag.addColorStop(.5,'#d9c8a8');ag.addColorStop(1,'#f4e3c0');
  x.fillStyle=ag;x.fillRect(0,top,BK.w,gy-top);
  x.globalCompositeOperation='destination-out';
  for(let a=-1;a*span<BK.w+span;a++){const ax=a*span+pier/2+(BK.w/2%span),ow=span-pier;
    // arco de baixo
    x.beginPath();x.moveTo(ax,gy);x.lineTo(ax,gy-H1+ow/2);x.arc(ax+ow/2,gy-H1+ow/2,ow/2,Math.PI,0);x.lineTo(ax+ow,gy);x.closePath();x.fill();
    // arco de cima
    const y2=gy-H1-.6*m;x.beginPath();x.moveTo(ax,y2);x.lineTo(ax,y2-H2+ow/2);x.arc(ax+ow/2,y2-H2+ow/2,ow/2,Math.PI,0);x.lineTo(ax+ow,y2);x.closePath();x.fill()}
  x.globalCompositeOperation='destination-over';
  // o que se vê pelos arcos: céu e sobrados já desenhados ficam por trás
  x.globalCompositeOperation='source-over';
  // repinta céu+sobrados atrás (desenho em camada separada)
  const back=mk(BK.w,BK.h),bxx=back.getContext('2d');bxx.fillStyle=sky;bxx.fillRect(0,0,BK.w,BK.h);bxx.fillStyle=cg;bxx.fillRect(0,0,BK.w,BK.h);
  i=0;bx=0;while(bx<BK.w){const bw=(5+hash(i*9.1)*4)*m,bh=(6+hash(i*5.3)*6)*m;bxx.fillStyle=cols[(i+2)%cols.length];bxx.fillRect(bx,gy-bh,bw-2,bh);
    for(let r=0;r<2;r++)for(let k=0;k<3;k++){const on=hash(i*17+r*5+k)>.4;bxx.fillStyle=on?'rgba(255,190,110,.8)':'rgba(10,8,10,.8)';bxx.fillRect(bx+bw*(.18+k*.28),gy-bh+bh*(.2+r*.35),bw*.12,bh*.16)}
    bx+=bw;i++}
  const out=mk(BK.w,BK.h),o=out.getContext('2d');o.drawImage(back,0,0);o.drawImage(c,0,0);
  // luz de baixo nos arcos e sombra no topo
  const lg=o.createLinearGradient(0,top,0,gy);lg.addColorStop(0,'rgba(0,0,0,.35)');lg.addColorStop(1,'rgba(0,0,0,0)');o.fillStyle=lg;o.fillRect(0,top,BK.w,gy-top);
  // desfoque de profundidade
  const bl=mk(BK.w,BK.h),b=bl.getContext('2d');b.filter='blur(5px)';b.drawImage(out,0,0);return bl;
}
function drawBackdrop(cam,Zb=70,alpha=1){
  const s=depthS(cam,Zb),k=s/BK.s;const gyS=cam.hy+cam.h*s;const x0=cam.cx+(0-cam.x)*s-BK.w/2*k,y0=gyS-BK.gy*k;
  g.save();g.globalAlpha=alpha;g.drawImage(SP.bk,x0,y0,BK.w*k,BK.h*k);
  if(y0>0){g.fillStyle='#07080d';g.fillRect(0,0,W,y0+1)}
  g.restore();
}

/* ---------- poste antigo da Lapa ---------- */
function drawLamp(cam,X,Z,on=1,t=0){
  const [bx,by,s]=proj(cam,X,0,Z);if(Z-cam.z<.3)return;
  const [lx,ly]=proj(cam,X,3.55,Z);
  g.save();g.fillStyle='#120c0a';g.strokeStyle='#2a1f1a';
  const pw=.09*s;g.fillRect(bx-pw/2,ly,pw,by-ly);g.fillRect(bx-pw*1.6,by-.5*s,pw*3.2,.5*s);
  g.beginPath();g.moveTo(lx-.16*s,ly-.05*s);g.lineTo(lx+.16*s,ly-.05*s);g.lineTo(lx+.1*s,ly+.12*s);g.lineTo(lx-.1*s,ly+.12*s);g.closePath();g.fill();
  g.beginPath();g.moveTo(lx-.2*s,ly-.42*s);g.lineTo(lx+.2*s,ly-.42*s);g.lineTo(lx,ly-.58*s);g.closePath();g.fill();
  const fl=on*(.92+.08*noise1(t*7+X));
  g.fillStyle=`rgba(255,${200+30*fl|0},120,${.95*on})`;g.fillRect(lx-.13*s,ly-.42*s,.26*s,.37*s);
  g.restore();
  glowAt(SP.dotAmber,lx,ly-.24*s,1.8*s,.75*fl);glowAt(SP.dotWarm,lx,ly-.24*s,.5*s,.9*fl);
}

/* ---------- gambiarra (varal de lâmpadas) ---------- */
const BULB_COLS=['#ffd27a','#ff9a4a','#fff0c8','#ff6a4a','#ffd27a','#ffe9a8'];
function drawFestoon(cam,A,B,n,sag,lit,t,salt=0){ // A,B = [X,Y,Z]; lit(i,n) -> 0..1
  const pts=[];for(let i=0;i<=n;i++){const u=i/n;const X=lerp(A[0],B[0],u),Y=lerp(A[1],B[1],u)-sag*4*u*(1-u),Z=lerp(A[2],B[2],u);pts.push(proj(cam,X,Y,Z))}
  g.save();g.strokeStyle='rgba(10,8,8,.9)';g.lineWidth=Math.max(1.5,pts[0][2]*.012);g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke();g.restore();
  for(let i=1;i<n;i++){const p=pts[i],s=p[2];const L=clamp(lit(i,n));const col=BULB_COLS[(i+salt)%BULB_COLS.length];
    g.save();g.fillStyle='#1a1210';g.fillRect(p[0]-.025*s,p[1],.05*s,.06*s);g.fillStyle=L>.05?rgba(col,.35+.65*L):'rgba(70,60,50,.9)';g.beginPath();g.ellipse(p[0],p[1]+.11*s,.045*s,.06*s,0,0,TAU);g.fill();g.restore();
    if(L>.02){glowAt(SP.dotWarm,p[0],p[1]+.11*s,.22*s,L*.95);glowAt(SP.dotAmber,p[0],p[1]+.11*s,.75*s,L*.35)}}
}

/* ---------- pegada dourada ---------- */
function makeFoot(){ // sola de sapato social, vista de cima; 100 x 260 + margem de brilho
  const pad=70,c=mk(100+pad*2,260+pad*2),x=c.getContext('2d');x.translate(pad,pad);
  const sole=()=>{x.beginPath();x.moveTo(50,2);x.bezierCurveTo(90,2,100,46,97,88);x.bezierCurveTo(94,122,76,140,74,160);x.lineTo(26,160);x.bezierCurveTo(24,140,6,122,3,88);x.bezierCurveTo(0,46,10,2,50,2);x.closePath();
    x.moveTo(20,174);x.lineTo(80,174);x.bezierCurveTo(84,208,78,254,50,256);x.bezierCurveTo(22,254,16,208,20,174);x.closePath()};
  x.shadowColor='#ffb028';x.shadowBlur=40;x.fillStyle='#ffc65a';sole();x.fill();x.shadowBlur=18;x.fill();x.shadowBlur=0;
  x.fillStyle='#fff1c4';x.save();x.translate(50,130);x.scale(.72,.82);x.translate(-50,-130);sole();x.fill();x.restore();
  return {c,pad};
}
// pegada no chão da rua (em perspectiva) ou no plano (vista de cima)
function footOnFloor(cam,X,Z,left,ang,a,size=.3){
  if(a<=0)return;const d=Z-cam.z;if(d<.2)return;const [sx,sy,s]=proj(cam,X,0,Z);const L=size*s,sq=cam.h/d;
  const F=SP.foot;const k=L/260;g.save();g.translate(sx,sy);g.scale(1,sq);g.rotate(ang);if(!left)g.scale(-1,1);g.globalCompositeOperation='lighter';g.globalAlpha=clamp(a);
  g.drawImage(F.c,-(50+F.pad)*k,-(130+F.pad)*k,F.c.width*k,F.c.height*k);g.restore();
}
function footFlat(x,y,ang,left,len,a){ // no sistema atual de coordenadas
  if(a<=0)return;const F=SP.foot,k=len/260;g.save();g.translate(x,y);g.rotate(ang);if(!left)g.scale(-1,1);g.globalCompositeOperation='lighter';g.globalAlpha=clamp(a);
  g.drawImage(F.c,-(50+F.pad)*k,-(130+F.pad)*k,F.c.width*k,F.c.height*k);g.restore();
}

/* ---------- personagens ---------- */
const ZE={bb:[328,125,1337,2496],bbc:[60,0,1500,2580],fx:705,fy:2496,h:2371,hm:1.92}; // fx/fy = meio dos pés na imagem parada
const MED={bb:[272,4,758,1528],fx:515,fy:1528,h:1524,hm:1.74};
const MEDC={...MED,bb:[150,-120,880,1528]}; // com o clipe C: espaço para o chapéu e para os braços
const CLIP_RECT=[70.2,6.5,1417.7,2562.7]; // onde o quadro do clipe A cai sobre a imagem parada
// fonte do Zé: imagem parada ou quadro do clipe (tempo do clipe em s)
// desenha o quadro do clipe `nome` no tempo clipT (s); devolve false se o clipe não existe
function clipDraw(ctx,nome,clipT){
  const fr=SP[nome];if(!fr||!fr.length)return false;
  const R=(AS.clipRects&&AS.clipRects[nome])||CLIP_RECT;
  const c=clamp(clipT*24,0,fr.length-1.001);const i=Math.floor(c),f=c-i;
  const A=fr[i]||fr.find(Boolean);ctx.drawImage(A,R[0],R[1],R[2],R[3]);
  if(f>.04&&fr[i+1]){const ga=ctx.globalAlpha;ctx.globalAlpha=ga*f;ctx.drawImage(fr[i+1],R[0],R[1],R[2],R[3]);ctx.globalAlpha=ga}
  return true;
}
const clipDur=nome=>SP[nome]&&SP[nome].length?SP[nome].length/24:0;
function zeSrc(ctx,clipT,a=1,nome='clipA'){
  if(clipT==null||!clipDraw(ctx,nome,clipT))ctx.drawImage(IMG.ze,0,0);
}
// desenha uma figura com luz de cena: st={x,y (pés na tela), s (px por metro), rot, a, clipT, warm, dark, rim, rimCol}
function drawPerson(fig,st,srcFn){
  const k=st.s*fig.hm/fig.h;const bw=(fig.bb[2]-fig.bb[0])*k,bh=(fig.bb[3]-fig.bb[1])*k;
  const R=fig.bbc||fig.bb,rw=(R[2]-R[0])*k,rh=(R[3]-R[1])*k; // área de desenho: cabe o clipe inteiro (braço levantado)
  const bx=Math.floor(st.x+(R[0]-fig.fx)*k)-30,by=Math.floor(st.y+(R[1]-fig.fy)*k)-30;
  const x0=Math.max(0,bx),y0=Math.max(0,by),x1=Math.min(W,bx+rw+60),y1=Math.min(H,by+rh+60);if(x1<=x0||y1<=y0)return;
  const B=SP.fb,X=B.getContext('2d');X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='source-over';X.globalAlpha=1;X.clearRect(0,0,x1-x0,y1-y0);
  X.translate(-x0,-y0);X.translate(st.x,st.y);if(st.rot)X.rotate(st.rot);if(st.sx)X.scale(st.sx,1);X.scale(k,k);X.translate(-fig.fx,-fig.fy);
  srcFn(X);
  X.setTransform(1,0,0,1,-x0,-y0);X.globalCompositeOperation='source-atop';
  // integra na noite: escurece de baixo para cima e aquece do lado da luz
  const top=st.y-fig.hm*st.s;const gr=X.createLinearGradient(0,top,0,st.y);gr.addColorStop(0,`rgba(20,10,8,${st.dark*.25})`);gr.addColorStop(.55,`rgba(20,10,8,${st.dark*.45})`);gr.addColorStop(1,`rgba(15,8,6,${st.dark*.75})`);
  X.fillStyle=gr;X.fillRect(x0,y0,x1-x0,y1-y0);
  if(st.warm){const wg=X.createLinearGradient(st.x+(st.lightX||-1)*bw*.6,0,st.x-(st.lightX||-1)*bw*.4,0);wg.addColorStop(0,rgba(st.warmCol||'#ffb060',st.warm));wg.addColorStop(1,rgba(st.warmCol||'#ffb060',0));X.fillStyle=wg;X.fillRect(x0,y0,x1-x0,y1-y0)}
  if(st.tint){X.fillStyle=st.tint;X.fillRect(x0,y0,x1-x0,y1-y0)}
  X.globalCompositeOperation='source-over';X.setTransform(1,0,0,1,0,0);
  // luz de recorte (rim) só na borda do lado da luz, por dentro da figura
  if(st.rim){const w=x1-x0,h=y1-y0,R=SP.rimF,RX=R.getContext('2d');RX.setTransform(1,0,0,1,0,0);RX.globalCompositeOperation='source-over';RX.globalAlpha=1;RX.clearRect(0,0,w,h);
    RX.drawImage(B,0,0,w,h,0,0,w,h);RX.globalCompositeOperation='source-in';RX.fillStyle=st.rimCol||'#ffb050';RX.fillRect(0,0,w,h);
    const off=Math.max(2.5,st.s*.0065),lx=st.lightX||-1;RX.globalCompositeOperation='destination-out';RX.drawImage(B,0,0,w,h,-lx*off,off*.55,w,h);
    X.globalCompositeOperation='source-atop';X.globalAlpha=clamp(st.rim);X.filter='blur(1.5px)';X.drawImage(R,0,0,w,h,0,0,w,h);X.filter='none';X.globalAlpha=1;X.globalCompositeOperation='source-over';
    if(st.glow){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=st.glow;g.filter='blur(18px)';g.drawImage(R,0,0,w,h,x0,y0,w,h);g.filter='none';g.restore()}}
  g.save();g.globalAlpha=st.a==null?1:st.a;g.drawImage(B,0,0,x1-x0,y1-y0,x0,y0,x1-x0,y1-y0);g.restore();
  return {x0,y0,x1,y1,k};
}
function shadowAt(x,y,rx,ry,a){if(a<=0)return;g.save();g.translate(x,y);g.scale(1,ry/rx);const gr=g.createRadialGradient(0,0,0,0,0,rx);gr.addColorStop(0,`rgba(0,0,0,${a})`);gr.addColorStop(.6,`rgba(0,0,0,${a*.5})`);gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.beginPath();g.arc(0,0,rx,0,TAU);g.fill();g.restore()}
// ponto da imagem do Zé -> tela (para rótulos e rosto)
const zePt=(st,ix,iy)=>{const k=st.s*ZE.hm/ZE.h;return [st.x+(ix-ZE.fx)*k*(st.sx||1),st.y+(iy-ZE.fy)*k]};
const medPt=(st,ix,iy)=>{const k=st.s*MED.hm/MED.h;return [st.x+(ix-MED.fx)*k,st.y+(iy-MED.fy)*k]};

/* ---------- malha: o corpo do médium solta (substitui o clipe C enquanto ele não chega) ---------- */
const MESH={cols:10,rows:20};
function medDisp(u,v,P){
  const bw=MED.bb[2]-MED.bb[0];let dx=0,dy=0;
  const ph=P.ph;const sway=Math.sin(ph),sway2=Math.sin(ph*2);
  const up=Math.pow(1-v,1.25);
  dx+=sway*P.sway*up;                                     // balanço geral (pés fixos)
  const hip=Math.exp(-Math.pow((v-.5)/.12,2)),sho=Math.exp(-Math.pow((v-.2)/.08,2));
  dx+=sway*P.ginga*(hip-.7*sho);                          // ginga: quadril vai, ombro volta
  dy+=-Math.abs(sway2)*P.bounce*(1-v);                    // passo leve: sobe e desce no tempo
  const side=Math.max(sstep(.6,.85,u),1-sstep(.15,.4,u));
  dy+=P.drop*sho*side*1.0;dx+=(u-.5)*bw*.02*P.drop/30*sho; // ombro solta (cai e abre)
  dy+=-P.lift*(1-sstep(.86,1,v));                         // fica leve: corpo sobe um pouco
  const br=Math.sin(P.t*TAU/3.4);dy+=-3*br*(v<.45?1:0);    // respiração
  return [dx,dy];
}
function tri(ctx,img,s0,s1,s2,d0,d1,d2){
  const [x0,y0]=s0,[x1,y1]=s1,[x2,y2]=s2,[u0,v0]=d0,[u1,v1]=d1,[u2,v2]=d2;
  const den=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0);if(Math.abs(den)<1e-6)return;
  const a=((u1-u0)*(y2-y0)-(u2-u0)*(y1-y0))/den,c=((u2-u0)*(x1-x0)-(u1-u0)*(x2-x0))/den,e=u0-a*x0-c*y0;
  const b=((v1-v0)*(y2-y0)-(v2-v0)*(y1-y0))/den,d=((v2-v0)*(x1-x0)-(v1-v0)*(x2-x0))/den,ff=v0-b*x0-d*y0;
  const cx=(u0+u1+u2)/3,cy=(v0+v1+v2)/3,ex=(p,q)=>{const dx=p-cx,dy=q-cy,l=Math.hypot(dx,dy)||1;return [p+dx/l*1.3,q+dy/l*1.3]};
  ctx.save();ctx.beginPath();let p=ex(u0,v0);ctx.moveTo(p[0],p[1]);p=ex(u1,v1);ctx.lineTo(p[0],p[1]);p=ex(u2,v2);ctx.lineTo(p[0],p[1]);ctx.closePath();ctx.clip();
  ctx.transform(a,b,c,d,e,ff);
  const sx=Math.max(0,Math.min(x0,x1,x2)-2),sy=Math.max(0,Math.min(y0,y1,y2)-2),sx2=Math.min(img.width,Math.max(x0,x1,x2)+2),sy2=Math.min(img.height,Math.max(y0,y1,y2)+2);
  if(sx2>sx&&sy2>sy)ctx.drawImage(img,sx,sy,sx2-sx,sy2-sy,sx,sy,sx2-sx,sy2-sy);
  ctx.restore();
}
function occupancy(img){const s=.1,c=mk(img.width*s,img.height*s),x=c.getContext('2d');x.drawImage(img,0,0,c.width,c.height);const d=x.getImageData(0,0,c.width,c.height).data;
  return (x0,y0,x1,y1)=>{for(let yy=Math.max(0,Math.floor(y0*s));yy<=Math.min(c.height-1,Math.ceil(y1*s));yy++)for(let xx=Math.max(0,Math.floor(x0*s));xx<=Math.min(c.width-1,Math.ceil(x1*s));xx++)if(d[(yy*c.width+xx)*4+3]>8)return true;return false}}
function medMesh(ctx,P){
  const f=MED,img=IMG.medium,m=16,x0=f.bb[0]-m,y0=f.bb[1]-m,w=f.bb[2]-f.bb[0]+2*m,h=f.bb[3]-f.bb[1]+2*m;const pts=[];
  for(let r=0;r<=MESH.rows;r++){const row=[];for(let c=0;c<=MESH.cols;c++){const sx=x0+w*c/MESH.cols,sy=y0+h*r/MESH.rows;
    const u=(sx-f.bb[0])/(f.bb[2]-f.bb[0]),v=(sy-f.bb[1])/(f.bb[3]-f.bb[1]);const [dx,dy]=medDisp(clamp(u),clamp(v),P);
    row.push([sx,sy,sx+dx,sy+(r===MESH.rows?0:dy)])}pts.push(row)}
  for(let r=0;r<MESH.rows;r++)for(let c=0;c<MESH.cols;c++){const A=pts[r][c],B=pts[r][c+1],C=pts[r+1][c],D=pts[r+1][c+1];
    if(!SP.medOcc(A[0],A[1],D[0],D[1]))continue;
    tri(ctx,img,A,B,C,[A[2],A[3]],[B[2],B[3]],[C[2],C[3]]);tri(ctx,img,B,D,C,[B[2],B[3]],[D[2],D[3]],[C[2],C[3]])}
}

/* ---------- chapéu (recortado da imagem do Zé) ---------- */
const HAT={ox:560,oy:100,w:440,h:245,cx:217,cy:190}; // cx/cy = centro da copa no recorte (ponto de giro)
function drawHat(x,y,k,rot,a=1,spinY=1){ // k = escala do recorte; spinY = giro em torno do eixo vertical (-1..1)
  if(a<=0)return;g.save();g.translate(x,y);g.rotate(rot);g.scale(k*spinY,k);g.globalAlpha=a;g.drawImage(IMG.hat,-HAT.cx,-HAT.cy);g.restore();
}
