/* ============ SOM: narração + trilha (atabaque ou samba) + efeitos de cada ação ============ */
function b64ToBuf(b64){const s=atob(b64.split(',')[1]);const u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return u.buffer}
let ABBUF=null; // áudio de abertura (do dono), toca no começo
async function decodeVO(ac){ABBUF=AS.abertura&&AS.abertura.audio?await ac.decodeAudioData(b64ToBuf(AS.abertura.audio)):null;return Promise.all(AS.vo.map(v=>ac.decodeAudioData(b64ToBuf(v))))}
function impulse(ac,sec,decay){const n=Math.floor(ac.sampleRate*sec),b=ac.createBuffer(2,n,ac.sampleRate);let s=12345;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};
  for(let c=0;c<2;c++){const d=b.getChannelData(c);for(let i=0;i<n;i++)d[i]=(r()*2-1)*Math.pow(1-i/n,decay)}return b}
function ksNote(ac,f,dur,bright=.5,damp=.996){
  const sr=ac.sampleRate,n=Math.floor(sr*dur),N=Math.max(2,Math.round(sr/f)),buf=ac.createBuffer(1,n,sr),d=buf.getChannelData(0);
  let s=777+f*13|0;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};
  const ring=new Float32Array(N);let prev=0;for(let i=0;i<N;i++){const x=r()*2-1;prev=prev+(x-prev)*bright;ring[i]=prev}
  let p=0;for(let i=0;i<n;i++){const a=ring[p],b=ring[(p+1)%N];const y=(a+b)*.5*damp;ring[p]=y;d[i]=a;p=(p+1)%N}
  let mx=0;for(let i=0;i<n;i++)mx=Math.max(mx,Math.abs(d[i]));for(let i=0;i<n;i++)d[i]/=mx||1;return buf;
}
function mixBuf(ac,parts,dur){const sr=ac.sampleRate,n=Math.floor(sr*dur),out=ac.createBuffer(1,n,sr),o=out.getChannelData(0);
  for(const [b,off,gn] of parts){const d=b.getChannelData(0),o0=Math.floor(off*sr);for(let i=0;i<d.length&&i+o0<n;i++)o[i+o0]+=d[i]*gn}return out}
function buildAudio(ac,out,T0,vo,mode){
  const A=x=>T0+x;let seed=11;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
  const master=ac.createGain();master.gain.value=.9;
  const comp=ac.createDynamicsCompressor();comp.threshold.value=-14;comp.ratio.value=3;comp.attack.value=.004;comp.release.value=.15;comp.knee.value=8;
  master.connect(comp);comp.connect(out);
  master.gain.setValueAtTime(.9,A(DUR-.5));master.gain.linearRampToValueAtTime(0.0001,A(DUR));
  const rev=ac.createConvolver();rev.buffer=impulse(ac,2.4,2.5);const revOut=ac.createGain();revOut.gain.value=.42;rev.connect(revOut);revOut.connect(master);
  const music=ac.createGain();if(mode!=='semtrilha')music.connect(master); // 'semtrilha' = só voz e efeitos, para pôr uma música por cima na hora de postar
  const sfx=ac.createGain();sfx.gain.value=.78;sfx.connect(master);
  const send=(node,amt)=>{if(amt<=0)return;const s=ac.createGain();s.gain.value=amt;node.connect(s);s.connect(rev)};
  const musEco=ac.createGain();musEco.connect(rev);
  const sendM=(node,amt)=>{if(mode==='semtrilha'||amt<=0)return;const s=ac.createGain();s.gain.value=amt;node.connect(s);s.connect(musEco)}; // eco dos instrumentos: sobe e desce junto com a música
  const pan=(x,dest=music)=>{const p=ac.createStereoPanner();p.pan.value=x;p.connect(dest);return p};
  // a música abaixa quando a voz fala (a frase inteira: pausas curtas não fazem a música subir e descer)
  // na receita, "musica_volume": [nas pausas, embaixo da voz]
  const [base,duck]=AS.musica_volume||[.8,.25],AB=AS.abertura?AS.abertura.dur:0,segs=[];
  CAPS.forEach(c=>{const s=c.words[0].t-.12,e=c.words[c.words.length-1].e+.15;const L=segs[segs.length-1];if(L&&s-L[1]<1.3)L[1]=e;else segs.push([s,e])});
  [[music.gain,1],[musEco.gain,1/.8]].forEach(([G,k])=>{if(AB){G.setValueAtTime(0,A(0));G.setTargetAtTime(base*k,A(AB-.15),.12)}else G.setValueAtTime(base*k,A(0));
    segs.forEach(([s,e])=>{G.setTargetAtTime(duck*k,A(s),.05);G.setTargetAtTime(base*k,A(e),.3)})});
  const comVoz=t=>segs.some(([s,e])=>t>=s-.05&&t<=e);
  const noise=ac.createBuffer(1,ac.sampleRate*2,ac.sampleRate);{const d=noise.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=rnd()*2-1}
  // ao gerar o arquivo, as notas são criadas aos poucos (de meio em meio segundo): com milhares de notas futuras de uma vez o navegador fica muito lento
  const FILA=[],lote=ac.length?(t,f)=>{const k=Math.max(0,Math.floor((t-T0)/.5));(FILA[k]||(FILA[k]=[])).push(f)}:(t,f)=>f(),adia=f=>(t,...a)=>lote(t,()=>f(t,...a));
  const soltaFila=()=>FILA.forEach((L,k)=>{const vai=()=>L.forEach(f=>f());if(k===0||k*.5>=DUR)vai();else ac.suspend(k*.5-.04).then(()=>{vai();ac.resume()})});
  const env=(gn,t,v,a,dcy)=>{gn.gain.setValueAtTime(0.0001,t);gn.gain.exponentialRampToValueAtTime(Math.max(v,0.0002),t+a);gn.gain.exponentialRampToValueAtTime(0.0001,t+a+dcy)};
  const tone=adia(tone_);function tone_(t,type,f0,f1,fdur,v,dcy,dest,rv=0){const o=ac.createOscillator(),gn=ac.createGain();o.type=type;o.frequency.setValueAtTime(f0,t);if(f1!==f0)o.frequency.exponentialRampToValueAtTime(f1,t+fdur);env(gn,t,v,.002,dcy);o.connect(gn);gn.connect(dest);send(gn,rv);o.start(t);o.stop(t+dcy+.05)}
  const nz=adia(nz_);function nz_(t,type,f,q,v,dcy,dest,rv=0,a=.001){const s=ac.createBufferSource();s.buffer=noise;const fl=ac.createBiquadFilter();fl.type=type;fl.frequency.value=f;fl.Q.value=q;const gn=ac.createGain();env(gn,t,v,a,dcy);s.connect(fl);fl.connect(gn);gn.connect(dest);send(gn,rv);s.start(t,rnd()*1.5);s.stop(t+a+dcy+.05)}
  // ---- efeitos ----
  const whoosh=adia(whoosh_);function whoosh_(t,d,v,f0=300,f1=3800){const s=ac.createBufferSource();s.buffer=noise;const fl=ac.createBiquadFilter();fl.type='bandpass';fl.Q.value=1.1;fl.frequency.setValueAtTime(f0,t);fl.frequency.exponentialRampToValueAtTime(f1,t+d);
    const gn=ac.createGain();gn.gain.setValueAtTime(0.0001,t);gn.gain.exponentialRampToValueAtTime(v,t+d*.75);gn.gain.exponentialRampToValueAtTime(0.0001,t+d+.1);s.connect(fl);fl.connect(gn);gn.connect(sfx);send(gn,.25);s.start(t,rnd());s.stop(t+d+.2)}
  function bell(t,f,v){[[1,1,1.2],[2.76,.45,.6],[5.4,.2,.3]].forEach(([m,a,d])=>f*m<2e4&&tone(t,'sine',f*m,f*m,0,v*a,d,sfx,.35))}
  const riscoS=adia(riscoS_);function riscoS_(t,d,v){const s=ac.createBufferSource();s.buffer=noise;const fl=ac.createBiquadFilter();fl.type='bandpass';fl.Q.value=2.5;fl.frequency.setValueAtTime(1800,t);fl.frequency.linearRampToValueAtTime(3200,t+d);
    const gn=ac.createGain();gn.gain.setValueAtTime(0.0001,t);gn.gain.exponentialRampToValueAtTime(v,t+.02);gn.gain.setValueAtTime(v,t+d*.7);gn.gain.exponentialRampToValueAtTime(0.0001,t+d);s.connect(fl);fl.connect(gn);gn.connect(sfx);s.start(t,rnd());s.stop(t+d+.05)}
  function thud(t,v){tone(t,'sine',95,38,.18,v,.5,sfx,.1);nz(t,'lowpass',400,.7,v*.5,.12,sfx)}
  function porta(t,v){const d=.9;const s=ac.createBufferSource();s.buffer=noise;const fl=ac.createBiquadFilter();fl.type='bandpass';fl.Q.value=6;fl.frequency.setValueAtTime(380,t);fl.frequency.exponentialRampToValueAtTime(1150,t+d);const gn=ac.createGain();gn.gain.setValueAtTime(0.0001,t);gn.gain.exponentialRampToValueAtTime(v,t+.15);gn.gain.exponentialRampToValueAtTime(0.0001,t+d);s.connect(fl);fl.connect(gn);gn.connect(sfx);s.start(t,rnd());s.stop(t+d+.05);thud(t+d,v*.8)}
  function passos(t,v){thud(t,v*.7);thud(t+.42,v*.7)}
  function murmurio(t,v){for(let i=0;i<6;i++){nz(t+i*.18+rnd()*.05,'bandpass',600+rnd()*500,1.2,v*.35,.22,sfx)}}
  function vento(t,v){whoosh(t,1.6,v,200,1800)}
  const sub=(t,v,d=1.6)=>tone(t,'sine',62,36,d*.8,v,d,sfx);
  const crash=(t,v,d=1.8)=>nz(t,'highpass',3500,.5,v,d,sfx,.5);
  const tic=(t,v)=>{tone(t,'sine',1500,1300,.01,v,.04,sfx);nz(t,'bandpass',3500,1.5,v*.6,.02,sfx)};
  const NOTES=[1046.5,1174.7,1318.5,1568,1760,2093];
  // ---- estilo da trilha ----
  const estilo=AS.musica_audio||AS.musica||'atabaque';let hit=(t,v,cr=1)=>{thud(A(t),v);if(cr)crash(A(t),.2*v*cr)};
  const fin=SC[SC.length-1],tFinal=fin.tipo==='final'?fin.t0:DUR;const iAb=SC[0].tipo==='abertura'?1:0,tMeio=SC.length>iAb+1?SC[iAb+1].t0:DUR;
  const MAPA=AS.visual==='barro'&&BARRO.trilha()||null,trecho=t=>{let m=-1;(MAPA||[]).forEach((x,i)=>{if(t>=x[0]-1e-6)m=i});return m<0?null:{modo:MAPA[m][1],u:(t-MAPA[m][0])/((MAPA[m+1]?MAPA[m+1][0]:DUR)-MAPA[m][0])}}; // pacote do visual "barro": como a música toca em cada trecho
  (MAPA||[]).forEach((x,i)=>{if(x[2]&&MAPA[i+1]){music.gain.setValueAtTime(i&&MAPA[i-1][2]||base,A(x[0]));music.gain.linearRampToValueAtTime(x[2],A(MAPA[i+1][0]-.01))}}); // 3º valor: volume a que a música chega no fim do trecho
  if(estilo==='atabaque'||estilo==='sinos'||estilo==='natal'||estilo==='ogum'){const SINO=estilo==='sinos',NOEL=estilo==='natal',OGUM=estilo==='ogum';
    const bus={rum:pan(-.35),rumpi:pan(.05),le:pan(.38),agogo:pan(.55),palma:pan(-.15),xeq:pan(.25)};sendM(bus.rum,.2);sendM(bus.rumpi,.2);sendM(bus.le,.15);sendM(bus.agogo,.2);
    const MODES=[[1,1],[1.59,.55],[2.14,.35],[2.65,.22],[2.92,.16],[3.5,.08]];
    const membrane=adia(membrane_);function membrane_(t,f0,v,dcy,bright,dest,drop=1.06){
      MODES.forEach(([m,a],j)=>{const o=ac.createOscillator(),gn=ac.createGain();o.type='sine';const f=f0*m*(1+(rnd()-.5)*.012);
        o.frequency.setValueAtTime(f*drop,t);o.frequency.exponentialRampToValueAtTime(f,t+.03);
        const d=dcy*(j?Math.max(.18,1-j*.17):1)*(1-bright*.35*(j>0));const amp=v*a*(j?bright+.4:1);
        gn.gain.setValueAtTime(0.0001,t);gn.gain.exponentialRampToValueAtTime(Math.max(amp,.0002),t+.002);gn.gain.exponentialRampToValueAtTime(0.0001,t+d);
        o.connect(gn);gn.connect(dest);o.start(t);o.stop(t+d+.05)});
      const s=ac.createBufferSource();s.buffer=noise;const fl=ac.createBiquadFilter();fl.type='bandpass';fl.frequency.value=f0*(4+bright*10);fl.Q.value=.9;
      const gn=ac.createGain();gn.gain.setValueAtTime(0.0001,t);gn.gain.exponentialRampToValueAtTime(v*(.18+bright*.55),t+.001);gn.gain.exponentialRampToValueAtTime(0.0001,t+.025+bright*.03);
      s.connect(fl);fl.connect(gn);gn.connect(dest);s.start(t,rnd()*1.5);s.stop(t+.1)}
    function drum(name,t,kind,v){const F={rum:150,rumpi:205,le:285}[name],d=bus[name];t+=(rnd()-.5)*.012;v*=.9+rnd()*.2;
      if(kind==='B')membrane(t,F*.62,v*1.1,.55,.05,d,1.12);if(kind==='O')membrane(t,F,v,.42,.25,d);if(kind==='S')membrane(t,F*1.03,v*.8,.12,1,d,1.02);if(kind==='M')membrane(t,F*1.05,v*.55,.06,.45,d,1.0)}
    const agogo=adia(agogo_);function agogo_(t,hi,v){if(NOEL)v*=.55;const f=NOEL?(hi?1174.7:880):hi?1120:840;[[1,1,.35],[2.71,.35,.18],[4.9,.12,.1]].forEach(([m,a,d])=>{const o=ac.createOscillator(),gn=ac.createGain();o.type='sine';o.frequency.value=f*m;
      gn.gain.setValueAtTime(0.0001,t);gn.gain.exponentialRampToValueAtTime(v*a,t+.002);gn.gain.exponentialRampToValueAtTime(0.0001,t+d);o.connect(gn);gn.connect(bus.agogo);o.start(t);o.stop(t+d+.05)})}
    const palma=adia(palma_);function palma_(t,v){for(let i=0;i<4;i++){const tt=t+i*.006+rnd()*.004;const s=ac.createBufferSource();s.buffer=noise;const fl=ac.createBiquadFilter();fl.type='bandpass';fl.frequency.value=1100+rnd()*500;fl.Q.value=1.1;
      const gn=ac.createGain();gn.gain.setValueAtTime(0.0001,tt);gn.gain.exponentialRampToValueAtTime(v*(i==3?1:.5),tt+.001);gn.gain.exponentialRampToValueAtTime(0.0001,tt+(i==3?.09:.012));s.connect(fl);fl.connect(gn);gn.connect(bus.palma);s.start(tt,rnd()*1.5);s.stop(tt+.15)}}
    const xeq=adia(xeq_);function xeq_(t,v){const s=ac.createBufferSource();s.buffer=noise;const fl=ac.createBiquadFilter();fl.type='highpass';fl.frequency.value=5200;const gn=ac.createGain();
      gn.gain.setValueAtTime(0.0001,t);gn.gain.exponentialRampToValueAtTime(v,t+.012);gn.gain.exponentialRampToValueAtTime(0.0001,t+.07);s.connect(fl);fl.connect(gn);gn.connect(bus.xeq);s.start(t,rnd()*1.5);s.stop(t+.1)}
    hit=(t,v,cr=1)=>{drum('rum',A(t),'B',1.1*v);if(!OGUM)sub(A(t),.7*v,1.8);if(cr)crash(A(t),(OGUM?.16:.22)*v*cr)};
    const st=OGUM?BEAT/4:.125,AG=[[0,1],[2,1],[4,0],[6,0],[8,1],[10,1],[11,0],[13,0]];const rollIni=tFinal-1.0;
    const FA=AS.trilha_ini?AS.trilha_ini-.1:DUR-.6; // com música em arquivo, o atabaque para quando ela entra
    // "Noite Feliz" (Franz Gruber, 1818, domínio público), em ré maior: caixinha de música, sopro macio, violão e guizos.
    // A "valsa" é o ritmo original, sem tambor; as outras partes estão em 4 tempos, para o toque do atabaque encaixar.
    // Quem diz qual parte toca e quando é o pacote: na trilha, trilha.canto=[[segundo,'parte'],…].
    let guizo=()=>{};
    if(NOEL){const CX=pan(.06),VI=pan(-.30),FL=pan(-.08),GZ=pan(.32),hz=n=>440*Math.pow(2,(n-69)/12);sendM(CX,.34);sendM(VI,.16);sendM(FL,.30);sendM(GZ,.12);
      const caixa=(t,n,v,d)=>[[1,1,d],[2,.20,d*.55],[3.01,.07,d*.3],[4.02,.12,.22]].forEach(([m,a,dc])=>tone(A(t),'sine',hz(n)*m,hz(n)*m,0,v*a,dc,CX));
      const flauta=adia((t,n,d,v)=>{const gn=ac.createGain(),lp=ac.createBiquadFilter(),vb=ac.createOscillator(),vg=ac.createGain();lp.type='lowpass';lp.frequency.value=2300;vb.frequency.value=5.1;vg.gain.setValueAtTime(0,t);vg.gain.linearRampToValueAtTime(hz(n)*.0035,t+.45);vb.connect(vg);
        gn.gain.setValueAtTime(0.0001,t);gn.gain.linearRampToValueAtTime(v,t+.05);gn.gain.setValueAtTime(v,t+Math.max(.06,d-.12));gn.gain.linearRampToValueAtTime(0.0001,t+d+.06);[['triangle',1],['sine',.6]].forEach(([ty,a])=>{const o=ac.createOscillator(),og=ac.createGain();o.type=ty;o.frequency.value=hz(n);vg.connect(o.frequency);og.gain.value=a;o.connect(og);og.connect(lp);o.start(t);o.stop(t+d+.1)});lp.connect(gn);gn.connect(FL);vb.start(t);vb.stop(t+d+.1)});
      const CD={},violao=adia((t,n,v)=>{const s=ac.createBufferSource();s.buffer=CD[n]||(CD[n]=ksNote(ac,hz(n),1.3,.38,.9965));const gn=ac.createGain();gn.gain.setValueAtTime(v,t);gn.gain.setTargetAtTime(0,t+.50,.20);s.connect(gn);gn.connect(VI);s.start(t)});
      guizo=adia((t,v)=>[[5200,8,.09],[6700,10,.11],[8300,11,.08],[9900,10,.06]].forEach(([f,q,d],i)=>nz_(t+i*.006+rnd()*.007,'bandpass',f*(1+(rnd()-.5)*.05),q,.20*v*(1-.14*i),d,GZ,.10)));
      const AC={D4:[50,57,62,66,69,66,62,57],D3:[50,57,62,66,62,57],A4:[45,52,57,61,67,61,57,52]};
      const PARTES={valsa:{n:[[0,.75,81],[.75,.25,83],[1,.5,81],[1.5,1.5,78]],h:[[0,'D3'],[1.5,'D3']]},       // noite feliz, no ritmo original
        feliz:{n:[[0,.75,81],[.75,.25,83],[1,1,81],[2,2,78]],h:[[0,'D4'],[2,'D4']]},                            // noite feliz
        senhor:{n:[[0,1,88],[1,1,88],[2,2,85],[4,1,86],[5,1,86],[6,2,81]],h:[[0,'A4'],[2,'A4'],[4,'D4'],[6,'D4']]}, // ó Senhor, Deus de amor
        paz:{n:[[0,.5,86],[.5,.5,81],[1,1,78],[2,.75,81],[2.75,.25,79],[3,1,76],[4,1.2,74],[5,.25,78,.55],[5.25,.25,81,.55],[5.5,.5,86,.6],[6,.5,88,.6],[6.5,.5,85,.55],[7,.5,81,.5],[7.5,.5,79,.45]],h:[[0,'D4'],[2,'A4'],[4,'D4'],[6,'A4']]}, // dorme em paz, ó Jesus + volta
        fim:{n:[[0,.75,81],[.75,.25,83],[1,1,81],[2,1.6,78]],h:[[0,'D4'],[2,'D4']],acorde:[2,[62,66,69,74,78]]}};  // noite feliz, para terminar e emendar com o começo
      ((MAPA&&MAPA.canto)||[[0,'feliz'],[4,'senhor'],[12,'paz']]).forEach(([t0,nome])=>{const pt=PARTES[nome],ok=t=>{const m=trecho(t);return t<DUR-.3&&!(m&&m.modo==='nada')};
        pt.n.forEach(([a,d,n,q=1])=>{const t=t0+a;if(!ok(t))return;caixa(t,n,.150*q,d>=1?1.7:.72);if(q===1&&d>=.5)caixa(t+.012,n+12,.020,.5);flauta(A(t),n,d,.034*q)});
        pt.h.forEach(([a,c])=>AC[c].forEach((n,i)=>{const t=t0+a+i*.25;if(ok(t))violao(A(t)+rnd()*.008,n,i===0?.30:.17+.03*rnd())}));
        if(pt.acorde)pt.acorde[1].forEach((n,i)=>{const t=t0+pt.acorde[0]+i*.035;if(ok(t)){violao(A(t),n,.22);caixa(t,n+12,.045,1.3)}})})}
    for(let k=0;k*st<FA;k++){const t=k*st,i=k%16,bar=Math.floor(k/16),T=A(t),m=trecho(t),modo=m&&m.modo,festa=modo==='festa';
      if(modo==='nada')continue;
      if(SINO){ // caixinha de música em lá maior; no modo 'caixinha' ela toca sozinha
        const AR=[[440,659.3,554.4,659.3,740,659.3,554.4,493.9],[587.3,880,740,880,987.8,880,740,659.3],[440,659.3,554.4,880,740,659.3,554.4,659.3],[493.9,740,659.3,830.6,880,830.6,659.3,554.4]][bar%4];
        if(k%2===0){const f=AR[i/2]*2,q=i%8===0?1:.72;[[1,1,.85],[2,.18,.5],[4.02,.12,.22]].forEach(([m,a,d])=>tone(T,'sine',f*m,f*m,0,.042*q*a,d,bus.agogo,.35))}
        if(modo==='caixinha'){xeq(T,i%4===0?.02:.008);continue}}
      if(NOEL){if(k%2===0)guizo(T,i%4===0?1:.5);if(modo==='caixinha')continue;
        if(modo==='leve'){xeq(T,i%4===0?.03:.014);if(i===0||i===8)drum('rum',T,'B',i?.26:.42);if(i===6||i===14)drum('rumpi',T,'M',.30);if(i%4===2)drum('le',T,'M',.20);continue}}
      if(OGUM){ // Congo de Ouro: grave, seco, seco, grave, grave, seco; o agogô de ferro marca a mesma frase. Modos: leve (agogô e um grave) | toque | festa
        const cheio=modo!=='leve',C={0:0,3:1,6:1,10:0,12:1};if(i in C)agogo(T,C[i],cheio?.115:.095);xeq(T,i%4===0?.055:i%2===0?.028:.014);
        if(i===0)drum('rum',T,'B',cheio?.72:.50);if(!cheio){if(i===10)drum('rum',T,'B',.30);if(i===6||i===12)drum('rumpi',T,'O',.46);if(i===3)drum('le',T,'O',.30);continue}
        if(i===8)drum('rum',T,'B',.44);if(i===10)drum('rum',T,'B',.60);if(i===3||i===6)drum('rumpi',T,'O',.80);if(i===12)drum('rumpi',T,'O',.98);
        if(i===2||i===4||i===14)drum('le',T,'M',.44);if(i===7||i===15)drum('le',T,'O',bar%2?.50:.36);if(bar%4===3&&i>12)drum('le',T,'O',.42+.08*(i-12));if(festa&&i in C)palma(T,.34);continue}
      if(modo==='congo'){ // levada de encruzilhada: palmas na clave, grave firme
        if([0,3,6,10,12].includes(i))palma(T,i===0?.44:.34);if(i===0||i===7||i===8)drum('rum',T,'B',i===7?.5:.95);if(i===6||i===14)drum('rum',T,'O',.62);if(i===4||i===12)drum('rumpi',T,'O',.6);if(i===2||i===10||i===15)drum('rumpi',T,'S',.36);if(i%2===0)drum('le',T,i%4===2?'O':'M',i%4===2?.42:.28);
        if([0,4,6,10,14].includes(i))agogo(T,i===0||i===6?0:1,.06);xeq(T,i%4===0?.05:.024);continue}
      if(modo==='conta'){const u=m.u;if(i%8===0){drum('rum',T,'B',.7+.5*u);if(u>.3)drum('rumpi',T,'O',.9*u);agogo(T,(k/8)%2?0:1,.05+.05*u)}if(i%8===4)drum('rum',T,'O',.2+.6*u);if(u>.35&&i%4===2)drum('le',T,'O',.1+.5*u);if(u>.66&&i%2===1)drum('rumpi',T,'S',.12+.4*u);xeq(T,(i%4===0?.03:.012)*(1+1.4*u));continue} // contagem: uma batida por segundo, crescendo
      if(modo==='rufo'){const u=m.u;if(u>.92)continue;drum(k%2?'rumpi':'rum',T,'O',.35+.75*u);drum('le',T+st/2,'S',.15+.65*u);if(u>.5)drum('rumpi',T+st/2,'O',.7*u);if(i%8===0)drum('rum',T,'B',1.1);continue} // rufo que cresce até o próximo trecho
      if(!m&&t>=rollIni&&t<tFinal){if(k%2===0||t>tFinal-.5){const p=(t-rollIni)/1.0;drum(k%2?'rumpi':'rum',T,'S',.3+p*.55)}continue}
      if(m?modo==='pulso':t<tMeio){ // gancho: pulso grave, como coração
        if(i===0||i===8)drum('rum',T,'B',.8);if(i===3||i===11)drum('rum',T,'M',.4);if(i%4===2)drum('le',T,'M',.25);xeq(T,i%4===0?.03:.015);continue}
      if(m||t<tFinal){ // toque inspirado no ijexá
        if(i===0)drum('rum',T,'B',.9);if(i===6||i===10)drum('rum',T,'O',.65);if(i===14)drum('rum',T,'S',.55);
        if(bar%2===1&&(i===12||i===13))drum('rum',T,'S',.5);if(i===3&&bar%2===1)drum('rum',T,'M',.4);
        if(i===4||i===12)drum('rumpi',T,'O',.58);if(i===2||i===10)drum('rumpi',T,'M',.38);if(i===7||i===15)drum('rumpi',T,'S',.35);
        if(i%4===2)drum('le',T,'O',.45);else if(i%2===0)drum('le',T,'M',.3);
        const ag=AG.find(a=>a[0]===i);if(ag)agogo(T,ag[1],.08);xeq(T,i%4===0?.045:.025);if(i===4||i===12)palma(T,festa?.42:.28);if(festa){if(i===0||i===8)palma(T,.26);if(i%4===0)drum('rum',T,i===0?'B':'M',.45)}continue}
      // final: só agogô e xequerê embaixo da saudação
      const ag=AG.find(a=>a[0]===i);if(ag)agogo(T,ag[1],.05);xeq(T,i%4===0?.03:.015);if(i===0&&!comVoz(t))drum('rum',T,'B',.5);
    }
    if(OGUM){drum('rum',A(DUR-.6),'B',.9);agogo(A(DUR-.6),0,.07)}
    // drone grave por baixo de tudo
    const dr=ac.createGain();const lp=ac.createBiquadFilter();lp.type='lowpass';lp.Q.value=2;lp.frequency.value=260;lp.connect(dr);dr.connect(music);sendM(dr,.25);
    if(!OGUM)(NOEL?[[146.8,'triangle'],[220,'triangle'],[293.7,'triangle']]:SINO?[[110,'triangle'],[164.8,'triangle'],[220,'triangle'],[277.2,'triangle']]:[[55,'sawtooth'],[55.35,'sawtooth'],[82.4,'sawtooth'],[110,'triangle']]).forEach(([f,ty])=>{const o=ac.createOscillator();o.type=ty;o.frequency.value=f;o.connect(lp);o.start(A(0));o.stop(A(DUR))});
    dr.gain.setValueAtTime(0.0001,A(0));dr.gain.linearRampToValueAtTime(.06,A(1.5));if(AS.trilha_ini){dr.gain.setValueAtTime(.06,A(FA-.8));dr.gain.linearRampToValueAtTime(0.0001,A(FA))}else{dr.gain.setValueAtTime(.06,A(Math.max(1.6,tFinal-1)));dr.gain.linearRampToValueAtTime(.07,A(tFinal));dr.gain.linearRampToValueAtTime(.05,A(DUR-.8));dr.gain.linearRampToValueAtTime(0.0001,A(DUR))}
  } else if(estilo==='baiao'){
    // baião de zabumba, triângulo e viola, em ré (quarta aumentada e sétima menor, o jeito nordestino). Modos: leve (só triângulo e viola) | toque | festa | nada
    const B={zab:pan(0),bac:pan(.12),tri:pan(.42),vio:pan(-.25),baixo:pan(-.05),mar:pan(-.45)};sendM(B.vio,.22);sendM(B.tri,.12);sendM(B.bac,.12);
    const zab=adia((t,v,ab)=>{const o=ac.createOscillator(),gn=ac.createGain();o.type='sine';o.frequency.setValueAtTime(ab?104:92,t);o.frequency.exponentialRampToValueAtTime(ab?58:64,t+.06);env(gn,t,v,.003,ab?.42:.16);o.connect(gn);gn.connect(B.zab);o.start(t);o.stop(t+.6);nz_(t,'lowpass',320,.7,v*.4,.04,B.zab)});
    const bac=(t,v)=>{nz(t,'bandpass',1900,1.4,v*.7,.035,B.bac);tone(t,'triangle',360,300,.02,v*.3,.04,B.bac)},tri=(t,v,ab)=>{[4310,6480,8720].forEach((f,i)=>tone(t,'sine',f,f,0,v*[1,.6,.35][i],ab?.34:.05,B.tri))},mar=(t,v)=>nz(t,'highpass',4600,.6,v,.05,B.mar,0,.012),palmaB=(t,v)=>[0,.011,.021].forEach(d=>nz(t+d,'bandpass',1150+rnd()*600,1.2,v*(d?.5:.8),.045,B.bac));
    const cord={},corda=(f,d,b)=>{const k=f+'_'+d;return cord[k]||(cord[k]=ksNote(ac,f,d,b,.9975))},toca=adia((t,f,d,b,v,dest)=>{const s=ac.createBufferSource();s.buffer=corda(f,d,b);const gn=ac.createGain();gn.gain.value=v;s.connect(gn);gn.connect(dest);s.start(t)});
    const A4=440,Bb=493.88,C5=523.25,D5=587.33,E4=329.63,F4=369.99,G4=415.3,D4=293.66,RIFF=[[[0,A4],[2,Bb],[3,A4],[4,F4],[6,G4],[7,A4]],[[0,Bb],[2,C5],[3,Bb],[4,A4],[6,F4],[7,E4]],[[0,D5],[2,C5],[3,Bb],[4,A4],[6,G4],[7,F4]],[[0,E4],[2,F4],[3,A4],[4,D4]]],SIX=BEAT/4,FA=DUR-.7;
    hit=(t,v,cr=1)=>{zab(A(t),1.1*v,1);if(cr)crash(A(t),.16*v*cr)};
    for(let k=0;k*SIX<FA;k++){const t=k*SIX,T=A(t)+(rnd()-.5)*.006,i=k%8,bar=Math.floor(k/8),z=trecho(t),modo=z&&z.modo;if(modo==='nada')continue;const cheio=modo!=='leve';
      tri(T,(i%4===2?.030:i%4===0?.018:.012)*(cheio?1:.8),i%4===2);RIFF[bar%4].forEach(([q,f])=>{if(q===i){toca(T,f,1.1,.62,.40,B.vio);toca(T+.012,f*2,.8,.7,.13,B.vio)}});if(i===0||i===3)toca(T,i?110:146.83,1.3,.4,.34,B.baixo);
      if(!cheio)continue;if(i===0||i===3)zab(T,i?.78:.98,1);if(i===6)zab(T,.5,0);if(i===4||i===7)bac(T,i===4?.42:.28);mar(T,i%2===0?.045:.022);if(modo==='festa'&&(i===2||i===6))palmaB(T,.40)}
    [[DUR-.6,1]].forEach(([t,v])=>{zab(A(t),v,1);[D4,F4,A4,D5].forEach((f,i)=>toca(A(t)+i*.018,f,1.2,.6,.36,B.vio))});
  } else if(estilo==='suspense'){
    const FD=AS.trilha_ini||DUR; // com a trilha do arquivo, o drone para quando o mp3 entra
    // trilha de suspense: grave contínuo, pulsos lentos e um toque agudo no começo (sintetizada, sem direitos)
    const dr=ac.createGain();const lp=ac.createBiquadFilter();lp.type='lowpass';lp.Q.value=3;lp.frequency.value=300;lp.connect(dr);dr.connect(music);sendM(dr,.3);
    [[55,'sawtooth'],[55.5,'sawtooth'],[41.2,'triangle'],[82.6,'sawtooth']].forEach(([f,ty])=>{const o=ac.createOscillator();o.type=ty;o.frequency.value=f;o.connect(lp);o.start(A(0));o.stop(A(FD))});
    dr.gain.setValueAtTime(0.0001,A(0));dr.gain.linearRampToValueAtTime(.36,A(2));dr.gain.linearRampToValueAtTime(.45,A(FD*.5));dr.gain.linearRampToValueAtTime(.36,A(FD-9));dr.gain.linearRampToValueAtTime(.7,A(FD-.5));dr.gain.linearRampToValueAtTime(0.0001,A(FD));
    const mg=ac.createGain();const mlp=ac.createBiquadFilter();mlp.type='lowpass';mlp.frequency.value=900;mlp.connect(mg);mg.connect(music);sendM(mg,.2);
    const mo=ac.createOscillator();mo.type='sawtooth';mo.frequency.value=220;mo.connect(mlp);mo.start(A(0));mo.stop(A(FD));
    const lfo=ac.createOscillator();lfo.frequency.value=5.5;const lg=ac.createGain();lg.gain.value=.09;lfo.connect(lg);lg.connect(mg.gain);lfo.start(A(0));lfo.stop(A(FD));
    mg.gain.setValueAtTime(0.0001,A(0));mg.gain.linearRampToValueAtTime(.09,A(3));mg.gain.linearRampToValueAtTime(.09,A(FD-9));mg.gain.linearRampToValueAtTime(.2,A(FD-.5));mg.gain.linearRampToValueAtTime(0.0001,A(FD));
    for(let tt=1.5;tt<FD-1;tt+=3){tone(A(tt),'sine',70,40,.4,.16,.7,music)}
    tone(A(.3),'sine',330,165,.9,.08,1.6,music,.3);
  } else if(estilo==='samba'){
    const B={surdo:pan(0),caixa:pan(.18),tamb:pan(-.32),pand:pan(.28),ago:pan(-.5),choc:pan(.45),cav:pan(-.2),baixo:pan(0)};
    sendM(B.caixa,.12);sendM(B.tamb,.15);sendM(B.cav,.2);sendM(B.ago,.2);
    function surdo(t,v,open){const f=open?57:66;const o=ac.createOscillator(),gn=ac.createGain();o.type='sine';o.frequency.setValueAtTime(f*1.45,t);o.frequency.exponentialRampToValueAtTime(f,t+.045);
      env(gn,t,v,.003,open?.95:.22);o.connect(gn);gn.connect(B.surdo);o.start(t);o.stop(t+1.1);tone(t,'triangle',f*2.1,f*1.6,.05,v*.25,.1,B.surdo);nz(t,'lowpass',260,.7,v*.5,.05,B.surdo)}
    function caixa(t,v){nz(t,'bandpass',2600,.8,v*.55,.07,B.caixa);nz(t,'highpass',5200,.6,v*.35,.1,B.caixa);tone(t,'triangle',205,170,.03,v*.25,.05,B.caixa)}
    function tamb(t,v){tone(t,'sine',860,790,.02,v*.7,.07,B.tamb);tone(t,'square',1720,1650,.01,v*.08,.03,B.tamb);nz(t,'bandpass',4200,1.2,v*.5,.018,B.tamb)}
    function pand(t,kind,v){if(kind==='g')tone(t,'sine',175,120,.06,v*.8,.2,B.pand);else if(kind==='p')tone(t,'sine',420,380,.02,v*.25,.05,B.pand);else nz(t,'bandpass',1500,.9,v*.6,.05,B.pand);
      nz(t,'highpass',7400,.7,v*.32,.06,B.pand);nz(t+.012,'highpass',8200,.7,v*.18,.05,B.pand)}
    function ago(t,hi,v){const f=hi?1150:860;[[1,1,.32],[2.71,.3,.16],[4.9,.1,.09]].forEach(([m,a,d])=>tone(t,'sine',f*m,f*m,0,v*a,d,B.ago))}
    function choc(t,v){nz(t,'highpass',6800,.6,v,.055,B.choc,0,.018)}
    function apito(t,dur,v){const o=ac.createOscillator();o.type='sine';o.frequency.value=3050;const am=ac.createGain();const lfo=ac.createOscillator();lfo.type='square';lfo.frequency.value=27;const lg=ac.createGain();lg.gain.value=.45;
      lfo.connect(lg);lg.connect(am.gain);am.gain.value=.55;const gn=ac.createGain();env(gn,t,v,.01,dur);o.connect(am);am.connect(gn);gn.connect(mode==='semtrilha'?music:sfx);sendM(gn,.25);o.start(t);o.stop(t+dur+.05);lfo.start(t);lfo.stop(t+dur+.05)}
    const CH=[[293.66,369.99,493.88,587.33],[311.13,369.99,440,493.88],[293.66,392,493.88,659.26],[277.18,392,440,659.26]];
    const BASS=[[73.42,110],[61.74,92.5],[82.41,123.47],[55,82.41]];
    const notes={};const nb=(f,d,br,dm)=>{const k=f+'_'+d;if(!notes[k])notes[k]=ksNote(ac,f,d,br,dm);return notes[k]};
    const STRUM=CH.map(ch=>[0,1].map(dir=>[0,1].map(mute=>{const ord=dir?[...ch].reverse():ch;const d=mute?.16:.6;
      const b=mixBuf(ac,ord.map((f,i)=>[nb(f,.9,.55,.995),i*.009,.3]),d+.05);if(mute){const x=b.getChannelData(0);const n=x.length;for(let i=0;i<n;i++)x[i]*=Math.min(1,(n-i)/(n*.6))}return b})));
    const BN=BASS.map(([r,f5])=>[nb(r,1.4,.35,.998),nb(f5,1.2,.35,.998),nb(r*1.122,1,.35,.998)]);
    function play(buf,t,v,dest){const s=ac.createBufferSource();s.buffer=buf;const gn=ac.createGain();gn.gain.value=v;s.connect(gn);gn.connect(dest);s.start(t)}
    const PROG=[0,0,1,1,2,3,0,3],SIX=BEAT/4,END=DUR-.8,breq=tFinal-BEAT*2;
    const AGP=[[0,1],[2,1],[3,0],[5,0],[6,1],[8,1],[10,0],[11,0],[13,1],[14,0]],TAMB=[0,2,3,5,7,8,10,11,13,15],CAVP=[[0,.55,1],[2,1,0],[3,.6,1],[5,.95,0],[7,.7,1]];
    hit=(t,v,cr=1)=>{surdo(A(t),v,true);tamb(A(t),.5*v);caixa(A(t),.45*v);if(cr)nz(A(t),'highpass',4200,.5,.25*v*cr,1.6,music,.3)};
    const palmaS=(t,v)=>[0,.011,.021].forEach(d=>nz(t+d,'bandpass',1150+rnd()*600,1.2,v*(d?.5:.8),.045,B.tamb));
    apito(A(.04),.42,.14);
    for(let k=0;k*SIX<END-.001;k++){const t=k*SIX,T=A(t),i8=k%8,i16=k%16,bar=Math.floor(k/8);const hum=()=>(rnd()-.5)*.006,z=trecho(t),modo=z&&z.modo;
      if(t>=breq&&t<tFinal||modo==='nada')continue; // breque antes do final, ou parada pedida pelo pacote
      if(modo==='doce'){const ch=[0,0,2,2][bar%4];if(i8===0||i8===3||i8===6)play(STRUM[ch][i8===3?1:0][0],T+hum(),i8?.24:.34,B.cav);if(i8===0)play(BN[ch][0],T,.56,B.baixo);if(i8===4){play(BN[ch][1],T,.44,B.baixo);surdo(T,.36,true)}if(k%2===0)choc(T+hum(),k%4===2?.07:.035);continue} // só cavaquinho, baixo e chocalho: parte de sentimento
      if(modo==='festa'&&[0,3,6,10,13].includes(i16))palmaS(T+hum(),.34);
      const full=z?modo!=='leve':t>=tMeio,lv=full?1:.5;
      if(i8===0)surdo(T,.55,false);if(i8===4)surdo(T,.95,true);if(i8===6&&bar%2===1)surdo(T,.35,false);
      if(TAMB.includes(i16))tamb(T+hum(),(i16%8===0?.38:.3)*lv);
      if(!full)continue;
      const kd=['g','p','t','p'][k%4];pand(T+hum(),kd,(k%4===3?.55:.4)*(kd==='g'?1.2:1)*.9);
      caixa(T+hum(),(k%4===3?.32:k%2?.12:.18)*.6);choc(T+hum(),(k%4===2?.13:.07)*.7);
      const ap=AGP.find(a=>a[0]===i16);if(ap)ago(T,ap[1],.075*.7);
      const cp=CAVP.find(c=>c[0]===i8);if(cp){const ch=PROG[bar%8];play(STRUM[ch][i8%2][cp[2]],T+hum(),.55*cp[1]*.8,B.cav)}
      {const ch=PROG[bar%8];if(i8===0)play(BN[ch][0],T,.62*.8,B.baixo);if(i8===4)play(BN[ch][1],T,.5*.8,B.baixo);if(i8===7&&bar%2===1)play(BN[ch][2],T,.4*.8,B.baixo)}
    }
    tamb(A(breq+.1),.42);tamb(A(breq+.25),.42);tamb(A(breq+.4),.5);apito(A(breq+.12),.5,.12);
    [[DUR-1.2,.8],[DUR-.9,.8],[DUR-.6,1.2]].forEach(([t,v])=>{hit(t,v);play(STRUM[0][0][0],A(t),.6,B.cav)});play(BN[0][0],A(DUR-.6),.8,B.baixo);
  }
  // ---- efeitos de cada cena ----
  const evs=[];const ev=(t,f)=>{if(t!=null&&t<DUR-.2){evs.push(t);f(t)}};
  hit(.02,.75,.35);
  // sons de papel: folha que desliza, tira que bate na mesa, fita, balão...
  const folha=(t,v)=>{whoosh(t,.24,.20*v,800,5200);nz(t+.20,'lowpass',520,.7,.30*v,.07,sfx)};
  const tapa=(t,v)=>{nz(t,'bandpass',2100,.8,.34*v,.045,sfx);nz(t,'lowpass',460,.7,.60*v,.09,sfx);tone(t,'sine',150,70,.06,.30*v,.10,sfx)};
  const PAPELS={folha,tapa,letra:(t,v)=>tapa(t,.55*v),num:(t,v)=>{thud(t,.85*v);tapa(t,.8*v)},pop:(t,v)=>{tone(t,'sine',360,760,.05,.17*v,.09,sfx);nz(t,'bandpass',2600,1,.08*v,.03,sfx)},risco:(t,v)=>{riscoS(t,.15,.26*v);tapa(t+.13,.6*v)},
    porta:(t,v)=>porta(t,.15*v),cai:(t,v)=>{tone(t,'triangle',620,120,.42,.10*v,.45,sfx);tapa(t+.46,1.1*v)},murcha:(t,v)=>{tone(t,'triangle',420,110,.5,.10*v,.5,sfx);whoosh(t,.45,.10*v,2600,400)},chama:(t,v)=>{nz(t,'bandpass',1000,.8,.16*v,.28,sfx,.2,.03)},toque:(t,v)=>{tone(t,'sine',214,152,.05,.60*v,.24,sfx,.18);tone(t,'sine',122,84,.08,.46*v,.34,sfx,.10);nz(t,'bandpass',1500,.9,.26*v,.03,sfx)}};
  if(AS.visual==='barro'){const amb=ac.createGain();amb.connect(master);amb.gain.setValueAtTime(.78,A(0));segs.forEach(([s,e])=>{amb.gain.setTargetAtTime(.34,A(s),.05);amb.gain.setTargetAtTime(.78,A(e),.25)}); // o ambiente também abaixa quando a voz fala
    const B=SOM_BARRO({ac,sfx,amb,tone,nz,whoosh,bell,thud,sub,crash,send,noise,rnd,adia});
    BARRO.eventos().forEach(([t,k,v=1,op={}])=>{if(t<0||t>DUR-.12||op.calado&&comVoz(t))return;if(k==='tambor')hit(t,v,op.cr??.5);else if(B[k])B[k](A(t),v,op);else console.warn('som que não existe:',k)})}
  SC.forEach((s,j)=>{
    if(s.tipo==='barro')return;
    if(s.tipo==='papel'){if(j>0)ev(s.t0-.06,t=>folha(A(t),1.1));PAPEL.eventos(s).forEach(([t0,k,v])=>ev(t0,t=>PAPELS[k](A(t),v)));return}
    if(j>0){whoosh(A(s.t0-.45),.45,.22,300,4000);const vz=comVoz(s.t0+.25);hit(s.t0,vz?.45:.7,vz?0:.6);evs.push(s.t0)}
    if(s.tipo==='gancho'&&s.palavra){ev(s.t_palavra!=null?s.t_palavra:s.t0+.15,t=>{thud(A(t),.8);bell(A(t),784,.04)});if(s.riscar)ev(s.t_risco,t=>riscoS(A(t),.3,.22))}
    if(s.tipo==='entidade')(s.rotulos||[]).forEach((r,i)=>ev(r.t,t=>{bell(A(t),NOTES[(i*2)%6],.06);whoosh(A(t-.2),.25,.08,500,3000)}));
    if(s.tipo==='palavra')(s.palavras||[]).forEach((p,i,P)=>{const last=i===P.length-1;ev(i===0?Math.min(p.t!=null?p.t:s.t0+.3,s.t0+.5):p.t,t=>{thud(A(t),last?.6:.75);if(last&&!p.riscar){[0,1,2,3].forEach(k=>bell(A(t+k*.06),NOTES[k+1],.04));whoosh(A(t-.35),.35,.12,800,5000)}});
      if(p.riscar)ev(p.t_risco,t=>riscoS(A(t),.3,.22))});
    if(s.tipo==='icones')(s.itens||[]).forEach((ic,i)=>ev(ic.t,t=>{bell(A(t),NOTES[[0,2,3][i%3]],.07);whoosh(A(t-.25),.25,.1,400,3500)}));
    if(s.tipo==='lista')(s.itens||[]).forEach((it,i)=>ev(it.t,t=>{tic(A(t),.12);bell(A(t+.04),NOTES[i%6],.05);whoosh(A(t-.2),.3,.08,300,2500)}));
    if(s.tipo==='lados'){[s.esq,s.dir].forEach((d,i)=>d&&ev(d.t,t=>{whoosh(A(t-.25),.35,.12,300,2500);bell(A(t),i?1318.5:659.3,.06)}));if(s.esq&&s.esq.riscar)ev(s.esq.t_risco,t=>riscoS(A(t),.3,.2))}
    if(s.tipo==='final'){(s.saudacao||[]).forEach((w,i)=>ev(w.t,t=>bell(A(t),i?1568:1046.5,.05)));ev(s.voFim+.05,t=>hit(t,.9,1));ev(s.t_chamada,t=>{bell(A(t),1318.5,.06);bell(A(t+.18),1760,.05)})}
    (s.sfx||[]).forEach(e=>ev(e.t,t=>{if(e.tipo==='porta')porta(A(t),.14);else if(e.tipo==='passos')passos(A(t),.12);else if(e.tipo==='murmurio')murmurio(A(t),.12);else if(e.tipo==='vento')vento(A(t),.12)}));
  });
  // brilho nas palavras destacadas da legenda (só onde não há outro efeito perto)
  let ni=0;if(AS.visual!=='papel'&&AS.visual!=='barro')CAPS.forEach(c=>c.words.forEach(w=>{if(w.hl&&!evs.some(e=>Math.abs(e-w.t)<.25)){bell(A(w.t),NOTES[ni++%NOTES.length],.035)}}));
  // ---- narração ----
  soltaFila();if(mode==='music')return;
  const voG=ac.createGain();voG.gain.value=2.0;voG.connect(master);
  if(ABBUF){const s=ac.createBufferSource();s.buffer=ABBUF;const gA=ac.createGain();gA.gain.value=AS.abertura.ganho||1;s.connect(gA);gA.connect(master);s.start(A(0))}
  const voRev=ac.createGain();voRev.gain.value=.05;voG.connect(voRev);voRev.connect(rev);
  vo.forEach((buf,i)=>{const s=ac.createBufferSource();s.buffer=buf;s.connect(voG);s.start(A(AS.voAt[i]))});
}
function wavB64(ab){
  const ch=ab.numberOfChannels,len=ab.length,sr=ab.sampleRate;const buf=new ArrayBuffer(44+len*ch*2);const v=new DataView(buf);
  const ws=(o,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o+i,s.charCodeAt(i))};
  ws(0,'RIFF');v.setUint32(4,36+len*ch*2,true);ws(8,'WAVE');ws(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,ch,true);v.setUint32(24,sr,true);v.setUint32(28,sr*ch*2,true);v.setUint16(32,ch*2,true);v.setUint16(34,16,true);ws(36,'data');v.setUint32(40,len*ch*2,true);
  const data=[];for(let c=0;c<ch;c++)data.push(ab.getChannelData(c));let o=44;
  for(let i=0;i<len;i++)for(let c=0;c<ch;c++){const s=Math.max(-1,Math.min(1,data[c][i]));v.setInt16(o,s<0?s*0x8000:s*0x7fff,true);o+=2}
  const u=new Uint8Array(buf);let bin='';for(let i=0;i<u.length;i+=0x8000)bin+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(bin);
}
