# ---------- as 16 cenas do mar, versão séria: noite em Minas ----------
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
_mar0=mar
def mar(tl,t,hz,zc,zm,*a,**k): # o céu sem a beira repetida lá em cima
    _mar0(tl,t,hz,zc,zm,*a,**k);y0=int(max(0,math.ceil(hz-(HZ-2)*zc)+28))
    if hz-(HZ-2)*zc>-6:tl[:y0]=tl[y0:2*y0][::-1].copy()
NOITE=(.80,.85,1.05)
def raio(tl,P,e=16,f=.9): # fio de luz por uma lista de pontos
    B=np.zeros((ALT,LARG),'uint8');cv2.polylines(B,[np.round(np.array(P)*16).astype('int32')],False,255,e,cv2.LINE_AA,4);g=cv2.resize(cv2.GaussianBlur(cv2.resize(B,(LARG//4,ALT//4)),(0,0),6),(LARG,ALT)).astype('float32')[...,None]/255;tl+=g*np.array((255,214,120),'float32')*f;m=B.astype('float32')[...,None]/255*.85;tl*=1-m;tl+=m*np.array((255,244,206),'float32')
def cena0(tl,t,i,b=None): # noite nos morros: ele olha para longe
    z=.94+.022*t;ceu_minas(tl,t,(196,664));montes(tl,t,14*t-10,24+6*t);cola(tl,X['casa'],196,1262+5*t,.40,0);clareia(tl,206,1284,150,(255,214,120),.40);moco(tl,'tri',z,(640,1000),t,i,b,giro=-1.2,cab=-5+2.4*math.sin(t*1.3+.4),palma=.05,luz=NOITE);poeira(tl,t,4,12,(40,900,1040,1420),(0,-26),(3,6),PRATA,.5)
@plano
def abre(tl,t,q,u,i): # moro longe do mar.
    cena0(tl,t,i)
@plano
def escuta(tl,t,q,u,i): # Iemanjá me escuta daqui? no quarto, com a lua na janela
    sala(tl,1,1.62+.06*u,330,640,300,760);clareia(tl,300,700,520,(150,180,255),.18);moco(tl,'tri',1.06+.06*u,(700,1000),t,i,giro=-1.5+1.5*u,cab=-7+2*math.sin(t*2),palma=.05,luz=(.80,.84,1.04));poeira(tl,t,4,16,(60,360,760,1100),(0,-40),(3,7),PRATA,.6)
@plano
def longe(tl,t,q,u,i): # mãe escuta de longe: a voz dele chega como luz, por cima do mar
    ceu_ie(tl,t,1120);feixes(tl,t,560,560,16,.55,(78,96,116),seed=.2);z=1.08+.07*u;fo,p0=(562,343),(610,600-8*u);x=ie(t,z,fo,p0,bracos=.5*ss(.3,1.2,q));halo(tl,x,(206,230,255),.95,70);poe(tl,x);clareia(tl,560,900,560,(214,234,255),.16)
    n=26;v=ss(.02,.62,q);P=[(lerp(-60,470,s),1240-640*s+70*math.sin(s*7-t*5)*(1-s)) for s in np.linspace(0,1,n)][:max(2,int(n*v))];Q=[np.round(np.array(P)*16).astype('int32')];B=np.zeros((ALT,LARG),'uint8');cv2.polylines(B,Q,False,255,22,cv2.LINE_AA,4);g=cv2.resize(cv2.GaussianBlur(cv2.resize(B,(LARG//4,ALT//4)),(0,0),6),(LARG,ALT)).astype('float32')[...,None]/255;tl+=g*np.array((255,214,120),'float32')*.9;m=B.astype('float32')[...,None]/255*.9;tl*=1-m;tl+=m*np.array((255,244,206),'float32')
    for k in range(9):s=(k/9+t*.55)%1;s<v and estrela(tl,lerp(-60,470,s),1240-640*s+70*math.sin(s*7-t*5)*(1-s),34*(1+.4*math.sin(t*9+k)),t*60+k*30)
    for k in range(3):e=q-.62-.30*k;0<e<.7 and cv2.ellipse(tl,(500,590),(int(50+190*e),int(70+230*e)),0,110,250,(255,236,180),max(2,int(13*(1-e/.7))),cv2.LINE_AA)
def mesa_noite(tl,y=1430,z=2.1,cx=240,cy=600,x=250,y0=520,f=.70,luz=.26): # a mesa do quarto, só com a lua
    sala(tl,1,z,cx,cy,x,y0);tl*=f;clareia(tl,560,860,620,(130,180,255),luz);mesa(tl,y,(.50,.53,.78))
@plano
def faco(tl,t,q,u,i): # e o que eu faço, então? ele na mesa vazia
    sala(tl,1,1.34+.05*u,300,600,262,640);clareia(tl,250,600,520,(170,196,255),.20);moco(tl,'tri' if t<W(2,5)-.05 else 'nor',1.10+.06*u,(560,930),t,i,giro=-.6,cab=-3+3*u,palma=.05,luz=(.84,.88,1.06));mesa(tl,1450,(.52,.54,.78));poeira(tl,t,9,14,(60,420,1000,1420),(0,-40),(3,7),PRATA,.6)
def numero_(tl,n,t,t0,x=170,y=440):solta(tl,X[f'n{n}'],t,t0,x,y,1.0,-5+2*math.sin(t*2),.9,3)
@plano
def copo(tl,t,q,u,i): # 1: um copo de água
    a=C['copo'];n=.06+.62*ss(a+.05,a+1.05,t);mesa_noite(tl,1430);x,y,z=560,1452,.80+.03*u;copo_(tl,VG,x,y,z,t,n,luz=(.90,.95,1.06));X_,Y0=no_copo(VG,x,y,z,668,196);Y1=no_copo(VG,x,y,z,668,1702-1202*n)[1]
    if q<1.1:jato(tl,X_,-30,min(Y0,-30+3600*q),34*z,t);q>.14 and respingo(tl,X_,Y1,t,6,3,240)
    numero_(tl,1,t,a+.08)
@plano
def flor(tl,t,q,u,i): # 2: uma flor branca
    a=C['flor'];mesa_noite(tl,1430,luz=.32);k=sai(min(1,q/.55));copo_(tl,VG,560,1452,.80+.03*u,t,.68,max(.001,k),luz=(.92,.96,1.06));clareia(tl,560,640,360,(236,244,255),.20*ss(.2,.7,q));numero_(tl,2,t,a+.08)
@plano
def conversa(tl,t,q,u,i): # 3: e uma conversa
    a=C['conversa'];sala(tl,1,1.30+.04*u,300,600,270,640);clareia(tl,250,600,520,(170,196,255),.20);b=int((t*4.2)%1<.5);moco(tl,'nor',1.0+.03*u,(350,900),t,i,b,cab=5,palma=.10,luz=(.86,.90,1.06));mesa(tl,1470,(.52,.54,.78));copo_(tl,VG,820,1498,.50,t,.68,1,0,(.86,.92,1.06));clareia(tl,820,1180,330,(170,214,255),.26);k=sai(min(1,max(0,q-.10)/.40))
    if k>0:halo_(tl,X['coracao'],790,640-40*u,.30*k*(1+.05*math.sin(t*5)),3*math.sin(t*2),(255,222,150),1.3,40)
    numero_(tl,3,t,a+.08)
@plano
def coracao(tl,t,q,u,i): # ela olha o coração: Iemanjá de perto, o coração sobe até ela
    ceu_ie(tl,t,1160);feixes(tl,t,540,470,16,.50,(78,96,116),seed=.2);z=1.40+.07*u;x=ie(t,z,(562,343),(540,410),bracos=.6*ss(.1,.9,q));halo(tl,x,(206,230,255),.95,70);poe(tl,x);b=.5+.5*math.sin(t*6);k=sai(min(1,q/.6));clareia(tl,540,1180,420,(255,220,160),.30*k);halo_(tl,X['coracao'],540,1190+500*(1-k),(.44+.035*b),3*math.sin(t*2),(255,220,150),1.4,44)
@plano
def onda(tl,t,q,u,i): # não o tamanho da onda: a onda enorme baixa, o coração cresce
    tl[:]=F1*.96;b_=W(4,8);k=sai(min(1,q/.55));c=ss(b_-.22,b_+.45,t);y=lerp(1400,600,k)+1000*c;clareia(tl,540,380,420,(214,232,255),.22)
    cola(tl,X['onda1'],560-60*math.sin(t*1.6),y+40,1.16,-3+2*math.sin(t*1.8),1,-1,1.2,ancora=(750,205));cola(tl,X['onda0'],540+70*math.sin(t*1.9),y+190,1.24,3*math.sin(t*1.8),1,1,1.3,ancora=(750,205))
    b=.5+.5*math.sin(t*6);halo_(tl,X['coracao'],540,lerp(430,780,c),lerp(.40,.80,c)*(1+.05*b),3*math.sin(t*2),(255,226,150),1.3,44);cola(tl,X['onda2'],540,1640+10*math.sin(t*2.4),1.0,0,1,1,1.1,ancora=(750,205))
def mesinha(tl,t,x=838,y=1432,s=.50,onda_=0.,luz=(.78,.84,1.04),V=None):copo_(tl,V or VG,x,y,s,t,.68,1,onda_,luz)
@plano
def odoya(tl,t,q,u,i): # odoyá, minha mãe! de noite, na mesa da sala
    f=ss(.2,1.6,q);sala(tl,1,1.30+.05*u,300,600,270,640);clareia(tl,250,600,520,(170,196,255),.20);moco(tl,'nor',1.02+.04*u,(470,890+6*math.sin(t*1.6)),t,i,cab=-3+4*f,giro=-.8,palma=.05,luz=(.84,.88,1.06));mesa(tl,1440,(.52,.54,.78));mesinha(tl,t);clareia(tl,838,1150,330,(170,214,255),.30+.06*math.sin(t*3));poeira(tl,t,9,22,(60,420,1000,1420),(0,-50),(3,8),PRATA,.75)
@plano
def olha(tl,t,q,u,i): # olha eu aqui em Minas! a casinha acesa no meio dos morros
    ceu_minas(tl,t,(850,430));montes(tl,t,20*u,40*u,1.0);x,y=560,1150+34*u;s=.92+.06*u;clareia(tl,x+20,y+40,420,(255,214,120),.42);cola(tl,X['casa'],x,y,s,0);moco(tl,'nor',.125,(x-250,y+96-124),t,i,palma=.9,luz=(.96,.92,.94));v=ss(.10,1.2,q);n=24;P=[(x-250+(850-x+250)*w,y-150-(780*math.sin(w*1.571))) for w in np.linspace(0,1,n)][:max(2,int(n*v))];raio(tl,P);X_,Y_=P[-1];estrela(tl,X_,Y_,70+12*math.sin(t*14),t*60)
@plano
def sobe(tl,t,q,u,i): # silêncio: a ondinha sobe dentro do copo
    e=t-SOBE;k=ss(0,1.0,e);sala(tl,1,2.1,240,600,250,520);tl*=.62;clareia(tl,560,900,640,(120,176,255),.18+.30*k);mesa(tl,1500,(.46,.50,.76));w=k*(1+.10*math.sin(t*7));z=.92+.10*ss(0,1.4,q);copo_(tl,VG,560,1524,z,t,.52,1,w,(lerp(.72,1.0,k),lerp(.80,1.0,k),1.06));clareia(tl,560,980,420,(150,206,255),.26*k)
    if e<.05:[cv2.ellipse(tl,(560,int(no_copo(VG,560,1524,z,668,1702-1202*.52)[1]+20)),(int(40+240*v),int(10+36*v)),0,0,360,(230,244,255),max(1,int(8*(1-v))),cv2.LINE_AA) for v in((q*2.4)%1,(q*2.4+.5)%1)]
    a=SOBE+.86;X_,Y_=no_copo(VG,560,1524,z,668,300);t>a and (splash_(tl,0,X_,Y_+30,.62,t-a,.6),gotas(tl,t-a,X_,Y_,16,5,820,2300,1.0,.9));poeira(tl,t,12,30,(120,260,960,1480),(0,-90),(3,9),PRATA,.85*k);tl*=VIN**.4
@plano
def viu(tl,t,q,u,i): # silêncio: ele vê, e a luz do copo bate no rosto dele
    sala(tl,1,1.62,330,640,300,700);clareia(tl,800,1100,620,(150,206,255),.34);moco(tl,'nor',1.12+.06*u,(390,880),t,i,0,giro=.8,cab=5+2*u,palma=.05,luz=(.94,.99,1.12));e=ss(.25,1.05,q);z_=1.12+.06*u;e>0 and gota(tl,390+(74-6*e)*z_,880+(-26+100*e)*z_,.28*min(1,e*5),0,.92);mesa(tl,1440,(.56,.60,.84));w=.92+.10*math.sin(t*5);copo_(tl,VG,820,1466,.56,t,.52,1,w,(1.0,1.0,1.05));clareia(tl,820,1130,300,(190,226,255),.22+.05*math.sin(t*4));poeira(tl,t,12,22,(560,360,1060,1160),(0,-110),(3,9),PRATA,.9)
@plano
def ouviu(tl,t,q,u,i): # ela ouviu: Iemanjá no céu de Minas, por cima da casinha
    k=ss(0,.75,q);ceu_minas(tl,t,(540,500),.6+.6*k);feixes(tl,t,540,500,18,.62*k,(84,102,124),seed=.2);z=.80+.03*u;x=ie(t,z,(562,343),(540,378),bracos=.8*k)*(.10+.90*k);v=np.clip((1330-yy)/420,0,1)[...,None];x=x*v;halo(tl,x,(206,230,255),1.0*k,80);poe(tl,x);perolas(tl,t,z,(562,343),(540,378),7,k);montes(tl,t,20,120+20*u,1.0,1.0+.35*k);x0,y0=540,1262+16*u;clareia(tl,x0,y0+20,460,(200,224,255),.30*k);clareia(tl,x0+16,y0+30,300,(255,214,120),.40);cola(tl,X['casa'],x0,y0,.66,0);petalas_(tl,t,8,4,.9*k)
CID=((MI,.0),((420,330),.14),((560,520),.24),((330,560),.34),((640,360),.44),((760,470),.54),((610,730),.64),((520,650),.74),((830,380),.84),((240,300),.94),((560,870),1.04)) # alfinetes no mapa
def mapa_(tl,t,t0,x0,y0,z,al=1.): # os alfinetes vão caindo pelo Brasil
    cola(tl,X['mapa'],x0,y0,z,-1.5+1.5*math.sin(t*1.4),al)
    for (x,y),d in CID:pino_(tl,x0+(x-500)*z,y0+(y-500)*z,.50*z/.8,t,t0+d,al)
@plano
def voce(tl,t,q,u,i): # e você, fala com ela de que cidade?
    chao(tl,'azul',t,-4*t,1.08,540,900);mapa_(tl,t,C['voce']+.10,540,650,.84+.03*u);a=W(6,2)-.03;ogo(tl,'desafia',BO[i],1.06+.05*u,(585,440),(540,1230),t,i,0,2.5*math.sin(t*4),jab=.9*ss(a,a+.09,t)*(1-ss(a+.35,a+.55,t)))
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
    if t<C['longe']+.12:cola(tl,TIT,540,350-720*ss(C['longe']-.04,C['longe']+.12,t),.96,-1.2)
    if n=='fim':
        q=t-a;s=ss(D-.40,D-.18,t);solta(tl,PERG,t,a+.08,540,366-800*s,.96*(1+.012*math.sin(t*8)),-1.6,.6,8);solta(tl,COM,t,a+.66,540,896+1300*s,1.0*(1+.014*math.sin(t*8+1)),1.4,.6,8)
        if t>D-.20:cola(tl,TIT,540,350,.96,-1.2,ss(D-.24,D-.04,t))
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z and n!='fim':carimba(tl,im,t,x,540,y,0,.18 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR_[1]+AR_[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL])
