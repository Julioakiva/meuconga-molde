# "Quando Tranca Rua chega no terreiro": o ponto inteiro (as duas voltas e o final), em quadrinho, dentro da gira
import sys
from encruza_tr import *
from tempo_tr import FPS,N,D,CORT,CENAS,LEG,GRITO,BO,INI
from entrega import arroba
_a=np.array(arroba(AQ)).astype('float32')[:260];AR=(_a[...,:3]*_a[...,3:]/255,1-_a[...,3:]/255) # @ do canal
SALA=Sala();VERM=(1.06,.74,.60);QUENTE=(1.06,.90,.74);NOITE=(.74,.80,1.06);OURO=(255,196,104);BRASA=(255,92,52)
def bate(t):k,q,f=TT.batida(t);return math.exp(-q/.09) # 1 na batida, vai a 0
def feixes(tl,t,cx,cy,cor,f,n=13,vel=.12): # raios largos girando atrás de quem chegou
    Y,X=np.mgrid[0:ALT//6,0:LARG//6].astype('float32')*6+3;a=np.arctan2(Y-cy,X-cx)+t*vel;d=np.hypot(X-cx,Y-cy);g=np.clip(np.sin(a*n)*1.5+.15,0,1)*np.clip(d/260,0,1)*np.exp(-(d/1150)**2)*f;tl+=cv2.resize(g,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*np.array(cor,'float32')
def fagulhas(tl,t,cx,cy,f,seed=5,n=54,larg=560): # brasas que sobem
    r=np.random.default_rng(seed);u0=r.random(n);xs=r.random(n);vs=.35+.75*r.random(n);ts=2+5.5*r.random(n)**2
    for a,x,vv,s in zip(u0,xs,vs,ts):
        u=(a+t*vv*.55)%1;px=cx+(x-.5)*2*larg*(.5+.6*u)+26*math.sin(t*4+a*30);py=cy-u*1500;k=math.sin(math.pi*u)**.7*f
        if k>.08 and 0<=px<LARG and 0<=py<ALT:cv2.circle(tl,(int(px*8),int(py*8)),int(s*(.6+.6*k)*8),(255,int(150+90*(1-u)),int(60+80*(1-u))),-1,cv2.LINE_AA,3)
def nevoa_chao(tl,t,base,f,cor=(255,206,170)):fumaca(tl,t,540,base,900,560,f,cor)
def _poder(tl,t,q,forca=1,cy=820): # fundo de quem chegou: cortina clara, raios dourados e brasas
    feixes(tl,t,540,cy,(255,176,84),.36*forca);clareia(tl,540,cy,640,(255,170,90),.34*forca)
TA='QUANDO TRANCA RUA\nCHEGA NO TERREIRO…';PLA=placa(TA,100);PLF=placa('TEM FÉ EM TRANCA RUA?\nCOMENTA LAROYÊ!',88)
GR={s:grito(s,tam) for s,tam in(('LAROYÊ!',250),('É MOJUBÁ!',214),('HÁ!',210))}
# ---------- a dança ----------
SEQ=[(b,'K' if k%2 else 'ED'[(k//2)%2]) for k,b in enumerate(TT.BAT)] # passo, bengala, passo para o outro lado, bengala: um por batida
GOL=[b for b,k in SEQ if k=='K'];ultimo=lambda t:max((b for b in GOL if b<=t+.017),default=-9) # hora em que a bengala bateu
def onda(tl,x,y,e,k=1,cor=(255,214,150)): # onda no chão quando a bengala bate
    if not 0<=e<.5:return
    r=(40+430*sai(e/.5))*k;al=(1-e/.5);im=np.zeros((ALT//2,LARG//2),'uint8');cv2.ellipse(im,(int(x/2),int(y/2)),(int(r/2),int(r*.25/2)),0,0,360,255,max(2,int(9*al*k)),cv2.LINE_AA);tl+=cv2.resize(im,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None].astype('float32')/255*np.array(cor,'float32')*al*.9
def veste(tl,x,halo=OURO,f=.36,fio=.8,quente=(255,110,70)): # brilho em volta e fio de luz na beirada
    tl+=brilho_volta(x,54)[...,None]*np.array(halo,'float32')*f;borda(x,-6,3,(255,206,130),fio);borda(x,6,3,quente,fio*.85);poe(tl,x)
def exu_danca(tl,t,alt,pos,f=.36,seq=None,luz=(1,1,1),po=True): # ele dançando, com a sombra dos pés e a onda da bengala
    x,P,h,z=danca(t,seq or SEQ,alt,pos);c=complex(*pos);e=alt/1060
    for n in('peE','peD'):p=c+P[IX[n]]*z;pes(tl,p.real,pos[1]+4*e,92*e,20*e,.62*max(.25,1-(pos[1]-p.imag)/(90*e)))
    if h is not None:
        p=c+P[IX['begP']]*z;onda(tl,p.real,p.imag,h,e)
        if po and h<.6:fumaca(tl,t,p.real,p.imag+34*e,(120+200*sai(h/.4))*e,130*e,.50*(1-h/.6),(255,214,170))
    x[...,:3]*=np.array(luz,'float32');veste(tl,x,f=f);return x
def _palco(tl,t,T): # a mesma imagem abre e fecha o vídeo: o fim emenda no começo
    k=math.exp(-max(0,t-ultimo(t))/.11);s=tranco(t,ultimo(t),9,10,.12);z=1.63+.014*T;SALA.fundo(tl,t,z,(378,690),(540+s[0],960+s[1]),True,.84,(1.07,.84,.66),1.4);feixes(tl,T,540,900,(255,176,84),.26);clareia(tl,540,900,600,(255,170,90),.26+.10*k);fagulhas(tl,T,540,1750,.9);f=z/1.63
    _roda(tl,t,0,(.80,.70,.60),[(k_,540+(x-540)*f+s[0],960+(y-960)*f+s[1],zz*f) for k_,x,y,zz in((1,236,1392,.90),(2,846,1392,.90),(0,74,1494,1.0),(3,1008,1494,1.0))],.7);exu_danca(tl,t,1072*f,(540+s[0],960+(1556-960)*f+s[1]),.42);riscos(tl,t,(540,980),(600,900),84,.020,(255,214,130),.05+.34*k);tl*=VIN**.7;flash(tl,.16*k)
def c_abre(tl,t,q,u,i):_palco(tl,t,t)
def c_final(tl,t,q,u,i):_palco(tl,t,t-D)
# ---------- o cambono leva o charuto ----------
PRES=os.environ.get('PRESENTE','charuto') # o que o cambono leva: charuto (apagado) ou vela
def presente(tl,p,z,g=0,t=0): # em cima das palmas
    if PRES=='charuto':cola(tl,CHAR,p[0],p[1]-9*z/2.5,80*z/690,g);return
    e=.40*z/2.5;x,y=p[0],p[1]+2*z/2.5;clareia(tl,x,y-330*e,200,(255,196,104),.36*tre(1,t));cola(tl,VEXU,x,y,e*1.25,g*.4,ancora=(100,312));cola(tl,SALA.fl[int(t*11)%7],x-1.3*g*.4,y-360*e,.92*e*(1+.05*math.sin(t*13)),5*math.sin(t*6.3),ancora=(42,122))
def c_vem(tl,t,q,u,i): # ele entra com o charuto nas palmas; o Exu espera dançando
    k,w_,f_=TT.batida(t);n=max(0,k-TT.batida(INI['vem'])[0]);w=w_/(w_+f_);pr=(n+ss(.10,.95,w))/5;b=bate(t);X=lerp(1330,838,min(1,pr));SALA.fundo(tl,t,2.0+.08*u,(392,700),(540+34*(1-u),930),True,.80,(1.07,.86,.68),1.4);clareia(tl,330,840,520,(255,170,90),.24);riscos(tl,t,(540,900),(640,900),84,.018,(255,205,120),.05+.12*b)
    gente(tl,t,0,30,1560,1.12,(.70,.60,.52),0,0,(6,3,(255,190,110),.6));gente(tl,t,2,640,1470,1.02,(.62,.54,.47),0,0,(-6,3,(255,190,110),.6));exu_danca(tl,t,1010,(312,1500),.34,po=False)
    A,B=('Am','Bm') if n%2==0 else('Bm','Am');sob=-20*math.sin(math.pi*w)+10*math.exp(-w_/.07);x,p,z=cambono(t,A,1560,(X,2300+sob),(0,3*math.exp(-w_/.09)),(1.5*math.sin(t*3),0,0),(B,ss(.62,1,w)));clareia(tl,p[0],p[1]-10,150,(255,206,120),.13);borda(x,-7,3,(255,206,130),.8);borda(x,7,3,(255,176,110),.5);poe(tl,x);presente(tl,p,z,2+2*math.sin(t*5),t)
    tl*=VIN**.8
def c_entrega(tl,t,q,u,i): # oferece; a mão do Exu vem buscar, pega na batida e leva para o peito
    T1,T2,T3=17.12,17.56,18.01;z=1.50+.05*u;yb=2140;s=tranco(t,T2,6,10,.12);k=ss(0,1,(t-T2-.03)/.40) if t>=T2 and PRES=='charuto' else 0;SALA.fundo(tl,t,2.7,(378,700),(540+s[0],930+s[1]),True,.70,(1.07,.86,.68),1.4);tl*=VIN**.8;clareia(tl,560,900,560,(255,180,96),.20+.30*k)
    if t>=T2:feixes(tl,t,560,930,(255,190,100),.30*k)
    gente(tl,t,1,560,1700,1.42,(.60,.52,.45),2.2);gente(tl,t,3,980,1700,1.42,(.60,.52,.45),2.2);of=ss(T1-.14,T1,t);px=348+s[0];an=ss(T2-.30,T2,t)*(1-k);X=lerp(1290,934,sai(q/.44))+s[0];cg=ss(T2-.12,T2,t)
    cam,p,zc=cambono(t,'Cm',1700,(X,yb+34+s[1]-8*math.sin(math.pi*min(1,q/.44))),(14*of-18*k,-12*of+34*k),(5*ss(T3-.2,T3+.1,t),0,6*ss(T3-.2,T3+.1,t)));borda(cam,-7,3,(255,206,130),.8);borda(cam,7,3,(255,176,110),.5)
    ex=px+14*an;AL=((p[0]-6-ex)/z+378-457,(p[1]-20-yb-s[1])/z+1262-449);T0_=T2-.30 # quanto a mão precisa andar para chegar no charuto
    if PRES!='charuto':k=0;an=0;x=exu_pe(z,(px,yb+s[1]),t,g=3.2*ss(.25,.60,q),dy=9*math.exp(-((t-T2-.06)/.13)**2)+7*math.exp(-((t-T3-.08)/.12)**2))
    elif t<T0_:x=exu_pe(z,(ex,yb+s[1]),t,g=3.2*ss(.25,.60,q))
    elif t<T2:w=ss(0,1,(t-T0_)/.27);x=exu_charuto(z,(ex,yb+s[1]),t,g=3.2+1.5*w,dy=5*w,vazia=1,braco=(lerp(30,AL[0],w),lerp(84,AL[1]-6,w)),gm=lerp(60,30,w))
    else:x=exu_charuto(z,(ex,yb+s[1]),t,g=4.7*(1-ss(.35,.8,t-T2)),dy=5*(1-k)+7*math.exp(-((t-T3-.10)/.12)**2),braco=(AL[0]*(1-k),AL[1]*(1-k)-20*math.sin(math.pi*k)),gm=30*(1-k))
    veste(tl,x,f=.30);poe(tl,cam)
    if PRES!='charuto':presente(tl,p,zc,1.5*math.sin(t*5),t)
    elif t<T2:presente(tl,(p[0],p[1]-6*cg),zc,1.5*math.sin(t*5)*(1-cg)-24*cg)
    if t>=T2:flash(tl,.12*math.exp(-(t-T2)/.05))
def c_agradece(tl,t,q,u,i): # ergue o charuto e agradece com a cabeça
    b=bate(t);z=2.06+.12*u;sb=ss(.22,.47,q)*(1-.45*ss(1.0,1.5,q));nod=math.exp(-((t-19.42)/.13)**2)+.7*math.exp(-((t-19.88)/.13)**2);SALA.fundo(tl,t,3.0,(300,660),(540,900),False,.82,(1.07,.84,.66),1.4);clareia(tl,560,820,640,(255,176,96),.24);riscos(tl,t,(540,900),(570,820),84,.018,(255,205,120),.08+.18*b);tl*=VIN
    gente(tl,t,3,70,1850,1.70,(.66,.57,.49),5);gente(tl,t,0,1030,1850,1.70,(.66,.57,.49),5);x=exu_charuto(z,(520,968),t,g=1.4*math.sin(t*2)-1.5*sb,dy=13*nod,braco=(-4*sb,-30*sb),foco=(378,420)) if PRES=='charuto' else exu_pe(z,(520,968),t,g=1.4*math.sin(t*2),dy=13*nod,foco=(378,420));veste(tl,x,f=.42)
def c_passo(tl,t,q,u,i): # atravessa o terreiro no passo
    k,w_,f_=TT.batida(t);n=k-TT.batida(INI['passo'])[0];w=w_/(w_+f_);X=352+98*(max(0,n)+ss(.45,1,w));kk=math.exp(-max(0,t-ultimo(t))/.11);s=tranco(t,ultimo(t),8,10,.12);z=1.72+.05*u;SALA.fundo(tl,t,z,(378,700),(560-(X-540)*.16+s[0],950+s[1]),True,.84,(1.06,.86,.68),1.4);clareia(tl,X,900,520,(255,170,90),.28);fagulhas(tl,t,X,1750,.7)
    _roda(tl,t,0,(.82,.72,.62),[(k_,x+s[0]-(X-540)*.10,y+s[1],zz) for k_,x,y,zz in((1,120,1412,.89),(3,400,1400,.89),(0,690,1408,.89),(2,968,1412,.89))],.7);exu_danca(tl,t,1130,(X+s[0],1492+s[1]),.40);riscos(tl,t,(int(X),900),(600,900),84,.020,(255,214,130),.05+.30*kk);tl*=VIN**.7;flash(tl,.14*kk)
def _giro(tl,t,seq,alt,pos,f=.42): # rodando devagar
    x,r,e,z=gira(t,seq,alt,pos);pes(tl,pos[0],pos[1]+4,170,30,.60);veste(tl,x,f=f)
def c_gira(tl,t,q,u,i): # na encruzilhada: uma volta devagar, um quarto por batida, com a lua atrás da nuvem
    encruzilhada(tl,t,u,SALA.fl);x,r,e,z=gira(t,[(22.13,'1'),(22.60,'2'),(23.04,'3'),(23.48,'4'),(23.97,'3m'),(24.43,'2m')],1150*(1+.05*u),(540,1476));x[...,:3]*=np.array([.94,.91,1.03],'float32');pes(tl,540,1480,176,30,.66);tl+=brilho_volta(x,54)[...,None]*np.array((150,170,255),'float32')*.34;borda(x,-6,4,(170,196,255),.9);borda(x,6,-2,(255,160,90),.8);poe(tl,x);fagulhas(tl,t,540,1980,.55,9,30,640);tl*=VIN**.5
HA_=cv2.resize(GR['HÁ!'],None,fx=.74,fy=.74,interpolation=cv2.INTER_AREA)
def c_ri(tl,t,q,u,i): # a gargalhada de perto
    a=25.02;ri=int(t>=a-.03);h=0
    for k,x_ in enumerate((25.02,25.41,25.57,25.82)):h+=math.exp(-(t-x_)/.08) if t>=x_ else 0
    s=tranco(t,a,9,9,.3);z=1.46+.10*u+.03*min(1.4,h);SALA.fundo(tl,t,3.2,(330,660),(540+s[0],900+s[1]),False,.78,(1.10,.72,.54),1.5);feixes(tl,t,540,900,(255,120,60),.22+.12*min(1,h));tl*=VIN;riscos(tl,t,(540,900),(560,820),84,.020,(255,150,90),.10+.26*min(1,h));fagulhas(tl,t,540,1900,1);x=exu_perto(ri,z,(384,690),(540+s[0],990+s[1]),0,g=1.2*math.sin(t*2)-2.4*min(1,h)*ri,dy=(6*math.sin(t*2*math.pi*5.6)-8*min(1,h))*ri);tl+=brilho_volta(x,60)[...,None]*np.array(BRASA,'float32')*.46;borda(x,-9,4,(255,170,96),.85);borda(x,9,4,(255,100,64),.65);poe(tl,x)
    for a_,x_,y,g in((25.02,150,1250,-14),(25.41,952,1230,10),(25.57,122,900,-9),(25.82,972,812,12)): # nos cantos, sem tampar o rosto
        if t>=a_:solta(tl,HA_,t,a_,x_,y,g,.6,8)
def c_contraluz(tl,t,q,u,i): # só o vulto: passo e bengala no chão
    T=26.69;e=t-T;b=math.exp(-max(0,e)/.14) if e>=0 else 0;s=tranco(t,T,18,10,.14);SALA.fundo(tl,t,2.0+.10*u,(378,690),(540+s[0],930+s[1]),True,.74,(1.24,.60,.36),1.7);feixes(tl,t,540,980,(255,120,40),.55+.5*b,11,.2);clareia(tl,540,980,560,(255,176,84),.75+.4*b);x,P,h,z=danca(t,SEQ,1190,(540+s[0],1486+s[1]));p=complex(540+s[0],1486+s[1])+P[IX['begP']]*z
    if h is not None and e>=0:onda(tl,p.real,p.imag,h,1.5);riscos(tl,t,(int(p.real),int(p.imag)),(300,260),60,.026,(255,224,150),.6*b)
    pes(tl,540,1490,220,34,.6);x=sombreia(x,(20,8,9));borda(x,-8,3,(255,190,96),1);borda(x,8,3,(255,150,70),1);tl+=brilho_volta(x,60)[...,None]*np.array((255,130,50),'float32')*.5;fagulhas(tl,t,540,1750,1.1);poe(tl,x);tl*=VIN;flash(tl,.42*math.exp(-max(0,e)/.05) if e>=0 else 0)
def c_apareceu(tl,t,q,u,i): # abre a capa no meio da corrente
    s=tranco(t,27.16,16,9,.15);k=1+.14*math.sin(math.pi*min(1,q/.4))*math.exp(-q*2);ab=lerp(.30,1,sai(q/.22))*k;SALA.fundo(tl,t,1.80-.06*sai(q/.4),(378,690),(540+s[0],930+s[1]),True,.86,(1.07,.84,.66),1.5);_poder(tl,t,q,1.15,780);fagulhas(tl,t,540,1750,1.1);_roda(tl,t,0,(.86,.75,.64),[(1,84,1500,1.04),(2,1000,1500,1.04)],.8);z=1.10*(1+.07*math.exp(-q/.10));p=(540+s[0],1600+s[1]);x=exu_capa(z,p,t,ab,1.5*math.sin(t*2.2),.6*ss(.25,.45,q)*(1-ss(1.0,1.4,q)));pes(tl,*p,240,34,.55);veste(tl,x,f=.46);riscos(tl,t,(540,820),(590,880),84,.024,(255,214,130),.45*math.exp(-q/.5)+.08);tl*=VIN**.7;flash(tl,.8*math.exp(-q/.07))
def c_laroye3(tl,t,q,u,i): # todo mundo em volta dele, e ele dançando
    k=sai(q/.35);z=lerp(1.95,1.54,k)-.04*u;kk=math.exp(-max(0,t-ultimo(t))/.13);b=math.exp(-max(0,t-30.85)/.30) if t>=30.85 else 0;s=tranco(t,ultimo(t),11,9,.13);f=z/1.54;Y=lambda y:900+(y-900)*f+s[1];X_=lambda x:540+(x-540)*f+s[0];SALA.fundo(tl,t,z,(378,680),(540+s[0],900+s[1]),True,.86,(1.06,.86,.68),1.4);_poder(tl,t,q,.8+.6*b,740);fagulhas(tl,t,540,1700,.9);_roda(tl,t,0,(.94,.83,.72),[(k_,X_(x),Y(y),zz*f) for k_,x,y,zz in((1,226,1320,.92),(2,856,1320,.92),(0,70,1420,1.02),(3,1012,1420,1.02))]);exu_danca(tl,t,1040*f,(X_(540),Y(1424)),.40);riscos(tl,t,(540,820),(600,900),84,.020,(255,214,130),.08+.30*kk+.25*b);tl*=VIN**.7;flash(tl,.35*math.exp(-q/.06)+.12*kk)
def c_odara(tl,t,q,u,i): # acaba a volta de frente
    b=bate(t);SALA.fundo(tl,t,1.90+.08*u,(378,690),(540,930),True,.88,(1.07,.86,.66),1.4);_poder(tl,t*1.6,q,1.1,860);fagulhas(tl,t,540,1850,.9);_roda(tl,t,0,(.84,.74,.62),[(0,84,1500,1.05),(3,1000,1500,1.05)],.7);_giro(tl,t,[(35.0,'3m'),(35.93,'2m'),(36.37,'1m'),(36.84,'F')],1150,(540,1482),.46);riscos(tl,t,(540,900),(600,900),84,.018,(255,214,130),.06+.16*b);tl*=VIN**.7
def c_todos(tl,t,q,u,i): # a gira inteira
    z=1.62-.08*sai(u*1.2);f=z/1.54;kk=math.exp(-max(0,t-ultimo(t))/.12);s=tranco(t,ultimo(t),8,10,.12);Y=lambda y:960+(y-960)*f+s[1];X_=lambda x:540+(x-540)*f+s[0];SALA.fundo(tl,t,z,(378,690),(540+s[0],930+s[1]),True,.88,(1.06,.88,.70),1.4);_poder(tl,t,q,.8,820);fagulhas(tl,t,540,1750,.8);_roda(tl,t,0,(.96,.86,.74),[(k_,X_(x),Y(y),zz*f) for k_,x,y,zz in((1,190,1376,.88),(2,676,1356,.88),(3,900,1346,.90),(0,44,1470,.97))]);exu_danca(tl,t,1010*f,(X_(408),Y(1512)),.38);ogã(tl,t,BO[i],1.0*f,(395,1344),(X_(872),1938+30*(f-1)),(.98,.88,.76),contorno=(-6,3,(255,200,120),.7));tl*=VIN**.7;flash(tl,.12*kk)
# ---------- cenas da chegada ----------
def c_oga(tl,t,q,u,i): # o tambor chama
    b=bate(t);s=tranco(t,TT.BAT[TT.batida(t)[0]],5*b,12,.08);SALA.fundo(tl,t,2.9+.25*u,(330,720),(540+s[0],960+s[1]),False,.66,QUENTE,1.3);tl*=VIN
    gente(tl,t,0,96,1660,1.28,(.62,.54,.48),5);gente(tl,t,3,1000,1650,1.28,(.62,.54,.48),5);riscos(tl,t,(540,900),(540,800),84,.018,(255,205,120),.08+.26*b);z=lerp(1.36,1.92,ss(0,1,u))*(1+.012*b);ogã(tl,t,BO[i],z,(lerp(378,368,u),140),(540+s[0],lerp(330,350,u)+s[1]),contorno=(-7,3,(255,190,110),.7));poeira(tl,t,540,1900,.5,520,1700)
def c_lua(tl,t,q,u,i): # a nuvem vai fechando
    c=ss(.35,1.72,q);janela(tl,t,1.04+.10*u,c);tl*=VIN**.7
def c_escurece(tl,t,q,u,i): # a luz cai e só as velas ficam
    c=ss(.05,1.30,q);L=lerp(.92,.36,c);z=1.50+.10*u;SALA.fundo(tl,t,z,(378,690),(540,930),True,L,tuple(lerp(a,b,c) for a,b in zip((.94,.92,1.0),(1.0,.70,.60))),lerp(.9,1.9,c));m=np.zeros((ALT//4,LARG//4),'float32');cv2.fillPoly(m,[np.array([(-40,40),(30,-40),(185,372),(86,392)],'int32')],1.0);m=cv2.GaussianBlur(m,(0,0),7);tl+=cv2.resize(m,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*np.array([120,140,196],'float32')*.62*(1-c)
    cor=tuple(lerp(a,b,c) for a,b in zip((.90,.90,.96),(.52,.40,.36)));bd=(-6,3,(255,150,84),.25+.6*c)
    for k,x,y,zz in((1,300,1478,.94),(2,786,1478,.94),(0,122,1566,1.04),(3,962,1566,1.04)):pes(tl,x,y,130,26,.45);gente(tl,t,k,x,y,zz,cor,contorno=bd if k in(2,3) else (6,3,(255,150,84),.25+.6*c))
    pes(tl,540,1600,190,34,.6);tr=1.2*c*math.sin(t*31);x=MPE.desenha(0,.90,(378,1262),(540+tr,1600),dict(topo=(3*math.sin(t*1.6),2)),cabeca=(1.5*math.sin(t*1.3),0,3*c),piv=(375,300),grupo=CABS);x[...,:3]*=np.array([lerp(.98,.74,c),lerp(.96,.56,c),lerp(1.0,.46,c)],'float32');borda(x,-6,3,(255,150,84),.3+.6*c);borda(x,6,3,(255,150,84),.3+.6*c);poe(tl,x);tl*=VIN**(.6+.7*c)
def c_agacha(tl,t,q,u,i): # ele abaixa com a mão para trás; a sombra na cortina já é outra
    z=2.02+.12*u;SALA.fundo(tl,t,z,(378,752),(540,960),True,.66,VERM,1.5);clareia(tl,540,760,620,(255,170,110),.26);k=ss(.62,1.86,q);e=960+(990-752)*z;zs=lerp(.98,1.04,k);sombra(tl,t,k,zs,(378,1262),(540+10*math.sin(t*1.9),e+30),.80,1,0,e);n=0 if q<.40 else 1 if q<.98 else 2;tr=(2.6*ss(.3,.9,q))*math.sin(t*2*math.pi*9.5);cai=sai(q/.35)
    pes(tl,540,1642,330,46,.62);x=MED.desenha(n,1.0,(378,1228),(540+tr,1640),dict(ombE=(0,2*math.sin(t*7)),ombD=(0,2*math.sin(t*7+.5)),topo=(0,-26*(1-cai))),cabeca=(1.6*math.sin(t*2.2),0,4*math.sin(t*3)),piv=(384,600),grupo=CABM);x[...,:3]*=np.array([.92,.74,.62],'float32');borda(x,-7,3,(255,160,90),.8);borda(x,7,3,(255,120,70),.7);poe(tl,x);nevoa_chao(tl,t,1800,.30*ss(.5,1.8,q),(255,170,130));tl*=VIN
def c_sombra(tl,t,q,u,i): # só a sombra, de cartola e capa, sacudindo os ombros
    ri=ss(.55,.68,q)*(1-ss(1.52,1.72,q));z=2.75+.18*u;s=tranco(t,10.46,10,8,.3);SALA.fundo(tl,t,z,(378,470),(540+s[0],900+s[1]),True,.80,(1.08,.66,.52),1.2);clareia(tl,540,800,760,(255,150,90),.30);riscos(tl,t,(540,820),(560,820),84,.018,(120,14,14),.10+.22*ri);sombra(tl,t,1,1.72+.10*u,(378,330),(540+s[0],850+s[1]),.86,1,ri)
    for k,(a,x,y,g,e) in enumerate(((10.46,196,470,-14,.80),(10.83,892,430,10,.92),(10.98,190,900,-9,1.02),(11.21,896,880,12,1.12))):
        if t>=a:solta(tl,GR['HÁ!'],t,a,x,y,g,.6,8)
    x=MED.desenha(2,1.70,(384,330),(540+2*math.sin(t*60)*ri,1392),dict(ombE=(0,3*math.sin(t*7)),ombD=(0,3*math.sin(t*7+.5))),cabeca=(1.2*math.sin(t*2.2),0,3*math.sin(t*3)),piv=(384,600),grupo=CABM);x[...,:3]*=np.array([.50,.36,.31],'float32');borda(x,0,9,(255,150,84),.9);poe(tl,x)
    tl*=VIN
def c_fumaca(tl,t,q,u,i): # um vulto sobe do chão
    s=tranco(t,11.82,5,9,.3);SALA.fundo(tl,t,1.60+.10*u,(378,690),(540+s[0],930+s[1]),True,.60-.20*u,VERM,1.7);feixes(tl,t,540,900,(255,70,40),.20+.30*u);clareia(tl,540,1000,520,(255,96,50),.40*u);k=sai(q/.88);ey=lerp(.60,1,k);x=sombreia(PE.desenha(0,.97,(378,1262),(540,1500),cabeca=(0,0,10*(1-k)),piv=(380,330),grupo=CABX),(20,8,9));borda(x,-9,3,(255,120,60),1.0);borda(x,9,3,(255,60,40),.9);x=estica(x,ey,540,1500,lerp(1.10,1,k));tl+=brilho_volta(x,70)[...,None]*np.array((255,70,36),'float32')*(.35+.35*u);poe(tl,x);fumaca(tl,t*1.3,540,1700,560,lerp(700,1300,u),.62,(255,176,140));fagulhas(tl,t,540,1700,ss(.05,.6,q));riscos(tl,t,(540,900),(500,760),84,.022,(20,8,8),.30+.5*u);tl*=VIN
def c_chegou(tl,t,q,u,i): # clarão: capa aberta e gargalhada
    s=tranco(t,INI['chegou'],26,9,.16);SALA.fundo(tl,t,1.62-.06*sai(q/.4),(378,690),(540+s[0],930+s[1]),True,.82,(1.08,.80,.62),1.5);_poder(tl,t,q);fagulhas(tl,t,540,1750,1.1);u_=q/.26;ab=1 if u_>4 else sai(u_)*(1+.20*math.sin(math.pi*min(1,u_/2.4))*math.exp(-u_*.5));z=.985*(1+.10*math.exp(-q/.10));p=(540+s[0],1480+s[1]);x=exu_capa(z,p,t,ab,1.5*math.sin(t*2.2),ss(.22,.40,q)*(1-.5*ss(1.0,1.4,q)));tl+=brilho_volta(x,64)[...,None]*np.array(OURO,'float32')*.46;pes(tl,p[0],p[1],230,36,.55);borda(x,-7,3,(255,206,130),.8);borda(x,7,3,(255,110,70),.8);poe(tl,x)
    for k in range(3):fumaca(tl,t+k*7,540+(k-1)*430*sai(q/.5),1640,330,560,.55*(1-ss(.35,1.4,q)),(255,214,180))
    riscos(tl,t,(540,820),(590,880),84,.024,(255,214,130),.55*math.exp(-q/.5)+.10);tl*=VIN**.7;flash(tl,1.15*math.exp(-q/.085))
def _dupla(tl,t,q,ks,xs,y,z,g,lado,cor=QUENTE): # dois da corrente, de perto
    a=next(h for x,w,_,h in GRITO if x<=t+.3 and t<w);b=math.exp(-abs(t-a)/.12) if t>=a else 0;SALA.fundo(tl,t,3.0,(250 if lado<0 else 510,650),(540,960),False,.78,cor,1.3);riscos(tl,t,(540,820),(560,840),84,.020,(255,196,110),.22+.5*b);tl*=VIN;k_=1+.035*b
    for k,x in zip(ks,xs):gente(tl,t,k,540+(x-540)*k_,960+(y-960)*k_,z*k_,(1.04,.95,.84),0,g,(-6*lado,3,(255,200,120),.8),1.25)
def c_laroye1(tl,t,q,u,i):_dupla(tl,t,q,(0,1),(292,806),2210-30*u,2.14,-2.2,1)
def c_laroye2(tl,t,q,u,i):_dupla(tl,t,q,(2,3),(276,800),2210-30*u,2.14,2.2,-1)
def _roda(tl,t,y0,cor,pessoas,contorno=.6): # corrente em volta
    for k,x,y,zz in pessoas:pes(tl,x,y,120,24,.42);gente(tl,t,k,x,y,zz,cor,contorno=((6 if x<540 else -6),3,(255,196,120),contorno))
def _sil(t,L): # empurrão da voz em cada sílaba do mojubá
    return sum(math.exp(-(t-a)/.09)*k for a,k in L if t>=a)
def c_mojuba1(tl,t,q,u,i): # ele acena com a cabeça e ri
    a=33.15;ri=int(t>=a-.03);e=_sil(t,((32.45,.6),(32.66,.5),(32.86,.5),(33.15,1.4)));z=1.50+.10*u;SALA.fundo(tl,t,3.2,(300,660),(540,900),False,.80,(1.08,.78,.60),1.4);riscos(tl,t,(540,900),(560,820),84,.020,(255,170,100),.16+.30*e);tl*=VIN;fagulhas(tl,t,540,1900,.9);x=exu_perto(ri,z*(1+.02*e),(384,690),(540,970),0,g=-2+1.6*e,dy=15*e+(5*math.sin(t*36) if ri else 0));tl+=brilho_volta(x,60)[...,None]*np.array(OURO,'float32')*.40;borda(x,-9,4,(255,190,110),.8);borda(x,9,4,(255,110,70),.6);poe(tl,x)
def c_mojuba2(tl,t,q,u,i): # a bengala bate no chão
    a=33.95;e=t-a;sobe=(ss(0,.22,q)*(1-ss(-.085,0,e)))*58;b=math.exp(-max(0,e)/.16) if e>=0 else 0;s=tranco(t,a,26,10,.13);z=2.62;fo=(300,1130);po=(540+s[0],1120+s[1]);SALA.fundo(tl,t,3.4,(378,1010),(540+s[0],700+s[1]),True,.80,(1.04,.80,.66),1.1);tl*=VIN
    for w,(x_,l) in enumerate(((270,150),(490,150))):pes(tl,po[0]+(x_-fo[0])*z,po[1]+(1262-fo[1])*z,l*1.5,36,.55)
    if e>=0: # onda no chão e poeira
        cx,cy=po[0]+(183-fo[0])*z,po[1]+(1263-fo[1])*z;r=60+900*sai(e/.5);al=max(0,1-e/.5);im=np.zeros((ALT//2,LARG//2),'uint8');cv2.ellipse(im,(int(cx/2),int(cy/2)),(int(r/2),int(r*.26/2)),0,0,360,255,max(2,int(13*al)),cv2.LINE_AA);tl+=cv2.resize(im,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None].astype('float32')/255*np.array((255,214,150),'float32')*al
    x=exu_pe(z,po,t,beng=sobe,foco=fo);borda(x,-8,4,(255,200,120),.8);borda(x,8,4,(255,110,70),.7);poe(tl,x)
    if e>=0:fumaca(tl,t,cx,cy+90,260+260*sai(e/.4),330,.75*max(0,1-e/.75),(255,214,170));riscos(tl,t,(int(cx),int(cy)),(330,300),60,.026,(255,224,150),.55*b);flash(tl,.35*math.exp(-e/.05))
def c_mojuba3(tl,t,q,u,i): # o tambor responde
    b=bate(t);s=tranco(t,TT.BAT[TT.batida(t)[0]],7*b,12,.08);SALA.fundo(tl,t,3.1,(470,700),(540+s[0],960+s[1]),False,.76,QUENTE,1.3);tl*=VIN;gente(tl,t,1,70,1760,1.42,(.70,.60,.52),4);gente(tl,t,2,1010,1760,1.42,(.70,.60,.52),4);riscos(tl,t,(540,820),(520,780),84,.020,(255,205,120),.14+.36*b);z=lerp(2.12,1.86,sai(u*1.4))*(1+.014*b);ogã(tl,t,BO[i],z,(362,140),(540+s[0],330+s[1]),contorno=(-7,3,(255,190,110),.7));poeira(tl,t,540,1900,.5,520,1700)
def c_fe(tl,t,q,u,i): # a fé no rosto da mais velha
    z=4.0+.25*u;SALA.fundo(tl,t,3.4,(180,640),(540,900),False,.84,(1.06,.86,.66),1.6);clareia(tl,820,420,620,OURO,.34);gente(tl,t,1,1010,2560,2.6,(.74,.64,.54),7);tl*=VIN;poeira(tl,t,540,1900,.7,520,1700);gente(tl,t,0,520,780+(968-262)*z,z,(1.05,.96,.84),0,0,(8,3,(255,206,130),.8),.8)
PL=[globals()['c_'+n] for n,_ in CENAS]
SOBE=dict(abre=205,final=205,escurece=70,fumaca=105,chegou=105,vem=215,passo=225,contraluz=240,apareceu=120,laroye3=200,odara=205,todos=195) # ninguém pisa na toalha nem nas velas: o pé fica sempre abaixo delas
for f,(n,_) in zip(PL,CENAS):f.__name__=n
CORES=dict(CRE=(255,240,206,255),OUR=(255,211,77,255));LI=[legenda(x,CORES[c],tam) for a,b,x,tam,c in LEG]
Y_GR=dict(laroye1=(540,1470,-4),laroye2=(540,1470,4),laroye3=(540,1540,-2),mojuba1=(540,1480,-3),mojuba2=(560,560,3),mojuba3=(540,1500,-3))
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k];n=f.__name__;SALA.sobe=SOBE.get(n,0);f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    for (x,z,tx,tam,_),im in zip(LEG,LI):
        if x<=t<z:carimba(tl,im,t,x,540,1530 if n!='sombra' else 1318,-1.2 if tam>=136 else 0,.40 if tam>=150 else .15)
    for j,(x,z,tx,h) in enumerate(GRITO):
        if x<=t<z:
            X_,Y,g=Y_GR[n] if n in Y_GR else Y_GR['laroye1'];p=math.exp(-(t-h)/.10) if t>=h else 0;e=t-x;im=GR[tx];cola(tl,im,X_+7*p*math.sin(t*71),Y+7*p*math.sin(t*83),(1+.10*p)*(.72+.28*sai(e/.09))*(1.10 if j==2 else 1),g+2.5*math.exp(-e/.10)*math.sin(e*34),min(1,e/.034+.4))
    if n=='abre':carimba(tl,PLA,t,-1,540,318,-1.4,0)
    if n=='todos':carimba(tl,PLF,t,CORT[k]+.02,540,318,-1.4,.5)
    if n=='final':carimba(tl,PLF,t,-1,540,318,-1.4,0)
    tl*=np.array([1.015,.99,.95],'float32')
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
