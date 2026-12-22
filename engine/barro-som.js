/* ============ sons do visual "barro": cada movimento tem o seu som. Tudo sintetizado: sem arquivo e sem direito autoral. ============
   O pacote de cenas diz o que toca:
     sons(P)  -> [[segundo,'tipo',volume,opções],…]   P = lista de cenas com t0 e t1;  opção calado:1 = só toca se ninguém estiver falando
     trilha   -> [[segundo,'pulso|toque|nada|conta|rufo|festa'],…]   como o atabaque toca em cada trecho; um 3º número faz a música subir até esse volume no fim do trecho */
const SOM_BARRO=({ac,sfx,amb,tone,nz,whoosh,bell,thud,sub,crash,send,noise,rnd,adia})=>{
  const ponto=(par,L,t,exp)=>L.forEach(([x,v],i)=>i?par[exp?'exponentialRampToValueAtTime':'linearRampToValueAtTime'](v,t+x):par.setValueAtTime(v,t+x));
  // ruído contínuo com filtro que anda: arrastar, respirar, tremer
  const sopro=adia((t,tipo,q,freq,vol,dest,rv=0)=>{const s=ac.createBufferSource();s.buffer=noise;s.loop=true;const fl=ac.createBiquadFilter();fl.type=tipo;fl.Q.value=q;ponto(fl.frequency,freq,t,true);const gn=ac.createGain();ponto(gn.gain,vol,t,false);s.connect(fl);fl.connect(gn);gn.connect(dest);send(gn,rv);s.start(t,rnd()*1.2);s.stop(t+vol[vol.length-1][0]+.03)});
  const lado=(x,dest)=>{const p=ac.createStereoPanner();p.pan.value=clamp(x,-1,1);p.connect(dest);return p};
  const metal=(t,v,f=1,dc=1,dest=sfx)=>{[[2090,1,.10],[3370,.7,.08],[4730,.42,.055],[6910,.22,.035]].forEach(([h,a,d])=>tone(t,'sine',h*f,h*f,0,.16*v*a,d*dc,dest,.12));nz(t,'bandpass',5200*f,1.2,.20*v,.014,dest)};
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
    certo:(t,v)=>{bell(t,1318.5,.06*v);bell(t+.09,1760,.06*v)},
    brilho:(t,v)=>[1568,1975.5,2637,3136].forEach((f,i)=>bell(t+i*.05,f,.03*v)),
    tique:(t,v,{f=1}={})=>{tone(t,'sine',1900*f,1500*f,.012,.16*v,.035,sfx,.15);nz(t,'bandpass',3300*f,2,.20*v,.014,sfx,.1);tone(t,'triangle',420*f,380*f,.01,.10*v,.03,sfx)},
    // --- ambiente (baixa quando a voz fala) ---
    crepita:(t,v,{d=2}={})=>{const n=Math.round(d*11);for(let i=0;i<n;i++)nz(t+rnd()*d,'bandpass',1800+rnd()*3600,1.6,v*(.04+.14*rnd()**3),.006+.012*rnd(),amb)},
    fogo:(t,v,{x=540}={})=>{const p=lado((x-540)/620,amb);tone(t-.42,'sine',500,1700,.38,.03*v,.42,p);tone(t,'sine',130,42,.25,.55*v,.5,p,.3);nz(t,'lowpass',1100,.6,.60*v,.35,p,.4);nz(t,'highpass',2500,.5,.10*v,.5,p,.4,.02);for(let i=0;i<16;i++)nz(t+.22+rnd()*.85,'highpass',3500+rnd()*2500,.8,v*(.05+.10*rnd()),.012+rnd()*.02,p,.15)},
    palmas:(t,v,{d=3}={})=>{const n=Math.round(d*26);for(let i=0;i<n;i++){const u=i/n;nz(t+d*u+rnd()*.05,'bandpass',900+rnd()*1000,1.2,v*(.07+.09*rnd())*Math.min(1,u*8)*(1-u)**.6,.045+.03*rnd(),lado(rnd()*1.6-.8,amb),.25)}},
    passaro:(t,v,{x=.4}={})=>{const p=lado(x,amb);[0,.13,.26,.47].forEach((d,i)=>tone(t+d,'sine',i%2?3900:3400,i%2?3100:4500,.07,.05*v,.085,p,.3))}
  };
  return S};
