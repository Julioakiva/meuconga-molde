/* ============ cenas 1 a 4 ============ */
const SHOTS=[
 {id:'chapeu',from:0,to:2.4},{id:'ze',from:2.4,to:5.4},{id:'mapa',from:5.4,to:9.0},{id:'detalhe',from:9.0,to:13.8},
 {id:'gira',from:13.8,to:22.2},{id:'circulo',from:22.2,to:27.6},{id:'lados',from:27.6,to:38.4},{id:'icones',from:38.4,to:43.2},
 {id:'alegria',from:43.2,to:51.0},{id:'salve',from:51.0,to:57.0},{id:'final',from:57.0,to:60.0},
];
// momentos-chave (todos no tempo do samba ou na palavra falada)
const EV={hatLand:bt(2),vagab:1.39,strike:1.72,footMap:5.1,jurema:6.58,nordeste:7.39,dive:8.72,terno:11.68,chapeu:12.7,ginga:13.25,
  pesado:15.81,hatMed:bt(30),solta:19.45,leve:20.68,closeCircle:bt(42),direita:30.22,esquerda:33.97,firme:35.06,casa:37.72,
  abre:39.16,quebra:40.25,balanca:42.39,enganar:45.25,cintura:47.57,alegria:50.34,breque:bt(92),fim:bt(95)};

/* ---------- rua: fundo + chão + postes ---------- */
function street(cam,S){
  const sb=depthS(cam,70),gyS=cam.hy+cam.h*sb;
  drawBackdrop(cam,70,S.bkA==null?1:S.bkA);
  drawFloor(cam,SP.pave,gyS);
  lightFloor(cam,S.amb||'rgb(70,58,62)',S.pools||[],gyS);
  (S.lamps||[]).filter(l=>l.z>(S.zSplit||2.2)).forEach(l=>drawLamp(cam,l.x,l.z,l.on==null?1:l.on,S.t||0));
}
function streetFront(cam,S){(S.lamps||[]).filter(l=>l.z<=(S.zSplit||2.2)).forEach(l=>drawLamp(cam,l.x,l.z,l.on==null?1:l.on,S.t||0))}
const camAt=(list,t)=>({cx:540,...objKF(list,t)});
function zeState(cam,X,Z,o={}){const [x,y,s]=proj(cam,X,0,Z);return {x,y,s,dark:.55,warm:.22,lightX:-1,rim:.55,rimCol:'#ffb050',...o}}
function claimFace(st,fig=ZE){if(fig===ZE){const [fx,fy]=zePt(st,780,440);const r=150*st.s*ZE.hm/ZE.h;claim('rosto do Zé','keep',fx-r,fy-r*1.25,r*2,r*2.3)}
  else{const [fx,fy]=medPt(st,515,95);const r=85*st.s*MED.hm/MED.h;claim('cabeça do médium','keep',fx-r,fy-r*1.1,r*2,r*2.2)}}

/* ---------- 1: o chapéu cai, o Zé aparece, "vagabundo" é riscado ---------- */
const CAM1=fillKF([[0,{x:.06,h:1.86,z:1.22,f:1500,hy:760}],[1.2,{z:.95,h:1.72},E.move],[2.4,{x:.03,z:-.02,h:1.25},E.move]]);
function shot1(t){
  const cam=camAt(CAM1,t),ZZ=2.3;
  street(cam,{t,lamps:[{x:-1.35,z:3.3},{x:2.7,z:8}],pools:[{x:-1.2,z:3.2,r:2.4,col:'#ffb35a',a:.95},{x:.1,z:2.3,r:1.3,col:'#ffcf8a',a:.6},{x:2.6,z:8,r:3,col:'#ff9a40',a:.7}]});
  const st=zeState(cam,0,ZZ);
  const rev=E.enter(prog(t,EV.hatLand,EV.hatLand+.85));
  if(rev>0){
    const top=st.y-ZE.hm*st.s,ry=lerp(top+.12*st.s,st.y+10,rev);
    shadowAt(st.x,st.y,.55*st.s,.12*st.s,.55*rev);
    g.save();g.beginPath();g.rect(0,-10,W,ry+10);g.clip();drawPerson(ZE,st,X=>zeSrc(X,null));g.restore();
    if(rev<1){const a=1-rev;g.save();g.globalCompositeOperation='lighter';const gr=g.createLinearGradient(0,ry-40,0,ry+6);gr.addColorStop(0,'rgba(255,190,80,0)');gr.addColorStop(1,`rgba(255,210,120,${.85*a})`);
      g.fillStyle=gr;g.fillRect(st.x-.42*st.s,ry-40,.84*st.s,46);g.restore();glowAt(SP.dotGold,st.x,ry,.6*st.s,.5*a)}
    claimFace(st);
  }
  // o chapéu caindo (mesma escala do chapéu da imagem quando pousa)
  const pf=prog(t,0,EV.hatLand),Yh=lerp(2.16,1.786,pf*pf),bounce=t>EV.hatLand?Math.sin(prog(t,EV.hatLand,EV.hatLand+.35)*Math.PI)*.025*(1-prog(t,EV.hatLand,EV.hatLand+.35)):0;
  const [hx,hy,hs]=proj(cam,.058+(1-pf)*(1-pf)*.12,Yh+bounce,ZZ);const k=hs*ZE.hm/ZE.h;
  const spin=t<EV.hatLand?Math.cos((1-pf)*TAU*1.5):1,rot=t<EV.hatLand?(1-E.out(pf))*.7*Math.sin((1-pf)*5):0;
  if(t<EV.hatLand+.9)drawHat(hx,hy,k,rot,1,Math.sign(spin||1)*Math.max(.38,Math.abs(spin)));
  if(t>EV.hatLand-.05&&t<EV.hatLand+.4){const p=prog(t,EV.hatLand,EV.hatLand+.4);glowAt(SP.dotWarm,hx,hy+40,260*(1+p),.5*(1-p))}
  // VAGABUNDO, grande, riscado
  const vy=1150;const q=1-prog(t,2.12,2.36);
  if(t>EV.vagab-.05&&q>0){
    font(800,100);spacing(-3);const tw0=g.measureText('VAGABUNDO').width;const size=Math.min(170,100*900/tw0);
    const tw=popWord('VAGABUNDO',540,vy,size,EV.vagab-.05,t,{col:COL.cream,shadow:28,out:2.12,id:'VAGABUNDO'});
    const sp=E.enter(prog(t,EV.strike,EV.strike+.3));if(sp>0){g.save();g.globalAlpha=q;g.strokeStyle='#e0302a';g.lineWidth=22;g.lineCap='round';g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=16;
      g.beginPath();g.moveTo(540-tw/2-24,vy+12);g.lineTo(540-tw/2-24+(tw+48)*sp,vy-10*sp);g.stroke();g.restore()}
  }
}

/* ---------- 2: o Zé gingando (clipe A) ---------- */
const CAM2=fillKF([[2.4,{x:.03,h:1.22,z:-.12,f:1500,hy:760}],[5.0,{x:.02,z:.22},E.sine],[5.4,{z:.34,h:1.15,hy:760},E.in]]);
function shot2(t){
  const cam=camAt(CAM2,t),ZZ=2.3;
  street(cam,{t,lamps:[{x:-1.35,z:3.3},{x:2.7,z:8}],pools:[{x:-1.2,z:3.2,r:2.4,col:'#ffb35a',a:.95},{x:.1,z:2.3,r:1.3,col:'#ffcf8a',a:.6},{x:2.6,z:8,r:3,col:'#ff9a40',a:.7}]});
  const st=zeState(cam,0,ZZ);
  // pegada dourada aparece ao lado do pé (transição para o mapa)
  const fp=prog(t,EV.footMap,EV.footMap+.12);if(fp>0){footOnFloor(cam,.16,1.9,true,-.12,E.out(fp)*1.4,.32);footOnFloor(cam,.42,1.78,false,-.12,E.out(prog(t,EV.footMap+.15,EV.footMap+.27))*1.4,.32)}
  shadowAt(st.x,st.y,.55*st.s,.12*st.s,.55);
  drawPerson(ZE,st,X=>zeSrc(X,clamp(t-2.4,0,3.2)));claimFace(st);
  if(fp>0){const [fx,fy,fs]=proj(cam,.3,0,1.84);const p=prog(t,EV.footMap+.05,5.4);glowAt(SP.dotGold,fx,fy,(.4+3.5*E.in(p))*fs,.8*E.in(p)+.3);
    if(p>.55){g.save();g.globalAlpha=E.in(prog(p,.55,1));g.fillStyle='#ffd27a';g.fillRect(0,0,W,H);g.restore()}}
}

/* ---------- 3: o mapa de calçada: da Jurema (Nordeste) ao Rio ---------- */
const MAPC={ne:[992,338],rio:[786.4,740.6]};
const TRAIL=[[975,352],[948,410],[918,470],[890,530],[866,590],[842,640],[818,690],[796,728]];
let BR=null;
function brPath(){g.beginPath();BR.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath()}
const CAM3=fillKF([[5.4,{cx:540,cy:640,k:.7,rot:-.05}],[6.2,{cx:530,cy:610,k:.9,rot:-.02},E.enter],[7.4,{cx:650,cy:520,k:1.02,rot:0},E.move],[8.6,{cx:830,cy:600,k:1.62},E.move],[9.0,{cx:796,cy:728,k:16},E.in]]);
function shot3(t){
  const cam=objKF(CAM3,t);
  g.fillStyle='#0b0908';g.fillRect(0,0,W,H);
  withCam({...cam,cy:cam.cy,cx:cam.cx},()=>{
    // mar de ondas (calçada de Copacabana) escurecido pela noite
    const P=SP.pave[1].p;P.setTransform(new DOMMatrix([1.25,0,0,1.25,0,0]));g.fillStyle=P;g.fillRect(-1500,-1500,4000,4000);
    g.fillStyle='rgba(12,8,10,.72)';g.fillRect(-1500,-1500,4000,4000);
    // terra: Brasil em pedrinhas creme
    const fillA=E.out(prog(t,5.55,6.3));
    g.save();brPath();g.clip();const Q=SP.paveCream[1].p;Q.setTransform(new DOMMatrix([1.1,0,0,1.1,0,0]));g.globalAlpha=fillA;g.fillStyle=Q;g.fillRect(-100,-100,1300,1300);
    g.fillStyle=`rgba(30,18,10,${.35})`;g.fillRect(-100,-100,1300,1300);
    // luz no Nordeste
    const ne=E.out(prog(t,EV.nordeste-.1,EV.nordeste+.5))*(1-.4*prog(t,8.2,8.9));
    if(ne>0){const gr=g.createRadialGradient(MAPC.ne[0]-60,MAPC.ne[1]+20,0,MAPC.ne[0]-60,MAPC.ne[1]+20,260);gr.addColorStop(0,`rgba(255,190,80,${.55*ne})`);gr.addColorStop(1,'rgba(255,190,80,0)');g.fillStyle=gr;g.fillRect(600,0,500,700)}
    g.restore();
    // contorno dourado sendo riscado (começa no Nordeste)
    const tr=E.move(prog(t,5.4,6.35));const n=BR.length,start=BR.startIdx,m=Math.floor(tr*n);
    g.save();g.lineJoin='round';g.lineCap='round';
    for(const [lw,col,a] of [[22/cam.k,'#ff9a2a',.25],[9/cam.k,'#ffc65a',.85],[3.5/cam.k,'#fff0c0',1]]){g.strokeStyle=col;g.globalAlpha=a;g.lineWidth=lw;g.beginPath();
      for(let i=0;i<=m&&i<=n;i++){const p=BR[(start+i)%n];i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])}g.stroke()}
    g.restore();
    // trilha de pegadas: Nordeste -> Rio (uma por semicolcheia)
    TRAIL.forEach((p,i)=>{const t0=7.65+i*.15;const a=E.out(prog(t,t0,t0+.12));if(a<=0)return;const nx=TRAIL[Math.min(i+1,TRAIL.length-1)],pv=TRAIL[Math.max(i-1,0)];
      const ang=Math.atan2(nx[1]-pv[1],nx[0]-pv[0])+Math.PI/2;const side=i%2?1:-1;const ox=Math.cos(ang-Math.PI/2)*12*side,oy=Math.sin(ang-Math.PI/2)*12*side;
      footFlat(p[0]+ox,p[1]+oy,ang,i%2===0,44,a*(1.15-.25*prog(t,t0+.4,t0+1.2)))});
    // alfinetes
    pin(MAPC.ne,EV.jurema-.08,t,cam.k);pin(MAPC.rio,8.45,t,cam.k);
  });
  // rótulos (em tela)
  const toS=(p)=>{const c=Math.cos(cam.rot),s=Math.sin(cam.rot);const x=(p[0]-cam.cx)*cam.k,y=(p[1]-cam.cy)*cam.k;return [540+x*c-y*s,960+x*s+y*c]};
  const lo=1-prog(t,8.55,8.75);
  if(lo>0){const [nx,ny]=toS(MAPC.ne);
    g.save();g.globalAlpha=lo;popWord('JUREMA',nx-40,ny+110,84,EV.jurema-.05,t,{col:COL.goldHi,align:'right',shadow:22,id:'JUREMA'});
    popWord('NORDESTE',nx-44,ny+190,44,EV.nordeste-.05,t,{w:700,col:COL.cream,align:'right',shadow:16,id:'NORDESTE'});g.restore()}
  const [rx,ry]=toS(MAPC.rio);if(t<8.75)popWord('RIO',rx-34,ry+8,50,8.45,t,{w:800,col:COL.cream,align:'right',shadow:16,id:'RIO'});
  // mergulho na última pegada: clarão dourado
  const dv=prog(t,8.78,9.0);if(dv>0){g.save();g.globalAlpha=E.in(dv);g.fillStyle='#ffd27a';g.fillRect(0,0,W,H);g.restore()}
}
function pin(p,t0,t,k){const a=E.pop(prog(t,t0,t0+.4));if(a<=0)return;g.save();g.translate(p[0],p[1]);const s=a/k;g.scale(s,s);
  for(let i=0;i<2;i++){const q=prog(t,t0+i*.3,t0+1.2+i*.3);if(q>0&&q<1){g.strokeStyle=`rgba(255,200,90,${(1-q)*.8})`;g.lineWidth=4;g.beginPath();g.arc(0,0,20+q*70,0,TAU);g.stroke()}}
  g.fillStyle='#fff1c4';g.shadowColor='#ffb028';g.shadowBlur=24;g.beginPath();g.arc(0,0,14,0,TAU);g.fill();g.restore()}

/* ---------- 4: detalhe: sapato -> terno -> chapéu -> ginga ---------- */
const CAM4=fillKF([[9.0,{cx:690,cy:2340,k:1.55}],[10.3,{cx:700,cy:2280,k:1.48},E.sine],[11.5,{cx:720,cy:930,k:1.12},E.move],[12.15,{cx:745,cy:880,k:1.1},E.sine],[12.6,{cx:770,cy:430,k:1.32},E.move],[13.05,{cx:770,cy:470,k:1.3},E.sine],[13.4,{cx:760,cy:1160,k:.66},E.move],[13.8,{cx:760,cy:1150,k:.67}]]);
function shot4(t){
  const cam=objKF(CAM4,t);
  // câmera 3D equivalente à câmera 2D (pedestal): o chão de pedra fica embaixo dos sapatos de verdade
  const PXM=ZE.h/ZE.hm,sM=cam.k*PXM,f=1500,D=f/sM,ZZ=2.3;
  const c3={x:(cam.cx-ZE.fx)/PXM,h:Math.max(.05,(ZE.fy-cam.cy)/PXM),z:ZZ-D,f,hy:960,cx:540};
  g.fillStyle='#0d0a0a';g.fillRect(0,0,W,H);
  const Zb=40,gyS=c3.hy+c3.h*depthS(c3,Zb);
  g.save();g.filter='blur(7px)';drawBackdrop(c3,Zb,.9);g.filter='none';g.restore();
  drawFloor(c3,SP.pave,gyS);
  lightFloor(c3,'rgb(70,58,62)',[{x:-1.2,z:3.2,r:2.4,col:'#ffb35a',a:.95},{x:.05,z:ZZ,r:1.1,col:'#ffcf8a',a:.75},{x:2.6,z:8,r:3,col:'#ff9a40',a:.7}],gyS);
  const vg=g.createRadialGradient(540,900,200,540,960,1200);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.55)');g.fillStyle=vg;g.fillRect(0,0,W,H);
  // o Zé (imagem parada nos detalhes; clipe na ginga)
  const cT=t>13.05?clamp((t-13.05)*1.6,0,1.2):null;
  const sway=Math.sin(t*TAU/2.4)*.006;
  const st={x:540+(ZE.fx-cam.cx)*cam.k,y:960+(ZE.fy-cam.cy)*cam.k,s:sM,dark:.25,warm:.18,lightX:-1,rim:.35,rot:sway};
  const fl=clamp(c3.h/D,.04,1);
  shadowAt(st.x,st.y,.55*sM,.55*sM*fl*.5,.55);shadowAt(st.x,st.y-.01*sM,.28*sM,.28*sM*fl*.45,.65);
  drawPerson(ZE,st,X=>zeSrc(X,cT));
  if(cam.k<1)claimFace(st);
  // rótulos com fio dourado (o do chapéu acompanha o chapéu quando a câmera abre)
  label('TERNO BRANCO',zePt(st,560,980),[330,1150],EV.terno-.06,t,12.3);
  const hA=zePt(st,700,200);label('CHAPÉU',hA,[hA[0]-233,hA[1]+30],EV.chapeu-.06,t,13.0);
  hatWipeOut(t,13.42,13.8,()=>zePt(st,777,290),st.s*ZE.hm/ZE.h);
}
function label(txt,[ax,ay],[lx,ly],t0,t,t1){
  const p=prog(t,t0,t0+.4);if(p<=0||t>t1+.25)return;const q=1-prog(t,t1,t1+.25);const lp=E.enter(p);
  g.save();g.globalAlpha=q;g.strokeStyle=COL.goldHi;g.lineWidth=5;g.lineCap='round';g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=10;
  g.beginPath();g.moveTo(ax,ay);g.lineTo(lerp(ax,lx,lp),lerp(ay,ly,lp));g.stroke();g.fillStyle=COL.goldHi;g.beginPath();g.arc(ax,ay,12*E.pop(p),0,TAU);g.fill();g.restore();
  popWord(txt,lx,ly,66,t0+.1,t,{col:COL.goldHi,id:txt,alpha:q,pill:'rgba(18,11,8,.86)'});
}
// o chapéu sai voando na direção da câmera e cobre a tela
function hatWipeOut(t,t0,t1,from,k0){
  if(t<t0||t>t1+.4)return;const p=prog(t,t0,t1);const [x0,y0]=from();
  const e=E.in(p);const k=k0*Math.exp(Math.log(28/k0+1e-9)*e*1.0);const x=lerp(x0,540,E.move(p)),y=lerp(y0,1000,E.move(p));
  drawHat(x,y,Math.max(k0,k),lerp(0,-.9,e),1,1);
  if(p>.75){g.save();g.globalAlpha=E.in(prog(p,.75,1));g.fillStyle=COL.straw;g.fillRect(0,0,W,H);g.restore()}
}
function hatWipeIn(t,t0,t1){ // continua do chapéu que cobriu a tela: some revelando a cena nova
  if(t<t0||t>t1)return;const p=prog(t,t0,t1);g.save();g.globalAlpha=1-E.out(p);g.fillStyle=COL.straw;g.fillRect(0,0,W,H);
  const k=28*(1+p*1.5);g.globalAlpha=(1-p)*.9;drawHat(540+p*300,1000-p*500,k,-.9-p*.8,1-p,1);g.restore();
}
