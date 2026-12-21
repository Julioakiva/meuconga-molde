/* ============ palco "lapa": calçada portuguesa e Arcos da Lapa à noite (perspectiva real) ============ */
function makePave(size,cell,kind,seed=1){
  const n=Math.round(size/cell),cs=size/n;
  const px=new Float32Array(n*n),py=new Float32Array(n*n),cr=new Float32Array(n*n*3);
  for(let j=0;j<n;j++)for(let i=0;i<n;i++){
    const k=j*n+i;px[k]=(i+.5+(hash(k*1.731+seed)-.5)*.78)*cs;py[k]=(j+.5+(hash(k*2.913+seed*1.3)-.5)*.78)*cs;
    let black=false;
    if(kind==='wave'){const u=px[k]/size,v=py[k]/size;black=Math.sin(TAU*(v*3+.32*Math.sin(TAU*u*2)))>0}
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
const TILE=1024,TILE_M=3.0;
// cam = {x, h (altura do olho, m), z, f (px), hy (horizonte, px), cx}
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
function lightFloor(cam,amb,lights,y0){
  const L=SP.lightC,x=L.getContext('2d');x.globalCompositeOperation='source-over';x.fillStyle=amb;x.fillRect(0,0,W,H);
  x.globalCompositeOperation='lighter';
  for(const l of lights){const d=l.z-cam.z;if(d<.3)continue;const [sx,sy,s]=proj(cam,l.x,0,l.z);const rx=l.r*s,ry=Math.max(4,l.r*s*cam.h/d);
    x.save();x.translate(sx,sy);x.scale(1,ry/rx);const gr=x.createRadialGradient(0,0,0,0,0,rx);gr.addColorStop(0,rgba(l.col,l.a));gr.addColorStop(.45,rgba(l.col,l.a*.45));gr.addColorStop(1,rgba(l.col,0));
    x.fillStyle=gr;x.beginPath();x.arc(0,0,rx,0,TAU);x.fill();x.restore()}
  g.save();g.globalCompositeOperation='multiply';const top=Math.max(0,Math.floor(y0));g.drawImage(L,0,top,W,H-top,0,top,W,H-top);g.restore();
  const fy0=Math.max(cam.hy,y0||0),fa=clamp(1-(fy0-cam.hy)/150);
  if(fa>0){const fg=g.createLinearGradient(0,fy0,0,fy0+260);fg.addColorStop(0,`rgba(30,18,14,${.95*fa})`);fg.addColorStop(1,'rgba(30,18,14,0)');g.fillStyle=fg;g.fillRect(0,fy0,W,260)}
}
const BK={w:3200,h:1300,gy:1150,s:26};
function makeBackdrop(){
  const c=mk(BK.w,BK.h),x=c.getContext('2d'),m=BK.s,gy=BK.gy,cx=BK.w/2;
  const sky=x.createLinearGradient(0,0,0,gy);sky.addColorStop(0,'#07080d');sky.addColorStop(.55,'#141019');sky.addColorStop(.85,'#2c1a17');sky.addColorStop(1,'#4a2a1a');
  x.fillStyle=sky;x.fillRect(0,0,BK.w,BK.h);
  for(let i=0;i<160;i++){x.fillStyle=`rgba(255,240,220,${.15+hash(i*3.1)*.4})`;const r=.6+hash(i*7.7)*1.2;x.beginPath();x.arc(hash(i*1.3)*BK.w,hash(i*2.9)*gy*.55,r,0,TAU);x.fill()}
  const cg=x.createRadialGradient(cx,gy,0,cx,gy,BK.w*.6);cg.addColorStop(0,'rgba(255,140,60,.35)');cg.addColorStop(1,'rgba(255,140,60,0)');x.fillStyle=cg;x.fillRect(0,0,BK.w,BK.h);
  const cols=['#2a2630','#33261f','#24302f','#3a2526','#2d2b22'];let bx=0,i=0;
  while(bx<BK.w){const bw=(6+hash(i*4.1)*4)*m,bh=(9+hash(i*2.3)*7)*m;x.fillStyle=cols[i%cols.length];x.fillRect(bx,gy-bh,bw-2,bh);
    for(let r=0;r<3;r++)for(let k=0;k<3;k++){const wx=bx+bw*(.18+k*.28),wy=gy-bh+bh*(.18+r*.27);if(wy>gy-1.5*m)continue;const on=hash(i*31+r*7+k)>.45;
      x.fillStyle=on?`rgba(255,${170+hash(i+r+k)*50|0},90,.85)`:'rgba(10,8,10,.8)';x.fillRect(wx,wy,bw*.12,bh*.14)}
    bx+=bw;i++}
  const H1=10.5*m,H2=6*m,span=6.4*m,pier=1.6*m,top=gy-H1-H2-1.2*m;
  const ag=x.createLinearGradient(0,top,0,gy);ag.addColorStop(0,'#9c8d78');ag.addColorStop(.5,'#d9c8a8');ag.addColorStop(1,'#f4e3c0');
  x.fillStyle=ag;x.fillRect(0,top,BK.w,gy-top);
  x.globalCompositeOperation='destination-out';
  for(let a=-1;a*span<BK.w+span;a++){const ax=a*span+pier/2+(BK.w/2%span),ow=span-pier;
    x.beginPath();x.moveTo(ax,gy);x.lineTo(ax,gy-H1+ow/2);x.arc(ax+ow/2,gy-H1+ow/2,ow/2,Math.PI,0);x.lineTo(ax+ow,gy);x.closePath();x.fill();
    const y2=gy-H1-.6*m;x.beginPath();x.moveTo(ax,y2);x.lineTo(ax,y2-H2+ow/2);x.arc(ax+ow/2,y2-H2+ow/2,ow/2,Math.PI,0);x.lineTo(ax+ow,y2);x.closePath();x.fill()}
  x.globalCompositeOperation='source-over';
  const back=mk(BK.w,BK.h),bxx=back.getContext('2d');bxx.fillStyle=sky;bxx.fillRect(0,0,BK.w,BK.h);bxx.fillStyle=cg;bxx.fillRect(0,0,BK.w,BK.h);
  i=0;bx=0;while(bx<BK.w){const bw=(5+hash(i*9.1)*4)*m,bh=(6+hash(i*5.3)*6)*m;bxx.fillStyle=cols[(i+2)%cols.length];bxx.fillRect(bx,gy-bh,bw-2,bh);
    for(let r=0;r<2;r++)for(let k=0;k<3;k++){const on=hash(i*17+r*5+k)>.4;bxx.fillStyle=on?'rgba(255,190,110,.8)':'rgba(10,8,10,.8)';bxx.fillRect(bx+bw*(.18+k*.28),gy-bh+bh*(.2+r*.35),bw*.12,bh*.16)}
    bx+=bw;i++}
  const out=mk(BK.w,BK.h),o=out.getContext('2d');o.drawImage(back,0,0);o.drawImage(c,0,0);
  const lg=o.createLinearGradient(0,top,0,gy);lg.addColorStop(0,'rgba(0,0,0,.35)');lg.addColorStop(1,'rgba(0,0,0,0)');o.fillStyle=lg;o.fillRect(0,top,BK.w,gy-top);
  const bl=mk(BK.w,BK.h),b=bl.getContext('2d');b.filter='blur(5px)';b.drawImage(out,0,0);return bl;
}
function drawBackdrop(cam,Zb=70,alpha=1){
  const s=depthS(cam,Zb),k=s/BK.s;const gyS=cam.hy+cam.h*s;const x0=cam.cx+(0-cam.x)*s-BK.w/2*k,y0=gyS-BK.gy*k;
  g.save();g.globalAlpha=alpha;g.drawImage(SP.bk,x0,y0,BK.w*k,BK.h*k);
  if(y0>0){g.fillStyle='#07080d';g.fillRect(0,0,W,y0+1)}
  g.restore();
}
// poste antigo
function drawLamp(cam,X,Z,on=1){
  const [bx,by,s]=proj(cam,X,0,Z),[tx,ty]=proj(cam,X,3.4,Z);if(s<2)return;
  g.save();g.strokeStyle='#15100e';g.lineWidth=Math.max(2,.09*s);g.beginPath();g.moveTo(bx,by);g.lineTo(tx,ty);g.stroke();
  g.fillStyle='#1d1612';g.fillRect(tx-.16*s,ty-.42*s,.32*s,.42*s);
  if(on>0){g.globalCompositeOperation='lighter';g.globalAlpha=on;g.fillStyle='#ffd99a';g.fillRect(tx-.11*s,ty-.36*s,.22*s,.3*s);
    const r=1.6*s;g.drawImage(SP.dotWarm,tx-r,ty-.2*s-r,r*2,r*2)}
  g.restore();
}
