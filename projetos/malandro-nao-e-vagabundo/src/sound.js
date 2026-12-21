/* ============ SOM: samba sintetizado a 100 BPM + efeitos + narração ============ */
function b64ToBuf(b64){const s=atob(b64.split(',')[1]);const u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return u.buffer}
async function decodeVO(ac){return Promise.all(AS.vo.map(v=>ac.decodeAudioData(b64ToBuf(v))))}
function impulse(ac,sec,decay){const n=Math.floor(ac.sampleRate*sec),b=ac.createBuffer(2,n,ac.sampleRate);let s=12345;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};
  for(let c=0;c<2;c++){const d=b.getChannelData(c);for(let i=0;i<n;i++)d[i]=(r()*2-1)*Math.pow(1-i/n,decay)}return b}
// corda dedilhada (Karplus-Strong), calculada uma vez
function ksNote(ac,f,dur,bright=.5,damp=.996){
  const sr=ac.sampleRate,n=Math.floor(sr*dur),N=Math.max(2,Math.round(sr/f)),buf=ac.createBuffer(1,n,sr),d=buf.getChannelData(0);
  let s=777+f*13|0;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};
  const ring=new Float32Array(N);let prev=0;for(let i=0;i<N;i++){const x=r()*2-1;prev=prev+(x-prev)*bright;ring[i]=prev}
  let p=0;for(let i=0;i<n;i++){const a=ring[p],b=ring[(p+1)%N];const y=(a+b)*.5*damp;ring[p]=y;d[i]=a;p=(p+1)%N}
  let mx=0;for(let i=0;i<n;i++)mx=Math.max(mx,Math.abs(d[i]));for(let i=0;i<n;i++)d[i]/=mx||1;
  return buf;
}
function mixBuf(ac,parts,dur){ // parts=[[buf,offset s,gain]]
  const sr=ac.sampleRate,n=Math.floor(sr*dur),out=ac.createBuffer(1,n,sr),o=out.getChannelData(0);
  for(const [b,off,gn] of parts){const d=b.getChannelData(0),o0=Math.floor(off*sr);for(let i=0;i<d.length&&i+o0<n;i++)o[i+o0]+=d[i]*gn}
  return out;
}
function buildAudio(ac,out,T0,vo,mode){
  const A=x=>T0+x;let seed=11;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
  const master=ac.createGain();master.gain.value=.9;
  const comp=ac.createDynamicsCompressor();comp.threshold.value=-14;comp.ratio.value=3;comp.attack.value=.004;comp.release.value=.15;comp.knee.value=8;
  master.connect(comp);comp.connect(out);
  master.gain.setValueAtTime(.9,A(59.5));master.gain.linearRampToValueAtTime(0.0001,A(60));
  const rev=ac.createConvolver();rev.buffer=impulse(ac,2.2,2.6);const revOut=ac.createGain();revOut.gain.value=.42;rev.connect(revOut);revOut.connect(master);
  const music=ac.createGain();if(mode!=="semmusica")music.connect(master);else{surdo=caixa=tamb=pand=ago=choc=cuica=apito=()=>{}}const sfx=ac.createGain();sfx.gain.value=.78;sfx.connect(master);
  const send=(node,amt)=>{if(amt<=0)return;const s=ac.createGain();s.gain.value=amt;node.connect(s);s.connect(rev)};
  const pan=x=>{const p=ac.createStereoPanner();p.pan.value=x;p.connect(music);return p};
  // ---- a música abaixa (pouco) quando a voz fala ----
  // (fica baixa a frase inteira: pausas curtas não fazem a música subir e descer)
  const base=.8,duck=.24;music.gain.setValueAtTime(base,A(0));const segs=[];
  CAPS.forEach(c=>{const s=c.words[0].t-.12,e=c.words[c.words.length-1].e+.15;const L=segs[segs.length-1];if(L&&s-L[1]<1.3)L[1]=e;else segs.push([s,e])});
  segs.forEach(([s,e])=>{music.gain.setTargetAtTime(duck,A(s),.05);music.gain.setTargetAtTime(base,A(e),.3)});
  const noise=ac.createBuffer(1,ac.sampleRate*2,ac.sampleRate);{const d=noise.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=rnd()*2-1}
  const env=(gn,t,v,a,dcy)=>{gn.gain.setValueAtTime(0.0001,t);gn.gain.exponentialRampToValueAtTime(Math.max(v,0.0002),t+a);gn.gain.exponentialRampToValueAtTime(0.0001,t+a+dcy)};
  function tone(t,type,f0,f1,fdur,v,dcy,dest,rv=0){const o=ac.createOscillator(),gn=ac.createGain();o.type=type;o.frequency.setValueAtTime(f0,t);if(f1!==f0)o.frequency.exponentialRampToValueAtTime(f1,t+fdur);env(gn,t,v,.002,dcy);o.connect(gn);gn.connect(dest);send(gn,rv);o.start(t);o.stop(t+dcy+.05)}
  function nz(t,type,f,q,v,dcy,dest,rv=0,a=.001){const s=ac.createBufferSource();s.buffer=noise;const fl=ac.createBiquadFilter();fl.type=type;fl.frequency.value=f;fl.Q.value=q;const gn=ac.createGain();env(gn,t,v,a,dcy);s.connect(fl);fl.connect(gn);gn.connect(dest);send(gn,rv);s.start(t,rnd()*1.5);s.stop(t+a+dcy+.05)}
  // ---- instrumentos ----
  const B={surdo:pan(0),caixa:pan(.18),tamb:pan(-.32),pand:pan(.28),ago:pan(-.5),choc:pan(.45),cav:pan(-.2),baixo:pan(0),cuica:pan(.35)};
  send(B.caixa,.12);send(B.tamb,.15);send(B.cav,.2);send(B.ago,.2);
  function surdo(t,v,open){const f=open?57:66;const o=ac.createOscillator(),gn=ac.createGain();o.type='sine';o.frequency.setValueAtTime(f*1.45,t);o.frequency.exponentialRampToValueAtTime(f,t+.045);
    env(gn,t,v,.003,open?.95:.22);o.connect(gn);gn.connect(B.surdo);o.start(t);o.stop(t+1.1);
    tone(t,'triangle',f*2.1,f*1.6,.05,v*.25,.1,B.surdo);nz(t,'lowpass',260,.7,v*.5,.05,B.surdo)}
  function caixa(t,v){nz(t,'bandpass',2600,.8,v*.55,.07,B.caixa);nz(t,'highpass',5200,.6,v*.35,.1,B.caixa);tone(t,'triangle',205,170,.03,v*.25,.05,B.caixa)}
  function tamb(t,v){tone(t,'sine',860,790,.02,v*.7,.07,B.tamb);tone(t,'square',1720,1650,.01,v*.08,.03,B.tamb);nz(t,'bandpass',4200,1.2,v*.5,.018,B.tamb)}
  function pand(t,kind,v){ // grave (polegar), ponta (dedos), tapa
    if(kind==='g'){tone(t,'sine',175,120,.06,v*.8,.2,B.pand)}else if(kind==='p'){tone(t,'sine',420,380,.02,v*.25,.05,B.pand)}else{nz(t,'bandpass',1500,.9,v*.6,.05,B.pand)}
    nz(t,'highpass',7400,.7,v*.32,.06,B.pand);nz(t+.012,'highpass',8200,.7,v*.18,.05,B.pand)}
  function ago(t,hi,v){const f=hi?1150:860;[[1,1,.32],[2.71,.3,.16],[4.9,.1,.09]].forEach(([m,a,d])=>tone(t,'sine',f*m,f*m,0,v*a,d,B.ago))}
  function choc(t,v){nz(t,'highpass',6800,.6,v,.055,B.choc,0,.018)}
  function cuica(t,v,shape){ // a cuíca "rindo"
    const o=ac.createOscillator();o.type='sawtooth';const fl=ac.createBiquadFilter();fl.type='bandpass';fl.Q.value=4;const gn=ac.createGain();
    o.frequency.setValueAtTime(shape[0][1],t);shape.forEach(([dt,f])=>o.frequency.linearRampToValueAtTime(f,t+dt));fl.frequency.setValueAtTime(900,t);
    shape.forEach(([dt,f])=>fl.frequency.linearRampToValueAtTime(f*1.6,t+dt));const end=shape[shape.length-1][0];
    gn.gain.setValueAtTime(0.0001,t);gn.gain.exponentialRampToValueAtTime(v,t+.03);gn.gain.setValueAtTime(v,t+end-.06);gn.gain.exponentialRampToValueAtTime(0.0001,t+end);
    o.connect(fl);fl.connect(gn);gn.connect(B.cuica);send(gn,.15);o.start(t);o.stop(t+end+.05)}
  function apito(t,dur,v){const o=ac.createOscillator();o.type='sine';o.frequency.value=3050;const am=ac.createGain();const lfo=ac.createOscillator();lfo.type='square';lfo.frequency.value=27;const lg=ac.createGain();lg.gain.value=.45;
    lfo.connect(lg);lg.connect(am.gain);am.gain.value=.55;const gn=ac.createGain();env(gn,t,v,.01,dur);o.connect(am);am.connect(gn);gn.connect(sfx);send(gn,.25);o.start(t);o.stop(t+dur+.05);lfo.start(t);lfo.stop(t+dur+.05)}
  // cavaquinho e violão de 7 cordas (cordas calculadas)
  const CH=[[293.66,369.99,493.88,587.33],[311.13,369.99,440,493.88],[293.66,392,493.88,659.26],[277.18,392,440,659.26]];
  const BASS=[[73.42,110],[61.74,92.5],[82.41,123.47],[55,82.41]];
  const notes={};const nb=(f,d,br,dm)=>{const k=f+'_'+d;if(!notes[k])notes[k]=ksNote(ac,f,d,br,dm);return notes[k]};
  const STRUM=CH.map(ch=>[0,1].map(dir=>[0,1].map(mute=>{const ord=dir?[...ch].reverse():ch;const d=mute?.16:.6;
    const b=mixBuf(ac,ord.map((f,i)=>[nb(f,.9,.55,.995),i*.009,.3]),d+.05);if(mute){const x=b.getChannelData(0);const n=x.length;for(let i=0;i<n;i++)x[i]*=Math.min(1,(n-i)/(n*.6))}return b})));
  const BN=BASS.map(([r,f5])=>[nb(r,1.4,.35,.998),nb(f5,1.2,.35,.998),nb(r*1.122,1,.35,.998)]);
  function play(buf,t,v,dest,rate=1){const s=ac.createBufferSource();s.buffer=buf;s.playbackRate.value=rate;const gn=ac.createGain();gn.gain.value=v;s.connect(gn);gn.connect(dest);s.start(t)}
  const PROG=[0,0,1,1,2,3,0,3]; // D6 D6 B7 B7 Em7 A7 D6 A7 (um compasso de 2/4 = 1,2s)
  // ---- arranjo: quanto de cada instrumento em cada trecho ----
  const KEYS={
    surdo:[[0,0],[1.15,1],[55.15,1],[55.2,0],[57,1],[60,1]],
    pand:[[0,0],[2.35,0],[2.4,.9],[37.15,.9],[37.2,0],[37.75,0],[37.8,.9],[55.15,1],[55.2,0],[57,1]],
    cav:[[0,0],[2.35,0],[2.4,.75],[37.15,.8],[37.2,0],[37.75,0],[37.8,.8],[55.15,.9],[55.2,0],[57,.9]],
    baixo:[[0,0],[2.35,0],[2.4,.8],[37.15,.8],[37.2,0],[37.75,0],[37.8,.8],[55.15,.9],[55.2,0],[57,.9]],
    tamb:[[0,0],[5.35,0],[5.4,.8],[9.0,.8],[9.05,.35],[13.75,.35],[13.8,.85],[37.15,.85],[37.2,0],[37.75,0],[37.8,.85],[38.4,.85],[38.45,.35],[43.15,.35],[43.2,.9],[55.15,1],[55.2,0],[57,1]],
    caixa:[[0,0],[13.75,0],[13.8,.6],[22.2,.6],[25.15,1],[25.2,.7],[27.6,.6],[37.15,.6],[37.2,0],[37.75,0],[37.8,.6],[38.4,.6],[38.45,0],[43.15,0],[43.2,.6],[50.3,.85],[55.15,1],[55.2,0],[57,1]],
    choc:[[0,0],[13.75,0],[13.8,.7],[37.15,.7],[37.2,0],[37.75,0],[37.8,.7],[38.4,.7],[38.45,.3],[43.15,.3],[43.2,.75],[55.15,.9],[55.2,0],[57,.9]],
    ago:[[0,0],[13.75,0],[13.8,.7],[37.15,.7],[37.2,0],[37.75,0],[37.8,.7],[38.4,.7],[38.45,0],[43.15,0],[43.2,.7],[55.15,.9],[55.2,0],[57,.9]],
  };
  const lvl=(k,t)=>{const L=KEYS[k];if(t<=L[0][0])return L[0][1];for(let i=0;i<L.length-1;i++){if(t<L[i+1][0]){const a=L[i],b=L[i+1];if(b[0]-a[0]<.1)return a[1];return lerp(a[1],b[1],(t-a[0])/(b[0]-a[0]))}}return L[L.length-1][1]};
  const SIX=BEAT/4,END=59.4;
  const AGP=[[0,1],[2,1],[3,0],[5,0],[6,1],[8,1],[10,0],[11,0],[13,1],[14,0]]; // agogô em 2 compassos
  const TAMB=[0,2,3,5,7,8,10,11,13,15]; // tamborim (teleco-teco)
  const CAVP=[[0,.55,1],[2,1,0],[3,.6,1],[5,.95,0],[7,.7,1]]; // levada do cavaquinho [semicolcheia, força, abafado]
  for(let k=0;k*SIX<END-.001;k++){
    const t=k*SIX,T=A(t),i8=k%8,i16=k%16,bar=Math.floor(k/8);const hum=()=>(rnd()-.5)*.006;
    // surdo: 1 abafado, 2 aberto (a marcação do samba)
    const sv=lvl('surdo',t);if(sv>0){if(i8===0)surdo(T,.55*sv,false);if(i8===4)surdo(T,.95*sv,true);if(i8===6&&bar%2===1)surdo(T,.35*sv,false)}
    // pandeiro: grave-ponta-tapa-ponta
    const pv=lvl('pand',t);if(pv>0){const kd=['g','p','t','p'][k%4];pand(T+hum(),kd,(k%4===3?.55:.4)*pv*(kd==='g'?1.2:1))}
    // tamborim
    const tv=lvl('tamb',t);if(tv>0&&TAMB.includes(i16))tamb(T+hum(),(i16%8===0?.38:.3)*tv);
    // caixa: semicolcheias com acento no último de cada tempo
    const cv2=lvl('caixa',t);if(cv2>0)caixa(T+hum(),(k%4===3?.32:k%2?.12:.18)*cv2);
    // chocalho
    const chv=lvl('choc',t);if(chv>0)choc(T+hum(),(k%4===2?.13:.07)*chv);
    // agogô
    const av=lvl('ago',t);if(av>0){const ap=AGP.find(a=>a[0]===i16);if(ap)ago(T,ap[1],.075*av)}
    // cavaquinho
    const cav=lvl('cav',t);if(cav>0){const cp=CAVP.find(c=>c[0]===i8);if(cp){const ch=PROG[bar%8];play(STRUM[ch][i8%2][cp[2]],T+hum(),.55*cp[1]*cav,B.cav)}}
    // violão de 7 cordas: fundamental, quinta e nota de passagem
    const bv=lvl('baixo',t);if(bv>0){const ch=PROG[bar%8];if(i8===0)play(BN[ch][0],T,.62*bv,B.baixo);if(i8===4)play(BN[ch][1],T,.5*bv,B.baixo);if(i8===7&&bar%2===1)play(BN[ch][2],T,.4*bv,B.baixo)}
  }
  // ---- viradas, breques e acentos ----
  const hitAll=(t,v)=>{if(mode==="semmusica")return;surdo(A(t),v,true);tamb(A(t),.5*v);caixa(A(t),.45*v);nz(A(t),'highpass',4200,.5,.25*v,1.6,music,.3)};
  // abertura: apito e o chapéu pousando no tempo 2
  apito(A(.04),.42,.16);
  for(let t=1.8;t<2.39;t+=SIX/2){const p=(t-1.8)/.6;caixa(A(t),.1+p*.3)}
  surdo(A(1.2),1,true);tamb(A(1.2),.45);
  // virada antes do círculo fechar e o "prato" no fecho
  for(let t=24.6;t<25.19;t+=SIX/2){const p=(t-24.6)/.6;caixa(A(t),.15+p*.35);if(((t-24.6)/SIX|0)%2===0)surdo(A(t),.3+p*.5,false)}
  hitAll(25.2,1.1);
  // breque antes de "casa" e volta forte
  tamb(A(37.5),.4);tamb(A(37.65),.45);hitAll(37.8,.9);
  // "firme"
  surdo(A(35.1),.8,true);
  // fim: breque e volta
  tamb(A(56.4),.42);tamb(A(56.55),.42);tamb(A(56.7),.5);apito(A(56.42),.5,.14);hitAll(57.0,1.1);
  // final do samba: tcham... tcham!
  [[58.8,.8],[59.1,.8],[59.4,1.2]].forEach(([t,v])=>{hitAll(t,v);play(STRUM[0][0][0],A(t),.6,B.cav)});play(BN[0][0],A(59.4),.8,B.baixo);
  apito(A(51.0),.3,.12);apito(A(53.4),.25,.1);apito(A(53.7),.4,.12);
  // ---- efeitos de cada ação ----
  function whoosh(t,d,v,f0=300,f1=3800){const s=ac.createBufferSource();s.buffer=noise;const fl=ac.createBiquadFilter();fl.type='bandpass';fl.Q.value=1.1;fl.frequency.setValueAtTime(f0,t);fl.frequency.exponentialRampToValueAtTime(f1,t+d);
    const gn=ac.createGain();gn.gain.setValueAtTime(0.0001,t);gn.gain.exponentialRampToValueAtTime(v,t+d*.75);gn.gain.exponentialRampToValueAtTime(0.0001,t+d+.1);s.connect(fl);fl.connect(gn);gn.connect(sfx);send(gn,.25);s.start(t,rnd());s.stop(t+d+.2)}
  function bell(t,f,v){[[1,1,1.2],[2.76,.45,.6],[5.4,.2,.3]].forEach(([m,a,d])=>tone(t,'sine',f*m,f*m,0,v*a,d,sfx,.35))}
  function risco(t,d,v){const s=ac.createBufferSource();s.buffer=noise;const fl=ac.createBiquadFilter();fl.type='bandpass';fl.Q.value=2.5;fl.frequency.setValueAtTime(1800,t);fl.frequency.linearRampToValueAtTime(3200,t+d);
    const gn=ac.createGain();gn.gain.setValueAtTime(0.0001,t);gn.gain.exponentialRampToValueAtTime(v,t+.02);gn.gain.setValueAtTime(v,t+d*.7);gn.gain.exponentialRampToValueAtTime(0.0001,t+d);s.connect(fl);fl.connect(gn);gn.connect(sfx);s.start(t,rnd());s.stop(t+d+.05)}
  function thud(t,v){tone(t,'sine',95,38,.18,v,.5,sfx,.1);nz(t,'lowpass',400,.7,v*.5,.12,sfx)}
  function clank(t,v){[[523,1,.5],[1311,.5,.35],[2187,.35,.25],[3420,.2,.18]].forEach(([f,a,d])=>tone(t,'square',f,f*.98,.05,v*a*.25,d,sfx,.2));nz(t,'highpass',3000,.7,v*.6,.08,sfx)}
  function buzz(t,d,v){const o=ac.createOscillator();o.type='sawtooth';o.frequency.value=120;const fl=ac.createBiquadFilter();fl.type='bandpass';fl.frequency.value=900;fl.Q.value=2;const gn=ac.createGain();
    gn.gain.setValueAtTime(0.0001,t);for(let i=0;i<d/.03;i++)gn.gain.setValueAtTime(rnd()>.4?v:v*.1,t+i*.03);gn.gain.setValueAtTime(0.0001,t+d);o.connect(fl);fl.connect(gn);gn.connect(sfx);o.start(t);o.stop(t+d+.05)}
  const tic=(t,v)=>{tone(A(t),'sine',1500,1300,.01,v,.04,sfx);nz(A(t),'bandpass',3500,1.5,v*.6,.02,sfx)};
  // 1: chapéu caindo girando, VAGABUNDO riscado
  for(let i=0;i<4;i++)whoosh(A(.05+i*.27),.26,.05+i*.025,500,2400);
  risco(A(1.72),.3,.22);
  // 2: pegada dourada
  bell(A(5.1),1568,.09);whoosh(A(5.0),.4,.12,400,5000);
  // 3: mapa: contorno, alfinetes, pegadas, mergulho
  whoosh(A(5.4),.9,.08,200,1600);bell(A(6.53),1318.5,.08);bell(A(7.37),987.8,.06);
  for(let i=0;i<8;i++)tic(7.65+i*.15,.1);bell(A(8.45),1174.7,.06);whoosh(A(8.62),.38,.2,300,6000);
  // 4: detalhes
  [[11.66,1046.5],[12.68,1318.5],[13.23,1568]].forEach(([t,f])=>{tamb(A(t),.45);bell(A(t),f,.06)});whoosh(A(13.42),.38,.22,250,5000);
  // 5: PESADO cai; chapéu chega; ombro solta; passo leve
  thud(A(15.95),.9);whoosh(A(16.95),.5,.1,800,5000);whoosh(A(17.3),.7,.1,600,3000);bell(A(18.0),1318.5,.08);
  cuica(A(19.45),.07,[[0,420],[.12,700],[.25,520]]);bell(A(20.68),1568,.05);bell(A(20.83),2093,.04);whoosh(A(21.7),.5,.16,300,4000);
  // 6: passos do círculo e o fecho
  for(let i=0;i<20;i++)tic(22.2+i*.15,.05+i*.004);
  [1046.5,1318.5,1568,2093].forEach((f,i)=>bell(A(25.2+i*.05),f,.07));whoosh(A(27.2),.4,.2,400,7000);
  // 7: direita/esquerda/firme/casa
  whoosh(A(28.05),.7,.05,300,1800);whoosh(A(29.95),.35,.1,500,3500);cuica(A(31.35),.08,[[0,500],[.1,880],[.2,600],[.32,940],[.45,560]]);
  whoosh(A(33.6),.4,.12,300,2500);thud(A(35.06),.7);bell(A(37.72),1318.5,.08);whoosh(A(38.05),.35,.18,200,1500);
  // 8: neon: porteira, corrente, balança
  buzz(A(38.75),.2,.05);whoosh(A(39.16),.35,.14,300,3000);bell(A(39.45),1568,.06);
  buzz(A(40.1),.15,.05);clank(A(40.3),.8);nz(A(40.3),'highpass',6000,.5,.12,.4,sfx);
  buzz(A(41.0),.15,.05);tone(A(42.1),'sine',300,180,.2,.25,.3,sfx);bell(A(42.45),2093,.08);bell(A(42.45),1046.5,.06);
  buzz(A(42.95),.25,.06);thud(A(43.2),.35);
  // 9: ENGANAR riscado, cintura, alegria
  risco(A(45.62),.3,.2);whoosh(A(47.5),.5,.08,500,2500);
  for(let i=0;i<10;i++)bell(A(49.62+i*.06),[1046.5,1174.7,1318.5,1568,1760,2093][i%6],.03);cuica(A(50.3),.08,[[0,520],[.12,900],[.26,640],[.4,980]]);
  // 10: chapéu para a câmera
  whoosh(A(56.55),.45,.24,250,6000);
  // ---- narração ----
  const voG=ac.createGain();voG.gain.value=2.0;voG.connect(master);
  const voRev=ac.createGain();voRev.gain.value=.05;voG.connect(voRev);voRev.connect(rev);
  vo.forEach((buf,i)=>{const s=ac.createBufferSource();s.buffer=buf;s.connect(voG);s.start(A(VO_AT[i]))});
}
function wavB64(ab){
  const ch=ab.numberOfChannels,len=ab.length,sr=ab.sampleRate;const buf=new ArrayBuffer(44+len*ch*2);const v=new DataView(buf);
  const ws=(o,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o+i,s.charCodeAt(i))};
  ws(0,'RIFF');v.setUint32(4,36+len*ch*2,true);ws(8,'WAVE');ws(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,ch,true);v.setUint32(24,sr,true);v.setUint32(28,sr*ch*2,true);v.setUint16(32,ch*2,true);v.setUint16(34,16,true);ws(36,'data');v.setUint32(40,len*ch*2,true);
  const data=[];for(let c=0;c<ch;c++)data.push(ab.getChannelData(c));let o=44;
  for(let i=0;i<len;i++)for(let c=0;c<ch;c++){const s=Math.max(-1,Math.min(1,data[c][i]));v.setInt16(o,s<0?s*0x8000:s*0x7fff,true);o+=2}
  const u=new Uint8Array(buf);let bin='';for(let i=0;i<u.length;i+=0x8000)bin+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(bin);
}
