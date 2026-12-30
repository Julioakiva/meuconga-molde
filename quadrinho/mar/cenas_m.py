# ---------- as 21 cenas do mar ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
def halo_(tl,im,x,y,s,giro,cor=(255,214,110),f=.9,r=26): # peça com luz em volta
    h,w=im.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),-giro,s);M[0,2]+=x-w/2;M[1,2]+=y-h/2;q=cv2.warpAffine(im,M,(LARG,ALT),flags=cv2.INTER_LINEAR);halo(tl,q,cor,f,r);poe(tl,np.clip(q,0,255))
PS=.62;QD=(.30,.92,1.54) # quando ele cai na água
def splash_(tl,k,x,y,esc,e,dur=.5): # respingo que abre e some
    if 0<=e<dur:u=e/dur;cola(tl,X[f'resp{k}'],x,y+60*u*u,esc*(.55+.45*sai(u*2.2)),0,1-ss(.55,1,u),1,(.72+.28*sai(u*2.4))*(1-.35*u),ancora=(1000,905))
def gotas(tl,e,x,y,n,seed,v=900,g=2300,abre_=1.2,s=1.): # pingos arremessados
    if not 0<e<.95:return
    r=np.random.default_rng(seed)
    for k in range(n):
        a,b,c_=r.random(3);A=-math.pi/2+(a-.5)*2*abre_;q=v*(.45+.8*b);X_,Y_=x+math.cos(A)*q*e,y+math.sin(A)*q*e+.5*g*e*e
        if Y_<ALT+30:gota(tl,X_,Y_,s*(.22+.26*c_)*(1-.4*e),math.atan2(math.cos(A)*q,-(math.sin(A)*q+g*e))*.9,1)
def cena0(tl,t,i,b=None): # ele pula a bacia no meio da sala
    e=((t-QD[0])%PS)/PS;d=((t-QD[0])%PS);n=max(0,min(2,int(math.floor((t-QD[0])/PS+1e-6)))) if t>=QD[0] else -1;h=tranco(t,QD[n],12) if 0<=t-QD[max(0,n)]<.4 and n>=0 else (0,0);sala(tl,0,1.03,540,960,540+h[0],960+h[1]);x,y=540+h[0],1700+h[1]
    pes(tl,540,1830,420,50,.45);bacia_(tl,x,y+10,.80,1.2*math.sin(t*19)*math.exp(-d/.2));H=165*4*e*(1-e);am=max(0,1-d/.08)*.05 if t>=QD[0]-.02 else 0;z=.39
    moco(tl,'sus' if e>.18 else 'nor',z,(540+h[0],1656-H-885+30*am+h[1]),t,i,b,giro=3.5*math.sin(t*5.1),palma=1.,passo=1.0*math.sin(math.pi*e)*(1 if n%2 else -1));bacia_(tl,x,y+10,.80,1.2*math.sin(t*19)*math.exp(-d/.2),1)
    splash_(tl,n%2,x,1668+h[1],1.05,d,.52);gotas(tl,d,x,1600,18,n+3,1250)
@plano
def abre(tl,t,q,u,i): # pulei sete ondas na bacia!
    cena0(tl,t,i);n=max((k for k in range(3) if t>=QD[k]),default=-1)
    if n>=0:e=t-QD[n];cola(tl,NUM[5+n],900,880,.74*(1+.5*math.exp(-e/.07)),8+3*math.sin(t*7))
@plano
def bacia(tl,t,q,u,i): # na bacia?!
    chao(tl,'azul',t,4*t,1.08,540,900);riscos(tl,t,(540,980),(500,680),84,.018,cor=(8,50,70),forca=.36);ogo(tl,'desafia',BO[i],1.16+.07*u,(585,440),(540,1080),t,i,0,-2+5*ss(.05,.3,q));s=sai(q/.16);y=430-500*(1-s);bacia_(tl,540,y,.62,5*math.sin(t*7));[gota(tl,(330,470,650,770)[k],y+120+((t*620+k*170)%420),.42,0,1) for k in range(4)]
@plano
def minas(tl,t,q,u,i): # moro em Minas!
    chao(tl,'mel',t,-4*t,1.08,540,800);z=.90+.04*u;x0,y0=520,760;v=sai(q/.16);cola(tl,X['mapa'],x0,y0,z*(.86+.14*v),-1);px,py=x0+(MI[0]-500)*z,y0+(MI[1]-500)*z;a=W(2,2)-.18;pino_(tl,px,py,.92,t,a);e=t-a-.12;e>0 and aneis(tl,e,px,py,(255,250,230),60,900,.36);solta(tl,PMG,t,a+.14,px-250,py-26,1.0,-4,.6,6);moco(tl,'nor',.86,(270,1290+300*(1-v)),t,i,palma=.6)
@plano
def cade(tl,t,q,u,i): # cadê o mar?! só tem morro
    morros(tl,t,0,70*math.sin(t*6),0);s=1 if q<.34 else -1;moco(tl,'esq' if s>0 else 'lad',1.02+.05*u,(540,1010),t,i,giro=2*s,cab=-9*s*ss(0,.10,q if q<.34 else q-.34),palma=.2)
    for k,(x,y,r,s_) in enumerate(((150,640,-16,.62),(930,600,14,.74),(130,1040,-8,.5))):solta(tl,INT,t,C['cade']+.10+.10*k,x,y,s_,r+6*math.sin(t*6+k),.7)
@plano
def molhou(tl,t,q,u,i): # molhou a sala toda, moço: a sala virou piscina, e ele navega na bacia
    sala(tl,0,1.10,560,900);y=1230-60*u;b=12*math.sin(t*3);r=5*math.sin(t*2.6);xb=770-90*u;tl*=np.array((.90,.95,1.0),'float32')
    cola(tl,X['barco'],150+30*u,y-60+10*math.sin(t*2.8),.34,-8+6*math.sin(t*2.4));bacia_(tl,xb,y+40+b,.46,r);moco(tl,'tri',.205,(xb+4*r,y+34+b-470),t,i,0,giro=r*1.4,palma=.3);bacia_(tl,xb,y+40+b,.46,r,1)
    e=(t-C['molhou']-.35)/.75
    if 0<e<1:cola(tl,X['peixe'],420+230*e,y+10-430*4*e*(1-e)*.8,.62,-46+110*e,1,-1,1)
    agua_(tl,y+70,t,(64,146,204),.72,16);cola(tl,X['chinelo'],930-40*u,y+150+10*math.sin(t*3.3),.60,12+8*math.sin(t*2.2));cola(tl,X['chinelo'],108+40*u,y+260+10*math.sin(t*2.9+1),.60,-30+8*math.sin(t*2.6))
    a=W(3,4)-.04;ogo(tl,'desafia',BO[i],1.0+.04*u,(585,440),(360,1180+b*.5),t,i,0,2.5*math.sin(t*3.4),jab=.7*ss(a-.04,a+.05,t)*(1-ss(a+.3,a+.5,t)));agua_(tl,1640,t+1,(70,152,210),.66,18,190,0)
@plano
def escuta(tl,t,q,u,i): # e Iemanjá me escuta daqui?
    sala(tl,1,1.62+.06*u,330,640,300,760);clareia(tl,300,700,520,(150,180,255),.16);moco(tl,'tri',1.02+.05*u,(700,1000),t,i,giro=-1.5+1.5*u,cab=-7+2*math.sin(t*2),palma=.12,luz=(.80,.84,1.04));poeira(tl,t,4,16,(60,360,760,1100),(0,-40),(3,7),PRATA,.6)
@plano
def longe(tl,t,q,u,i): # mãe escuta de longe: a voz dele chega como luz, por cima do mar
    ceu_ie(tl,t,1120);feixes(tl,t,560,560,16,.55,(78,96,116),seed=.2);z=1.08+.07*u;fo,p0=(562,343),(610,600-8*u);x=ie(t,z,fo,p0,bracos=.5*ss(.3,1.2,q));halo(tl,x,(206,230,255),.95,70);poe(tl,x);clareia(tl,560,900,560,(214,234,255),.16)
    n=26;v=ss(.02,.62,q);P=[(lerp(-60,470,s),1240-640*s+70*math.sin(s*7-t*5)*(1-s)) for s in np.linspace(0,1,n)][:max(2,int(n*v))];Q=[np.round(np.array(P)*16).astype('int32')];B=np.zeros((ALT,LARG),'uint8');cv2.polylines(B,Q,False,255,22,cv2.LINE_AA,4);g=cv2.resize(cv2.GaussianBlur(cv2.resize(B,(LARG//4,ALT//4)),(0,0),6),(LARG,ALT)).astype('float32')[...,None]/255;tl+=g*np.array((255,214,120),'float32')*.9;m=B.astype('float32')[...,None]/255*.9;tl*=1-m;tl+=m*np.array((255,244,206),'float32')
    for k in range(9):s=(k/9+t*.55)%1;s<v and estrela(tl,lerp(-60,470,s),1240-640*s+70*math.sin(s*7-t*5)*(1-s),34*(1+.4*math.sin(t*9+k)),t*60+k*30)
    for k in range(3):e=q-.62-.30*k;0<e<.7 and cv2.ellipse(tl,(500,590),(int(50+190*e),int(70+230*e)),0,110,250,(255,236,180),max(2,int(13*(1-e/.7))),cv2.LINE_AA)
@plano
def faco(tl,t,q,u,i): # e o que eu faço, então?
    chao(tl,'agua',t,4*t,1.08,540,900,(.86,.94,1.0));riscos(tl,t,(540,900),(500,660),84,.016,cor=(20,90,130),forca=.32);k=sai(q/.12);moco(tl,'tri' if t<W(6,5)-.05 else 'nor',(1.18+.07*u)*(.92+.08*k),(540,960),t,i,giro=1.5*math.sin(t*3),palma=.7)
def numero_(tl,n,t,t0,x=176,y=430):solta(tl,X[f'n{n}'],t,t0,x,y,1.02,-6+3*math.sin(t*4),.8,8)
@plano
def copo(tl,t,q,u,i): # 1: um copo de água
    a=C['copo'];n=.06+.62*ss(a+.05,a+.95,t);chao(tl,'azul',t,-4*t,1.08,540,820);clareia(tl,560,820,620,(200,236,255),.22);mesa(tl,1430);x,y,z=560,1452,.80+.03*u;copo_(tl,VG,x,y,z,t,n);X_,Y0=no_copo(VG,x,y,z,668,196);Y1=no_copo(VG,x,y,z,668,1702-1202*n)[1]
    if q<1.0:jato(tl,X_,-30,min(Y0,-30+3600*q),34*z,t);q>.14 and respingo(tl,X_,Y1,t,8,3,300)
    numero_(tl,1,t,a+.06)
@plano
def flor(tl,t,q,u,i): # 2: uma flor branca
    a=C['flor'];chao(tl,'verde',t,4*t,1.08,540,820);clareia(tl,560,760,620,(240,255,230),.20);mesa(tl,1430);k=sai(min(1,q/.34));copo_(tl,VG,560,1452,.66+.02*u,t,.68,max(.001,k));e=q-.30;0<e<.5 and (respingo(tl,560,900,t,7,5,320),[estrela(tl,560+260*math.cos(j*1.3),560+230*math.sin(j*1.3),64*math.sin(math.pi*e/.5),30*j) for j in range(5)]);numero_(tl,2,t,a+.06)
@plano
def conversa(tl,t,q,u,i): # 3: e uma conversa
    a=C['conversa'];chao(tl,'mel',t,-4*t,1.08,540,820);b=int((t*5.2)%1<.55);moco(tl,'nor',.98+.03*u,(330,900),t,i,b,cab=4,palma=.5);mesa(tl,1500);copo_(tl,VG,830,1530,.46,t,.68,1);k=pula(q-.06,.16,.2)
    if k>0:cola(tl,X['balao'],700,470,.98*k,1.5*math.sin(t*3));cola(tl,X['coracao'],708,440,.36*k*(1+.07*math.sin(t*9)),4*math.sin(t*4))
    numero_(tl,3,t,a+.06,150)
@plano
def soisso(tl,t,q,u,i): # só isso?!
    chao(tl,'fogo',t,5*t,1.08,540,860);riscos(tl,t,(540,880),(470,620),90,.02,cor=(120,40,8),forca=.44);k=sai(q/.10);moco(tl,'sus',(1.52+.09*u)*(.90+.10*k),(540,900),t,i,giro=1.5*math.sin(t*9)*math.exp(-q/.3),palma=.2,dy=-10*math.exp(-q/.1))
@plano
def coracao(tl,t,q,u,i): # ela olha o coração
    chao(tl,'vinho',t,3*t,1.08,540,620);b=.5+.5*math.sin(t*8.4);k=pula(q-.05,.18,.2);clareia(tl,540,600,560,(255,150,120),.34+.10*b);k>0 and halo_(tl,X['coracao'],540,620,(.86+.07*b)*k,3*math.sin(t*3),(255,214,150),1.2,44);ogo(tl,'terno',BO[i],1.02+.05*u,(580,440),(540,1290),t,i,0,3*math.sin(t*2.6))
@plano
def onda(tl,t,q,u,i): # não o tamanho da onda
    tl[:]=F1*.96;a=W(9,5)-.06;b_=W(9,8);k=sai(min(1,q/.40));c=ss(b_-.10,b_+.34,t);y=lerp(1500,560,k)+1000*c;clareia(tl,540,380,420,(214,232,255),.22);h=tranco(t,a,12)
    cola(tl,X['onda1'],560-60*math.sin(t*2),y+40,1.16,-3+2*math.sin(t*2.2),1,-1,1.2,ancora=(750,205));cola(tl,X['onda0'],540+70*math.sin(t*2.4)+h[0],y+190+h[1],1.24,3*math.sin(t*2.2),1,1,1.3,ancora=(750,205));t<b_+.2 and solta(tl,X['xis'],t,a,540,y+620,.94*(1-ss(b_-.05,b_+.18,t)),-4,.8,12)
    b=.5+.5*math.sin(t*8.4);halo_(tl,X['coracao'],540,lerp(420,760,c),lerp(.42,.86,c)*(1+.06*b),4*math.sin(t*3),(255,226,150),1.3,44);cola(tl,X['onda2'],540,1640+10*math.sin(t*3),1.0,0,1,1,1.1,ancora=(750,205))
def mesinha(tl,t,x=838,y=1432,s=.50,onda_=0.,luz=(.78,.84,1.04),V=None):copo_(tl,V or VG,x,y,s,t,.68,1,onda_,luz)
@plano
def odoya(tl,t,q,u,i): # odoyá, minha mãe! de noite, na mesa da sala
    f=ss(.2,1.6,q);sala(tl,1,1.30+.05*u,300,600,270,640);clareia(tl,250,600,520,(170,196,255),.20);moco(tl,'nor',1.02+.04*u,(470,890+6*math.sin(t*1.6)),t,i,cab=-3+4*f,giro=-.8,palma=.05,luz=(.84,.88,1.06));mesa(tl,1440,(.52,.54,.78));mesinha(tl,t);clareia(tl,838,1150,330,(170,214,255),.30+.06*math.sin(t*3));poeira(tl,t,9,22,(60,420,1000,1420),(0,-50),(3,8),PRATA,.75)
@plano
def olha(tl,t,q,u,i): # olha eu aqui em Minas! a casinha acesa no meio dos morros
    morros(tl,t,1,20*u,40*u,1.0);x,y=560,1150+34*u;s=.92+.06*u;v=ss(.10,1.0,q);clareia(tl,x+20,y+40,420,(255,214,120),.42);cola(tl,X['casa'],x,y,s,0);p=abs(math.sin(t*8.5));moco(tl,'nor',.125,(x-250,y+96-24*p-124),t,i,palma=1.,giro=4*math.sin(t*8.5),luz=(.96,.92,.94))
    n=24;P=[(x-250+(1130-x+250)*w**1.1,y-150-(620*math.sin(w*2.3))) for w in np.linspace(0,1,n)][:max(2,int(n*v))];B=np.zeros((ALT,LARG),'uint8');cv2.polylines(B,[np.round(np.array(P)*16).astype('int32')],False,255,16,cv2.LINE_AA,4);g=cv2.resize(cv2.GaussianBlur(cv2.resize(B,(LARG//4,ALT//4)),(0,0),6),(LARG,ALT)).astype('float32')[...,None]/255;tl+=g*np.array((255,214,120),'float32')*.9;m=B.astype('float32')[...,None]/255*.85;tl*=1-m;tl+=m*np.array((255,244,206),'float32')
    X_,Y_=P[-1];estrela(tl,X_,Y_,74+14*math.sin(t*20),t*90)
@plano
def sobe(tl,t,q,u,i): # silêncio: a ondinha sobe dentro do copo
    e=t-SOBE;k=ss(0,1.0,e);sala(tl,1,2.1,240,600,250,520);tl*=.62;clareia(tl,560,900,640,(120,176,255),.18+.30*k);mesa(tl,1500,(.46,.50,.76));w=k*(1+.10*math.sin(t*7));z=.92+.10*ss(0,1.4,q);copo_(tl,VG,560,1524,z,t,.52,1,w,(lerp(.72,1.0,k),lerp(.80,1.0,k),1.06));clareia(tl,560,980,420,(150,206,255),.26*k)
    if e<.05:[cv2.ellipse(tl,(560,int(no_copo(VG,560,1524,z,668,1702-1202*.52)[1]+20)),(int(40+240*v),int(10+36*v)),0,0,360,(230,244,255),max(1,int(8*(1-v))),cv2.LINE_AA) for v in((q*2.4)%1,(q*2.4+.5)%1)]
    a=SOBE+.86;X_,Y_=no_copo(VG,560,1524,z,668,300);t>a and (splash_(tl,0,X_,Y_+30,.62,t-a,.6),gotas(tl,t-a,X_,Y_,16,5,820,2300,1.0,.9));poeira(tl,t,12,30,(120,260,960,1480),(0,-90),(3,9),PRATA,.85*k);tl*=VIN**.4
@plano
def fez(tl,t,q,u,i): # o copo fez onda!
    a=W(11,2)-.05;h=tranco(t,a,14);sala(tl,1,1.62,330,640,300,700);clareia(tl,800,1100,620,(150,206,255),.30);k=sai(q/.12);moco(tl,'lad',(1.06+.06*u)*(.93+.07*k),(400+h[0],880+h[1]),t,i,giro=2*math.sin(t*8)*math.exp(-max(0,t-a)/.3),cab=5,palma=.4,luz=(.92,.97,1.10));mesa(tl,1440,(.56,.60,.84));w=.92+.12*math.sin(t*7);copo_(tl,VG,820,1466,.56,t,.52,1,w,(1.0,1.0,1.05));X_,Y_=no_copo(VG,820,1466,.56,668,300);d=(t-C['fez'])%.62;splash_(tl,int((t-C['fez'])/.62)%2,X_,Y_+20,.44,d,.5);gotas(tl,d,X_,Y_,10,int((t-C['fez'])/.62)+2,700,2300,1.1,.8)
@plano
def ouviu(tl,t,q,u,i): # ela ouviu: Iemanjá aparece na luz, atrás dele
    tl[:]=F1*.92;feixes(tl,t,540,520,16,.50,(78,96,116),seed=.2);k=ss(0,.45,q);z=.84+.04*u;x=ie(t,z,(562,343),(540,330),bracos=.7*k)*(.30+.70*k);halo(tl,x,(206,230,255),.95*k,70);poe(tl,x);perolas(tl,t,z,(562,343),(540,330),7,k);ogo(tl,'terno',BO[i],.94+.05*u,(580,440),(540,1300),t,i,0,3*math.sin(t*2.2),luz=(.98,.98,1.04));petalas_(tl,t,8,4,.9*k)
CID=((MI,.0),((420,330),.14),((560,520),.24),((330,560),.34),((640,360),.44),((760,470),.54),((610,730),.64),((520,650),.74),((830,380),.84),((240,300),.94),((560,870),1.04)) # alfinetes no mapa
def mapa_(tl,t,t0,x0,y0,z,al=1.): # os alfinetes vão caindo pelo Brasil
    cola(tl,X['mapa'],x0,y0,z,-1.5+1.5*math.sin(t*1.4),al)
    for (x,y),d in CID:pino_(tl,x0+(x-500)*z,y0+(y-500)*z,.50*z/.8,t,t0+d,al)
@plano
def voce(tl,t,q,u,i): # e você, fala com ela de que cidade?
    chao(tl,'azul',t,-4*t,1.08,540,900);mapa_(tl,t,C['voce']+.10,540,650,.84+.03*u);a=W(12,2)-.03;ogo(tl,'desafia',BO[i],1.06+.05*u,(585,440),(540,1230),t,i,0,2.5*math.sin(t*4),jab=.9*ss(a,a+.09,t)*(1-ss(a+.35,a+.55,t)))
def digita(tl,q,y,k=1.,x0=140): # o campo de comentário com as cidades sendo escritas
    v=max(0,q);n=int(v/.86)%len(PAL);p=PAL[n];m=int(min(len(p),max(0,(v%.86-.02)/.036)));cola(tl,CAMPO,540,y,.96*k,0);w=0
    if m:im=escrito(p[:m],96,(60,40,30));cola(tl,im,x0+im.shape[1]*.5,y+10,1.0);w=im.shape[1]-60
    q>0 and k>=.99 and (int(q*4)%2==0 or 0<m<len(p)) and cv2.line(tl,(int(x0+36+w),y-44),(int(x0+36+w),y+44),(206,46,42),9,cv2.LINE_AA)
@plano
def fim(tl,t,q,u,i): # de que cidade você fala com Iemanjá?
    s=ss(D-.42,D-.08,t);chao(tl,'azul',t,-4*t,1.08,540,900);mapa_(tl,t,C['voce']+.10-9,540,900,1.05,.34);ogo(tl,'terno',0,.88,(580,440),(540,1420),t,i,0,3*math.sin(t*2.2));k=pula(q-.26,.16,.18);k>0 and digita(tl,q-.50,700,k)
    if s>0:S_=np.zeros_like(tl);cena0(S_,t-D,0,1 if t>D-.10 else 0);tl*=1-s;tl+=S_*s
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    if t<C['bacia']+.12:cola(tl,TIT,540,350-720*ss(C['bacia']-.02,C['bacia']+.10,t),(.93+.05*math.exp(-t/.09)*math.cos(t*30)),-1.6)
    if n=='fim':
        q=t-a;s=ss(D-.40,D-.18,t);solta(tl,PERG,t,a+.08,540,366-800*s,.96*(1+.012*math.sin(t*8)),-1.6,.6,8);solta(tl,COM,t,a+.66,540,896+1300*s,1.0*(1+.014*math.sin(t*8+1)),1.4,.6,8)
        if t>D-.20:cola(tl,TIT,540,350-720*(1-ss(D-.20,D-.03,t)),.98,-1.6)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z and n!='fim':carimba(tl,im,t,x,540,y,0,.18 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR_[1]+AR_[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL])
