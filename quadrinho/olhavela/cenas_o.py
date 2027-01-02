# ---------- as 20 cenas da vela ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
NO,ESC,QU=(.58,.56,.74),(.26,.30,.56),(.70,.62,.62) # luz do que sobra: noite, escuro, quente
FL_Y=1404-(1196-PAV[1])*VK # altura do pavio no mundo
def cena0(tl,t,i,b=None): # olha bem pra essa vela: o Ogã atrás da mesa, a vela na frente
    u=t/1.4;c=Cam(540,1000,1.+.02*u);cena_(tl,c,812,t,normal(t),NO,quem=lambda q:ogo(q,'desafia',BO[i] if b is None else b,1.10+.02*u,(585,440),(350,800),t,i,0,-1+2*math.sin(t*2.2),luz=(1.06,1.02,1.0)))
@plano
def abre(tl,t,q,u,i):cena0(tl,t,i)
@plano
def quantas(tl,t,q,u,i): # quantas vezes ela vai mudar?
    c=Cam(540,lerp(880,850,u),1.22+.08*u);cena_(tl,c,540,t,normal(t),NO,borra=1)
    for k,(x,y,s,g) in enumerate(((196,800,.62,-14),(886,740,.74,12),(214,1130,.50,10),(872,1120,.56,-12))):
        e=t-(W(0,5)-.02+.16*k)
        if e>0:cola(tl,INT,x+8*math.sin(t*2+k),y+12*math.sin(t*2.4+k*2),s*pula(e+.02,.16,.2),g+4*math.sin(t*2.2+k))
def _int(cor=(255,214,66)):f=Folha(360,460,120,2);f.letra('?',180,236,420,cor=cor,borda=26,cb=TINTA);f.letra('?',180,236,420,cor=cor,borda=0);return f.pronta()
INT=_int()
ALTA=C['alta']+.24 # a chama cresce aqui
def fl_alta(t):v=sai((t-ALTA)/.42);n=normal(t);return dict(h=lerp(n['h'],478,v),w=lerp(54,47,v),inc=n['inc']*(1-v),trem=1-.94*v)
@plano
def alta(tl,t,q,u,i): # alta e parada: a chama cresce e fica quieta
    c=Cam(540,lerp(900,820,ss(0,1,u)),1.20+.06*u);x,y=cena_(tl,c,540,t,fl_alta(t),QU);muda(tl,t,ALTA,x,y-180*c.z)
@plano
def leem(tl,t,q,u,i): # muita gente lê: pedido aceito
    c=Cam(540,950,1.06+.03*u);a=W(1,7)-.05;h=tranco(t,a,13);c.h=h;cena_(tl,c,286,t,fl_alta(t),QU);k=pula(q+.04,.16,.16);x,y,s=726+h[0],750+h[1],.80*k;papel_(tl,PAPEL,x,y,s,2.5+.8*math.sin(t*1.7))
    if t>=a:e=t-a;carimba_(tl,'aceito',x+6,y+44,(1+1.1*math.exp(-e/.05))*.98,-13,min(1,e/.05));clareia(tl,x,y,420,(190,255,190),.26*math.exp(-e/.2));aneis(tl,e,x,y+30,(210,255,200),120,1300,.36)
SO,DE,FI=W(2,0)-.10,W(2,1)-.06,E(2,2)
def fl_sobe(t): # sobe na palavra "sobe", desce na palavra "desce", e continua
    h=230+250*pulso(t,SO,SO+.20,DE-.06,DE+.18)-150*pulso(t,DE+.02,DE+.24,FI+.10,FI+.34)
    if t>FI+.10:h+=120*math.sin((t-FI-.10)*7.6)*ss(FI+.10,FI+.4,t)
    return dict(h=h*(1+.03*math.sin(t*19)),w=54+8*math.sin(t*7.6),inc=12*math.sin(t*3.1),trem=1.3)
@plano
def sobe(tl,t,q,u,i): # sobe e desce
    f=fl_sobe(t);c=Cam(540,840,1.24+.04*u,tranco(t,DE+.10,7));x,y=cena_(tl,c,540,t,f,NO);muda(tl,t,SO+.02,x,y-160)
BOL=((0,226,440,.92,W(2,3)-.10),(1,556,310,.90,W(2,4)-.04),(2,884,460,.92,W(2,6)-.08))
@plano
def longe(tl,t,q,u,i): # sua cabeça está longe: celular, relógio, conta
    c=Cam(540,1000,1.0+.03*u);cena_(tl,c,250,t,fl_sobe(t),NO,quem=lambda z:ru(z,'limpo',.98+.03*u,(676,840),t,i,0,giro=1.4*math.sin(t*1.6),cab=5+2.5*math.sin(t*1.9)))
    for n,x,y,s,a in BOL:balde(tl,t,a,n,x,y,s)
@plano
def volta(tl,t,q,u,i): # volta pro pedido: os balões estouram, ela fecha os olhos
    a=W(2,7)-.02;v=ss(a,a+.5,t);c=Cam(540,1000,1.03+.04*u);f=fl_sobe(t);n=normal(t);f={k:lerp(f.get(k,1),n[k],v) for k in n}
    def g(z):x=ru(z,'olhos',1.01+.04*u,(676,840),t*.8,i,0,cab=-1-2*v,so=True);halo(z,x,(255,220,140),.55*v,40);poe(z,x)
    cena_(tl,c,250,t,f,lp(NO,QU,v),quem=g)
    for n,x,y,s,a_ in BOL:balde(tl,t,a_,n,x,y,s,a+.09*n)
    poeira(tl,t,5,18,(420,520,980,1300),(0,-70),(3,8),ORO,.8*v)
lp=lambda a,b,k:tuple(lerp(x,y,k) for x,y in zip(a,b))
@plano
def segue(tl,t,q,u,i): # segue o Meu Congá, e aprende a olhar a sua
    h=tranco(t,APERTA,8);c=Cam(540,1000,1.+.02*u,h);cena_(tl,c,226,t,normal(t),QU,ev=.80,quem=lambda z:ogo(z,'terno',BO[i],1.18+.03*u,(575,450),(680+h[0],1090+h[1]),t,i,0,1.5*math.sin(t*2.6),luz=(1.06,1.02,1.0)));poeira(tl,t,9,26,(20,300,1060,1500),(-10,-40),(3,8),ORO,.8);cartao(tl,t,APERTA,k=pula(q+.05,.12,.14),h=h);dedo(tl,t,APERTA)
LA=lambda t0:((112,t0,560,19,1.7),(330,t0+.16,430,16,1.5),(226,t0+.34,700,21,1.2),(412,t0+.50,330,15,1.6),(168,t0+.80,300,14,1.4)) # x no desenho, quando começa, até onde desce, grossura, pressa
CH=C['chorou']+.18
@plano
def chorou(tl,t,q,u,i): # chorou: a cera desce
    c=Cam(540,lerp(980,1060,ss(0,1,u)),1.62+.06*u);x,y=cena_(tl,c,540,t,dict(normal(t),h=200),(.52,.56,.82),L=LA(CH));e=t-CH;clareia(tl,540,900,420,(170,200,255),.30*math.exp(-max(0,e)/.2)*(e>0));e>0 and aneis(tl,e,540,820,(214,230,255),80,1200,.40)
@plano
def dificil(tl,t,q,u,i): # pedido difícil
    c=Cam(540,950,1.06+.03*u);a=W(4,2)-.05;h=tranco(t,a,13);c.h=h;cena_(tl,c,286,t,dict(normal(t),h=190),(.52,.56,.80),L=LA(CH));k=pula(q+.04,.16,.16);x,y,s=726+h[0],750+h[1],.80*k;papel_(tl,PAPEL,x,y,s,2.5+.8*math.sin(t*1.7))
    if t>=a:e=t-a;carimba_(tl,'dificil',x+6,y+44,(1+1.1*math.exp(-e/.05))*.98,-13,min(1,e/.05));aneis(tl,e,x,y+30,(255,206,190),120,1300,.36)
@plano
def reza(tl,t,q,u,i): # reza mais um pouco: olhos fechados, a luz cresce
    v=ss(.1,1.2,q);c=Cam(540,1000,1.03+.05*u)
    def g(z):x=ru(z,'olhos',1.03+.05*u,(676,840),t*.8,i,0,cab=-3+1.5*math.sin(t*1.5),so=True);halo(z,x,(255,222,150),.75*v,44);poe(z,x)
    cena_(tl,c,250,t,dict(normal(t),h=210+60*v),lp((.52,.56,.80),QU,v),L=LA(CH),quem=g);poeira(tl,t,5,34,(380,300,1000,1300),(0,-120),(3,9),ORO,.95*v)
def fl_danca(t,f=1.):return dict(h=196*(1+.08*math.sin(t*27)),w=56,inc=f*(150*math.sin(t*9.4)+60*math.sin(t*15.1+1)),trem=1+.8*f)
def vento_(tl,t,n,f,y0=300,y1=1300,seed=3): # riscos de vento, da janela para dentro
    r=np.random.default_rng(seed)
    for k in range(n):
        a,b,c_=r.random(3);v=(t*(1.1+.7*b)+a)%1;x=lerp(-300,1300,v);y=lerp(y0,y1,c_)+30*math.sin(v*7+k);l=150+170*b;Q=curva([(x,y),(x+l*.4,y-16),(x+l*.8,y+10),(x+l,y-4)],False,8);w=math.sin(math.pi*v)*f
        if w>.05:B=tl.copy();cv2.polylines(B,[np.round(Q*16).astype('int32')],False,(226,236,255),max(2,int(7*w)),cv2.LINE_AA,4);tl[:]=tl*(1-.6*w)+B*.6*w
@plano
def dancou(tl,t,q,u,i): # dançou: o vento entra pela janela
    v=ss(0,.18,q);c=Cam(540,860,1.18+.05*u,(6*math.sin(t*11),0));x,y=cena_(tl,c,540,t,fl_danca(t,v),NO,L=LA(CH));vento_(tl,t,9,.9*v);muda(tl,t,C['dancou']+.10,x,y-120)
def janela_(tl,t,ab,c,luz): # janela aberta que fecha: ab = 1 aberta, 0 fechada
    parede(tl,c,0,0,1.);z=c.z
    if ab<1:
        a=ab*math.radians(84);w=(AB[2]-AB[0])/2*math.cos(a);pe=1+.30*math.sin(a)
        for k in(0,1):
            X0=AB[0] if k==0 else AB[2];X1=X0+w*(1 if k==0 else -1);ym=(AB[1]+AB[3])/2;hh=(AB[3]-AB[1])/2+3;D_=np.float32([c(X0,ym-hh),c(X1,ym-hh*pe),c(X1,ym+hh*pe),c(X0,ym+hh)]);im=X['folha'];hi,wi=im.shape[:2];S__=np.float32([[0,0],[wi,0],[wi,hi],[0,hi]]);q=cv2.warpPerspective(im,cv2.getPerspectiveTransform(S__,D_),(LARG,ALT),flags=cv2.INTER_AREA);q[...,:3]*=1-.35*math.sin(a);poe(tl,np.clip(q,0,255))
@plano
def janela(tl,t,q,u,i): # antes de tudo, fecha a janela
    f=1-ss(FECHA-.30,FECHA-.02,t);v=(1-min(1,max(0,(t-(FECHA-.30))/.28))**2.2);h=tranco(t,FECHA,20);c=Cam(540,1000,1.02+.03*u,h);janela_(tl,t,v,c,1);vento_(tl,t,12,.95*f,320,1200);mesa(tl,c);n=normal(t);g=fl_danca(t,1);g['inc']=170+70*math.sin(t*13);w=ss(FECHA,FECHA+.30,t);fl={k:lerp(g.get(k,1),n[k],w) for k in n};px,py=c(300,FL_Y);ilumina(tl,px,py-90,.62,NO);vela(tl,c,300,t,fl,LA(CH),1.,NO)
    e=t-FECHA
    if e>0:
        aneis(tl,e,540,786,(255,236,206),120,1700,.40)
        for k in range(10):w_=2*math.pi*k/10+.2;r=260+320*sai(e/.5);s=1-ss(.25,.6,e);s>0 and pufe(tl,540+r*.55*math.cos(w_),786+r*1.05*math.sin(w_),34*s,.85*s,(226,206,184))
@plano
def calma(tl,t,q,u,i): # silêncio: a chama fica quieta… e apaga sozinha
    e=t-PUF;c=Cam(540,lerp(900,870,u),1.20+.06*u);a=1-ss(0,.10,e);h=lerp(230,150,ss(PUF-.55,PUF-.05,t))*(1+.02*math.sin(t*9))*(1-ss(0,.10,e));f=dict(h=h,w=50,inc=3*math.sin(t*2),trem=.35)
    x,y=cena_(tl,c,540,t,f if a>0 else None,lp(NO,ESC,1-a),L=LA(CH),fechada=1,ac=a);fumo(tl,t,x,y,PUF,.85);e>0 and e<.4 and clareia(tl,x,y,60,(255,110,40),.8*(1-e/.4))
def escuro(tl,c,vx,t,quem=None,brasa=0.):
    x,y=cena_(tl,c,vx,t,None,ESC,L=LA(CH),fechada=1,ac=0.,quem=quem);fumo(tl,t,x,y,PUF,.75)
    if brasa>0:clareia(tl,x,y+6,40,(255,96,30),brasa)
    return x,y
@plano
def cade(tl,t,q,u,i): # apagou! e o meu pedido? o rosto dela no escuro
    h=tranco(t,W(6)-.02,14);c=Cam(540,900,1.10);parede(tl,c,1,1);tl*=np.array((.34,.40,.74),'float32');clareia(tl,250,700,520,(120,150,240),.20);v=ss(W(6,1)-.1,W(6,1)+.2,t)
    x=RV.figura('susto',BM[i],1.46+.08*u,(528+h[0],770+h[1]),t,1.2*math.sin(t*2),None,0,EN[min(i,N)],0.,2.2*(1-v)+.5,luz=(.56,.62,.90));poe(tl,x);clareia(tl,300,640,420,(140,170,255),.16);aroma(tl,[(-40,1500),(120,1240),(60,980),(190,720),(110,420)],t,((150,152,176),(206,210,226),(50,50,76)),34,1.,0.,34,1.5,.60,1,3.4);tl*=VIN**.8
@plano
def apaga(tl,t,q,u,i): # a vela apaga.
    escuro(tl,Cam(540,lerp(880,900,u),1.24+.05*u),540,t,brasa=.55*(1-ss(.2,1.2,q)))
@plano
def pedido(tl,t,q,u,i): # o seu pedido, não: o papel acende sozinho no escuro
    v=ss(.02,.45,q);n=W(7,6)-.05;g=ss(n,n+.14,t);c=Cam(540,900,1.06);x,y=escuro(tl,c,540,t);px,py,s=540,760-14*math.sin(t*1.6),lerp(.66,.98,sai(q/.6))*(1+.05*math.exp(-max(0,t-n)/.08)*(t>n));tl*=1-.25*v
    aroma(tl,[(x,y),(x+50,y-90),(x-46,y-190),(px+20,py+260)],t,((255,206,96),(255,246,206),(150,84,24)),34,ss(0,.35,q),0.,22,1.4,.9*v,2,7.)
    feixes_(tl,t,px,py,16,(.34+.50*g)*v,(255,206,110),260,1700);clareia(tl,px,py,620,(255,196,96),(.40+.34*g)*v);papel_(tl,np.clip(PAPEL*np.append(np.array((1.04,1.02,.98),'float32')*lerp(.5,1,v),1).astype('float32'),0,255),px,py,s,-2+.8*math.sin(t*1.6),min(1,q/.08));poeira(tl,t,6,46,(80,260,1000,1400),(0,-110),(3,9),ORO,.95*v)
    if t>n:e=t-n;aneis(tl,e,px,py,(255,236,170),200,1700,.45);[estrela(tl,px+(430+90*sai(e/.4))*math.cos(w),py+(470+100*sai(e/.4))*math.sin(w),54*(1-ss(.35,.8,e)),20*k) for k,w in enumerate(np.linspace(.3,2*math.pi+.3,8,endpoint=False))]
@plano
def acende(tl,t,q,u,i): # acende de novo: o fósforo risca e o pavio pega
    a=ss(PEGA,PEGA+.16,t);n=normal(t);c=Cam(540,900,1.18+.04*u);e=t-RISCA;f=dict(n,h=n['h']*(sai((t-PEGA)/.25)+.35*math.exp(-max(0,t-PEGA)/.12)*(t>PEGA)));mx,my=c(540,FL_Y);k=ss(RISCA+.10,PEGA,t);r=ss(PEGA+.18,PEGA+.62,t);X_,Y_=lerp(900,mx+20,k)+560*r,lerp(980,my-16,k)+60*r
    parede(tl,c,1,1);mesa(tl,c);fm=(1-r)*min(1,max(0,e)/.05)
    if a>0:ilumina(tl,mx,my-90,.62*a,lp(ESC,NO,a))
    else:ilumina(tl,X_,Y_,.40*fm,ESC,520.)
    x,y=vela(tl,c,540,t,f if a>0 else None,LA(CH),a,ESC);cola(tl,X['fosforo']*np.append(np.array((1.,.94,.84),'float32')*(.55+.45*fm),1).astype('float32'),X_,Y_,.62,24,1,ancora=(58,68))
    if e>0 and r<1:chama(tl,X_+4,Y_-4,150*(1+1.1*math.exp(-e/.07))*(1-r)*(1+.06*math.sin(t*25)),34,30*math.sin(t*6),t,1.2)
    if e>0:[cv2.circle(tl,(int((X_+260*e*math.cos(w)*(1+.5*math.sin(w*3)))*8),int((Y_+260*e*math.sin(w)+500*e*e)*8)),int(6*(1-e/.3)*8),(255,226,140),-1,cv2.LINE_AA,3) for w in np.linspace(0,2*math.pi,14) if e<.3]
    muda(tl,t,PEGA+.02,x,y-130)
@plano
def perto(tl,t,q,u,i): # e fica perto dela.
    c=Cam(540,1000,1.02+.05*u);cena_(tl,c,262,t,normal(t),QU,L=LA(CH),fechada=1,quem=lambda z:ru(z,'limpo',1.03+.05*u,(676,830),t,i,0,giro=1.0*math.sin(t*1.8),cab=-3+1.5*math.sin(t*2)));poeira(tl,t,5,16,(60,300,1020,1300),(0,-60),(3,8),ORO,.7)
def _final(tl,t,i,b=None):
    q=t-C['fim'];c=Cam(540,1000,1.+.006*q);cena_(tl,c,812,t,normal(t),NO,L=LA(CH),fechada=1,quem=lambda z:ogo(z,'terno',BO[i] if b is None else b,1.22+.01*q,(575,450),(350,850),t,i,0,1.6*math.sin(t*2.0),luz=(1.06,1.02,1.0)))
@plano
def fim(tl,t,q,u,i): # e aí, quantas vezes ela mudou?
    s=ss(D-.42,D-.08,t);_final(tl,t,i)
    if s>0:S_=np.zeros_like(tl);cena0(S_,max(0,t-D+.0)+0,0,1 if t>D-.10 else 0);tl*=1-s;tl+=S_*s
PQ=E(9)+.16
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    if n in('abre','quantas'):z=C['alta'];cola(tl,TIT,540,338-700*ss(z-.12,z-.01,t),1+.03*math.exp(-t/.09)*math.cos(t*30),-1.6)
    if n=='fim':
        e=t-PQ;s=ss(D-.40,D-.18,t);e>0 and solta(tl,PERG,t,PQ,540,338-800*s,.98*(1+.010*math.sin(t*6)),-1.6,.5,5)
        if e>.55:cola(tl,COME,540,1520+900*s,.98*pula(e-.53,.16,.2)*(1+.012*math.sin(t*7)),1.2)
        if t>D-.20:cola(tl,TIT,540,338-700*(1-ss(D-.20,D-.03,t)),1,-1.6)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z:carimba(tl,im,t,x,540,y,0,.14 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR_[1]+AR_[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL])
