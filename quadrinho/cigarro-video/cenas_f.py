# ---------- as 21 cenas do cigarro ----------
import gente_m as GM
X['mao']=GM.MAO;_E=np.load(SC+'erros2/erros.npz');X.update({k:_E[k].astype('float32') for k in('e1','e2','e3')});_b=np.load(SC+'banho/banho.npz')['sol'];X['sol']=_b.astype('float32')
_C=np.load(o+'/cigarro.npz');CG={k:_C[k].astype('float32') for k in _C.files};_j=np.load(SC+'trancarua/cache/janela.npz');X['lua']=_j['lua'].astype('float32')
_X=np.load(o+'/exu.npz');EX={k:_X[k].astype('float32') for k in _X.files};EXM={k:cv2.resize(v,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA) for k,v in EX.items()};FO=dict(perto=(1000,1204),pe=(703,2360),capa=(703,2360))
_co=np.load(SC+'trancarua/cache/corrente.npz');GTE={n:cv2.resize(_co[f'{n}00'].astype('float32'),None,fx=.56,fy=.56,interpolation=cv2.INTER_AREA) for n in range(4)}
for _n in GTE: # cor vezes transparência, para colar sem borda
    if float((GTE[_n][::3,::3,:3].max(2)-GTE[_n][::3,::3,3]).max())>30:GTE[_n][...,:3]*=GTE[_n][...,3:]/255
FUM=((176,186,202),(238,242,248),(40,46,60));FOU=((236,206,150),(255,246,214),(96,62,28));NOITE=(.80,.88,1.10)
PL=[]
def plano(f):assert f.__name__.rstrip('_')==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
_to=np.array(Image.open(o+'/terreiro-orixas.png').convert('RGB')).astype('float32');_k=max(LARG/_to.shape[1],ALT/_to.shape[0])*1.25
def _ter(s,cy=.42):q=cv2.warpAffine(_to,np.float32([[_k,0,540-_k*_to.shape[1]*.5],[0,_k,900-_k*_to.shape[0]*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);q=cv2.resize(cv2.GaussianBlur(cv2.resize(q,(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),s),(LARG,ALT),interpolation=cv2.INTER_CUBIC);return np.clip(q,0,255)
F4=_ter(1.5)
_h=EX['perto'].shape[0];_ds=np.clip((_h*.94-np.arange(_h,dtype='float32'))/(_h*.30),0,1);_ds=(_ds*_ds*(3-2*_ds))[:,None,None];EX['some']=EX['perto']*_ds;EXM['some']=cv2.resize(EX['some'],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);FO['some']=FO['perto']
def fundo(tl,F,luz=1.,u=0.):z=1.03+.03*u;tl[:]=cv2.warpAffine(F,np.float32([[z,0,540-z*540],[0,z,960-z*960]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);tl*=np.array(luz,'float32')
def exu(n,z,pos,t,giro=0,luz=(1.,1.,1.),ex=1): # o Exu, inteiro (pe, capa) ou de perto; devolve a figura pronta para colar
    A,k=(EX[n],1.) if z>.60 else (EXM[n],2.);fx,fy=FO[n];g=math.radians(giro+.5*math.sin(t*1.3));c,s=math.cos(g)*z,math.sin(g)*z;r=1+.004*math.sin(t*2.0);x,y=pos;M=np.float32([[c*k*ex,-s*k,x-c*ex*fx+s*fy],[s*k*ex,c*k*r,y-s*ex*fx-c*r*fy]]);q=cv2.warpAffine(A,M,(LARG,ALT),flags=cv2.INTER_LINEAR);q[...,:3]*=np.array(luz,'float32');return np.clip(q,0,255)
def dois_fios(tl,t,cor=FUM,al=.74,l=92,yb=0): # fumaça que sobe dos dois lados
    aroma(tl,[(-120,1500+yb),(140,1420+yb),(210,1180+yb),(60,980+yb),(190,760+yb),(110,560+yb),(240,400+yb)],t,cor,l,1.,0,34,1.9,al,.5,ponta=False);aroma(tl,[(1200,1560+yb),(960,1440+yb),(890,1200+yb),(1030,980+yb),(900,760+yb),(1000,560+yb),(880,400+yb)],t,cor,l,1.,0,34,1.9,al,2.4,ponta=False)
def selo(tl,t,n,t0,x=176,y=420,s=1.):
    if t-t0>-.02:solta(tl,X[f'e{n}'],t,t0,x,y,s,-6+2*math.sin(t*3),.9,10)
# ---------- letreiros ----------
AM,CR,VM,VD=(255,214,66),(255,250,240),(206,46,42),(34,120,70)
TIT=placa('MAIS DE 100\nCOMENTÁRIOS',128,AM);NF=placa('AQUI NINGUÉM FUMA',92,CR,VM);PERG=placa('É DE DIA OU\nDE MADRUGADA?',124,AM);MANDA=placa('MANDA PRA QUEM JÁ SENTIU',84,VM,CR);OTO=placa('OTORRINO CUIDA DISSO',96,CR,(24,60,110))
ID={k:(placa(a,72,AM),placa(b,tam,cor,tin)) for k,a,b,tam,cor,tin in(('exu','CIGARRO','EXU',146,(38,26,30),(255,214,66)),('gira','CIGARRO','POMBA GIRA',138,(186,24,58),CR),('velho','CACHIMBO','PRETO-VELHO',132,CR,(24,14,12)),('caboclo','CHARUTO','CABOCLO',150,VD,CR))}
def ident(tl,k,t,a,y=378,x=540):solta(tl,ID[k][1],t,a,x,y,1,-2,.5,6);solta(tl,ID[k][0],t,a+.10,x-ID[k][1].shape[1]*.5+ID[k][0].shape[1]*.42,y-ID[k][1].shape[0]*.40,1,-5,.5,5)
BAL=((0,560,-2,-1.),(3,706,1.4,-1.),(1,852,-1.6,.16),(4,998,1.4,.32),(2,1144,-1.6,.48),(5,1290,1.4,.64)) # (qual, altura, giro, quando chega); todos encostados na direita, longe do rosto dela
def cena0(tl,t,i,b=None): # cheiro de cigarro! os comentários enchem a sala
    u=t/1.47;cozinha(tl,cam(600,960,1.14+.05*u,-1.2),t,.62,NOITE,.8);clareia(tl,360,930,560,(255,206,130),.28);h=tranco(t,.02,8);x,y,z=286+h[0],1050+h[1],.90+.03*u
    moca(tl,'aflita',BM[i] if b is None else b,z,(x,y),t,i,-2+2*math.sin(t*5));aroma(tl,[(-160,1720),(60,1640),(170,1470),(60,1320),(70,1190),(150,1110),(x-38*z,y+16)],t,FUM,84,1.,0,20,1.7,.92,0.)
    for k,by,g,a in BAL:
        e=t-a
        if e>0:p=pula(e,.13,.18) if a>=0 else 1;s=.70;cola(tl,CG[f'b{k}'],1070-CG[f'b{k}'].shape[1]*s/2,by+5*math.sin(t*3+k*1.7),s*p,g+.8*math.sin(t*2.4+k))
@plano
def abre(tl,t,q,u,i):cena0(tl,t,i)
@plano
def ninguem(tl,t,q,u,i): # e aqui ninguém fuma: a fumaça passa sozinha pela cozinha
    c=cam(700,1000,1.36+.06*u);cozinha(tl,c,t,.74,NOITE,.9);aroma(tl,[(-160,760),(80,860),(280,770),(470,900),(650,800),(860,930),(1240,820)],t,FUM,84,min(1,.35+1.3*q),0,28,1.7,.90,0.);solta(tl,NF,t,C['ninguem']+.06,540,372,1.0,-2,.5,5)
    d=-620*(1-sai(q/.14));S_=F1.copy();moca(S_,'desconfiada',BM[i],.90,(800-d,1240),t,i,2*math.sin(t*3));quadrinho(tl,S_,[(x_-d,y_) for x_,y_ in((560,968),(1110,916),(1110,1440),(520,1422))],.85)
@plano
def quem_(tl,t,q,u,i): # e quem é? a fumaça passa atrás dela com jeito de cartola
    fundo(tl,F3,(.70,.74,.86),u);clareia(tl,820,740,520,(206,216,240),.34);x=exu('some',.44,(lerp(960,800,ss(0,.8,q)),730-12*math.sin(q*4)),t,2*math.sin(t*2));y=fantasma(x,t,FUM,.0);halo(tl,y,(206,216,240),.8,60);poe(tl,y*.90);moca(tl,'desconfiada',BM[i],1.06+.05*u,(290,1190),t,i,-3+3*u)
@plano
def terreiro_(tl,t,q,u,i): # em muito terreiro,
    fundo(tl,F4,(.88,.84,.84),u);clareia(tl,540,900,620,(255,214,150),.16);aroma(tl,[(1230,1460),(1010,1330),(930,1120),(1040,930),(900,740),(1000,540),(900,380)],t,FUM,84,min(1,.4+1.0*q),0,30,1.9,.76,1.);ogo(tl,'terno',BO[i],1.34+.06*u,(575,470),(lerp(560,500,sai(q/.2)),960),t,i,0,-2+4*u)
@plano
def exu_(tl,t,q,u,i): # é Exu: a fumaça vira ele
    p=ss(.04,.46,q);chao(tl,'azul',t,2*math.sin(t*.6),1.03,540,860,.92);clareia(tl,540,800,620,(255,226,160),.22+.10*p);dois_fios(tl,t,FUM,.78);z=.70*(1.05-.05*sai(min(1,q/.4))+.02*u);x=exu('perto',z,(606,912),t);y=fantasma(x,t,FUM,p,(600,890));halo(tl,y,(255,232,180),.80,60);poe(tl,y);poeira(tl,t,5,26,(90,480,990,1430),(0,-90),(3,8),ORO,.8*p);ident(tl,'exu',t,W(2,4)-.04,1322,190)
@plano
def gira_(tl,t,q,u,i): # ou Pomba Gira
    p=ss(.04,.46,q);chao(tl,'vinho',t,5*math.sin(t*.8),1.04,540,860,1.0);clareia(tl,540,820,600,(255,150,130),.24);dois_fios(tl,t,FUM,.66,84);x=dama('gira',1 if math.sin(t*9)>-.2 else 0,.82,(560,1066+10*math.sin(t*4)),t,6*math.sin(t*3.4),0,0,.6);halo(tl,x,(255,190,160),.70,54);poe(tl,fantasma(x,t,FUM,p,(560,760)));ident(tl,'gira',t,W(2,6)-.04)
@plano
def susto(tl,t,q,u,i): # Exu?! veio me assustar?
    fundo(tl,F1,(.86,.90,1.06),u);clareia(tl,560,820,560,(214,226,255),.16);aroma(tl,[(1230,1500),(980,1420),(920,1180),(1040,960),(930,720),(1000,500)],t,FUM,78,1.,0,28,2.0,.66,2.,ponta=False);h=tranco(t,C['susto']+.02,12);moca(tl,'aflita',BM[i],1.24+.10*u,(530+h[0],960+h[1]),t,i,-2+3*u)
@plano
def nao(tl,t,q,u,i): # não.
    a=W(4);fundo(tl,F4,(.52,.50,.58),u);clareia(tl,540,820,560,(255,206,150),.18);ogo(tl,'terno',BO[i],1.42+.05*u,(575,450),(540,930),t,i,0,4.5*math.sin((t-a)*8)*ss(a-.05,a+.08,t)*(1-ss(a+.55,a+.8,t)))
def casa(tl,z,cx,cy,luz):M=np.float32([[z,0,540-z*cx],[0,z,960-z*cy]]);tl[:]=cv2.warpAffine(CG['casa'],M,(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);tl*=np.array(luz,'float32');return lambda x,y:(z*x+540-z*cx,z*y+960-z*cy)
@plano
def guarda(tl,t,q,u,i): # veio te guardar: de noite, ele de pé na frente da casa
    z=1.02+.06*u;P=casa(tl,z,540,1010-10*u,(.46,.54,.90));x0,y=P(196,1655);x1,_=P(884,1655);cv2.line(tl,(int(x0),int(y)),(int(x1),int(y)),(255,226,150),9,cv2.LINE_AA);clareia(tl,540,y+10,420,(255,206,110),.46);clareia(tl,540,820,760,(150,176,240),.20);ff=P(540,1790)
    aroma(tl,[(-140,1760),(120,1700),(230,1500),(80,1280),(190,1040),(90,800),(210,560)],t,FUM,84,1.,0,32,1.9,.70,.5,ponta=False);pes(tl,540,ff[1]-6,300*z,44*z,.62);x=exu('pe',.655*z,(548,ff[1]),t);halo(tl,x,(255,226,160),.62,50);poe(tl,x);aroma(tl,[(1220,1800),(980,1730),(890,1540),(1030,1330),(900,1100),(1010,860),(890,620)],t,FUM,84,1.,0,32,1.9,.70,2.4,ponta=False)
@plano
def segue(tl,t,q,u,i): # segue o Meu Congá, e perde esse medo
    h=tranco(t,APERTA,8);fundo(tl,F4,(1.02,.98,.92),u);clareia(tl,540,760,760,(255,214,130),.18);poeira(tl,t,9,50,(20,200,1060,1880),(-26,-40),(3,9),(255,226,150),.9);ogo(tl,'desafia',BO[i],1.10+.04*u,(585,520),(430+h[0],1260+h[1]),t,i,0,2*math.sin(t*3));cartao(tl,t,APERTA,k=pula(q+.05,.12,.14),h=h);dedo(tl,t,APERTA)
@plano
def cachimbo(tl,t,q,u,i): # cachimbo é Preto-Velho
    p=ss(.04,.44,q);chao(tl,'mel',t,2*math.sin(t*.6),1.02,540,860,.92);dois_fios(tl,t,FOU,.72);a=1.14+.05*u;x=velho('calmo',0,a*(1.06-.06*p),(540,960),t,0,3*math.sin(t*1.8),0);y=fantasma(x,t,FOU,p);halo(tl,y,(255,232,180),.85,60);poe(tl,y);poeira(tl,t,5,26,(90,480,990,1430),(0,-90),(3,8),ORO,.8*p);ident(tl,'velho',t,W(6,0)-.02)
@plano
def charuto(tl,t,q,u,i): # charuto é Caboclo
    c=cam(330,972,1.40+.07*u);cozinha(tl,c,t,.70,(.84,.98,1.08),.35);x_,y_=tela(c,*PORTA);clareia(tl,x_,y_-60,460,(190,226,255),.60);feixes_(tl,t,x_-60,y_-220,12,.34,(90,120,104));x,y=tela(c,330,1470);z=.47*c['s'];p=ss(.04,.44,q);w=math.sin(t*3.1)
    if p>.3:pes(tl,x,y-8,190*z/.63,34*z/.63,.5*ss(.3,.8,p))
    f=nova('caboclo',z,(560,1905),(x,y),t,0,1.0*math.sin(t*1.5),dict(pena=(5*w,0),penE=(4*w,0),penD=(5*w,2*w),arcT=(3*w,0)));g=fantasma(f,t,FUM,p,(x,y-1500*z));halo(tl,g,(206,246,214),.85,54);poe(tl,g);aroma(tl,[(1240,1640),(1010,1560),(940,1340),(1050,1120),(930,900),(1030,690),(900,520)],t,FUM,84,1.,0,32,1.9,.74,2.4,ponta=False);chove(tl,t,FH,7,51,.80,260,1,420,140,livre=(x,y-1500*z,190));ident(tl,'caboclo',t,W(6,3)-.02)
def feixes_(tl,t,cx,cy,n,f,cor,r0=60,r1=1500,seed=0): # raios de luz
    B=np.zeros((ALT//4,LARG//4),'uint8')
    for j in range(n):a=2*math.pi*j/n+.16*t+seed;d=.055+.03*math.sin(j*2.3+t*1.7);P=np.array([(cx+math.cos(a+e_)*r_,cy+math.sin(a+e_)*r_) for e_,r_ in((-d*.4,r0),(d*.4,r0),(d,r1),(-d,r1))]);cv2.fillPoly(B,[np.round(P/4*16).astype('int32')],int(150+100*math.sin(j*1.9+t*2.3)),cv2.LINE_AA,4)
    q=cv2.resize(cv2.GaussianBlur(B,(0,0),4),(LARG,ALT)).astype('float32')[...,None]/255*f;tl+=q*np.array(cor,'float32')
FH=('folha0','folha1','folha2','folha3')
@plano
def porque(tl,t,q,u,i): # e por que fumaça?
    fundo(tl,F2,(.96,.98,1.08),u);clareia(tl,640,800,560,(230,236,255),.18);moca(tl,'desconfiada',BM[i],1.20+.05*u,(600,1010),t,i,2-3*u);aroma(tl,[(-160,1420),(60,1330),(190,1180),(90,980),(210,780),(150,590),(330,430)],t,FUM,92,min(1,.45+.9*q),0,28,1.8,.90,0.)
def pessoa(tl,n,x,y,h,t,luz=1.,ex=1): # alguém do terreiro, de pé; (x,y) = pés
    a=GTE[n];s=h/a.shape[0]*(1+.003*math.sin(t*2+n));cola(tl,np.clip(a*np.append(np.array((luz,)*3 if isinstance(luz,(int,float)) else luz,'float32'),1),0,255),x,y,s,.5*math.sin(t*1.3+n),1,ex=ex,ancora=(a.shape[1]/2,a.shape[0]-6))
@plano
def limpa(tl,t,q,u,i): # no terreiro, a fumaça limpa: ela passa e leva o peso embora
    a=W(8,2)-.10;k=ss(a+.10,W(8,4)+.10,t);fundo(tl,F4,tuple(lerp(x,y,k) for x,y in zip((.62,.60,.68),(1.04,.98,.90))),u);clareia(tl,540,860,700,(255,224,160),.06+.26*k);pes(tl,540,1800,240,36,.55);pessoa(tl,2,540,1806,1420,t,lerp(.74,1.04,k))
    r=np.random.default_rng(4);B=[]
    for j in range(26): # o peso: uma nuvem escura nos ombros, que a fumaça empurra para fora
        g,h_,c_=r.random(3);w=2*math.pi*(j*.382);m=sai(min(1,max(0,k*1.5-.5*g)));x=540+(210+70*h_)*math.cos(w)+900*m;y=760+(150+60*c_)*math.sin(w)-260*m;s=(86+44*g)*(1-m)
        if s>4:B.append((x+8*math.sin(t*2+j),y+8*math.cos(t*1.7+j),s))
    B and fofo(tl,B,.86,(52,46,62),(30,30,34),t);v=min(1,max(0,t-a)/.95)
    if v>0:
        for j,(dy,l,at) in enumerate(((0,118,0),(-250,92,.10),(230,96,.18))):w=min(1,max(0,t-a-at)/.85);aroma(tl,[(-220,1220+dy),(60,1120+dy),(280,960+dy),(480,1010+dy),(690,860+dy),(900,900+dy),(1300,720+dy)],t,FUM,l,min(1,1.5*w),max(0,1.9*w-.9),30,1.8,.92,j*1.7,ponta=False)
    e=t-W(8,4)
    if e>-.05:halo_=np.zeros((ALT,LARG,4),'float32');pessoa(halo_[...,:3],2,540,1806,1420,t);poeira(tl,t,6,40,(180,500,900,1500),(0,-120),(3,8),ORO,.95*ss(-.05,.25,e));[estrela(tl,540+dx,y_,46*(1-min(1,max(0,e-.05*j)/.6)),t*80+50*j) for j,(dx,y_) in enumerate(((-250,640),(260,760),(-220,1120),(230,1240))) if 0<e-.05*j<.6]
@plano
def faco(tl,t,q,u,i): # e o que eu faço?
    fundo(tl,F1,(.96,.94,.96),u);clareia(tl,560,820,560,(255,230,180),.16);moca(tl,'animada',BM[i],1.14+.05*u,(560,980),t,i,1.5*math.sin(t*2.3))
JZ=.905 # a janela, por dentro
def janela(tl,t,z,cx,cy,h,luz=(.78,.82,.98)):
    m=z*JZ;q=np.zeros_like(tl);p=1+(z-1)*1.9;rx,ry=795,900;k_=.86*p;ox,oy=z*(655*JZ-cx-21)+540,z*(900*JZ-cy)+960
    vx,vy=z*((248+990)/2*JZ-21-cx)+540+140*p*(1-.0),z*(930*JZ-cy)+960+60*p
    M=np.float32([[k_,0,vx-k_*rx],[0,k_,vy-k_*ry]]);q[:]=cv2.warpAffine(CG['rua'],M,(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);clareia(q,vx,vy,230*p,(255,206,110),.34);cola(q,X['lua'],vx-250*p,vy-430*p,.28*p,0)
    P=[(vx+20,vy-10),(vx-60*p,vy-130*p),(vx-170*p,vy-70*p),(vx-230*p,vy+110*p),(vx-120*p,vy+260*p),(vx-240*p,vy+430*p)];aroma(q,P,t,FUM,50*p,min(1,h*1.6),0,14*p,1.6,.86,0.,ponta=False)
    M=np.float32([[m,0,540-z*(cx+21)],[0,m,960-z*cy]]);a=cv2.warpAffine(CG['janela'],M,(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);a[...,:3]*=np.array(luz,'float32');k=a[...,3:]/255;tl[:]=q*(1-k)+a[...,:3]
    if h>.55:x,y=P[-1];aroma(tl,[(x+40*p,y-90*p),(x-10*p,y+20*p),(x+90*p,y+130*p),(x-60*p,y+300*p),(x+150*p,y+470*p),(x-20*p,y+700*p)],t,FUM,84*p,min(1,(h-.55)*2.4),0,24,1.7,.92,0.);
    return vx,vy
@plano
def janela_(tl,t,q,u,i): # um: confere a janela. pode vir de fora: a fumaça sai da casa do vizinho
    v=ss(W(10,4)-.20,C['agradece'],t);z=1.0+.05*u+.42*v;h=ss(W(10,1)-.20,W(10,3)+.30,t);x,y=janela(tl,t,z,lerp(540,600,v),lerp(960,900,v),h);e=t-W(10,4)+.02
    if e>0:clareia(tl,x,y,360,(255,220,130),.34*math.exp(-e/.5)+.12)
    selo(tl,t,1,W(10)-.04)
@plano
def agradece(tl,t,q,u,i): # dois: agradece a proteção: eles atrás dela, feitos de fumaça
    p=ss(W(11,1)-.10,W(11,1)+.50,t);fundo(tl,F4,(.80,.76,.78),u);clareia(tl,540,820,760,(255,216,140),.16+.20*p)
    for x,y_ in((exu('some',.43,(232,690-24*p),t,luz=(1.12,1.04,.84)),0),(dama('sorri',0,.74,(864,700-24*p),t+1,luz=(1.10,1.02,.84)),1)): # os dois atrás dela, na luz
        if y_:g_=np.clip((1230-_gy)/330,0,1)[...,None];x=x*g_
        x=fantasma(x,t,FOU,.30+.62*p,(232 if not y_ else 864,690));halo(tl,x,(255,226,160),.75*p,46);poe(tl,x*(.80*p))
    moca(tl,'impressionada',0,1.06+.05*u,(520,1170),t*.8,i,-1+2*u);poeira(tl,t,4,34,(60,300,1020,1500),(0,-70),(3,8),ORO,.9*p);e_=t-W(11)+.04;e_>-.02 and p<.98 and solta(tl,X['e2'],t,W(11)-.04,176,420-60*p,1.,-6+2*math.sin(t*3),.9,10,1-p)
DV=(4,6,7,11,12,14,18,19,21,25,27,29) # dias em que o cheiro voltou
CLARO,SOMBRA,TRACO=(np.array(c,'float32') for c in((226,231,240),(132,143,164),(34,39,52)))
def bafo(tl,B,al=.97): # fumaça de gibi: bolinhas com um contorno só
    B=[b for b in B if b[2]>1.5]
    if not B or al<=.02:return
    x0=max(0,int(min(x-r for x,y,r in B))-40);x1=min(LARG,int(max(x+r for x,y,r in B))+40);y0=max(0,int(min(y-r for x,y,r in B))-40);y1=min(ALT,int(max(y+r for x,y,r in B))+40)
    if x1-x0<8 or y1-y0<8:return
    m,c,l=(np.zeros((y1-y0,x1-x0),'uint8') for _ in range(3))
    for x,y,k in B:x-=x0;y-=y0;p=(int(x*8),int(y*8));cv2.circle(m,p,int((k+min(6,k*.35))*8),255,-1,cv2.LINE_AA,3);cv2.circle(c,p,int(k*8),255,-1,cv2.LINE_AA,3);cv2.circle(l,(int((x-k*.16)*8),int((y-k*.22)*8)),int(k*.74*8),255,-1,cv2.LINE_AA,3)
    f=lambda q,s=0:((cv2.GaussianBlur(q,(0,0),s) if s else q).astype('float32')/255)[...,None];M,C_,L_=f(m),f(c),f(l,2);q=tl[y0:y1,x0:x1];q*=1-M*al;q+=M*al*TRACO;k=C_*al;q*=1-k;q+=k*(SOMBRA*(1-L_)+CLARO*L_)
@plano
def volta(tl,t,q,u,i): # três: só você sente (os outros não), e volta sempre?
    a=W(12,4)-.14
    if t<a:
        fundo(tl,F1,(.88,.90,1.0),u);clareia(tl,540,860,520,(255,226,170),.20);pessoa(tl,0,176,1890,1360,t,.74);pessoa(tl,1,920,1890,1420,t,.74);X_,Y_=548,1080;z=1.04+.05*u;f_=max(0,math.sin((q-.2)*5))**1.2;x=nova('cheira',z,(540,780),(X_,Y_),t,-2,-2.5-3*f_,dict(ombE=(0,-14*f_),ombD=(0,-14*f_),topo=(0,-6*f_)));poe(tl,x);aroma(tl,[(-180,1800),(60,1700),(170,1540),(80,1380),(200,1250),(340,1170),(X_-42*z,Y_+30*z)],t,FUM,78,min(1,.5+.9*q),0,22,1.8,.92,0.)
    else:
        e=t-a;fundo(tl,F3,(.92,.94,1.02),u);clareia(tl,540,820,620,(255,236,200),.20);s=1.12*pula(e+.03,.14,.14);x0,y0,g=560,860,-2.;cola(tl,CG['cal'],x0,y0,s,g);w,h=820,860;gr=math.radians(g)
        for j,d in enumerate(DV):
            ee=e-.16-.085*j
            if ee>0:n=d-1+5;c_,l=n%7,n//7;dx,dy=(76+c_*111-w/2)*s,(300+l*98-h/2)*s;x=x0+dx*math.cos(gr)-dy*math.sin(gr);y=y0+dx*math.sin(gr)+dy*math.cos(gr);k=pula(ee,.12,.20);bafo(tl,[(x-20*k,y+8*k,25*k),(x+20*k,y+9*k,23*k),(x+1*k,y-13*k+2*math.sin(t*5+j),28*k)],.96)
    selo(tl,t,3,W(12)-.04,150 if t>=a else 176,330 if t>=a else 420)
_th=np.linspace(0,math.pi,120);HX=16*np.sin(_th)**3;HY=-(13*np.cos(_th)-5*np.cos(2*_th)-2*np.cos(3*_th)-np.cos(4*_th));_d=np.r_[0,np.cumsum(np.hypot(np.diff(HX),np.diff(HY)))];_d/=_d[-1]
def coracao(tl,t,h1,h2,cx=540,cy=880,R=21.,s=1.): # metade estetoscópio, metade guia
    R=R*s;L=lambda P,cor,l:cv2.polylines(tl,[np.round(np.array(P)*16).astype('int32')],False,cor,max(1,int(l*s)),cv2.LINE_AA,4);pe=(cx,cy+17*R);to=(cx,cy-5*R)
    for ex in(-1,1): # os dois canos que vão para os ouvidos
        P=curva([(cx,to[1]),(cx+ex*6*s,to[1]-90*s),(cx+ex*96*s,to[1]-210*s),(cx+ex*92*s,to[1]-330*s),(cx+ex*52*s,to[1]-384*s)],False,16);L(P,TINTA,34);L(P,(176,186,198),18);L([(x-4*s,y) for x,y in P],(232,238,244),5);x,y=P[-1];cv2.circle(tl,(int(x),int(y)),int(25*s),TINTA,-1,cv2.LINE_AA);cv2.circle(tl,(int(x),int(y)),int(16*s),(70,84,112),-1,cv2.LINE_AA)
    if h1>.01:n=max(3,int(np.searchsorted(_d,h1)));P=[(cx-HX[k]*R,cy+HY[k]*R) for k in range(min(n+1,120))];L(P,TINTA,52);L(P,(44,86,140),34);L([(x+6*s,y-6*s) for x,y in P],(126,170,214),7)
    if h2>.01:
        N_=19
        for k in range(N_):
            f=(k+.45)/N_;e=(h2-f*.86)/.14
            if e>0:j=np.interp(f,_d,np.arange(120));x,y=cx+np.interp(j,np.arange(120),HX)*R,cy+np.interp(j,np.arange(120),HY)*R;r=31*s*pula(min(e*.16,.4),.12,.20);cv2.circle(tl,(int(x*8),int(y*8)),int((r+7*s)*8),TINTA,-1,cv2.LINE_AA,3);cv2.circle(tl,(int(x*8),int(y*8)),int(r*8),((252,248,238),(252,248,238),(252,248,238),(66,124,196))[k%4],-1,cv2.LINE_AA,3);cv2.circle(tl,(int((x-r*.3)*8),int((y-r*.34)*8)),int(r*.26*8),(255,255,255),-1,cv2.LINE_AA,3)
    if h1>.94:e=min(1,(h1-.94)/.06);x,y=int(pe[0]),int(pe[1]);[cv2.circle(tl,(x,y),int(r*s*e),c,-1,cv2.LINE_AA) for r,c in((92,TINTA),(80,(196,206,216)),(60,TINTA),(53,(236,241,246)),(24,(206,216,226)))]
@plano
def medico(tl,t,q,u,i): # procura um médico
    chao(tl,'ceu',t,2*math.sin(t*.6),1.03,540,900,1.0);clareia(tl,540,860,620,(255,255,250),.24);coracao(tl,t,sai(min(1,max(0,q-.02)/.62)),0,540,900,20.5,1+.02*u);solta(tl,OTO,t,C['medico']+.26,540,308,1.0,-2,.5,5)
@plano
def fe(tl,t,q,u,i): # cuidar do corpo também é fé: a outra metade do coração é a guia
    k=ss(0,.5,q);chao(tl,'ceu',t,2*math.sin(t*.6),1.03,540,900,1.0);S_=np.zeros_like(tl);chao(S_,'mel',t,3*math.sin(t*.6),1.03,540,900,1.0);tl*=1-k;tl+=S_*k;a=W(13,3)-.10;h=ss(W(13)-.12,a+.10,t);b=sum(math.exp(-(t-v)/.12)*(t>=v) for v in(a+.12,a+.40,a+.98,a+1.26));clareia(tl,540,900,760,(255,236,170),.24+.22*min(1,b));coracao(tl,t,1.,h,540,900,20.5,1.02+.05*min(1.,b));poeira(tl,t,8,50*1,(40,300,1040,1500),(0,-110),(3,9),(255,240,190),.95*ss(.3,.9,q))
    solta(tl,OTO,t,C['medico']+.26,540,308-560*ss(.0,.30,q),1.0,-2,.5,0)
def cenaf(tl,t,q,u,i): # de dia ou de madrugada? a mesma cozinha, metade no sol e metade na lua
    A=np.zeros_like(tl);c=cam(600,1000,1.18+.04*u);cozinha(A,c,t*0,1.16,(1.06,1.0,.86),0);clareia(A,230,620,560,(255,226,140),.34);cozinha(tl,c,t,.52,(.74,.84,1.22),.0);clareia(tl,880,620,460,(170,196,255),.26);m=np.clip((lerp(610,470,1)*0+(560-(_gy-960)*.10)-_gx)/3+.5,0,1)[...,None];tl[:]=A*m+tl*(1-m)
    P=[(560+96,-10),(560-106,1930)];cv2.line(tl,P[0],P[1],TINTA,26,cv2.LINE_AA);cv2.line(tl,P[0],P[1],(255,248,232),12,cv2.LINE_AA);cola(tl,X['sol'],196,640+8*math.sin(t*1.6),.30,10*math.sin(t*.8));cola(tl,X['lua'],892,640-8*math.sin(t*1.6),.40,-4+3*math.sin(t*.9))
    aroma(tl,[(-180,1330),(80,1250),(300,1370),(540,1290),(780,1390),(1000,1270),(1260,1340)],t,FUM,84,1.,0,26,1.8,.90,0.,ponta=False)
    x=MN.figura('desconfiada',0,1.02+.02*u,(550,1110),1.5*math.sin(t*1.4),0,t);x[...,:3]*=(np.array((1.06,1.0,.90),'float32')*m+np.array((.62,.70,.98),'float32')*(1-m));poe(tl,np.clip(x,0,255))
@plano
def fim(tl,t,q,u,i):
    cenaf(tl,t,q,u,i);s=(t-(D-.52))/.50
    if s>0: # a fumaça cresce, toma a tela e o cheiro começa de novo
        A=np.zeros_like(tl);cena0(A,0,0,1);y=lerp(ALT+420,-520,min(1,s)**1.1);X_=_gx[0];cr=y+70*np.sin(X_/160+t*4)+44*np.sin(X_/71-t*3);m=np.clip((_gy-cr[None]-300)/70,0,1)[...,None];tl[:]=tl*(1-m)+A*m;B=[]
        for k in range(16):xx_=k/15*1180-50;B+=[(xx_,y+40*math.sin(k*2.1)+60,150+40*math.sin(k*1.7)),(xx_+30,y+250+30*math.sin(k*1.3),170)]
        nuvem(tl,B,FUM)
def nuvem(tl,B,cor): # nuvem de gibi com um contorno só
    M=np.zeros((ALT//2,LARG//2),'uint8');[cv2.circle(M,(int(x*8),int(y*8)),max(1,int(r*8)),255,-1,cv2.LINE_AA,4) for x,y,r in B];d=cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)));L_=np.zeros_like(M);[cv2.circle(L_,(int((x-r*.12)*8),int((y-r*.16)*8)),max(1,int(r*.74*8)),255,-1,cv2.LINE_AA,4) for x,y,r in B];U=lambda z:cv2.resize(z,(LARG,ALT),interpolation=cv2.INTER_LINEAR).astype('float32')[...,None]/255
    for m,c_ in((d,TINTA),(M,cor[0]),(cv2.GaussianBlur(L_,(0,0),5),cor[1])):k=U(m);tl*=1-k;tl+=k*np.array(c_,'float32')
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=TN.NOMES[k];f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    if n=='abre':cola(tl,TIT,540,336,1+.04*math.exp(-t/.09)*math.cos(t*30),-1.6)
    if n=='fim':
        q=t-a;s=(t-(D-.52))/.50;y=lerp(ALT+420,-520,min(1,max(0,s))**1.1);tr=s>0 and y+260<336
        if not tr:
            solta(tl,PERG,t,a+.12,540,336,1+.012*math.sin(t*5),-1.6,.5,6);e=q-2.9
            if e>0 and y>1500:cola(tl,MANDA,540,1500,.98*pula(e+.02,.16,.2)*(1+.012*math.sin(t*7)),1.2)
        else:cola(tl,TIT,540,336,1.04,-1.6)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z and not(n=='fim' and x>E(14)):carimba(tl,im,t,x,540,y,0,.16 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(n,round(c,2)) for n,c in zip(TN.NOMES,CORT)])
