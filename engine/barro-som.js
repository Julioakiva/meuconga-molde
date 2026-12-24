/* ============ sons do visual "barro": cada movimento tem o seu som. Tudo sintetizado: sem arquivo e sem direito autoral. ============
   O pacote de cenas diz o que toca:
     sons(P)  -> [[segundo,'tipo',volume,opções],…]   P = lista de cenas com t0 e t1;  opção calado:1 = só toca se ninguém estiver falando
     trilha   -> [[segundo,'pulso|toque|nada|conta|rufo|festa'],…]   como o atabaque toca em cada trecho; um 3º número faz a música subir até esse volume no fim do trecho
                 (no samba: 'leve|cheio|doce|nada|festa'); pode ser uma função, para usar os tempos das cenas */
const SOM_BARRO=({ac,sfx,amb,tone,nz,whoosh,bell,thud,sub,crash,send,noise,rnd,adia})=>{
  const ponto=(par,L,t,exp)=>L.forEach(([x,v],i)=>i?par[exp?'exponentialRampToValueAtTime':'linearRampToValueAtTime'](v,t+x):par.setValueAtTime(v,t+x));
  // ruído contínuo com filtro que anda: arrastar, respirar, tremer
  const sopro=adia((t,tipo,q,freq,vol,dest,rv=0)=>{const s=ac.createBufferSource();s.buffer=noise;s.loop=true;const fl=ac.createBiquadFilter();fl.type=tipo;fl.Q.value=q;ponto(fl.frequency,freq,t,true);const gn=ac.createGain();ponto(gn.gain,vol,t,false);s.connect(fl);fl.connect(gn);gn.connect(dest);send(gn,rv);s.start(t,rnd()*1.2);s.stop(t+vol[vol.length-1][0]+.03)});
  const lado=(x,dest)=>{const p=ac.createStereoPanner();p.pan.value=clamp(x,-1,1);p.connect(dest);return p};
  const metal=(t,v,f=1,dc=1,dest=sfx)=>{[[2090,1,.10],[3370,.7,.08],[4730,.42,.055],[6910,.22,.035]].forEach(([h,a,d])=>tone(t,'sine',h*f,h*f,0,.16*v*a,d*dc,dest,.12));nz(t,'bandpass',5200*f,1.2,.20*v,.014,dest)};
  const pad=adia((t,f,c,v,a,d,dest)=>{const o=ac.createOscillator(),gn=ac.createGain();o.type='triangle';o.frequency.value=f;o.detune.value=c;ponto(gn.gain,[[0,.0001],[a,v],[d*.6,.75*v],[d,.0001]],t,false);o.connect(gn);gn.connect(dest);send(gn,.4);o.start(t);o.stop(t+d+.05)});
  // assobio de boca: tom puro com vibrato e um sopro junto
  const silva=adia((t,f0,f1,d,v,dest)=>{const o=ac.createOscillator(),l=ac.createOscillator(),lg=ac.createGain(),gn=ac.createGain();o.type='sine';o.frequency.setValueAtTime(f0*.965,t);o.frequency.exponentialRampToValueAtTime(f0,t+.035);o.frequency.exponentialRampToValueAtTime(f1,t+d);l.frequency.value=5.6;ponto(lg.gain,[[0,0],[.10,0],[.22,f0*.008]],t,false);l.connect(lg);lg.connect(o.frequency);ponto(gn.gain,[[0,.0001],[.03,v],[Math.max(.04,d-.05),.8*v],[d+.03,.0001]],t,false);o.connect(gn);
    const s=ac.createBufferSource(),fl=ac.createBiquadFilter(),sg=ac.createGain();s.buffer=noise;s.loop=true;fl.type='bandpass';fl.Q.value=9;fl.frequency.value=f0;sg.gain.value=.30;s.connect(fl);fl.connect(sg);sg.connect(gn);gn.connect(dest);send(gn,.3);[o,l].forEach(q=>{q.start(t);q.stop(t+d+.08)});s.start(t,rnd());s.stop(t+d+.08)});
  const S={
    // --- cadeado, chave e portão ---
    corrente:(t,v,{n=5,d=.26}={})=>{for(let i=0;i<n;i++)metal(t+d*i/n+rnd()*.03,v*(.5+.5*rnd())*(1-.35*i/n),.72+.5*rnd(),.8);nz(t,'bandpass',900,.9,.22*v,.05,sfx);tone(t,'triangle',190,140,.04,.18*v,.07,sfx)},
    tranco:(t,v)=>{thud(t,.34*v);metal(t+.01,.35*v,.42,2.2)},
    trinco:(t,v)=>{nz(t,'bandpass',1700,1.4,.42*v,.022,sfx);metal(t,.5*v,.62,.7);nz(t+.055,'bandpass',2500,1.4,.5*v,.02,sfx);metal(t+.055,.8*v,.9,1)},
    queda:(t,v,{d=.55}={})=>{const q=t+d;whoosh(t+.05,d-.12,.09*v,2400,500);thud(q,.7*v);metal(q,1.1*v,.46,4);metal(q+.005,.8*v,.7,3);nz(q,'bandpass',1200,.7,.5*v,.05,sfx,.2);[[.19,.42],[.31,.22],[.39,.12]].forEach(([x,a])=>{metal(q+x,a*v,.52,2);nz(q+x,'lowpass',500,.7,.5*a*v,.05,sfx)})},
    chave:(t,v)=>{metal(t,.35*v,1.25,.6);metal(t+.06,.30*v,1.4,.5);metal(t+.11,.42*v,1.1,.6);nz(t,'highpass',4200,.7,.10*v,.12,sfx,0,.03)},
    gira:(t,v,{d=.8}={})=>{[0,.3,.55,.78].forEach((x,i)=>{nz(t+x*d,'bandpass',1500+i*200,1.6,(.20+.07*i)*v,.018,sfx);metal(t+x*d,(.18+.06*i)*v,.8,.6)});S.trinco(t+d,.8*v)},
    tremor:(t,v,{d=2}={})=>{sopro(t,'lowpass',.8,[[0,70],[d,210]],[[0,.0001],[d*.92,.55*v],[d,.0001]],sfx);const n=Math.round(d*9);for(let i=1;i<n;i++)metal(t+d*Math.sqrt(i/n),.30*v*i/n,.6+.5*rnd(),.7)},
    sobe:(t,v,{d=2}={})=>{sopro(t,'bandpass',.8,[[0,500],[d,5200]],[[0,.0001],[d*.5,.07*v],[d*.97,.34*v],[d,.0001]],sfx,.15)}, // vento que cresce até a virada
    portao:(t,v)=>{sub(t,.9*v,2.2);thud(t,.9*v);crash(t,.16*v,2.6);sopro(t+.05,'bandpass',7,[[0,210],[.7,430],[1.3,300]],[[0,.0001],[.2,.30*v],[.9,.22*v],[1.4,.0001]],sfx,.3);
      [220,277.2,329.6,440,554.4,659.3].forEach((f,i)=>[-4,4].forEach(c=>{const o=ac.createOscillator(),gn=ac.createGain();o.type='triangle';o.frequency.value=f;o.detune.value=c;ponto(gn.gain,[[0,.0001],[.5+.06*i,.034*v],[2.2,.026*v],[4,.0001]],t,false);o.connect(gn);gn.connect(amb);send(gn,.4);o.start(t);o.stop(t+4.05)}))}, // acorde de luz, no tom da trilha
    // --- corpo e coisas ---
    passo:(t,v,{terra=0}={})=>{nz(t,'lowpass',terra?900:420,.8,.50*v,.07,sfx);tone(t,'sine',105,58,.05,.34*v,.09,sfx);if(terra)nz(t+.03,'bandpass',2600,.7,.13*v,.10,sfx,0,.03);else nz(t,'bandpass',1500,.8,.08*v,.025,sfx)},
    povo:(t,v,{d=1.3,n=14}={})=>{for(let i=0;i<n;i++)S.passo(t+d*(i+rnd()*.8)/n,v*(.45+.55*rnd()),{terra:1})},
    pano:(t,v,{d=.35}={})=>whoosh(t,d,.16*v,420,2600),
    maos:(t,v)=>{nz(t,'lowpass',850,.7,.36*v,.06,sfx);tone(t,'sine',170,110,.04,.24*v,.07,sfx)},
    arrasto:(t,v,{d=.5}={})=>{sopro(t,'bandpass',1.1,[[0,380],[d*.6,760],[d,420]],[[0,.0001],[d*.3,.42*v],[d*.75,.34*v],[d,.0001]],sfx);const n=Math.round(d*26);for(let i=0;i<n;i++)nz(t+d*(.08+.84*i/n)+rnd()*.015,'bandpass',300+rnd()*500,2.2,.16*v*Math.sin(Math.PI*(i+.5)/n),.03,sfx)},
    puxaAr:(t,v,{d=.9}={})=>sopro(t,'bandpass',.9,[[0,700],[d,1900]],[[0,.0001],[d*.55,.16*v],[d*.92,.22*v],[d,.0001]],sfx,.1),
    soltaAr:(t,v,{d=.9}={})=>sopro(t,'bandpass',.8,[[0,1500],[d,520]],[[0,.0001],[.07,.26*v],[d*.5,.13*v],[d,.0001]],sfx,.1),
    peso:(t,v)=>sub(t,.5*v,.9),
    // --- letreiros ---
    letra:(t,v)=>{thud(t,.30*v);nz(t,'bandpass',1300,.9,.22*v,.05,sfx)},
    estalo:(t,v,{f=1}={})=>{tone(t,'sine',330*f,720*f,.05,.20*v,.10,sfx,.05);nz(t,'bandpass',1900,1,.16*v,.03,sfx);tone(t+.05,'triangle',520*f,410*f,.03,.10*v,.06,sfx)},
    some:(t,v)=>whoosh(t,.42,.07*v,2200,500),
    certo:(t,v,{f=1}={})=>{bell(t,1318.5*f,.06*v);bell(t+.09,1760*f,.06*v)},
    brilho:(t,v,{f:k=1}={})=>[1568,1975.5,2637,3136].forEach((f,i)=>bell(t+i*.05,f*k,.03*v)), // f afina com a música: 1.4983 combina com ré, 1.1225 com lá
    tique:(t,v,{f=1}={})=>{tone(t,'sine',1900*f,1500*f,.012,.16*v,.035,sfx,.15);nz(t,'bandpass',3300*f,2,.20*v,.014,sfx,.1);tone(t,'triangle',420*f,380*f,.01,.10*v,.03,sfx)},
    // --- papel, bar e rua (Seu Zé) ---
    folha:(t,v,{d=.24}={})=>{whoosh(t,d,.20*v,800,5200);nz(t+d*.85,'lowpass',520,.7,.26*v,.06,sfx)},
    risco:(t,v,{d=.28}={})=>{sopro(t,'bandpass',2,[[0,1500],[d,3300]],[[0,.0001],[.025,.42*v],[d*.8,.36*v],[d,.0001]],sfx);const n=Math.round(d*70);for(let i=0;i<n;i++)nz(t+d*i/n,'bandpass',2200+rnd()*2200,3,.13*v*(.5+.5*rnd()),.010,sfx);tone(t+d,'triangle',250,150,.03,.16*v,.05,sfx);nz(t+d,'bandpass',1500,1,.14*v,.02,sfx)}, // lápis no papel, com a batida no fim
    escreve:(t,v,{d=.8}={})=>{for(let x=0,i=0;x<d-.05;i++){const q=.06+rnd()*.075,c=i%2;sopro(t+x,'bandpass',2.2,[[0,c?2700:1700],[q,c?1800:3000]],[[0,.0001],[.012,(.20+.12*rnd())*v],[q*.8,.18*v],[q,.0001]],sfx);x+=q+rnd()*.03}},
    copo:(t,v,{f=1}={})=>[[2350,1,.30],[3890,.5,.18],[6120,.22,.09]].forEach(([h,a,d])=>tone(t,'sine',h*f,h*f,0,.05*v*a,d,sfx,.25)),
    piscada:(t,v)=>{tone(t,'sine',1568,2637,.05,.10*v,.12,sfx,.3);bell(t+.05,2637,.04*v)},
    bengala:(t,v)=>{tone(t,'triangle',520,300,.02,.30*v,.06,sfx,.1);nz(t,'bandpass',1800,1.6,.30*v,.02,sfx);tone(t,'sine',140,80,.04,.20*v,.07,sfx)},
    vapor:(t,v,{d=.8}={})=>sopro(t,'highpass',.7,[[0,2800],[d,5200]],[[0,.0001],[.04,.16*v],[d*.4,.09*v],[d,.0001]],sfx,.1),
    asas:(t,v,{d=1.4}={})=>{const n=Math.round(d*24);for(let i=0;i<n;i++)nz(t+i/24,'bandpass',800+500*Math.sin(i*.5)**2,1.4,.12*v*Math.sin(Math.PI*(i+.5)/n),.016,sfx)},
    quebra:(t,v)=>{nz(t,'lowpass',650,.7,.34*v,.06,sfx);for(let i=0;i<8;i++)nz(t+i*.02+rnd()*.012,'bandpass',900+rnd()*1900,1.3,v*(.34-.035*i),.016+.02*rnd(),sfx)}, // pão partido
    arvore:(t,v,{d=.34}={})=>{for(let i=0;i<6;i++)nz(t+d*.75*(i/6)**1.4+rnd()*.012,'bandpass',600+rnd()*1100,2,.46*v*(.6+.4*rnd()),.03,sfx,.15);sopro(t,'bandpass',.9,[[0,1000],[d,300]],[[0,.0001],[d*.85,.46*v],[d+.05,.0001]],sfx,.1); // estala, cai e bate
      thud(t+d,1.05*v);sub(t+d,.75*v,1.4);nz(t+d,'lowpass',800,.6,.75*v,.30,sfx,.3);sopro(t+d,'highpass',.6,[[0,2400],[1,1700]],[[0,.0001],[.03,.22*v],[.3,.10*v],[1,.0001]],sfx,.2)},
    luz:(t,v,{d=3,f=1}={})=>[146.8,220,293.7,370,440,587.3].forEach((h,i)=>[-4,4].forEach(c=>pad(t,h*f,c,(i?.034:.05)*v,.35+.07*i,d,amb))), // acorde aberto e macio, em ré (tom do samba); f:1.4983 = em lá (tom do atabaque)
    assobio:(t,v,{notas=[]}={})=>{const p=lado(-.15,amb);notas.forEach(([x,f,d,f1])=>silva(t+x,f,f1||f,d,.16*v,p))},
    // --- vela, vento e noite ---
    fosforo:(t,v,{d=.2}={})=>{sopro(t,'bandpass',1.6,[[0,2100],[d,4300]],[[0,.0001],[.015,.34*v],[d*.85,.42*v],[d,.0001]],sfx);const n=Math.round(d*90);for(let i=0;i<n;i++)nz(t+d*i/n,'bandpass',2600+rnd()*2600,3,.15*v*(.5+.5*rnd()),.008,sfx);nz(t+d,'highpass',1800,.5,.30*v,.34,sfx,.2,.01);tone(t+d,'sine',240,90,.1,.18*v,.16,sfx)}, // risca na caixa e pega fogo
    acende:(t,v)=>{nz(t,'lowpass',950,.6,.55*v,.24,sfx,.25,.03);tone(t,'sine',130,58,.16,.42*v,.30,sfx,.15);sopro(t,'highpass',.6,[[0,2200],[.5,3400]],[[0,.0001],[.05,.16*v],[.5,.0001]],sfx,.25);for(let i=0;i<7;i++)nz(t+.08+rnd()*.5,'highpass',3600+rnd()*2400,.8,v*(.06+.09*rnd()),.010+.014*rnd(),sfx,.15)},
    apaga:(t,v)=>{sopro(t,'bandpass',.7,[[0,700],[.07,2400],[.42,5200]],[[0,.0001],[.012,.60*v],[.10,.26*v],[.42,.0001]],sfx,.25);tone(t,'sine',190,55,.14,.36*v,.22,sfx,.15);nz(t+.05,'highpass',5200,.7,.10*v,.5,sfx,.3,.02)},
    balanca:(t,v,{n=4,d=.5}={})=>{for(let i=0;i<n;i++)whoosh(t+d*i/n,.07,.15*v*(1-.1*i),i%2?900:600,i%2?2400:3200)}, // fósforo sacudido
    rajada:(t,v,{d=.7,x=0}={})=>sopro(t,'bandpass',.9,[[0,260],[d*.45,1500],[d,420]],[[0,.0001],[d*.42,.44*v],[d,.0001]],lado(x,sfx),.15),
    borbulha:(t,v,{d=1.2,n=9}={})=>{for(let i=0;i<n;i++){const f=170+rnd()*190;tone(t+d*(i+rnd()*.7)/n,'sine',f,f*(1.7+rnd()*.6),.05,.24*v*(.6+.4*rnd()),.06,sfx,.08)}},
    coracao:(t,v)=>[[0,1],[.17,.72]].forEach(([x,a])=>{tone(t+x,'sine',92,48,.07,.62*v*a,.13,sfx);nz(t+x,'lowpass',240,.8,.42*v*a,.06,sfx)}),
    trovao:(t,v,{d=1.5}={})=>{const V=[[0,.0001],[d*.3,1],[d*.48,.55],[d*.66,.85],[d,.0001]];sopro(t,'lowpass',.9,[[0,80],[d*.35,170],[d*.6,110],[d,70]],V.map(([a,k])=>[a,1.5*v*k]),sfx,.2);sopro(t,'bandpass',1.2,[[0,220],[d*.4,380],[d,200]],V.map(([a,k])=>[a,.30*v*k]),sfx,.25)},
    aviso:(t,v,{b=1568}={})=>[[0,1174.7],[.11,b]].forEach(([x,f])=>{tone(t+x,'sine',f,f,0,.11*v,.16,sfx,.2);tone(t+x,'triangle',f*2,f*2,0,.025*v,.07,sfx)}), // mensagem no celular
    xis:(t,v)=>[0,.10].forEach((x,i)=>{sopro(t+x,'bandpass',1.8,[[0,i?2600:1700],[.09,i?1500:3000]],[[0,.0001],[.012,.42*v],[.07,.34*v],[.09,.0001]],sfx);nz(t+x+.08,'lowpass',700,.7,.30*v,.05,sfx)}),
    // --- arco, flecha e bicho grande (Okê Arô) ---
    arco:(t,v,{d=.8}={})=>{sopro(t,'bandpass',3,[[0,260],[d,520]],[[0,.0001],[d*.3,.20*v],[d*.95,.34*v],[d,.0001]],sfx);const n=Math.round(d*13);for(let i=0;i<n;i++)nz(t+d*i/n+rnd()*.02,'bandpass',500+500*i/n+rnd()*200,4,.22*v*(.4+.6*i/n),.022,sfx)}, // corda que estica e range
    solta:(t,v)=>{tone(t,'triangle',196,176,.05,.42*v,.34,sfx,.15);tone(t,'sine',392,360,.05,.16*v,.20,sfx);nz(t,'bandpass',2300,1,.40*v,.025,sfx);whoosh(t,.22,.30*v,1200,6200)}, // a corda estala e a flecha sai
    zunido:(t,v,{d=.3,x=0}={})=>sopro(t,'bandpass',2.4,[[0,2200],[d*.4,4800],[d,1500]],[[0,.0001],[d*.35,.34*v],[d,.0001]],lado(x,sfx),.1),
    crava:(t,v)=>{nz(t,'bandpass',1300,1,.50*v,.03,sfx);tone(t,'triangle',240,120,.03,.42*v,.09,sfx,.1);for(let i=0;i<7;i++)tone(t+.03+i*.028,'triangle',168,160,.01,.13*v*(1-i/7),.024,sfx)}, // bate na madeira e treme
    asa:(t,v,{d=.42}={})=>{sopro(t,'lowpass',.8,[[0,240],[d*.45,900],[d,200]],[[0,.0001],[d*.4,.80*v],[d,.0001]],sfx,.1);tone(t+d*.35,'sine',88,50,.12,.30*v,.16,sfx)}, // batida de asa pesada
    grito:(t,v)=>{sopro(t,'bandpass',9,[[0,900],[.10,1750],[.42,1300],[.72,700]],[[0,.0001],[.05,1.3*v],[.40,.9*v],[.72,.0001]],sfx,.35);tone(t+.02,'sawtooth',760,430,.55,.035*v,.55,sfx,.35)},
    // --- carta e carimbo (Laroiê) ---
    carimbo:(t,v)=>{thud(t,.60*v);nz(t,'bandpass',1500,.9,.40*v,.045,sfx);nz(t+.10,'highpass',3000,.7,.08*v,.06,sfx)},
    selo:(t,v)=>{for(let i=0;i<5;i++)nz(t+i*.014,'bandpass',1500+rnd()*2400,2,v*(.36-.05*i),.014,sfx);tone(t,'triangle',300,170,.03,.20*v,.06,sfx)}, // lacre que quebra
    caixa:(t,v)=>{nz(t,'lowpass',900,.8,.42*v,.05,sfx);metal(t+.02,.40*v,.55,1.2);tone(t,'triangle',210,130,.03,.28*v,.09,sfx)}, // tampa da caixa de correio
    // --- Natal ---
    veneziana:(t,v)=>{sopro(t,'bandpass',5,[[0,420],[.22,760]],[[0,.0001],[.08,.22*v],[.22,.0001]],sfx,.1);nz(t+.24,'lowpass',900,.7,.55*v,.05,sfx,.1);tone(t+.24,'triangle',190,110,.03,.36*v,.09,sfx);nz(t+.31,'lowpass',700,.7,.26*v,.04,sfx)}, // abre e bate na parede
    // --- cordel e estrada (Seu Zé) ---
    prensa:(t,v)=>{nz(t,'lowpass',700,.7,.55*v,.07,sfx);tone(t,'sine',120,60,.06,.42*v,.14,sfx);sopro(t+.05,'bandpass',1.4,[[0,900],[.16,2100]],[[0,.0001],[.03,.16*v],[.16,.0001]],sfx)}, // matriz de madeira batendo no papel
    maraca:(t,v,{n=4,d=.6}={})=>{for(let i=0;i<n;i++){const x=t+d*i/n;nz(x,'highpass',4200,.7,.24*v,.07,sfx,.1,.02);nz(x+.03,'bandpass',6200,1,.12*v,.05,sfx)}},
    // --- rua, palco e rosa (curtos de 26/12) ---
    reco:(t,v,{d=.30,n=15,s=1}={})=>{for(let i=0;i<n;i++){const u=(i+.5)/n,f=1450+950*(s>0?u:1-u);nz(t+d*u,'bandpass',f,3,.62*v*(.55+.45*Math.sin(Math.PI*u)),.012,sfx,.08);tone(t+d*u,'triangle',f*.40,f*.34,.008,.16*v,.018,sfx)}}, // vareta raspando os dentes da madeira
    rasga:(t,v,{d=.38}={})=>{sopro(t,'bandpass',.8,[[0,1100],[d*.5,3200],[d,1700]],[[0,.0001],[.02,.34*v],[d*.8,.44*v],[d,.0001]],sfx,.05);const n=Math.round(d*105);for(let i=0;i<n;i++)nz(t+d*i/n+rnd()*.004,'bandpass',1300+rnd()*3600,2.4,.24*v*(.3+.7*rnd()),.007,sfx)}, // papel rasgado
    chifres:(t,v)=>{[[640,.9],[1010,.5],[1530,.28]].forEach(([f,a])=>tone(t,'triangle',f,f*.96,.02,.40*v*a,.13,sfx,.25));nz(t,'bandpass',2300,1.6,.60*v,.022,sfx,.2);thud(t,.22*v)}, // um chifre bate no outro
    raio:(t,v)=>{nz(t,'highpass',2200,.6,.95*v,.10,sfx,.35);for(let i=0;i<9;i++)nz(t+.03+i*.022+rnd()*.012,'bandpass',1200+rnd()*4200,1.2,v*(.62-.055*i),.03,sfx,.3);crash(t,.13*v,1.4);sub(t+.03,.85*v,1.8);sopro(t+.05,'lowpass',.8,[[0,240],[.5,120],[1.6,70]],[[0,.0001],[.04,1.25*v],[.6,.62*v],[1.6,.0001]],sfx,.3)},
    galope:(t,v,{d=1.2}={})=>{for(let a=0;a<d-.05;a+=.36)[0,.09,.18].forEach((x,i)=>{nz(t+a+x,'lowpass',320,.8,(.70-.10*i)*v,.06,sfx,.05);tone(t+a+x,'sine',92,50,.05,.46*v,.08,sfx)})},
    petala:(t,v,{f=1}={})=>{nz(t,'bandpass',2600*f,1.2,.30*v,.02,sfx,.1);tone(t+.012,'sine',880*f,1180*f,.03,.13*v,.07,sfx,.2)}, // pétala que solta do miolo
    engrena:(t,v,{d=.7}={})=>{const n=Math.round(d*14);for(let i=0;i<n;i++){nz(t+d*i/n,'bandpass',900+(i%2)*500,2.6,.30*v,.014,sfx);tone(t+d*i/n,'triangle',210,170,.01,.10*v,.02,sfx)}sopro(t,'lowpass',.8,[[0,150],[d*.5,300],[d,140]],[[0,.0001],[d*.4,.30*v],[d,.0001]],sfx)}, // palco de madeira girando
    onda:(t,v,{d=1.1}={})=>sopro(t,'bandpass',.6,[[0,420],[d*.45,1500],[d,480]],[[0,.0001],[d*.42,.34*v],[d,.0001]],amb,.2),
    // --- ambiente (baixa quando a voz fala) ---
    vento:(t,v,{d=2,x=0}={})=>{const n=Math.max(2,Math.round(d/.55)),F=[],V=[[0,.0001]];for(let i=0;i<=n;i++)F.push([d*i/n,340+430*rnd()]);for(let i=1;i<n;i++)V.push([d*i/n,.5+.5*rnd()]);V.push([d,.0001]);const p=lado(x,amb);sopro(t,'bandpass',.8,F,V.map(([a,k])=>[a,.50*v*k]),p,.15);sopro(t,'bandpass',14,F.map(([a,f])=>[a,f*1.9]),V.map(([a,k])=>[a,.42*v*k]),p,.3)}, // sopro e assobio na fresta
    helice:(t,v,{d=1}={})=>{sopro(t,'lowpass',.7,[[0,560],[d,600]],[[0,.0001],[.1,.34*v],[d-.1,.34*v],[d,.0001]],amb);const n=Math.round(d*15);for(let i=0;i<n;i++)nz(t+i/15,'bandpass',430,1,.24*v,.035,amb);[98,196].forEach(f=>pad(t,f,0,.05*v,.1,d,amb))}, // ventilador
    grilo:(t,v,{d=3,x=-.5}={})=>{const p=lado(x,amb);for(let a=.05;a<d-.2;a+=.60+rnd()*.12)for(let i=0;i<4;i++)tone(t+a+i*.046,'sine',4300,4300,0,.030*v,.028,p,.15)},
    crepita:(t,v,{d=2}={})=>{const n=Math.round(d*11);for(let i=0;i<n;i++)nz(t+rnd()*d,'bandpass',1800+rnd()*3600,1.6,v*(.04+.14*rnd()**3),.006+.012*rnd(),amb)},
    fogo:(t,v,{x=540}={})=>{const p=lado((x-540)/620,amb);tone(t-.42,'sine',500,1700,.38,.03*v,.42,p);tone(t,'sine',130,42,.25,.55*v,.5,p,.3);nz(t,'lowpass',1100,.6,.60*v,.35,p,.4);nz(t,'highpass',2500,.5,.10*v,.5,p,.4,.02);for(let i=0;i<16;i++)nz(t+.22+rnd()*.85,'highpass',3500+rnd()*2500,.8,v*(.05+.10*rnd()),.012+rnd()*.02,p,.15)},
    palmas:(t,v,{d=3}={})=>{const n=Math.round(d*26);for(let i=0;i<n;i++){const u=i/n;nz(t+d*u+rnd()*.05,'bandpass',900+rnd()*1000,1.2,v*(.07+.09*rnd())*Math.min(1,u*8)*(1-u)**.6,.045+.03*rnd(),lado(rnd()*1.6-.8,amb),.25)}},
    passaro:(t,v,{x=.4}={})=>{const p=lado(x,amb);[0,.13,.26,.47].forEach((d,i)=>tone(t+d,'sine',i%2?3900:3400,i%2?3100:4500,.07,.05*v,.085,p,.3))}
  };
  return S};
