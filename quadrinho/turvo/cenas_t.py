# ---------- as 19 cenas do copo turvo ----------
import gente_m as GM
X['mao']=GM.MAO;_E=np.load(SC+'erros2/erros.npz');X.update({k:_E[k].astype('float32') for k in('e1','e2','e3')});X['sol']=np.load(SC+'banho/banho.npz')['sol'].astype('float32');X['lua']=np.load(SC+'trancarua/cache/janela.npz')['lua'].astype('float32')
_T=np.load(o+'/turvo.npz');CT={k:_T[k].astype('float32') for k in _T.files}
PL=[]
def plano(f):assert f.__name__.rstrip('_')==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
_to=np.array(Image.open(o+'/terreiro-orixas.png').convert('RGB')).astype('float32');_k=max(LARG/_to.shape[1],ALT/_to.shape[0])*1.25
def _ter(s,cy=.42):q=cv2.warpAffine(_to,np.float32([[_k,0,540-_k*_to.shape[1]*.5],[0,_k,900-_k*_to.shape[0]*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);q=cv2.resize(cv2.GaussianBlur(cv2.resize(q,(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),s),(LARG,ALT),interpolation=cv2.INTER_CUBIC);return np.clip(q,0,255)
F4=_ter(1.5)
def _quarto(): # o quarto de manhã sem ninguém (a moça do outro vídeo sai do desenho antes de borrar)
    a=np.asarray(K_._ma2);h,w=a.shape[:2];q=cv2.resize(a,(w//8,h//8),interpolation=cv2.INTER_AREA);m=np.zeros(q.shape[:2],'uint8');k=1125/396./4 # medidas do desenho pela metade -> este tamanho
    P=[(430,455),(900,455),(960,1000),(1060,1300),(1125,1400),(1125,2000),(0,2000),(0,1480),(270,1300),(300,1060),(420,960)];cv2.fillPoly(m,[np.round(np.array(P)*(w/8/1125.)).astype('int32')],255);q=cv2.inpaint(q,m,5,cv2.INPAINT_TELEA);b=cv2.GaussianBlur(q,(0,0),9);k_=cv2.GaussianBlur(m,(0,0),3).astype('float32')[...,None]/255;q=q*(1-k_)+b*k_;return cv2.resize(q.astype('float32'),(w//2,h//2),interpolation=cv2.INTER_CUBIC)
_qt=_quarto()
def _corta(cx,cy,z,s,esp=False): # um pedaço do quarto, borrado
    x=cv2.warpAffine(_qt,np.float32([[z,0,540-z*cx],[0,z,960-z*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);x=cv2.resize(cv2.GaussianBlur(cv2.resize(x,(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),s),(LARG,ALT),interpolation=cv2.INTER_CUBIC);return np.clip(x[:,::-1] if esp else x,0,255).copy()
FM=_corta(330,640,1.62,2.6);FM2=_corta(350,560,1.9,3.0,True)
RP.B['animado'].im=RP.B['animado'].im[:2]+[olhos_rapaz.fecha(RP.B['animado'].im[b],RP.B['animado'].K,[((463,800),(515,801),778,810),((586,806),(650,806),782,815)],'mole') for b in(0,1)] # sorrindo de olhos fechados
_mz=KX['mesa'][150:820,60:1180,:3];TAM=cv2.resize(cv2.rotate(np.clip(_mz,0,255).astype('uint8'),cv2.ROTATE_90_CLOCKWISE),(LARG+80,ALT+80),interpolation=cv2.INTER_CUBIC).astype('float32')[40:40+ALT,40:40+LARG]
def fundo(tl,F,luz=1.,u=0.):z=1.03+.03*u;tl[:]=cv2.warpAffine(F,np.float32([[z,0,540-z*540],[0,z,960-z*960]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);tl*=np.array(luz,'float32')
def feixes_(tl,t,cx,cy,n,f,cor,r0=60,r1=1500,seed=0): # raios de luz
    B=np.zeros((ALT//4,LARG//4),'uint8')
    for j in range(n):a=2*math.pi*j/n+.16*t+seed;d=.055+.03*math.sin(j*2.3+t*1.7);P=np.array([(cx+math.cos(a+e_)*r_,cy+math.sin(a+e_)*r_) for e_,r_ in((-d*.4,r0),(d*.4,r0),(d,r1),(-d,r1))]);cv2.fillPoly(B,[np.round(P/4*16).astype('int32')],int(150+100*math.sin(j*1.9+t*2.3)),cv2.LINE_AA,4)
    q=cv2.resize(cv2.GaussianBlur(B,(0,0),4),(LARG,ALT)).astype('float32')[...,None]/255*f;tl+=q*np.array(cor,'float32')
def selo(tl,t,n,t0,x=176,y=420,s=1.):
    if t-t0>-.02:solta(tl,X[f'e{n}'],t,t0,x,y,s,-6+2*math.sin(t*3),.9,10)
def _int(cor=(255,214,66)):
    f=Folha(360,460,120,2);f.letra('?',180,236,420,cor=cor,borda=26,cb=TINTA);f.letra('?',180,236,420,cor=cor,borda=0);return f.pronta()
INT=_int();XL=cv2.resize(KX['xis'],(800,330),interpolation=cv2.INTER_AREA)
lp=lambda a,b,k:tuple(lerp(x,y,k) for x,y in zip(a,b))
# ---------- letreiros ----------
AM,CR,VM,VD=(255,214,66),(255,250,240),(206,46,42),(34,120,70)
TIT=placa('SEU COPO AMANHECEU\nTURVO?',116);CAST=placa('CASTIGO',176,(44,34,42),(255,214,66));UMA=placa('UMA VEZ POR SEMANA',112,VD,CR);GROS=placa('SAL GROSSO',168,VD,CR);APR=placa('APRENDEU\nCOM QUEM?',136);PERG=placa('A MÃE OU A AVÓ?',138);MAE=placa('MÃE',150,VM,CR);AVO=placa('AVÓ',150,(40,84,160),CR);MANDA=placa('MANDA PRA QUEM TE ENSINOU',84,VD,CR)
# ---------- cenas ----------
def cena0(tl,t,i,b=None): # meu copo amanheceu turvo!
    u=t/1.8;fundo(tl,FM,(1.0,.98,.94),u);clareia(tl,240,620,560,(255,236,186),.20);h=tranco(t,.02,9);rap(tl,'assustado',.90+.03*u,(768+h[0],1040+h[1]),t,i,2*math.sin(t*5),b);K_.mesa(tl,1490);vidro(tl,296+h[0]*.5,1514,.84+.03*u,t*1.7+3)
    fofo(tl,[(296+70*math.sin(t*2+k*2.1)+36*(k-1.5),700-54*k+14*math.sin(t*3+k),(58,50,40,28)[k]) for k in range(4)],.72,(96,88,104),(30,30,34),t)
@plano
def abre(tl,t,q,u,i):cena0(tl,t,i)
@plano
def calma(tl,t,q,u,i): # calma.
    fundo(tl,F4,(.76,.72,.74),u);clareia(tl,540,860,620,(255,214,150),.20);ogo(tl,'terno',BO[i],1.42+.06*u,(575,450),(540,930),t,i,0,-2+3*u)
@plano
def castigo(tl,t,q,u,i): # turvo não é castigo: a palavra é riscada e a luz volta
    a=W(1,2)-.03;k=ss(a-.02,a+.26,t);g=3*math.sin(t);chao(tl,'roxo',t,g,1.04,540,900,.70)
    if k>0:A=np.zeros_like(tl);chao(A,'mel',t,g,1.04,540,900,.96);tl[:]=tl*(1-k)+A*k
    h=tranco(t,a,16);K_.mesa(tl,1400,lp((.62,.56,.72),(1,1,1),k),h[1]*.4);clareia(tl,540,900,560,(255,240,200),.06+.24*k);vidro(tl,540+h[0],1414+h[1],.80+.03*u,t*1.6+4,cor=lp((.74,.72,.88),(1,1,1),k));solta(tl,CAST,t,C['castigo']+.02,540,396,.96,-3,.5,8);solta(tl,XL,t,a,540,396,.92,-3,.8,12)
@plano
def sera(tl,t,q,u,i): # não é?
    fundo(tl,FM2,1.0,u);clareia(tl,520,820,560,(255,240,200),.26);rap(tl,'confuso',1.20+.06*u,(500,1130),t,i,-2+3*u);solta(tl,INT,t,C['sera']+.12,880,470,.86,10,.6,8)
@plano
def antigos(tl,t,q,u,i): # os antigos liam assim: dois retratos antigos sobre a mesa
    z=1.02+.05*u;tl[:]=cv2.warpAffine(TAM,np.float32([[z,0,540-z*540],[0,z,900-z*900]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);tl*=np.array((.74,.66,.62),'float32');clareia(tl,560,820,700,(255,214,150),.30)
    for n,a,x,y,s,g,dx in((1,.02,748,632,.68,5,900),(0,.20,350,1010,.78,-5,-900)):
        e=sai((q-a)/.30)
        if q>a:x_=540+(x-540)*z+dx*(1-e);y_=900+(y-900)*z;sm=np.zeros((ALT//4,LARG//4),'float32');h_,w_=CT[f'foto{n}'].shape[:2];M=cv2.getRotationMatrix2D((x_/4+7,y_/4+9),-g-16*(1-e),1);R=np.array([(x_/4+7+sx*w_*s*z/8,y_/4+9+sy*h_*s*z/8,1) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))])@M.T;cv2.fillPoly(sm,[np.round(R).astype('int32')],1.);tl*=1-(cv2.resize(cv2.GaussianBlur(sm,(0,0),5),(LARG,ALT))*.5)[...,None];cola(tl,CT[f'foto{n}'],x_,y_,s*z,g+16*(1-e))
    poeira(tl,t,6,22,(60,240,1020,1420),(14,-26),(2,6),(255,232,180),.7)
@plano
def peso(tl,t,q,u,i): # o peso ficou na água: desce, roda e se espalha
    K_.noite_(tl,t,1400);n=ss(.30,1.45,q);x,y,z=540,1414,.92+.06*u;P=[curva([(p*1080,-90),(lerp(p*1080,540,.45),lerp(90,170,k%2)),(540+50*(k-2),300),(540,430),(540,510)],False,14) for k,p in enumerate((.02,.24,.74,1.0,.46))];fi=1-ss(1.05,1.55,q)
    B=[(a_,b_,r_*fi) for k,p in enumerate(P) for s_ in(0,.52) for a_,b_,r_ in K_.rastro(p,(q*1.15+.46-.07*k+s_)%1.35,15,84-7*k,24,t,k*1.4+s_*9,.036,18)];yf=lerp(430,1660,ss(.0,1.0,q))
    def m_(r,m):
        a_,b_=int(95+80*math.sin(t*1.1)),int(95+80*math.cos(t*1.4));g=VG.nu[0][a_:a_+VG.h,b_:b_+VG.w]+.7*VG.nu[1][b_:b_+VG.h,a_:a_+VG.w];d=np.clip(VG.y-480,0,None);hw=46+360*(1-np.exp(-d/330));xc=668+70*np.sin(VG.y/170-t*4.2)*np.clip(d/300,0,1);k=np.clip((hw-np.abs(VG.x-xc)+95*g)/110,0,1)*np.clip((yf-VG.y+110*g)/130,0,1)*m*.92*(1-.85*n);k=k[...,None];c1=np.array([72,60,106],'float32')+np.clip(g,-1.2,1.2)[...,None]*np.array([26,24,30],'float32');r*=1-k;r+=c1*k
    vidro(tl,x,y,z,t*1.4+2,turvo=n,tinta=lp((.94,.98,1.),(.80,.80,.90),n),cor=(.86,.90,1.0),sombra=.55,frente=m_);fofo(tl,B,t=t)
    e=t-W(3,8)+.02;e>0 and aneis(tl,e,540,y-560,(206,214,240),180,1500,.40)
@plano
def voce(tl,t,q,u,i): # e não em você: ele leve, na luz; o peso ficou lá no copo
    a=W(3,10)-.05;k=ss(C['voce']+.05,a+.28,t);chao(tl,'ouro',t,4*math.sin(t*.7),1.04,540,860,lerp(.58,1.02,k));feixes_(tl,t,600,760,12,.30*k,(90,70,24));clareia(tl,600,800,620,(255,236,180),.10+.24*k);x=rap(tl,'animado',1.02+.05*u,(590,1060-8*math.sin(t*2.4)),t,i,b=0,so=True,esp=True,luz=lp((.84,.82,.90),(1.02,1.,.97),k));halo(tl,x,(255,234,176),.95*k,60);poe(tl,x)
    X_,Y_=176,1600;vidro(tl,X_,Y_,.50,t*1.5+6,V=VG);fofo(tl,[(X_+44*math.sin(t*2.2+j*2),Y_-520-40*j,(44,36,26)[j]) for j in range(3)],.8,(86,76,104),(30,30,34),t);poeira(tl,t,7,40,(300,300,1040,1500),(0,-110),(3,9),ORO,.95*k)
@plano
def segue(tl,t,q,u,i): # segue o Meu Congá. todo dia tem um ensinamento
    h=tranco(t,APERTA,8);fundo(tl,F4,(1.02,.98,.92),u);clareia(tl,540,760,760,(255,214,130),.18);poeira(tl,t,9,50,(20,200,1060,1880),(-26,-40),(3,9),(255,226,150),.9);ogo(tl,'desafia',BO[i],1.10+.04*u,(585,520),(430+h[0],1260+h[1]),t,i,0,2*math.sin(t*3));cartao(tl,t,APERTA,k=pula(q+.05,.12,.14),h=h);dedo(tl,t,APERTA)
@plano
def faco(tl,t,q,u,i): # e o que eu faço com ele?
    fundo(tl,FM,(1.03,1.,.95),u);clareia(tl,780,640,480,(255,236,186),.18);rap(tl,'confuso',.98+.04*u,(330,1080),t,i,2-3*u,esp=True);K_.mesa(tl,1490);vidro(tl,790,1514,.74+.03*u,t*1.4+2);solta(tl,INT,t,W(5,4)-.02,800,560,.62,10,.6,8)
@plano
def joga(tl,t,q,u,i): # um: joga na água corrente
    chao(tl,'ceu',t,3-6*u,1.08,540,1000,.90);w0=W(6,1)-C['joga']-.02;a=ss(w0-.10,w0+.40,q);G=74*a;z=.62;esv=ss(w0+.36,w0+1.35,q)**.8;YR=1262;XT,YT=655,486;cola(tl,KX['ralo'],560,YR,1.0);K_.jato(tl,XT,YT,YR+22,40,t,1,abre=.16)
    px,py=lerp(420,560,a),lerp(700,850,a)+4*math.sin(t*9)*a;th=math.radians(G);gx,gy=math.sin(th),math.cos(th);lab=gx*1290+gy*236;c0=gx*668+gy*560;fim_=gx*1165+gy*1745;c_=max(c0,lab)+(fim_-max(c0,lab))*esv
    Q=VG.monta(1,0,t=t*1.4,turvo=.85,tinta=(.96,.96,.95),incl=((gx,gy),c_));cola(tl,Q,px,py,z,G,1,ancora=(1290*VG.k,236*VG.k))
    if c0<lab+30 and esv<.98 and a>.5: # a água velha indo embora
        w=30*(1-.7*esv)+3;s=np.linspace(0,1,26);X_=px-6+(XT-70-px)*(1-(1-s)**1.8);Y_=py+(YR+18-py)*s**1.5;k0=min(1,max(0,q-w0-.12)/.20);n_=max(3,int(26*k0));P=np.c_[X_,Y_][:n_];dx,dy=np.gradient(P[:,0]),np.gradient(P[:,1]);m=np.hypot(dx,dy)+1e-6;nr=np.c_[-dy/m,dx/m];on=(w*(1+.14*np.sin(np.arange(n_)*1.1-t*24)))[:,None];A_,B_=P+nr*on,P-nr*on;Z=np.zeros((ALT,LARG,3),'uint8');M=np.zeros((ALT,LARG),'uint8');I=[np.round(np.r_[A_,B_[::-1]]*16).astype('int32')];f=lambda L_:[np.round(L_*16).astype('int32')];cv2.fillPoly(M,I,255,cv2.LINE_AA,4);[cv2.polylines(M,f(L_),False,255,10,cv2.LINE_AA,4) for L_ in(A_,B_)];Z[:]=(134,126,120);[cv2.polylines(Z,f(P+nr*on*k),False,c1,5,cv2.LINE_AA,4) for k,c1 in((.4,(178,172,166)),(-.35,(104,98,96)))];[cv2.polylines(Z,f(L_),False,TINTA,10,cv2.LINE_AA,4) for L_ in(A_,B_)];k=M.astype('float32')[...,None]/255;tl*=1-k;tl+=Z*k
        for k in range(12):e=((t*2.1+k*.083)%1);j=int(e*(n_-1));cola(tl,KX[f'grao{k%5}'],P[j,0]+10*math.sin(k*3),P[j,1],.50,k*60+t*300)
    K_.respingo(tl,XT,YR+14,t,14,7,360);cola(tl,KX['torneira'],796,320,.85)
    for k in range(3):e=(t*1.1+k/3)%1;cv2.ellipse(tl,(570,YR+30),(int(90+350*e),int(26+122*e)),0,0,360,(236,248,255),max(1,int(8*(1-e))),cv2.LINE_AA)
    selo(tl,t,1,W(6)-.04,170,380)
_vs=np.linspace(0,1,ALT,dtype='float32')[:,None,None];CN=np.array((18,24,66),'float32')*(1-_vs)+np.array((64,72,140),'float32')*_vs;CD=np.array((120,176,232),'float32')*(1-_vs)+np.array((255,214,140),'float32')*_vs;_rs=np.random.default_rng(8);EST=[(int(a*1080),int(b*1300),1.5+3.5*c) for a,b,c in _rs.random((70,3))]
@plano
def agradece(tl,t,q,u,i): # dois: agradece a noite: a lua se despede e o sol chega
    k=ss(.50,1.75,q);tl[:]=np.broadcast_to(CN*(1-k)+CD*k,tl.shape)
    for x,y,r in EST:
        a=(1-k)*(.6+.4*math.sin(t*4+x))
        if a>.05:cv2.circle(tl,(x,y),max(1,int(r)),tuple(float(v) for v in np.array((236,240,255))*a+tl[y,x]*(1-a)),-1,cv2.LINE_AA)
    X_,Y_=860,lerp(1420,560,k);clareia(tl,X_,Y_,620,(255,214,120),.80*k);k>.02 and cola(tl,X['sol'],X_,Y_,300/X['sol'].shape[0]*(1+.03*math.sin(t*4)),t*24);k<.98 and cola(tl,X['lua'],850,430+240*k,230/X['lua'].shape[0],-8,1-k)
    x=rap(tl,'animado',1.30+.05*u,(470,1150),t*.6,i,-1+2*u,b=2,so=True,luz=lp((.66,.72,1.0),(1.05,1.,.94),k));halo(tl,x,lp((150,170,230),(255,228,160),k),.55+.4*k,56);poe(tl,x);poeira(tl,t,12,36,(80,300,1000,1480),(0,-80),(3,8),ORO,.9*k);selo(tl,t,2,W(7)-.04,170,400)
@plano
def lava(tl,t,q,u,i): # três: lava o copo
    chao(tl,'ceu',t,-3+6*u,1.08,540,1000,.96);YR=1296;XT,YT=655,470;cola(tl,KX['ralo'],600,YR,1.0);x,y,z=640,1300,.66;yb=y-1722*VG.k*z;w0=W(8,1)-C['lava'];n=.10+.62*ss(.0,1.2,q);yc=y+(1702-1202*n-1922)*VG.k*z
    bol=[(700+330*math.sin(k*2.4),1660-((q*1.7+k*.137)%1)*(1660-(1702-1202*n)-120),14+10*(k%3)) for k in range(14)];Q=VG.monta(n,0,t=t,tinta=(1.0,1.02,1.04),frente=lambda r,m:[cola(r,KX['bolha'],*VG.P(a_,b_),c_/40*.62,0,.85) for a_,b_,c_ in bol]);K_.poe_copo(tl,VG,Q,x,y,z,1.4*math.sin(t*13)*ss(w0,w0+.1,q),None,.4);K_.jato(tl,XT,YT,max(yb+60,yc+22),34,t,1);K_.respingo(tl,XT,yc+6,t,12,4,300);cola(tl,KX['torneira'],796,304,.85)
    e=ss(w0-.10,w0+.10,q);sy=930+150*math.sin((q-w0)*15)*e;cola(tl,CT['esponja'],lerp(-240,360,sai((q-w0+.20)/.22)),sy,.92,-72+6*math.sin(t*15))
    r=np.random.default_rng(3)
    for k in range(26): # espuma que sobe
        f,g,h_=r.random(3);p=((q*.75+f)%1);a=min(1,p/.12)*(1-ss(.8,1,p))*e;cola(tl,KX['bolha'],360+560*(g-.35)+34*math.sin(t*3+k),1240-760*p,(.40+.75*h_)*a,0,.95*a) if a>.05 else None
    for j,(dx,dy,r_) in enumerate(((-150,-560,64),(160,-300,54),(-90,-180,44))):p=((q*1.3+.31*j)%1);estrela(tl,x+dx,y+dy,r_*math.sin(math.pi*p)*e,p*2+j)
    selo(tl,t,3,W(8)-.04,170,380)
@plano
def separa(tl,t,q,u,i): # e deixa ele só pra isso: os outros copos saem, ele fica
    a=W(8,7)-.06;k=sai((t-a)/.32) if t>a else 0;fundo(tl,F2,lp((1.12,1.06,1.0),(.66,.62,.62),k),u);K_.mesa(tl,1330,lp((1,1,1),(.80,.76,.74),k));clareia(tl,540,900,500,(255,238,186),.12+.40*k)
    for n,x,y,s,d in(('can0',150,1196,.70,-560),('can1',912,1196,.70,560)):cola(tl,CT[n],x+d*k,y,s,(8 if d>0 else -8)*k) # duas canecas (o copo de suco parecia cerveja)
    z=.70+.03*u;vidro(tl,540,1344,z,t,turvo=0,tinta=(1.03,1.02,1.0),luz=.25*k);solta(tl,CT['etiq'],t,a+.10,548,950+6*math.sin(t*2.2),.86,4+2*math.sin(t*2.2),.5,6)
    for j,(dx,dy,r_) in enumerate(((-250,-560,70),(262,-380,60),(-240,-160,50))):p=((q*1.1+.31*j)%1);estrela(tl,540+dx,1344+dy,r_*math.sin(math.pi*p)*k,p*2+j)
ICO=VP.monta(1,1,t=1,turvo=0,tinta=(1.02,1.01,1.));ICA=(668*VP.k,1922*VP.k)
def semana_(tl,t,y,tam,sel=None,ks=0.): # os sete dias; tam(k) = tamanho do copinho; sel = o dia que fica
    B=np.round(caixa(16,y-150,1064,y+136,34)*16).astype('int32');M=np.zeros((ALT,LARG),'uint8');cv2.fillPoly(M,[B],255,cv2.LINE_AA,4);m=(M.astype('float32')/255*.94)[...,None];tl*=1-m;tl+=m*(np.array((30,38,92),'float32')+np.array((26,30,46),'float32')*((_gy-y+150)/286)[...,None]);cv2.polylines(tl,[B],True,TINTA,12,cv2.LINE_AA,4);[cv2.circle(tl,(x_,y+y_),3,(236,240,255),-1,cv2.LINE_AA) for x_,y_ in((60,-128),(210,-122),(352,-130),(505,-124),(640,-131),(790,-122),(930,-128),(1020,-118),(130,122),(420,120),(700,123),(985,121))]
    for k in range(7):
        x=540+(k-3)*147;g=(-1.5,1,-1,1.4,-1.2,1,-1)[k];on=sel==k;s=.52*(1+.16*ks*on);al=1-.42*ks*(not on and sel is not None)
        if on and ks>0:continue
        cola(tl,CT[f'd{k}'],x,y,s,g,al);v=tam(k);v>.02 and cola(tl,ICO,x+2,y+92,.29*v,0,al,ancora=ICA)
    if sel is not None and ks>0:
        k=sel;x=540+(k-3)*147;clareia(tl,x,y,230,(255,220,110),.75*ks);cola(tl,CT[f'd{k}'],x,y,.52*(1+.34*ks),0);cola(tl,ICO,x+2,y+92*(1+.34*ks),.29*(1+.34*ks),0,1,ancora=ICA);a=np.linspace(-1.9,-1.9+6.6*ks,60);P=np.c_[x+128*np.cos(a)*(1+.012*a),y+166*np.sin(a)*(1+.012*a)];cv2.polylines(tl,[np.round(P*16).astype('int32')],False,TINTA,24,cv2.LINE_AA,4);cv2.polylines(tl,[np.round(P*16).astype('int32')],False,(255,206,60),14,cv2.LINE_AA,4)
@plano
def toda(tl,t,q,u,i): # faço toda noite?
    fundo(tl,FM2,(1.0,.99,.96),u);clareia(tl,540,900,560,(255,240,200),.18);rap(tl,'confuso',1.0+.04*u,(540,1250),t,i,-2+3*u);a=W(9,1)-.10;semana_(tl,t,470,lambda k:pula(t-a-.075*k,.12,.25) if t>a+.075*k else 0)
@plano
def semana(tl,t,q,u,i): # uma vez por semana já está bom
    a=W(10,1)-.05;ks=sai((t-a)/.26) if t>a else 0;fundo(tl,F4,(.90,.86,.84),u);clareia(tl,540,900,620,(255,214,150),.18);ogo(tl,'terno',BO[i],1.16+.04*u,(575,470),(540,1190),t,i,0,-2+4*u);semana_(tl,t,520,lambda k:1-ks,4,ks);solta(tl,UMA,t,W(10,2)-.04,540,262,.96,-1.6,.5,6)
@plano
def fino(tl,t,q,u,i): # pode ser sal fino?
    fundo(tl,FM,(1.02,1.,.96),u);clareia(tl,260,640,520,(255,236,186),.18);rap(tl,'confuso',.98+.04*u,(744,1080),t,i,-2+3*u);K_.mesa(tl,1490);h=tranco(t,C['fino']+.10,10);e=sai(q/.22);cola(tl,CT['saleiro'],256+h[0],1186-520*(1-e)+h[1],.84,-3+1.5*math.sin(t*3));solta(tl,INT,t,W(11,2)-.04,262,616,.66,-8,.6,8)
@plano
def grosso(tl,t,q,u,i): # a tradição fala do grosso: os cristais no fundo do copo acendem
    a=W(12,4)-.06;g=ss(a-.30,a+.10,t);e=t-a;K_.noite_(tl,t,1488,lerp(.80,1.05,g));h=tranco(t,a,14);z=1.0+.07*u;x,y=540+h[0],1500+h[1];Q=VS.monta(1,1,tinta=lp((.86,.90,1.0),(1.,.99,.90),g),t=t,luz=.30+1.35*g*(.55+.45*math.exp(-max(0,e)/1.0)));K_.poe_copo(tl,VS,Q,x,y,z,0,lp((.82,.88,1.0),(1.,1.,1.),g),0);clareia(tl,540,1130,620,(255,190,70),.30*g);flash(tl,e,.16,.40,(255,236,170))
    if e>-.2:
        for j,(X_,Y_,r_) in enumerate(((250,1080,70),(430,1230,52),(640,1050,84),(840,1200,60),(540,1330,46),(330,1340,40),(760,1360,50))):k=(t*1.3+j*.31)%1;estrela(tl,X_,Y_,r_*math.sin(math.pi*k)*g,k+j)
    e>0 and aneis(tl,e,540,1130,(255,226,130),200,2100,.42);solta(tl,GROS,t,a,540,420,1.0,-2,.5,8)
@plano
def quem(tl,t,q,u,i): # e você, aprendeu o copo com quem?
    fundo(tl,F4,(.98,.94,.90),u);clareia(tl,540,860,640,(255,214,150),.20);ogo(tl,'desafia',BO[i],1.24+.05*u,(585,520),(500,1080),t,i,0,2*math.sin(t*3));solta(tl,APR,t,W(13,2)-.04,540,372,.92,-1.8,.5,7)
_av=K_.CORPO*(1-K_.BRACO[...,3:]/255)+K_.BRACO;_c2=np.load(SC+'trancarua/cache/corrente.npz')['200'].astype('float32')
if float((_c2[::4,::4,:3].max(2)-_c2[::4,::4,3]).max())>30:_c2[...,:3]*=_c2[...,3:]/255
MAE_=_c2[:int(_c2.shape[0]*.62)]
def cenaf(tl,t,q,u,i): # a mãe ou a avó?
    A=np.zeros_like(tl);chao(tl,'rosa',t,2*math.sin(t*.6),1.05,300,860,.98);chao(A,'azul',t,-2*math.sin(t*.6),1.05,800,860,.98);d=540+70-(_gy-960)*.12;m=np.clip((_gx-d)/2+.5,0,1)[...,None];tl[:]=tl*(1-m)+A*m
    for L_,c_ in((26,TINTA),(12,(255,250,240))):cv2.line(tl,(int(610+960*.12),0),(int(610-960*.12),1920),c_,L_,cv2.LINE_AA)
    clareia(tl,270,840,430,(255,236,200),.30);clareia(tl,820,840,430,(226,240,255),.30);s=2050/_c2.shape[0]*(1+.02*u);b=.5*math.sin(t*2.0);cola(tl,MAE_,286,2560,s,b,1,ancora=(MAE_.shape[1]/2,_c2.shape[0]))
    s=.66*(1+.02*u);cola(tl,_av,742,800,s,-.5*math.sin(t*1.8),1,ancora=(521,249));K_.mesa(tl,1400);vidro(tl,540,1412,.36,t,turvo=0,tinta=(1.03,1.02,1.0),luz=.2)
    solta(tl,MAE,t,W(13,8)-.04,214,1268,1.0,-4,.5,7);solta(tl,AVO,t,W(13,11)-.04,812,1268,1.0,4,.5,7)
@plano
def fim(tl,t,q,u,i):
    cenaf(tl,t,q,u,i);s=ss(D-.36,D-.10,t)
    if s>0:A=np.zeros_like(tl);cena0(A,0,0,1);tl[:]=tl*(1-s)+A*s
# ---------- quadro ----------
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=TN.NOMES[k];f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    if n=='abre':cola(tl,TIT,540,344,1+.04*math.exp(-t/.09)*math.cos(t*30),-1.6)
    if n=='fim':
        q=t-a;vz=(t-(D-.34))/.22
        if vz<=0:
            solta(tl,PERG,t,a+.12,540,336,1+.012*math.sin(t*5),-1.6,.5,6);e=q-(E(13)-a)-.55
            if e>0:cola(tl,MANDA,540,1516,.98*pula(e+.02,.16,.2)*(1+.012*math.sin(t*7)),1.2)
        else:cola(tl,PERG if vz<.5 else TIT,540,344 if vz>=.5 else 336,1.,-1.6,1,ex=max(.05,abs(math.cos(math.pi*min(1,vz)))))
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z and not(n=='fim' and t>E(13)+.5):carimba(tl,im,t,x,540,y,0,.16 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(n,round(c,2)) for n,c in zip(TN.NOMES,CORT)])
