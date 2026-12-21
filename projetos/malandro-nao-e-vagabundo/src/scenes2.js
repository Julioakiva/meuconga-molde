/* ============ cenas 5 a 7 ============ */

/* ---------- 5: na gira o médium solta o corpo; o chapéu do Zé chega ---------- */
const CAM5=fillKF([[13.8,{x:0,h:1.16,z:.05,f:1500,hy:760}],[17.6,{x:.01,z:.3,h:1.14,hy:820},E.sine],[19.3,{x:.02,z:.5,h:1.12,hy:900},E.sine],[20.5,{x:.0,z:.38,h:1.0,hy:960},E.move],[21.6,{z:.40,h:1.0,hy:965},E.sine],[22.2,{z:.85,h:.55,hy:-260},E.in]]);
// ajuste do clipe C (médium soltando o corpo): começa em `ini` s do clipe, na velocidade `vel`
const C5={ini:0,vel:1};
// onde o chapéu pousa: igual à imagem enviada ao Gemini (com o clipe C) ou o pouso antigo (sem ele)
const hatPouso=()=>SP.clipC?{x:514.9,y:124.7,k:.705,r:-.1047}:{x:512,y:52,k:.88,r:0};
function medParams(t){
  const ph=TAU*(t-17.3)/(2*BEAT);const on=SP.clipC?0:sstep(17.5,18.6,t); // com o clipe C a malha fica parada até a troca
  return {t,ph,sway:9*on,ginga:26*on,bounce:10*sstep(20.6,21.0,t),drop:24*E.pop(prog(t,EV.solta,EV.solta+.45)),lift:20*E.pop(prog(t,EV.leve,EV.leve+.45))};
}
function shot5(t){
  const cam=camAt(CAM5,t),ZZ=2.3;const shake=bump(t,15.93,15.97,16.3)*Math.sin(t*90)*12;g.save();g.translate(0,shake);
  // a câmera entra na ginga (balanço leve no tempo do samba) quando o chapéu pousa
  const gOn=sstep(17.7,18.5,t)*(1-sstep(21.5,21.9,t));if(gOn>0){const ph=TAU*(t-17.3)/(2*BEAT);const roll=.016*Math.sin(ph)*gOn,zx=1+.04*gOn;
    g.translate(540,1150);g.rotate(roll);g.scale(zx,zx);g.translate(-540+9*Math.sin(ph-.6)*gOn,-1150)}
  street(cam,{t,lamps:[{x:-1.15,z:3.0},{x:2.4,z:7.5}],pools:[{x:-1.0,z:2.9,r:2.3,col:'#ffb35a',a:.95},{x:0,z:2.3,r:1.2,col:'#ffd08a',a:.5+.4*sstep(20.6,21.2,t)},{x:2.4,z:7.5,r:3,col:'#ff9a40',a:.7}]});
  const [x,y,s]=proj(cam,0,0,ZZ);const P=medParams(t);
  const st={x,y,s,dark:.35,warm:.25,lightX:-1,rim:.6,rimCol:'#ffc070'};
  // pegadas de luz sob os pés (o passo fica leve)
  const fl=E.out(prog(t,EV.leve,EV.leve+.3));if(fl>0){footOnFloor(cam,-.13,ZZ+.04,true,.05,fl*(1+.2*pulse(t)),.3);footOnFloor(cam,.14,ZZ-.02,false,-.05,fl*(1+.2*pulse(t+.3)),.3)}
  shadowAt(x,y,.42*s,.1*s,.5);
  if(SP.clipC&&t>=EV.hatMed)drawPerson(MEDC,st,X=>clipDraw(X,'clipC',C5.ini+(t-EV.hatMed)*C5.vel));
  else drawPerson(MED,st,X=>medMesh(X,P));
  if(t<21.75)claimFace(st,MED); // na virada rápida da câmera a cabeça só passa
  // luz que sobe dos pés
  if(fl>0){emitRise(t,EV.leve,22.2,x,y,s,fl)}
  // o chapéu do Zé chega e pousa na cabeça do médium
  const hp=prog(t,17.25,EV.hatMed);if(hp>0){const [dx,dy]=medDisp(.5,.02,P);const kM=s*MED.hm/MED.h;const HP=hatPouso();
    const [hx0,hy0]=medPt(st,HP.x+dx,HP.y+dy);const fall=E.in(hp);const hx=hx0+(1-fall)*60,hy=hy0-(1-fall)*700+(t>EV.hatMed?Math.sin(prog(t,EV.hatMed,EV.hatMed+.3)*Math.PI)*-10*(1-prog(t,EV.hatMed,EV.hatMed+.3)):0);
    const spin=hp<1?Math.cos((1-hp)*6):1;const rot=(1-E.out(hp))*1.1+Math.sin(P.ph)*.04*sstep(17.5,18.6,t);
    if(!(SP.clipC&&t>=EV.hatMed))drawHat(hx,hy,kM*HP.k,rot+HP.r,clamp(hp*4),Math.sign(spin||1)*Math.max(.15,Math.abs(spin))); // com o clipe C, o chapéu já está no clipe
    if(hp>=1&&t<21.75){const hw=HAT.w*kM*HP.k,hh=HAT.h*kM*HP.k;claim('chapéu no médium','keep',hx-hw*.5,hy-hh*.8,hw,hh*.95)}
    if(t>EV.hatMed-.05&&t<EV.hatMed+.5){const q=prog(t,EV.hatMed,EV.hatMed+.5);glowAt(SP.dotGold,hx,hy,260*(1+q),.6*(1-q))}}
  // ombro solta: arcos de movimento
  const sp=prog(t,EV.solta,EV.solta+.7);if(sp>0&&sp<1){for(const [ix,sd] of [[360,-1],[672,1]]){const [ax,ay]=medPt(st,ix+(sd*-40),330);g.save();g.globalAlpha=Math.sin(sp*Math.PI);g.strokeStyle=COL.goldHi;g.lineWidth=7;g.lineCap='round';
    g.beginPath();g.arc(ax,ay,70,sd<0?Math.PI*1.05:-.05*Math.PI,sd<0?Math.PI*1.05+.9*E.enter(sp):-.05*Math.PI-.9*E.enter(sp),sd>0);g.stroke();g.restore()}}
  // PESADO cai com peso e depois sai flutuando
  if(t>EV.pesado-.12&&t<17.6){const fp=prog(t,EV.pesado-.12,EV.pesado+.06),up=E.in(prog(t,16.95,17.55));
    const py=lerp(-200,1130,E.in(fp))-up*1300;const a=clamp(fp*5)*(1-prog(t,17.12,17.32));
    font(800,190);spacing(-6);g.save();g.globalAlpha=a;g.translate(540,py);g.rotate(up*.25);g.textAlign='center';g.textBaseline='middle';g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=30;g.shadowOffsetY=10;
    g.fillStyle='#d9cdb4';g.fillText('PESADO',0,0);g.restore();spacing(0);if(a>.3&&t>EV.pesado+.06)claimScreen('PESADO','text',140,py-100,800,200);
    if(t>EV.pesado+.06&&t<EV.pesado+.9){const q=prog(t,EV.pesado+.06,EV.pesado+.9);for(let i=0;i<14;i++){const ang=Math.PI*(1+hash(i*3.3))*1,r=40+q*260*(.5+hash(i*1.7));g.fillStyle=`rgba(190,170,150,${.35*(1-q)})`;g.beginPath();g.arc(540+Math.cos(ang)*r*1.6,1225+Math.sin(ang)*r*.35,14+q*30,0,TAU);g.fill()}}}
  g.restore();
}
function emitRise(t,t0,t1,x,y,s,a){ // pontos dourados subindo dos pés
  const rate=26,life=1.4;const kmin=Math.ceil(Math.max(t-life,t0)*rate),kmax=Math.floor(Math.min(t,t1)*rate);
  g.save();g.globalCompositeOperation='lighter';
  for(let k=kmin;k<=kmax;k++){const b=k/rate,age=t-b;if(age<0||age>life)continue;const u=age/life;const h1=hash(k*1.37),h2=hash(k*7.1);
    const px=x+(h1-.5)*.6*s+Math.sin(age*3+k)*.05*s,py=y-.05*s-u*(.9+h2*.9)*s;const r=(.012+.02*h2)*s*(1-u*.5);
    g.globalAlpha=a*(1-u)*Math.min(1,u*6);g.drawImage(SP.dotGold,px-r*3,py-r*3,r*6,r*6)}
  g.restore();
}

/* ---------- 6: vista de cima: os passos riscam o círculo de proteção (momento "uau") ---------- */
const CIR={R:1.3,n:20,t0:22.2,dt:.15}; // 20 passos em semicolcheias, fecha no tempo 42 (25,2s)
const cirAng=i=>-Math.PI/2+i*TAU/CIR.n;
function shot6(t){
  const rot=lerp(-.35,.42,E.sine(prog(t,22.2,27.6)));
  const kick=bump(t,EV.closeCircle-.02,EV.closeCircle+.08,EV.closeCircle+.6)*.06;
  const k=scalarKF([[22.2,350],[25.0,335],[25.7,365],[27.6,540]],t,E.sine)*(1+kick);
  const C=[540,800];
  g.fillStyle='#0b0908';g.fillRect(0,0,W,H);
  g.save();g.translate(C[0],C[1]);g.rotate(rot);g.scale(k,k);
  const P=SP.pave[0].p;P.setTransform(new DOMMatrix([TILE_M/TILE,0,0,TILE_M/TILE,.4,.2]));g.fillStyle=P;g.fillRect(-4,-5,8,10);
  g.restore();
  // luz: poça quente no centro e o resto na noite (multiplica)
  const close=prog(t,EV.closeCircle-.05,EV.closeCircle+.15);
  g.save();g.globalCompositeOperation='multiply';const lr=g.createRadialGradient(C[0],C[1],0,C[0],C[1],k*2.6);
  const inner=lerp(.62,1,E.out(close));lr.addColorStop(0,`rgb(${255*inner|0},${215*inner|0},${160*inner|0})`);lr.addColorStop(.5,'rgb(150,115,95)');lr.addColorStop(1,'rgb(40,32,38)');
  g.fillStyle=lr;g.fillRect(0,0,W,H);g.restore();
  g.save();g.translate(C[0],C[1]);g.rotate(rot);g.scale(k,k);
  // pegadas do círculo
  const nSteps=Math.floor((t-CIR.t0)/CIR.dt)+1;
  for(let i=0;i<Math.min(nSteps,CIR.n);i++){const a=cirAng(i+.5),left=i%2===0,r=CIR.R+(left?-.085:.085);const ts=CIR.t0+i*CIR.dt;
    const age=t-ts;const glow=age<0?0:(1.3-.45*prog(age,.05,.8))+(close>0?.6*Math.max(0,1-prog(t,EV.closeCircle,EV.closeCircle+.9)):0)+.15*pulse(t+i*.03);
    footFlat(Math.cos(a)*r,Math.sin(a)*r,a+Math.PI,left,.3,glow*clamp(age*12))}
  // anel de luz quando fecha
  if(close>0){const a=E.out(close);g.save();g.globalCompositeOperation='lighter';
    for(const [lw,col,al] of [[.22,'#ff9a2a',.35],[.09,'#ffc65a',.8],[.035,'#fff2c8',1]]){g.strokeStyle=col;g.globalAlpha=al*a*(.85+.15*pulse(t));g.lineWidth=lw;g.beginPath();g.arc(0,0,CIR.R,0,TAU);g.stroke()}
    // domo de luz dentro do círculo
    const dg=g.createRadialGradient(0,0,0,0,0,CIR.R);dg.addColorStop(0,`rgba(255,200,110,${.32*a})`);dg.addColorStop(.85,`rgba(255,170,70,${.18*a})`);dg.addColorStop(1,`rgba(255,170,70,${.4*a})`);g.globalAlpha=1;g.fillStyle=dg;g.beginPath();g.arc(0,0,CIR.R,0,TAU);g.fill();
    for(let j=0;j<3;j++){const q=prog(t,EV.closeCircle+j*.12,EV.closeCircle+1.1+j*.12);if(q>0&&q<1){g.strokeStyle=`rgba(255,210,120,${(1-q)*.7})`;g.lineWidth=.05*(1-q);g.beginPath();g.arc(0,0,CIR.R*(1+E.out(q)*.9),0,TAU);g.stroke()}}
    for(let i=0;i<40;i++){const q=prog(t,EV.closeCircle,EV.closeCircle+1.6+hash(i)*.8);if(q<=0||q>=1)continue;const an=hash(i*2.1)*TAU+t*.2,rr2=CIR.R*(1+E.out(q)*(.4+hash(i*5.3)*.9));
      g.globalAlpha=(1-q);g.drawImage(SP.dotGold,Math.cos(an)*rr2-.06,Math.sin(an)*rr2-.06,.12,.12)}
    // brilhos girando no anel
    for(let i=0;i<10;i++){const an=i*TAU/10+t*.9;g.globalAlpha=.5*a;g.drawImage(SP.dotWarm,Math.cos(an)*CIR.R-.12,Math.sin(an)*CIR.R-.12,.24,.24)}
    g.restore()}
  // quem pede ajuda (no centro, ajoelhado, visto de cima)
  g.save();g.scale(1.25,1.25);topPerson(0,.04,a=>a,t);g.restore();
  // o Zé visto de cima: chapéu, ombros e sapatos bicolores
  const sf=(t-CIR.t0)/CIR.dt;const th=cirAng(sf)+(t>EV.closeCircle?0:0);
  topZe(Math.cos(th)*CIR.R,Math.sin(th)*CIR.R,th+Math.PI,sf,t);
  g.restore();
  // a pessoa do centro não pode ser coberta por texto
  claimScreen('pessoa no centro','keep',C[0]-.3*k,C[1]-.3*k,.6*k,.6*k);
  // corte pela luz
  const fl=prog(t,27.25,27.6);if(fl>0){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=E.in(fl);g.fillStyle='#ffe0a0';g.fillRect(0,0,W,H);g.restore()}
}
function topPerson(x,y,_,t){
  g.save();g.translate(x,y);
  g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.ellipse(.03,.05,.3,.34,0,0,TAU);g.fill();
  // pernas dobradas atrás (ajoelhado)
  g.fillStyle='#3b3f52';g.beginPath();g.ellipse(-.09,.2,.075,.16,.08,0,TAU);g.fill();g.beginPath();g.ellipse(.09,.2,.075,.16,-.08,0,TAU);g.fill();
  g.fillStyle='#d8cfc2';g.beginPath();g.ellipse(-.1,.36,.045,.03,0,0,TAU);g.fill();g.beginPath();g.ellipse(.1,.36,.045,.03,0,0,TAU);g.fill();
  // ombros e braços para frente com as mãos juntas
  g.fillStyle='#8c9bb3';g.beginPath();g.ellipse(0,0,.23,.11,0,0,TAU);g.fill();
  g.fillStyle='#7a89a2';g.beginPath();g.ellipse(-.13,-.08,.05,.1,.35,0,TAU);g.fill();g.beginPath();g.ellipse(.13,-.08,.05,.1,-.35,0,TAU);g.fill();
  g.fillStyle='#b98b6a';g.beginPath();g.arc(0,-.17,.045,0,TAU);g.fill();
  // cabeça (um pouco baixa)
  const look=sstep(26.2,27.0,t)*.03;g.fillStyle='#2a1c14';g.beginPath();g.ellipse(0,-.01-look,.1,.11,0,0,TAU);g.fill();
  g.fillStyle='rgba(255,220,170,.18)';g.beginPath();g.ellipse(-.03,-.04-look,.05,.05,0,0,TAU);g.fill();
  g.restore();
}
function topZe(x,y,face,sf,t){ // face = direção para onde anda
  const ph=sf*Math.PI;const sway=Math.sin(ph)*.05,tw=Math.sin(ph)*.18;
  g.save();g.translate(x,y);g.rotate(face+Math.PI/2+tw);
  g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.ellipse(.04,.05,.3,.22,0,0,TAU);g.fill();
  // sapatos: um vai à frente, outro atrás (alternando)
  const st=Math.sin(ph);for(const sd of [-1,1]){const fy=-st*sd*.16;g.save();g.translate(sd*.09,fy);g.fillStyle='#f3ece0';g.beginPath();g.ellipse(0,0,.05,.13,0,0,TAU);g.fill();
    g.fillStyle='#b3221f';g.beginPath();g.ellipse(0,-.08,.047,.055,0,0,TAU);g.fill();g.beginPath();g.ellipse(0,.1,.04,.03,0,0,TAU);g.fill();g.restore()}
  g.translate(sway,0);
  // ombros (terno branco) e braços balançando
  g.fillStyle='#e9e1d0';g.beginPath();g.ellipse(0,0,.26,.13,0,0,TAU);g.fill();
  for(const sd of [-1,1]){g.fillStyle='#ddd3bf';g.beginPath();g.ellipse(sd*.27,st*sd*.08,.06,.12,0,0,TAU);g.fill();g.fillStyle='#7d93b0';g.beginPath();g.arc(sd*.27,st*sd*.08-.12,.035,0,TAU);g.fill()}
  // chapéu: aba, fita vermelha e copa
  g.fillStyle='#efe1bd';g.beginPath();g.arc(0,0,.21,0,TAU);g.fill();
  g.strokeStyle='rgba(150,120,80,.35)';g.lineWidth=.008;for(let r=.14;r<.21;r+=.02){g.beginPath();g.arc(0,0,r,0,TAU);g.stroke()}
  g.fillStyle='#c4262a';g.beginPath();g.arc(0,0,.135,0,TAU);g.fill();
  g.fillStyle='#f7ecd0';g.beginPath();g.arc(0,0,.11,0,TAU);g.fill();
  g.strokeStyle='rgba(140,110,70,.45)';g.lineWidth=.012;g.beginPath();g.moveTo(0,-.08);g.lineTo(0,.08);g.stroke();
  g.fillStyle='rgba(255,240,200,.35)';g.beginPath();g.arc(-.05,-.05,.07,0,TAU);g.fill();
  g.restore();
}

/* ---------- 7: direita e esquerda; quem ensina é a sua casa ---------- */
const CAM7=fillKF([[27.6,{x:0,h:1.2,z:-.15,f:1500,hy:810}],[33.9,{z:0},E.sine],[35.06,{z:.12},E.pop],[37.6,{z:.32},E.sine],[38.4,{z:1.6,h:1.35},E.in]]);
// ajuste do clipe D: começa em `ini` s do clipe, na velocidade `vel` (8 s de clipe nos 10,8 s da cena)
const D7={ini:0,vel:.74};
function shot7(t){
  const cam=camAt(CAM7,t);const shake=bump(t,EV.firme,EV.firme+.04,EV.firme+.35)*Math.sin(t*80)*9;g.save();g.translate(shake,0);
  const pre=.16*E.enter(prog(t,28.05,28.9));const rOn=Math.max(pre,E.enter(prog(t,29.95,30.3))),lOn=Math.max(pre,E.enter(prog(t,33.6,34.0)));const brq=bump(t,37.15,37.3,37.72);
  const wallZ=4.0,[,wy]=proj(cam,0,0,wallZ);
  // parede dividida
  const dim=1-.35*brq;
  const L=lerp(0,1,lOn)*dim,R=lerp(0,1,rOn)*dim;
  g.fillStyle=`rgb(${lerp(26,150,L)|0},${lerp(18,22,L)|0},${lerp(16,24,L)|0})`;g.fillRect(0,0,540,wy+2);
  g.fillStyle=`rgb(${lerp(26,236,R)|0},${lerp(18,222,R)|0},${lerp(16,196,R)|0})`;g.fillRect(540,0,540,wy+2);
  // textura: veludo à esquerda, linho à direita
  g.save();g.globalAlpha=.10;g.drawImage(SP.grain[0],0,0,W,wy);g.restore();
  const vg=g.createLinearGradient(0,0,0,wy);vg.addColorStop(0,'rgba(0,0,0,.35)');vg.addColorStop(.6,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.4)');g.fillStyle=vg;g.fillRect(0,0,W,wy);
  // chão
  drawFloor(cam,SP.pave,wy);lightFloor(cam,'rgb(64,52,56)',[{x:0,z:2.8,r:1.8,col:'#ffd8a0',a:.9},{x:1.6,z:3.2,r:2,col:'#fff0d0',a:.5*R},{x:-1.6,z:3.2,r:2,col:'#ff3a2a',a:.6*L}],wy);
  // o Zé no meio dos dois lados
  const [x,y,s]=proj(cam,0,0,2.55);
  // o Zé se mexe a cena toda: clipe D (leve, depois firme) ou, sem ele, o gingado, mais lento no "mais firme"
  const nD=SP.clipD?'clipD':'clipA';
  const cT=nD==='clipD'?D7.ini+(t-27.6)*D7.vel:(t<33.25?.4+(t-27.6):6.05+(t-33.25)*.45);
  const st={x,y,s,dark:.4,warm:.3*Math.max(R,L),lightX:R>L?1:-1,warmCol:L>R?'#ff3a2a':'#fff0d0',rim:.4+.5*Math.max(R,L),rimCol:L>R*.9?'#ff4030':'#fff0c8',tint:L>.01?`rgba(120,0,0,${.12*L})`:null};
  shadowAt(x,y,.55*s,.12*s,.6);
  drawPerson(ZE,st,X=>zeSrc(X,cT,1,nD));
  claimFace(st);
  // rótulos dos lados
  const hideTop=prog(t,36.3,36.6);
  popWord('DIREITA',810,300,66,EV.direita-.06,t,{col:'#5a1a12',id:'DIREITA',alpha:1-hideTop});
  popWord('ESQUERDA',270,300,66,EV.esquerda-.06,t,{col:COL.cream,id:'ESQUERDA',alpha:1-hideTop});
  // a casa: telhado e paredes saem da linha do meio
  const hp=E.enter(prog(t,36.46,36.95)),wp=E.enter(prog(t,36.85,37.35));
  if(hp>0){const ap=[540,96],le=[70,372],ri=[1010,372];const fl2=1+1.2*bump(t,EV.casa-.02,EV.casa+.05,EV.casa+.6);
    g.save();g.lineCap='round';g.lineJoin='round';
    for(const [lw,col,al] of [[26,'#ff9a2a',.25*fl2],[10,COL.goldHi,.95],[4,'#fff6dc',1]]){g.strokeStyle=col;g.globalAlpha=Math.min(1,al);g.lineWidth=lw;g.beginPath();
      g.moveTo(lerp(ap[0],le[0],hp),lerp(ap[1],le[1],hp));g.lineTo(ap[0],ap[1]);g.lineTo(lerp(ap[0],ri[0],hp),lerp(ap[1],ri[1],hp));
      if(wp>0){g.moveTo(le[0],le[1]);g.lineTo(le[0],lerp(le[1],wy,wp));g.moveTo(ri[0],ri[1]);g.lineTo(ri[0],lerp(ri[1],wy,wp))}g.stroke()}
    g.restore();
    popWord('SUA CASA',540,282,64,EV.casa-.05,t,{col:COL.goldHi,id:'SUA CASA',pill:'rgba(18,11,8,.88)',out:38.0});
  }
  g.restore();
  // a porteira abre: tudo escurece e a câmera entra
  const dk=prog(t,38.05,38.4);if(dk>0){g.save();g.globalAlpha=E.in(dk);g.fillStyle='#0b0706';g.fillRect(0,0,W,H);g.restore()}
}
