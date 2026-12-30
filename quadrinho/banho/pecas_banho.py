# peças do "Banho da virada" (vídeo de ensinar): ramos de arruda, alecrim e manjericão, sol, praia, chuveiro, panela, coador, toalha, chão de terra
import os,sys,math,numpy as np,cv2
AQ=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQ)
if len(sys.argv)<2:sys.argv.append(AQ)
from nanquim import Folha,curva,reta,caixa,bola,TINTA,_nuvem
import pecas_dificil as PD
BR=(255,250,240);LARG,ALT=1080,1920
def gira(P,x,y,g,L=1.):c,n=math.cos(math.radians(g))*L,math.sin(math.radians(g))*L;return [(x+c*a-n*b,y+n*a+c*b) for a,b in P]
GOMO=[(0,0),(.35,-.20),(.74,-.27),(1.,-.12),(1.04,.04),(.94,.20),(.62,.26),(.28,.16)] # folhinha de arruda: fina no pé e redonda na ponta
def gomo(f,x,y,L,g,cor,esp=3.4):f.forma(curva(gira(GOMO,x,y,g,L),True,6),cor,esp,mancha=.08,beira=.20);f.pena(gira([(.08,.0),(.80,.0)],x,y,g,L),max(1.6,L*.045),cor=tuple(int(v*.62) for v in cor))
def cola4(D,im,x,y,esc,giro,anc): # cola uma figurinha dentro de outra figura transparente (rápido: só mexe no pedaço)
    g=math.radians(giro);c,n=math.cos(g)*esc,math.sin(g)*esc;h,w=im.shape[:2];M=np.float32([[c,-n,x-c*anc[0]+n*anc[1]],[n,c,y-n*anc[0]-c*anc[1]]]);k=np.array([[0,0,1],[w,0,1],[w,h,1],[0,h,1]])@M.T;x0,y0=max(0,int(k[:,0].min())-2),max(0,int(k[:,1].min())-2);x1,y1=min(D.shape[1],int(k[:,0].max())+3),min(D.shape[0],int(k[:,1].max())+3)
    if x1<=x0 or y1<=y0:return
    M[0,2]-=x0;M[1,2]-=y0;r=np.clip(cv2.warpAffine(im,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if esc<.6 else cv2.INTER_LINEAR),0,255);q=D[y0:y1,x0:x1];q*=1-r[...,3:]/255;q+=r
def _fig(w,h,seed,faz_):f=Folha(w,h,seed,2);faz_(f);return f.pronta()
def _gomos():return [_fig(150,90,850+k,lambda f,c=c:gomo(f,14,46,122,0,c,6)) for k,c in enumerate(((120,170,138),(98,152,124),(142,188,146),(110,162,140)))]
AG=[(0,0),(.3,-.075),(.8,-.07),(1,0),(.8,.07),(.3,.075)]
def _agulhas():return [_fig(150,40,860+k,lambda f,c=c:(f.forma(curva(gira(AG,10,20,0,130),True,5),c,5.6,mancha=.06,beira=.14),f.pena([(26,20),(126,20)],3.4,cor=(176,204,164)))) for k,c in enumerate(((72,124,86),(90,142,98),(62,108,78),(104,156,108)))]
def _folhas(C):return [_fig(250,150,870+k,lambda f,c=c,k=k:PD.folha(f,130,75,200,0,c,k*7+3)) for k,c in enumerate(C)]
def _traco(D,P,e,cor): # cabinho rápido
    for w,c in((e+7,TINTA),(e,cor)):
        m=np.zeros(D.shape[:2],'uint8');cv2.polylines(m,[np.round(np.array(P)*16).astype('int32')],False,255,max(1,int(round(w))),cv2.LINE_AA,4);a=m[...,None].astype('float32')/255;D*=1-a;D+=a*np.array([*c,255],'float32')
def ponto_(P,u):P=np.array(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];q=u*d[-1];x,y=np.interp(q,d,P[:,0]),np.interp(q,d,P[:,1]);e=.01*d[-1];a=math.degrees(math.atan2(np.interp(q+e,d,P[:,1])-np.interp(q-e,d,P[:,1]),np.interp(q+e,d,P[:,0])-np.interp(q-e,d,P[:,0])));return x,y,a
def barbante(f,x,y,w):
    for k in range(4):f.pena(curva([(x-w,y+k*11-5),(x,y+k*11+4),(x+w,y+k*11-5)]),13,afina=False);f.pena(curva([(x-w,y+k*11-5),(x,y+k*11+4),(x+w,y+k*11-5)]),8,cor=(222,182,116),afina=False)
def _amarra(D,y,w):
    B=_fig(200,120,880,lambda f:barbante(f,100,42,w));cola4(D,B,310,y,1,0,(100,56))
def arruda():
    D=np.zeros((820,620,4),'float32');r=np.random.default_rng(4);G=_gomos();CB=(128,156,96)
    for s,(tx,ty) in ((-1,(120,170)),(1,(500,160)),(0,(312,70))):
        H=curva([(310+10*s,800),(310+16*s,620),(310+(tx-310)*.55,400),(tx,ty)],False,20);_traco(D,H,7,CB)
        for k in range(6):
            u=.34+.115*k;x,y,a=ponto_(H,min(.985,u))
            for l in(-1,1):
                g=a+l*(50-3*k);L=132*(1-.38*u)+8*r.random();R_=curva([(x,y),(x+L*.55*math.cos(math.radians(g)),y+L*.55*math.sin(math.radians(g))-6),(x+L*math.cos(math.radians(g-l*9)),y+L*math.sin(math.radians(g-l*9)))],False,8);_traco(D,R_,3,CB)
                for v,ab in((.45,58),(.45,-58),(.74,46),(.74,-46),(1.,0)):px,py,pa=ponto_(R_,min(.98,v));cola4(D,G[int(r.integers(4))],px,py,(42+9*r.random())/122,pa+ab+6*r.normal(),(14,46))
        x,y,a=ponto_(H,.99)
        for ab in(-62,-24,16,54):cola4(D,G[int(r.integers(4))],x,y,.40,a+ab,(14,46))
    def flor(f):
        for q in range(4):a=q*90+35;f.forma(bola(40+22*math.cos(math.radians(a)),40+22*math.sin(math.radians(a)),20,14,a),(250,218,62),5,mancha=.04,beira=.12)
        f._poe((150,150,40),f._m(bola(40,40,10)))
    F=_fig(80,80,881,flor)
    for k,(x,y) in enumerate(((286,62),(338,48),(312,96),(108,150),(150,132),(486,140),(528,152))):cola4(D,F,x,y,.58,k*31,(40,40))
    _amarra(D,676,34);return D
def alecrim():
    D=np.zeros((820,620,4),'float32');r=np.random.default_rng(6);G=_agulhas()
    for s,(tx,ty) in enumerate(((92,240),(530,230),(200,110),(424,96),(312,40))):
        H=curva([(310+(tx-310)*.05,800),(310+(tx-310)*.12,640),(310+(tx-310)*.62,400),(tx,ty)],False,20);_traco(D,H,8,(150,120,78))
        for k in range(26):
            u=.27+.028*k;x,y,a=ponto_(H,min(.99,u))
            for l in(-1,1):cola4(D,G[int(r.integers(3))],x,y,(70-26*u)*(1+.10*r.normal())/130,a+l*(42-14*u)+4*r.normal(),(10,20))
        x,y,a=ponto_(H,.99)
        for ab in(-20,0,20):cola4(D,G[3],x,y,.34,a+ab,(10,20))
    def flor(f):
        for q in range(3):a=q*120+20;f.forma(bola(36+16*math.cos(math.radians(a)),36+16*math.sin(math.radians(a)),18,12,a),(176,160,226),5,beira=.1)
    F=_fig(72,72,882,flor)
    for k,(x,y) in enumerate(((150,300),(470,280),(250,210),(392,190),(318,150))):cola4(D,F,x,y,.6,k*40,(36,36))
    _amarra(D,684,32);return D
def manjericao():
    D=np.zeros((820,620,4),'float32');r=np.random.default_rng(8);G=_folhas(((92,176,64),(118,198,78),(74,156,58)));N=_folhas(((142,214,96),(156,222,110)))
    for s,(tx,ty) in enumerate(((150,300),(470,290),(310,150))):
        H=curva([(310+(tx-310)*.05,800),(310+(tx-310)*.12,650),(310+(tx-310)*.7,470),(tx,ty)],False,20);_traco(D,H,10,(140,180,96))
        for u,L in((.52,186),(.72,198),(.90,168)):
            x,y,a=ponto_(H,u)
            for l in(-1,1):cola4(D,G[int(r.integers(3))],x,y,L/200,a+l*(66-20*u),(30,75))
        x,y,a=ponto_(H,.99)
        for ab,L in((-34,122),(34,122),(0,136)):cola4(D,N[int(r.integers(2))],x,y,L/200,a+ab,(30,75))
    _amarra(D,710,34);return D
def solta_(q,k): # uma folhinha solta de cada erva
    f=Folha(170,170,810+k,2)
    if q=='a':
        f.pena(curva([(20,140),(70,100),(118,52)]),6);f.pena(curva([(20,140),(70,100),(118,52)]),3,cor=(128,156,96))
        for x,y,g in((60,108,-100),(62,106,10),(92,78,-104),(94,78,14),(116,54,-46)):gomo(f,x,y,46,g,((120,170,138),(98,152,124))[k%2])
    if q=='l':
        H=curva([(20,146),(80,92),(146,26)],False,10);f.pena(H,7);f.pena(H,4,cor=(150,120,78))
        for u in np.linspace(.12,.95,9):
            x,y,a=ponto_(H,float(u))
            for l in(-1,1):P=gira([(0,0),(.3,-.08),(.8,-.07),(1,0),(.8,.07),(.3,.08)],x,y,a+l*36,44);f.forma(curva(P,True,5),((72,124,86),(96,148,102))[k%2],2.6)
    if q=='m':PD.folha(f,86,84,142,-42,((92,176,64),(124,202,82))[k%2],30+k)
    return f.pronta()
def sol():
    f=Folha(900,900,820,2)
    for k in range(16):a=k*22.5;L=(430,350)[k%2];w=(8.2,6.4)[k%2];f.forma(reta([(450+236*math.cos(math.radians(a-w)),450+236*math.sin(math.radians(a-w))),(450+L*math.cos(math.radians(a)),450+L*math.sin(math.radians(a))),(450+236*math.cos(math.radians(a+w)),450+236*math.sin(math.radians(a+w)))]),((255,150,40),(255,190,60))[k%2],10,mancha=.05,beira=.12)
    f.forma(bola(450,450,214),(255,202,58),13,mancha=.05,beira=.20);f._poe((255,232,140),f._m(bola(410,400,120,104,-30))*.55);f.pena(curva([(300,390),(330,318),(402,276)]),14,cor=(255,250,220));return f.pronta()
def praia(): # praia de dia, céu limpo
    y,x=np.mgrid[0:ALT,0:LARG].astype('float32');n=cv2.resize(_nuvem(831,960,540),(LARG,ALT));A=lambda c:np.array(c,'float32');k=np.clip(y/860,0,1)[...,None];z=A((86,178,232))*(1-k)+A((214,240,248))*k
    m=np.clip((y-860)/1.5,0,1)[...,None];q=np.clip((y-860)/420,0,1)[...,None];z=z*(1-m)+(A((30,122,170))*(1-q)+A((92,196,206))*q)*m;b=1270+26*np.sin(x/150)+12*np.sin(x/57+1);m=np.clip((y-b)/2,0,1)[...,None];q=np.clip((y-b)/600,0,1)[...,None];z=z*(1-m)+(A((250,226,172))*(1-q)+A((232,192,124))*q)*m;z*=(1+.030*n)[...,None];tl=np.clip(z,0,255).copy()
    P=lambda d,h=0:np.round(np.c_[np.arange(0,LARG+9,9),1270+d+26*np.sin(np.arange(0,LARG+9,9)/150)+12*np.sin(np.arange(0,LARG+9,9)/57+1)]*16).astype('int32');cv2.polylines(tl,[P(-6)],False,(250,253,255),34,cv2.LINE_AA,4);cv2.polylines(tl,[P(-26)],False,(196,234,236),9,cv2.LINE_AA,4);cv2.polylines(tl,[P(14)],False,(214,178,116),6,cv2.LINE_AA,4);cv2.line(tl,(0,860),(LARG,860),(24,70,104),6,cv2.LINE_AA);r=np.random.default_rng(5)
    for _ in range(26):a,b_,c=r.random(3);yy=int(890+330*b_);xx=int(a*LARG);w=int(30+90*c);cv2.polylines(tl,[np.round(curva([(xx,yy),(xx+w*.5,yy-7),(xx+w,yy)])*16).astype('int32')],False,(226,248,250),4,cv2.LINE_AA,4)
    for _ in range(150):a,b_=r.random(2);cv2.circle(tl,(int(a*LARG),int(1330+580*b_)),int(2+3*r.random()),(206,164,98),-1,cv2.LINE_AA)
    return np.clip(tl,0,255).round().astype('uint8')
def guardasol():
    f=Folha(760,980,832,2);f.pena(reta([(400,150),(356,968)],False),22,afina=False);f.pena(reta([(400,150),(356,968)],False),12,cor=(236,226,206),afina=False);T=(400,96);B_=[(40,372),(180,404),(330,418),(480,414),(620,392),(730,350)]
    for k in range(5):
        a,b=B_[k],B_[k+1];C=curva([a,((a[0]+b[0])/2,(a[1]+b[1])/2-26),b],False,8);E1=curva([T,((T[0]+a[0])/2+(a[0]-400)*.16,(T[1]+a[1])/2-52),a],False,10);E2=curva([T,((T[0]+b[0])/2+(b[0]-400)*.16,(T[1]+b[1])/2-52),b],False,10);f.forma(np.vstack([E1,C,E2[::-1]]),((226,58,52),(255,248,236))[k%2],9,mancha=.05,beira=.14)
    f.forma(bola(400,92,15),(226,58,52),7);return f.pronta()
def chuveiro():
    f=Folha(640,420,833,2);C=curva([(640,70),(470,66),(360,80),(318,150),(316,190)],False,16);f.pena(C,50,afina=False,treme=.3);f.pena(C,33,cor=(176,190,206),afina=False,treme=.3);f.pena(C-np.array([6,8]),7,cor=(236,242,248),treme=.3);f.forma(curva([(276,190),(358,190),(400,250),(484,300),(484,326),(150,326),(150,300),(234,250)],True,8),(176,190,206),11,mancha=.05,beira=.22);f.forma(bola(317,326,170,24),(120,134,154),9)
    for k in range(9):f._poe((40,46,58),f._m(bola(197+k*30,326+5*math.sin(k),6,4)))
    f.pena(curva([(210,292),(262,262),(286,216)]),9,cor=(240,246,250));return f.pronta()
def sabonete():
    f=Folha(460,300,834,2);f.forma(curva([(60,150),(76,84),(150,56),(310,56),(384,84),(400,150),(384,214),(310,242),(150,242),(76,214)],True,8),(252,206,216),12,mancha=.03,beira=.20);f.pena(curva([(112,150),(124,108),(170,92),(292,92),(338,108),(348,150),(338,192),(292,206),(170,206),(124,192)],True,6),5,True,cor=(224,150,170));f.letra('SABONETE',230,152,56,(196,96,126));f.pena(curva([(92,118),(108,84),(150,72)]),9,cor=(255,246,248));return f.pronta()
def panela(parte):
    f=Folha(900,620,835,2)
    if parte=='tras':
        f.forma(bola(450,150,330,70),(46,40,48),12,mancha=.05,beira=.05);return f.pronta()
    if parte in('agua','cha'):
        c=(150,212,232) if parte=='agua' else (150,186,92);f.forma(bola(450,176,296,50),c,6,mancha=.05,beira=.10);f.pena(curva([(250,170),(330,156),(420,154)]),7,cor=tuple(min(255,v+50) for v in c));f.pena(curva([(520,196),(600,190),(660,176)]),6,cor=tuple(min(255,v+40) for v in c));return f.pronta()
    P=np.vstack([curva([(120,152),(240,206),(450,222),(660,206),(780,152)],False,12),curva([(780,160),(764,330),(730,470),(650,540),(450,560),(250,540),(170,470),(136,330),(120,160)],False,12)]);m=f.forma(P,(206,52,46),14,mancha=.06,beira=.26)
    for s in(-1,1):H=curva([(450+s*326,250),(450+s*404,250),(450+s*414,318),(450+s*318,334)],False,8);f.pena(H,40,afina=False);f.pena(H,22,cor=(60,54,62),afina=False)
    f.pena(curva([(186,250),(198,360),(236,456)]),16,cor=(250,150,136));f.pena(curva([(140,176),(260,232),(450,248),(640,232),(760,176)]),8,cor=(250,170,156));return f.pronta()
def tampa():
    f=Folha(900,330,836,2);f.forma(curva([(110,268),(180,170),(330,110),(450,100),(570,110),(720,170),(790,268),(640,300),(450,310),(260,300)],True,8),(206,52,46),13,mancha=.06,beira=.22);f.forma(caixa(414,46,486,112,22),(46,40,48),10);f.forma(bola(450,44,52,28),(60,54,62),10);f.pena(curva([(214,216),(300,160),(396,136)]),14,cor=(250,150,136));return f.pronta()
def fogao(): # boca do fogão
    f=Folha(1080,300,837,2);f.forma(caixa(-20,96,1100,320),(228,232,238),11,mancha=.03,beira=.10)
    for x in(250,390,540,690,830):f.pena(reta([(x,24),(x+(x-540)*.10,104)],False),24,afina=False)
    f.pena(reta([(180,30),(900,30)],False),26,afina=False);f.forma(caixa(420,58,660,106,18),(74,70,80),9);return f.pronta()
def botao():
    f=Folha(190,190,838,2);f.forma(bola(95,95,78),(60,58,68),10,mancha=.05,beira=.22);f.forma(caixa(80,20,110,100,12),(236,238,244),6);return f.pronta()
def coador(parte):
    f=Folha(860,520,839,2)
    if parte=='tras':f.forma(bola(360,150,270,58),(212,220,232),11,mancha=.03);return f.pronta()
    H=curva([(626,150),(740,128),(836,120)],False,8);f.pena(H,46,afina=False);f.pena(H,28,cor=(206,52,46),afina=False);m=f._m(np.vstack([curva([(92,156),(200,202),(360,212),(520,202),(628,156)],False,10),curva([(628,160),(596,300),(500,400),(360,436),(220,400),(124,300),(92,160)],False,10)]));f._poe((236,240,246),m*.42);yy,xx=np.mgrid[0:520*2,0:860*2].astype('float32')/2;g=np.maximum(np.abs(((xx+yy)%26)-13),0);h=np.maximum(np.abs(((xx-yy)%26)-13),0);f._poe((96,104,120),m*np.clip(np.maximum(g-10.6,h-10.6)*1.0,0,1)*.9)
    f.pena(np.vstack([curva([(92,156),(124,300),(220,400),(360,436),(500,400),(596,300),(628,156)],False,10)]),13,afina=False);f.pena(curva([(92,156),(200,202),(360,212),(520,202),(628,156)],False,10),15,afina=False);f.pena(curva([(100,154),(200,198),(360,207),(520,198),(620,154)],False,10),6,cor=(236,240,246),afina=False);return f.pronta()
def toalha():
    f=Folha(560,820,840,2);f.pena(reta([(30,60),(530,60)],False),34,afina=False);f.pena(reta([(30,60),(530,60)],False),20,cor=(190,150,96),afina=False);f.forma(curva([(110,40),(280,30),(450,40),(462,300),(452,700),(420,742),(280,726),(150,744),(108,700),(98,300)],True,8),(252,250,244),12,mancha=.02,beira=.12)
    for y in(560,604):f.pena(curva([(112,y),(280,y-12),(450,y)]),16,cor=(84,170,150),afina=False)
    for x in(170,230,300,370):f.pena(curva([(x,120),(x+10,300),(x-6,500)]),4,cor=(206,206,214))
    return f.pronta()
def aviao():
    f=Folha(560,400,841,2);f.forma(reta([(30,190),(530,30),(330,370),(236,246)]),(255,255,252),11,mancha=.015,beira=.10);f.forma(reta([(236,246),(530,30),(250,350)]),(196,214,232),9,mancha=.02,beira=.12);f.forma(reta([(30,190),(530,30),(236,246)]),(250,252,255),9,mancha=.015,beira=.08);return f.pronta()
def broto(): # muda que nasce onde as folhas voltaram
    f=Folha(420,560,842,2);H=curva([(210,560),(204,420),(216,280),(208,150)],False,10);f.pena(H,18,afina=False);f.pena(H,11,cor=(120,170,84),afina=False)
    for x,y,L,g,s in((120,330,170,200,1),(306,290,176,-24,2),(138,190,150,214,3),(284,150,156,-34,4),(212,84,140,-92,5)):PD.folha(f,x,y,L,g,((92,176,64),(124,202,82))[s%2],s)
    return f.pronta()
def chao_terra(): # canteiro: céu de fim de tarde e terra
    y,x=np.mgrid[0:ALT,0:LARG].astype('float32');n=cv2.resize(_nuvem(843,960,540),(LARG,ALT));A=lambda c:np.array(c,'float32');k=np.clip(y/1180,0,1)[...,None];z=A((250,206,130))*(1-k)+A((255,238,196))*k;b=1180+20*np.sin(x/170+.6)+9*np.sin(x/61);m=np.clip((y-b)/2,0,1)[...,None];q=np.clip((y-b)/700,0,1)[...,None];z=z*(1-m)+(A((132,84,48))*(1-q)+A((84,50,28))*q)*m;z*=(1+(.035+.05*m[...,0])*n)[...,None];tl=np.clip(z,0,255).copy();r=np.random.default_rng(9)
    X=np.arange(0,LARG+9,9);cv2.polylines(tl,[np.round(np.c_[X,1180+20*np.sin(X/170+.6)+9*np.sin(X/61)]*16).astype('int32')],False,TINTA,13,cv2.LINE_AA,4)
    for _ in range(120):a,c=r.random(2);p=(int(a*LARG),int(1236+660*c));s=int(5+9*r.random());cv2.ellipse(tl,p,(s,int(s*.7)),float(r.random()*180),0,360,(172,122,78) if r.random()>.4 else (62,36,20),-1,cv2.LINE_AA)
    return np.clip(tl,0,255).round().astype('uint8')
R=PD.raiado
FUNDO=dict(f_verde=((92,150,92),(112,172,106),(232,244,200),540,960,24,41,.64,(24,64,40),.30),f_creme=((238,214,164),(246,226,184),(255,250,234),540,960,24,42,.62,(170,120,60),.24),f_sol=((250,150,36),(255,178,58),(255,240,170),540,820,28,43,.66,(180,60,10),.34),f_queima=((190,34,28),(214,54,36),(255,196,110),540,900,28,44,.60,(80,6,8),.40),f_agua=((112,190,206),(136,206,218),(240,252,252),540,900,24,45,.62,(20,90,120),.26))
LISTA={**{n:(lambda n=n:globals()[n]()) for n in('arruda','alecrim','manjericao','sol','guardasol','chuveiro','sabonete','tampa','fogao','botao','toalha','aviao','broto')},**{f's{q}{k}':(lambda q=q,k=k:solta_(q,k)) for q in'alm' for k in(0,1)},**{'pan_'+p:(lambda p=p:panela(p)) for p in('tras','agua','cha','frente')},**{'coa_'+p:(lambda p=p:coador(p)) for p in('tras','frente')},'f_praia':lambda:praia(),'f_terra':lambda:chao_terra(),**{n:(lambda a=a:R(*a)) for n,a in FUNDO.items()}}
PC=AQ+'/pc/'
def uma(n):
    import time;t0=time.time();np.save(PC+n+'.tmp.npy',np.clip(LISTA[n](),0,255).round().astype('uint8'));os.replace(PC+n+'.tmp.npy',PC+n+'.npy');return n,round(time.time()-t0,1)
def faz(so=()): # só desenha o que falta (ou o que foi pedido)
    from multiprocessing import Pool
    os.makedirs(PC,exist_ok=True);F=[n for n in LISTA if n in so or not os.path.exists(PC+n+'.npy')]
    with Pool(4) as p:
        for n,s in p.imap_unordered(uma,F):print(n,s,end=' | ',flush=True)
    np.savez(AQ+'/banho.npz',**{n:np.load(PC+n+'.npy') for n in LISTA});print('peças',len(LISTA))
if __name__=='__main__':
    import time;t0=time.time();faz(sys.argv[2:]);z=np.load(AQ+'/banho.npz')
    def fit(a,h,bg=(196,206,190)):
        a=a.astype('float32')
        if a.shape[2]==4:b=np.zeros_like(a[...,:3]);b[:]=bg;a=a[...,:3]+b*(1-a[...,3:]/255)
        return cv2.resize(a.clip(0,255).astype('uint8'),(max(1,int(a.shape[1]*h/a.shape[0])),h),interpolation=cv2.INTER_AREA)
    L=[[fit(z[k],560) for k in('arruda','alecrim','manjericao','sol','guardasol','toalha','broto')],[fit(z[k],260) for k in('chuveiro','sabonete','pan_tras','pan_agua','pan_cha','pan_frente','tampa','coa_tras','coa_frente','aviao')],[fit(z[k],170) for k in('fogao','botao','sa0','sa1','sl0','sl1','sm0','sm1')],[fit(z[k],520) for k in('f_praia','f_terra','f_verde','f_creme','f_sol','f_queima','f_agua')]]
    w=max(sum(a.shape[1]+6 for a in l) for l in L);P=[]
    for l in L:q=np.hstack([np.pad(a,((0,0),(0,6),(0,0)),constant_values=90) for a in l]);P.append(np.pad(q,((0,8),(0,w-q.shape[1]),(0,0)),constant_values=90))
    cv2.imwrite(AQ+'/ver/pecas.jpg',cv2.cvtColor(np.vstack(P),cv2.COLOR_RGB2BGR),[1,90]);print(round(time.time()-t0),'s')
