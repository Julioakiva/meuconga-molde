/* ============ cenas 8 a 11 ============ */

/* ---------- 8: letreiros de neon na parede da Lapa ---------- */
function neon(drawPath,col,on,lw=12){ // tubo de neon: brilho largo + tubo + miolo claro
  if(on<=0)return;g.save();g.lineCap='round';g.lineJoin='round';
  g.globalCompositeOperation='lighter';
  g.globalAlpha=.22*on;g.strokeStyle=col;g.lineWidth=lw*4.5;g.filter='blur(14px)';drawPath();g.stroke();g.filter='none';
  g.globalAlpha=.9*on;g.lineWidth=lw;drawPath();g.stroke();
  g.globalAlpha=on;g.strokeStyle='rgba(255,250,235,.95)';g.lineWidth=lw*.38;drawPath();g.stroke();
  g.restore();
}
const flick=(t,t0,t1=1e9)=>{if(t<t0||t>t1+.12)return 0;const a=t-t0;let v=a<.18?(hash(Math.floor(a*60))>.45?1:.15):1;if(t>t1)v*=hash(Math.floor((t-t1)*70)+7)>.5?.6:0;return v};
function shot8(t){
  g.drawImage(SP.brick,0,0);
  const cy=760;
  // 1) a porteira abre e o caminho se abre até o horizonte
  const on1=flick(t,38.75,40.15);
  if(on1>0){const gp=E.pop(prog(t,EV.abre-.04,EV.abre+.4)),rp=E.enter(prog(t,EV.abre+.15,EV.abre+.75));const vp=[540,420],bl=[150,1170],br=[930,1170];
    neon(()=>{g.beginPath();g.moveTo(bl[0],bl[1]);g.lineTo(lerp(bl[0],vp[0],rp*.97),lerp(bl[1],vp[1],rp*.97));g.moveTo(br[0],br[1]);g.lineTo(lerp(br[0],vp[0],rp*.97),lerp(br[1],vp[1],rp*.97))},COL.goldHi,on1,12);
    // faixas do meio correndo para a frente
    neon(()=>{g.beginPath();for(let i=0;i<6;i++){const u=((i/6+(t-39)*.9)%1+1)%1;const v0=Math.pow(u,1.8),v1=Math.pow(Math.min(1,u+.06),1.8);if(v0>rp)continue;
      g.moveTo(540,lerp(vp[1],bl[1],1-v0));g.lineTo(540,lerp(vp[1],bl[1],1-Math.min(v1,rp)))}},COL.cream,on1*rp,8);
    // porteira: duas folhas que giram para fora
    const gw=180,gh=230,gy=bl[1]-gh;for(const sd of [-1,1]){const ang=gp*1.25;neon(()=>{g.save();g.translate(540+sd*2*gw*0+sd*gw,gy+gh/2);g.scale(Math.cos(ang),1);g.translate(-sd*gw/2,0);
      g.beginPath();g.rect(-gw/2,-gh/2,gw,gh);g.moveTo(-gw/2,-gh/2);g.lineTo(gw/2,gh/2);g.moveTo(-gw/2,0);g.lineTo(gw/2,0);g.restore()},COL.red,on1*(1-prog(t,EV.abre+.4,EV.abre+.7)),10)}
    claimScreen('caminho','keep',150,420,780,750)}
  // 2) a corrente quebra
  const on2=flick(t,40.1,41.05);
  if(on2>0){const br=prog(t,EV.quebra+.05,EV.quebra+.55);const fall=E.out(br);const n=7,lw=150,lh=86,x0=540-(n-1)*lw*.5*.72;
    for(let i=0;i<n;i++){const side=i<3?-1:i>3?1:0;if(side===0&&br>0)continue;const px=x0+i*lw*.72;let ang=0,ox=0,oy=0;
      if(side!==0&&br>0){const piv=side<0?x0-lw*.4:x0+(n-1)*lw*.72+lw*.4;ang=side*fall*.75*-1;const dx=px-piv;ox=dx*(Math.cos(ang)-1);oy=dx*Math.sin(ang)}
      neon(()=>{g.save();g.translate(px+ox,cy+oy);g.rotate(ang+(i%2?0:0));g.beginPath();if(i%2){g.moveTo(-lw*.42,0);g.lineTo(lw*.42,0)}else{g.ellipse(0,0,lw*.5,lh*.5,0,0,TAU)}g.restore()},i%2?COL.cream:COL.goldHi,on2,i%2?10:12)}
    if(br>0){const cx2=x0+3*lw*.72;for(let k=0;k<26;k++){const q=prog(t,EV.quebra+.05,EV.quebra+.05+.5+hash(k)*.4);if(q<=0||q>=1)continue;const an=hash(k*3.7)*TAU;const r=E.out(q)*(120+hash(k*1.9)*260);
      glowAt(SP.dotWarm,cx2+Math.cos(an)*r,cy+Math.sin(an)*r+q*q*120,16*(1-q)+4,1-q)}
      neon(()=>{g.beginPath();g.arc(x0+3*lw*.72-30,cy+fall*180,lh*.5,.3,2.4);g.moveTo(x0+3*lw*.72+40,cy+fall*220);g.arc(x0+3*lw*.72+30,cy+fall*220,lh*.5,-2.5,-.3)},COL.goldHi,on2*(1-br),12)}
    claimScreen('corrente','keep',90,cy-120,900,240)}
  // 3) a balança: o chapéu do Zé cai no prato mais leve e equilibra
  const on3=flick(t,41.0,42.9);
  if(on3>0){const piv=[540,560];const drop=prog(t,41.75,42.1);
    let ang;if(t<42.1)ang=-.34;else{const u=t-42.1;ang=-.34*Math.exp(-u*3.2)*Math.cos(u*11)}
    if(t>=EV.balanca+.05){const u=t-EV.balanca-.05;ang*=Math.max(.2,Math.exp(-u*2))}
    const L2=320,ends=[-1,1].map(sd=>[piv[0]+sd*L2*Math.cos(ang),piv[1]+sd*L2*Math.sin(ang)]);
    neon(()=>{g.beginPath();g.moveTo(540,560);g.lineTo(540,1150);g.moveTo(400,1150);g.lineTo(680,1150);g.moveTo(ends[0][0],ends[0][1]);g.lineTo(ends[1][0],ends[1][1]);
      ends.forEach(([ex,ey])=>{g.moveTo(ex,ey);g.lineTo(ex-110,ey+230);g.moveTo(ex,ey);g.lineTo(ex+110,ey+230);g.moveTo(ex-130,ey+230);g.quadraticCurveTo(ex,ey+330,ex+130,ey+230);g.closePath()})},COL.goldHi,on3,11);
    neon(()=>{g.beginPath();g.arc(540,545,22,0,TAU)},COL.red,on3,10);
    // chapéu caindo no prato da direita (o mais alto)
    if(drop>0){const [ex,ey]=ends[1];const hy=lerp(120,ey+205,E.in(drop));const hx=ex;
      neon(()=>{g.beginPath();g.ellipse(hx,hy,95,22,0,0,TAU);g.moveTo(hx-52,hy-4);g.lineTo(hx-44,hy-70);g.quadraticCurveTo(hx,hy-92,hx+44,hy-70);g.lineTo(hx+52,hy-4)},COL.cream,on3,9);
      neon(()=>{g.beginPath();g.moveTo(hx-50,hy-22);g.lineTo(hx+50,hy-22)},COL.red,on3,9)}
    claimScreen('balança','keep',90,420,900,1000)}
  // apaga o neon (zumbido) e a cena seguinte acende no poste
  const off=prog(t,42.95,43.2);if(off>0){g.save();g.globalAlpha=off;g.fillStyle='#050403';g.fillRect(0,0,W,H);g.restore()}
}

/* ---------- 9: jogo de cintura e alegria ---------- */
const CAM9=fillKF([[43.2,{x:.12,h:1.15,z:-.45,f:1500,hy:760}],[50.9,{x:.06,z:.35,h:1.18},E.sine],[51.0,{z:.36}]]);
const FEST=[{A:[-3.6,3.05,4.3],B:[3.8,3.25,5.2],n:16,sag:.55,salt:0},{A:[-4.2,3.6,7.5],B:[4.4,3.3,6.6],n:18,sag:.5,salt:3}];
function festLit(t){ // gambiarra acende em cascata em "sem perder a alegria"
  return (i,n,j)=>{const t0=49.62+(i/n)*.55+j*.12;return E.out(prog(t,t0,t0+.18))*(1+.25*bump(t,EV.alegria,EV.alegria+.1,EV.alegria+.6))}}
function shot9(t){
  const cam=camAt(CAM9,t),ZZ=2.45;const warmUp=E.out(prog(t,49.6,50.6));
  street(cam,{t,lamps:[{x:-1.5,z:3.4,on:prog(t,43.2,43.35)},{x:2.6,z:7.8}],pools:[{x:-1.3,z:3.3,r:2.4,col:'#ffb35a',a:.95*prog(t,43.2,43.35)},{x:.1,z:2.4,r:1.4,col:'#ffd08a',a:.55+.35*warmUp},{x:0,z:5,r:5,col:'#ffb060',a:.45*warmUp},{x:2.6,z:7.8,r:3,col:'#ff9a40',a:.7}],amb:`rgb(${70+30*warmUp|0},${58+20*warmUp|0},${62+8*warmUp|0})`});
  const lit=festLit(t);FEST.forEach((f,j)=>drawFestoon(cam,f.A,f.B,f.n,f.sag,(i,n)=>lit(i,n,j),t,f.salt));
  const st=zeState(cam,.05,ZZ,{warm:.22+.15*warmUp,rim:.55+.3*warmUp});
  shadowAt(st.x,st.y,.55*st.s,.12*st.s,.55);
  drawPerson(ZE,st,X=>zeSrc(X,clamp(2.2+(t-43.2),0,9.99)));claimFace(st);
  // ENGANAR riscado (rima com VAGABUNDO)
  if(t>EV.enganar-.06&&t<46.7){const q=1-prog(t,46.35,46.6);const vy=1160;font(800,100);spacing(-3);const tw0=g.measureText('ENGANAR').width;const size=Math.min(170,100*820/tw0);
    const tw=popWord('ENGANAR',540,vy,size,EV.enganar-.06,t,{col:COL.cream,shadow:28,out:46.35,id:'ENGANAR'});
    const sp=E.enter(prog(t,45.62,45.95));if(sp>0){g.save();g.globalAlpha=q;g.strokeStyle='#e0302a';g.lineWidth=22;g.lineCap='round';g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=16;g.beginPath();g.moveTo(540-tw/2-24,vy+12);g.lineTo(540-tw/2-24+(tw+48)*sp,vy-10*sp);g.stroke();g.restore()}}
  // jogo de cintura: arcos dourados em volta do quadril
  const cp=prog(t,EV.cintura-.1,49.1);if(cp>0&&cp<1){const [wx,wy]=zePt(st,760,1180);const a=Math.sin(cp*Math.PI);const sw=Math.sin((t-43.2)*TAU/(2*BEAT))*.35;
    g.save();g.translate(wx,wy);g.scale(1,.32);g.lineCap='round';
    for(const [lw,col,al] of [[46,'#ff9a2a',.3],[17,COL.goldHi,1],[6,'#fff6dc',1]]){g.strokeStyle=col;g.globalAlpha=al*a;g.lineWidth=lw;
      g.beginPath();g.arc(0,0,330,Math.PI*.1+sw,Math.PI*.1+sw+E.enter(prog(cp,0,.4))*1.5);g.stroke();g.beginPath();g.arc(0,0,330,Math.PI*1.1+sw,Math.PI*1.1+sw+E.enter(prog(cp,.05,.45))*1.5);g.stroke()}
    g.restore()}
  // brilho de alegria
  if(t>EV.alegria-.05){const q=prog(t,EV.alegria-.05,EV.alegria+.7);for(let i=0;i<22;i++){const an=hash(i*4.4)*TAU,r=E.out(q)*(260+hash(i*2.2)*380);
    glowAt(SP.dotWarm,540+Math.cos(an)*r,560+Math.sin(an)*r*.8,18*(1-q)+4,(1-q)*.9)}}
}

/* ---------- 10: samba no pé, breque e "Salve a malandragem!" ---------- */
// aproxima menos que antes: o clipe do Gemini tem 720x1280 e o rosto borrava no fim
const CAM10=fillKF([[51.0,{x:.04,h:1.5,z:.7,f:1500,hy:700}],[55.2,{x:.02,z:.8},E.sine],[56.5,{x:.03,z:.85},E.sine],[57,{z:.88}]]);
// ajuste do clipe B (Zé tirando o chapéu): começa em `ini` s do clipe, na velocidade `vel`
const B10={ini:0,vel:1};
function shot10(t){
  const cam=camAt(CAM10,t),ZZ=2.45;const brk=t>=EV.breque&&t<EV.fim;const dimB=brk?E.out(prog(t,EV.breque,EV.breque+.08)):0;
  street(cam,{t,lamps:[{x:-1.5,z:3.4,on:1-.6*dimB},{x:2.6,z:7.8,on:1-.6*dimB}],pools:[{x:-1.3,z:3.3,r:2.4,col:'#ffb35a',a:.95-.5*dimB},{x:.1,z:2.4,r:1.4,col:'#ffd08a',a:.95},{x:0,z:5,r:5,col:'#ffb060',a:.5-.4*dimB}],amb:`rgb(${100-40*dimB|0},${78-30*dimB|0},${70-25*dimB|0})`});
  // lâmpadas piscando no samba (acende um grupo por tempo)
  FEST.forEach((f,j)=>drawFestoon(cam,f.A,f.B,f.n,f.sag,(i,n)=>{const b=Math.floor((t-51)/BEAT);const on=(i+b+j)%3===0?1:.55;return brk?(i===8&&j===0?1:.12):on*(.75+.25*pulse(t))},t,f.salt));
  if(brk){g.save();g.globalCompositeOperation='multiply';const sg=g.createRadialGradient(540,700,100,540,800,900);sg.addColorStop(0,'rgb(255,255,255)');sg.addColorStop(1,`rgb(${255-170*dimB|0},${255-180*dimB|0},${255-180*dimB|0})`);g.fillStyle=sg;g.fillRect(0,0,W,H);g.restore()}
  const st=zeState(cam,.05,ZZ,{warm:.3,rim:.8,dark:.4});
  const nB=SP.clipB?'clipB':'clipA';
  const cT=nB==='clipB'?B10.ini+(t-51)*B10.vel:(t<EV.breque?2.6+(t-51)*(3.4/4.2):Math.min(7.6,6.0+(t-EV.breque)*.9));
  drawPerson(ZE,st,X=>zeSrc(X,cT,1,nB));claimFace(st);
  // título que fica no cartão final
  if(t<=56.55)drawSalve(t);
  // o chapéu vai para a câmera e vira o fundo do cartão final
  hatWipeOut(t,56.55,57.0,()=>zePt(st,777,290),st.s*ZE.hm/ZE.h);
  if(t>56.55)drawSalve(t);
}
function drawSalve(t){
  const [w0,w1,w2]=SALVE;const y1=1070,y2=1215;
  popWord('Salve a',540,y1,118,w0.t-.04,t,{col:t<57?COL.cream:COL.red,shadow:t<57?30:0,id:'Salve a'});
  popWord('malandragem!',540,y2,128,w2.t-.04,t,{col:t<57?COL.goldHi:COL.creamHi,shadow:t<57?30:0,id:'malandragem!'});
}

/* ---------- 11: cartão final (a copa do chapéu vira o fundo) ---------- */
function shot11(t){
  g.drawImage(SP.straw,0,0);
  // faixa vermelha do chapéu atrás do título
  const bp=E.enter(prog(t,57.0,57.4));g.save();g.fillStyle=COL.red;g.globalAlpha=.96;g.fillRect(0,1215-82*bp,W,164*bp);g.restore();
  // arco da Lapa com o Zé
  const ap=E.pop(prog(t,57.05,57.55));if(ap>0){g.save();g.translate(540,640);g.scale(ap,ap);
    const aw=520,ah=640;const arch=()=>{g.beginPath();g.moveTo(-aw/2,ah/2);g.lineTo(-aw/2,-ah/2+aw/2);g.arc(0,-ah/2+aw/2,aw/2,Math.PI,0);g.lineTo(aw/2,ah/2);g.closePath()};
    g.shadowColor='rgba(60,30,10,.35)';g.shadowBlur=40;g.shadowOffsetY=16;g.fillStyle='#1a1210';arch();g.fill();g.shadowBlur=0;g.shadowOffsetY=0;
    g.save();arch();g.clip();g.drawImage(SP.bk,BK.w/2-300,BK.gy-700,600,760,-aw/2,-ah/2,aw,ah);
    g.drawImage(IMG.ze,330,60,900,1110,-aw/2+10,-ah/2+48,900*.56,1110*.56);g.restore();
    g.lineWidth=14;g.strokeStyle=COL.cream;arch();g.stroke();g.lineWidth=4;g.strokeStyle=COL.gold;arch();g.stroke();g.restore();
    claimScreen('arco com o Zé','keep',540-260,640-320,520,640)}
  drawSalve(t);
  const cp=prog(t,57.75,58.3);if(cp>0){
    g.save();g.translate(540,1420);const s=E.pop(cp);g.scale(s,s);g.globalAlpha=clamp(cp*2);
    const pw=840,ph=140;rr(-pw/2,-ph/2,pw,ph,ph/2);g.fillStyle=COL.ink;g.shadowColor='rgba(10,58,38,.35)';g.shadowBlur=40;g.shadowOffsetY=14;g.fill();g.shadowBlur=0;g.shadowOffsetY=0;
    g.save();g.clip();const shx=lerp(-pw,pw,prog(t,58.35,59.1));const sg=g.createLinearGradient(shx-120,0,shx+120,0);sg.addColorStop(0,'rgba(255,255,255,0)');sg.addColorStop(.5,'rgba(255,255,255,.28)');sg.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=sg;g.fillRect(-pw/2,-ph/2,pw,ph);g.restore();
    font(700,44);g.textAlign='center';g.textBaseline='middle';g.fillStyle=COL.lime;g.fillText('Envie para quem precisa entender',0,2);g.restore();
    claimScreen('botão','text',540-420,1420-70,840,140);
    const ap2=prog(t,58.1,58.55);if(ap2>0){g.save();g.globalAlpha=ap2;font(800,52);g.textAlign='center';g.fillStyle=COL.ink;g.fillText('siga @meuconga',540,1585+Math.sin(t*3)*4);g.restore();claimScreen('siga','text',330,1545,420,60)}
  }
}

/* ---------- RENDER(t) ---------- */
const DRAW=[shot1,shot2,shot3,shot4,shot5,shot6,shot7,shot8,shot9,shot10,shot11];
function render(t){
  LAYOUT=[];g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';
  const i=SHOTS.findIndex(s=>t>=s.from&&t<s.to);const si=i<0?SHOTS.length-1:i;
  DRAW[si](t);
  g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';
  if(t>=13.8&&t<14.2)hatWipeIn(t,13.8,14.2);
  // vinheta e grão
  const vg=g.createRadialGradient(540,900,500,540,960,1250);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,`rgba(0,0,0,${si===10?.18:.5})`);g.fillStyle=vg;g.fillRect(0,0,W,H);
  g.save();g.globalAlpha=.06;g.globalCompositeOperation='overlay';g.drawImage(SP.grain[Math.floor(t*FPS)%4],0,0,W,H);g.restore();
  // legendas e marca
  CAP_Y=1415;
  drawCaptions(t);
  const hA=1-(sstep(17.8,17.98,t)-sstep(22.2,22.45,t))-(sstep(36.2,36.55,t)-sstep(38.4,38.8,t))-sstep(55.1,55.3,t);drawHandle(t,clamp(hA));
  window.LAYOUT=LAYOUT;
}
