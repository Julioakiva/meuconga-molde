/* ============ cenas do visual "papel" (cada uma recebe a cena s, com os tempos já resolvidos) ============ */
(()=>{const {C,CENA,k:K}=PAPEL;const {fala,on,P,som,rnd,semente,fundo,brilho,papel,foto,letras,tira,cabe,larg,reg,L,F,N,fita,ret,bola,mao,vestido,CAMISETA,estrelas,balao,celular,lua,atabaque,vela,casa}=K;
const PIJAMA={dorme:[[[281,73],[300,52],[320,41],[335,39],[352,43],[375,62],[395,85],[406,98],[402,108],[385,107],[372,112],[356,120],[352,130],[343,145],[345,158],[340,168],[320,168],[300,166],[290,165],[300,152],[306,136],[300,120],[290,100]]],
 celular:[[[280,55],[296,40],[318,34],[340,40],[365,58],[385,78],[398,88],[395,100],[380,96],[372,102],[360,104],[352,112],[345,118],[343,135],[352,160],[340,172],[300,186],[275,188],[255,176],[238,160],[245,150],[262,160],[278,170],[296,152],[300,128],[288,98],[276,72]],
  [[395,100],[398,88],[408,84],[430,92],[444,92],[455,84],[480,74],[510,68],[540,68],[560,72],[590,88],[620,112],[640,124],[660,130],[668,138],[700,146],[745,160],[740,182],[725,220],[722,240],[715,255],[700,268],[690,285],[670,300],[650,315],[627,340],[610,325],[590,305],[570,285],[560,278],[520,262],[480,248],[440,238],[405,228],[338,226],[336,212],[372,206],[408,196],[410,175],[406,140]]]};
const roupa=n=>({cor:C.most,polis:PIJAMA[n],bolas:C.branco});

/* 1. chega em casa: a porta abre e ela aparece na luz */
CENA.porta=s=>{const T=s.t0,q=K.q,ab=E.io(P(T+.25,.55)),an=P(T+.5,1.1);fundo(C.azul);estrelas(1,9,60,60,1020,210);estrelas(2,5,700,600,1020,760);lua(858,420,128);
  papel(ret(400,840,460,980),C.most);papel([[-20,1812],[1100,1802],[1100,1940],[-20,1940]],C.tinta);if(ab>0)papel([[400,1814],[860,1808],[860+90*ab,1960],[400-90*ab,1960]],'#a97a26',{s:0});
  if(ab>.12)foto('chega',{k:1.04,cel:9},{x:628,y:lerp(1812,1850,an)-(an<1?Math.abs(Math.sin(q*8.5))*16:0),a:an<1?Math.sin(q*8.5)*.022:0,e:lerp(.84,1,E.sine(an))});
  const xf=860-460*Math.cos(ab*1.885);som(T+.25,'porta');papel([[860,840],[xf,840+60*ab*ab],[xf,1820+60*ab],[860,1820]],C.verm);papel(bola(13,12),C.creme,{x:lerp(860,xf,.80),y:1350+25*ab,s:.3});
  L('VOLTOU',64,480,600,290,C.creme,T);L('DA GIRA?',64,735,600,260,C.most,fala(s,'gira'));F('NÃO FAÇA ISSO',400,1430,88,C.verm,C.branco,-.035,fala(s,'nao'));F('ANTES DE DORMIR',560,1580,88,C.branco,C.tinta,.02,fala(s,'antes'))};

/* 2. quatro erros que derrubam */
CENA.quatro=s=>{fundo(C.creme);const cai=fala(s,'buscar')+.38,p=E.out(P(cai,.3));N('4',C.verm,330,1170,1060,s.t0+.17);L('ERROS',1010,800,404,280,C.tinta,fala(s,'erros'),{al:'right'});L('DERRUBAM O QUE',64,1345,952,150,C.tinta,fala(s,'derrubam'));som(cai,'tapa',1.2);
  g.save();g.translate(64,1530);g.rotate(.045*p);g.translate(-64,-1530+10*p);L('VOCÊ FOI BUSCAR',64,1530,952,150,C.azul,fala(s,'voce'));g.restore();F('o último quase todo mundo comete',540,1672,58,C.verm,C.branco,-.02,fala(s,'ultimo'))};

/* 3. erro 1: deitar com a roupa da gira */
CENA.cama=s=>{const T=s.t0,x=fala(s,'gira')+.34;fundo(C.verm);som(T+.12,'folha');foto('dorme',{k:1.13,cel:10},{x:540-(1-E.out(P(T+.12,.36)))*1150,y:1520});N('1',C.creme,205,920,760,fala(s,'um'));
  L('DEITAR',1010,460,600,200,C.creme,fala(s,'deitar'),{al:'right'});L('COM A ROUPA',1010,640,600,170,C.creme,fala(s,'com'),{al:'right'});L('DA GIRA',1010,850,600,200,C.most,fala(s,'gira'),{al:'right'});fita(560,1300,310,.78,C.tinta,x);fita(560,1300,310,-.78,C.tinta,x+.17)};

/* 4. a roupa sai do corpo e lava separada */
CENA.varal=s=>{const T=s.t0,q=K.q,b=Math.exp(-(q-T)*.5),v=.13*Math.sin((q-T)*4.2)*b+.018*Math.sin(q*1.7),sai=fala(s,'separada');fundo(C.ceu);papel(bola(120),C.most,{x:900,y:250,j:3});
  if(!K.gravando()){g.strokeStyle=C.tinta;g.lineWidth=9;g.beginPath();g.moveTo(-60,372);g.quadraticCurveTo(520,470,1140,330);g.stroke()}
  som(sai,'folha');const f=E.io(P(sai,.42));papel(CAMISETA,C.tinta,{x:838+f*470,y:418,e:.80,a:-v*1.2-.06*f});papel(ret(-12,-40,24,88),C.verm,{x:800+f*470,y:404,s:.5});papel(ret(-12,-40,24,88),C.verm,{x:878+f*470,y:398,s:.5});
  vestido(385,432,v,.90);[[290,424],[482,430]].forEach(([x,y])=>papel(ret(-13,-44,26,96),C.most,{x,y,a:v*.5,s:.6}));
  L('LAVA',64,1475,300,190,C.creme,fala(s,'lavar'));L('SEPARADA',400,1475,616,190,C.most,sai)};

/* 5. erro 2: mão na cabeça */
CENA.mao=s=>{const T=s.t0,q=K.q,dx=fala(s,'deixar'),cb=fala(s,'cabeca'),co=fala(s,'coroa'),nem=fala(s,'nem');fundo(C.most);const c=E.pop(P(co,.3));som(co,'pop',1.2);
  if(on(co))for(let i=0;i<16;i++){const a=i/16*TAU+q*.25;papel([[-24,-212],[0,-212-84*c],[24,-212]],i%2?C.branco:C.verm,{x:716,y:1214,a,s:.5,n:i})}
  som(T+.1,'folha');foto('chega',{k:2.75,corte:.40,cel:12},{x:716,y:1990+(1-E.pop(P(T+.1,.4)))*820,a:on(cb)&&q<cb+.5?Math.sin(q*30)*.006:0});N('2',C.verm,235,930,780,fala(s,'dois'));
  const d=E.io(P(dx,Math.max(.5,cb-dx))),foge=E.in(P(nem,.32));som(nem,'folha',1.2);mao(800+foge*120,lerp(-420,706,d)-foge*1500,.22+Math.sin(q*5)*.018,1.12);
  L('NEM',56,1210,300,180,C.tinta,nem);L('CAFUNÉ',56,1385,346,150,C.tinta,fala(s,'cafune'))};

/* 6. erro 3: o recado se espalha e murcha */
CENA.recado=s=>{const T=s.t0,q=K.q,a=fala(s,'sair'),b=fala(s,'falou')+.15,m=fala(s,'perde');fundo(C.creme);som(T+.1,'folha');foto('homem',{k:2.12,corte:.50,cel:11},{x:850+(1-E.out(P(T+.2,.35)))*760,y:1990});
  foto('cochicha',{k:2.25,corte:.47,cel:11},{x:270-(1-E.out(P(T+.1,.35)))*760,y:1990,a:q>a&&q<m?Math.sin(q*13)*.010:0});N('3',C.verm,225,890,740,fala(s,'tres'));
  [[676,974,456,146,'O GUIA FALOU…',C.tinta,C.branco,62,-.03],[872,806,330,126,'JURA?',C.most,C.tinta,62,.05],[660,648,420,136,'ME CONTA!',C.azul,C.branco,60,-.03],[842,490,390,130,'VOU POSTAR',C.verm,C.branco,58,.05],[742,320,540,146,'JÁ TÁ NO GRUPO',C.tinta,C.branco,66,-.02]].forEach(([x,y,w,h,t,cp,ct,z,r],i)=>{const t0=lerp(a,b,i/4),f=E.in(P(m+i*.05,.55));som(t0,'pop');if(!on(t0)||f>=1)return;const e=E.pop(P(t0,.28))*(1-.6*f),Y=y+f*620,R=r+f*(i%2?.5:-.5);
    papel([[-20,h*.36],[-64,h*.92],[36,h*.40]],cp,{x,y:Y,a:R,e,s:.5,n:i});papel(balao(w,h),cp,{x,y:Y,a:R,e,n:i});if(K.gravando())return;g.save();g.translate(x,Y);g.rotate(R);g.scale(e,e);g.font=`400 ${z}px Anton`;g.fillStyle=ct;g.textAlign='center';g.textBaseline='middle';g.fillText(t,0,4);if(e>=.98&&!f)reg('balao:'+t,-w/2,-h/2,w,h);g.restore()});som(m,'murcha')};

/* 7. erro 4: o celular empilha peso em cima dela */
CENA.celular=s=>{const T=s.t0,q=K.q,ps=fala(s,'peso'),pilha=[['MAIS UM VÍDEO',560,1138,-.04,C.creme,C.tinta,92,fala(s,'rolando')],['“VIU ISSO?”',640,988,.035,C.luz,C.tinta,92,fala(s,'celular')+.1],['BRIGA',548,808,-.05,C.verm,C.branco,130,fala(s,'briga')],['NOTÍCIA RUIM',600,616,.03,C.branco,C.tinta,118,fala(s,'noticia')],['FOFOCA',556,424,-.04,C.most,C.tinta,120,fala(s,'fofoca')]];
  let am=.075*E.out(P(ps,.2));pilha.forEach(z=>{const l=z[7]+.17;am+=.045*bump(q,l-.02,l+.05,l+.28)});const Y=am*430;
  fundo(C.tinta);if(!K.gravando())brilho(330,1400,900,`rgba(140,190,246,${(.70+.16*hash(Math.floor(q*4))).toFixed(2)})`);som(T+.1,'folha');
  foto('celular',{k:1.16,cel:9.5,tinta:[14,26,44],papelCor:'#bcd8f6',veste:roupa('celular')},{x:548,y:1500+(1-E.out(P(T+.1,.36)))*760,ey:1-am});N('4','#66524a',215,840,780,fala(s,'quarto'));
  pilha.forEach(([t,x,y,a,cp,ct,z,t0])=>{som(t0+.17,'tapa',1.25);if(on(t0))tira(t,x,y-90+Y-(1-E.in(P(t0,.17)))*1000,z,cp,ct,a+(1-P(t0,.17))*.2,{conta:false})});som(ps,'num',.9)};

/* 8. larga a tela, agradece, dorme */
CENA.vela=s=>{const T=s.t0,q=K.q,la=fala(s,'larga')+.12,ag=fala(s,'agradece'),f=E.in(P(la,.55)),cv=E.out(P(ag+.05,.4)),lz=E.out(P(ag+.45,.5));fundo(C.noite);if(lz>0)brilho(906,1170,760+30*hash(Math.floor(q*6)),`rgba(240,176,70,${(.62*lz).toFixed(2)})`);
  if(f<1){if(!K.gravando())brilho(540,1230,620,`rgba(150,196,246,${(.5*(1-f)).toFixed(2)})`);celular(540+60*f,1230+f*1300,-.08+f*1.5,1,f<.2?1:0)}som(la,'cai');
  som(ag,'folha');if(on(ag))foto('mulher',{k:3.9,janela:[62,158,232,352],cel:12,papelCor:'#f6e3b4',borda:22},{x:424-(1-E.out(P(ag,.36)))*980,y:1690,a:-.05});
  if(on(ag+.05))vela(906,1282+(1-cv)*620,1.28,on(ag+.45)?E.pop(P(ag+.45,.3)):0);som(ag+.45,'chama');papel([[-20,1700],[1100,1676],[1100,1980],[-20,1980]],C.tinta);
  L('LARGA A TELA.',64,420,820,170,C.creme,fala(s,'larga'));L('AGRADECE.',64,602,512,170,C.most,ag);L('DORME.',64,784,370,170,C.creme,fala(s,'dorme'))};

/* 9. cada casa tem o seu fundamento */
CENA.casas=s=>{const T=s.t0;fundo(C.creme);papel(bola(112),C.verm,{x:914,y:975-50*E.out(P(T,1.6)),j:3});papel([[-20,1290],[260,1210],[560,1270],[820,1190],[1100,1260],[1100,1980],[-20,1980]],C.most);
  [[230,1270,.92,C.branco,C.azul],[560,1300,1.12,C.verm,C.tinta],[890,1260,.86,C.azul,C.verm],[360,1540,1.0,C.tinta,C.most],[760,1560,1.12,C.branco,C.verm]].forEach(([x,y,e,cp,ct],i)=>{const t0=T+.2+i*.19;som(t0,'pop',.9);if(on(t0))casa(x,y,e*E.pop(P(t0,.3)),cp,ct,i)});
  L('CADA CASA',64,440,800,240,C.tinta,fala(s,'cada'));L('TEM O SEU',64,610,560,170,C.tinta,fala(s,'tem'));L('FUNDAMENTO.',64,800,700,200,C.verm,fala(s,'fundamento'));F('na dúvida, pergunta pro seu dirigente',540,1680,58,C.tinta,C.branco,-.012,fala(s,'na'))};

/* 10. o atabaque toca e para exatamente na palavra "para" */
CENA.atabaque=s=>{const T=s.t0,q=K.q,pa=fala(s,'para');fundo(C.most);const bt=[];for(let i=0,t=T+.5;t<pa-.08;t+=.25,i++)if('x.xx.xx.'[i%8]==='x')bt.push([t,bt.length%2]);bt.forEach(([t,m])=>som(t,'toque',m?.75:1));
  const g0=bt.reduce((a,[t])=>Math.max(a,bump(q,t-.02,t+.04,t+.17)),0),sai=E.io(P(pa+.05,.4));som(T+.08,'num',.7);atabaque(812,930-(1-E.out(P(T+.05,.3)))*1300,1.14,.07,1-.022*g0);
  if(on(T+.3)){const en=E.out(P(T+.3,.25));[0,1].forEach(m=>{const h=bt.filter(b=>b[1]===m).reduce((a,[t])=>Math.max(a,bump(q,t-.09,t,t+.16)),0);mao(lerp(1500,[770,900][m],en)+sai*760,[800,836][m]+h*88-sai*60,[1.18,1.32][m]-.10*h,.52,m?C.tinta:'#3a2a24')})}
  L('A GIRA',64,450,620,260,C.tinta,fala(s,'gira'));L('NÃO ACABA',64,700,860,220,C.verm,fala(s,'nao'));L('QUANDO',64,1060,480,190,C.tinta,fala(s,'quando'));L('O ATABAQUE',64,1232,480,150,C.tinta,fala(s,'atabaque'));L('PARA.',64,1440,480,220,C.tinta,pa)};

/* 11. deita em paz */
CENA.paz=s=>{const T=s.t0,q=K.q;fundo(C.noite);estrelas(3,26,40,60,1040,200);estrelas(4,12,60,900,1020,1080);lua(620,1140+(1-E.out(P(T,1.8)))*560,270);papel([[-20,1600],[1100,1580],[1100,1980],[-20,1980]],C.azul);
  som(T+.1,'folha',.7);foto('dorme',{k:1.14,cel:9.5,veste:roupa('dorme')},{x:540+(1-E.out(P(T+.1,.45)))*1150,y:1650,ey:1+.012*Math.sin(q*2.1)});
  if(!K.gravando())[0,1,2].forEach(i=>{const t0=fala(s,'paz')+.25+i*.45,u=P(t0,2.6);if(u>0&&u<1){g.globalAlpha=1-u*u;letras('z',330+i*26+Math.sin(q*2+i)*12,1210-u*230,64+i*18,C.creme,{s:.5,conta:false});g.globalAlpha=1}});
  L('ELA ACABA',64,420,760,210,C.creme,fala(s,'ela'));L('QUANDO VOCÊ',64,610,760,190,C.creme,fala(s,'quando'));L('DEITA EM PAZ.',64,824,900,250,C.most,fala(s,'deita'))};

/* 12. comenta axé */
CENA.axe=s=>{const T=s.t0,q=K.q,ax=fala(s,'axe');fundo(C.verm);if(on(ax)&&!K.gravando()){semente(4242);for(let i=0;i<46;i++){const x=rnd()*W,v=260+rnd()*260,y0=-80-rnd()*900,r=rnd()*6,w=10+rnd()*16,cor=[C.creme,C.most,C.azul,C.tinta][i%4],y=y0+(q-ax)*v+500*E.out(P(ax,.5)),gd=[x+Math.sin(q*2+r)*26,y,r+(q-ax)*(2+r*.3)];const guarda=[...gd];if(y>-40&&y<1660)papel(ret(-w/2,-w*.7,w,w*1.4),cor,{x:guarda[0],y:guarda[1],a:guarda[2],s:.25,j:.5,n:i});semente(4242+i*17+3)}}
  som(T+.1,'folha');const s1=(1-E.pop(P(T+.1,.4)))*1000,s2=(1-E.pop(P(T+.22,.4)))*1000,pl=on(ax)?Math.abs(Math.sin((q-ax)*6.283))*10*Math.exp(-(q-ax)*.35):0;foto('homem',{k:1.0,cel:9},{x:760,y:1830+s2-pl});foto('chega',{k:1.0,cel:9},{x:330,y:1838+s1-pl});papel([[-20,1640],[1100,1612],[1100,1980],[-20,1980]],C.tinta);
  const co=fala(s,'comenta'),vai=E.in(P(co-.25,.2));if(vai<1){g.save();g.translate(0,-vai*1100);L('FOI NA GIRA',540,440,860,230,C.creme,fala(s,'foi'),{al:'center'});L('ESSA SEMANA?',540,650,860,200,C.most,fala(s,'essa'),{al:'center'});g.restore()}else{som(fala(s,'foi'),'letra');som(fala(s,'essa'),'letra')}som(co-.25,'folha');
  L('COMENTA',540,430,760,210,C.creme,co,{al:'center'});som(ax,'num',1.2);if(on(ax))letras('AXÉ',540,850,cabe('AXÉ',640,360)*(1+.03*Math.exp(-(q-ax)*2)*Math.sin((q-ax)*18)),C.most,{al:'center',p:P(ax,.28),forca:1.9});F('segue o @meuconga',540,1560,76,C.branco,C.tinta,-.02,s.voFim+.4)};
})();
