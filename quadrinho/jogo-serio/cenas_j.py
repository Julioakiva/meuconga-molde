# ---------- as 20 cenas do jogo, versão séria ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
INI=((560,430),(548,960)) # enquadramento do começo (o fim termina nele)
def ceninha(tl,t,i,u=0,k=0,b=None): # o Ogã, no atabaque, chama quem está vendo
    chao(tl,'oga',t,2+5*u,1+.02*k);riscos(tl,t,(540,1080),(600,860),70,.016,cor=(30,8,60),forca=.34);clareia(tl,540,900,620,(255,214,150),.16);ogo(tl,'desafia',BO[i] if b is None else b,1.08*(1+.05*u),(585,440),INI[1],t,i,0,-2+1.5*math.sin(t*2.2),jab=.5*k,toca=True)
@plano
def abre(tl,t,q,u,i): # nível impossível. de quem é?
    c=W(0,2);k=ss(c-.05,c+.10,t)*(1-ss(c+.42,c+.70,t));ceninha(tl,t,i,u,k,1 if t<.14 else None)
@plano
def optcha(tl,t,q,u,i): # Optchá!: moedas e rosas sobem com a mão dele no couro
    c=CHAMA['optcha'];h=tranco(t,c,12);chao(tl,'c_cigana',t,-4-4*u,1.05);riscos(tl,t,(540,1060),(520,700),80,.018,cor=(76,6,40),forca=.36);estoura(tl,t-c,[X['moedinha'],X['rosa0'],X['moedinha'],X['rosa1']],540,1100,30,8,2100,2300,(.8,1.4));ogo(tl,'desafia',BO[i],1.56+.10*u,(585,440),(540+h[0],1130+h[1]),t,i,0,-2+3*ss(0,.2,q))
def painel(tl,S_,P,q,d0=760): # quadro que sobe de baixo
    d=d0*(1-sai(q/.16));quadrinho(tl,S_,[(x,y+d) for x,y in P]);return d
PB=[(-30,1216),(1110,1130),(1110,1960),(-30,1960)];PF=[(-30,1080),(1110,1250),(1110,1960),(-30,1960)]
QP=dict(cigana='pensa1',ere='pensa2',oba='pensa3')
def vulto(tl,t,q,u,n,z=.58,pe=(560,1640)): # quem é? no escuro
    b=CONTA[QP[n]];e=max(0,t-max([x for x in b if x<=t+.017],default=b[0]));p=math.exp(-e/.12);chao(tl,'h_'+n,t,1.5*math.sin(t),1.02+.03*u+.012*p,540,860,1+.14*p);quem(tl,n,True,z*(1+.05*u+.010*p),(pe[0],pe[1]+20*u),t,1.1)
def nuvem_(tl,t,q,x,y,s,lado=1): # balão de pensamento com a interrogação
    k=pula(q-.10,.16,.25)
    if k<=0:return
    for a,b,r in((-150*lado,150,17),(-106*lado,104,27)):cv2.circle(tl,(int(x+a*s),int(y+b*s)),int(r*s*k)+5,TINTA,-1,cv2.LINE_AA);cv2.circle(tl,(int(x+a*s),int(y+b*s)),int(r*s*k),(255,252,244),-1,cv2.LINE_AA)
    cola(tl,NUV,x,y+4*math.sin(t*2.2),s*k,1.5*math.sin(t*1.8));cola(tl,INT_,x,y+4*math.sin(t*2.2)+2,.36*s*k,6*math.sin(t*3.0))
def _nuv():
    f=Folha(360,280,85,2);P=[];n=8
    for k in range(n*6):a=2*math.pi*k/(n*6);r=1+.11*abs(math.sin(a*n/2));P.append((180+140*r*math.cos(a),140+100*r*math.sin(a)))
    f.forma(P,(255,252,244),11,mancha=.015,beira=.05);return f.pronta().astype('float32')
NUV=_nuv();INT_=grito('?',300,(255,214,66),(40,30,90)).astype('float32')
@plano
def pensa1(tl,t,q,u,i): # quem está vendo pensa junto com ele
    vulto(tl,t,q,u,'cigana',pe=(600,1640));S_=np.zeros_like(tl);chao(S_,'rapaz',t,4*math.sin(t*1.3),1.05,540,1500);d=720*(1-sai(q/.16));rap(S_,'confuso',.74,(330,1540+d),t,i,0,b=0,cab=3+2*math.sin(t*1.6));painel(tl,S_,PB,q);nuvem_(tl,t,q,770,1420,1.05);numero(tl,t,'pensa1',150,1010,.95)
@plano
def cigano(tl,t,q,u,i): # do povo Cigano!
    chao(tl,'rapaz',t,-3+6*u,1.06,540,1000);riscos(tl,t,(540,1080),(560,760),70,.016,cor=(6,60,72),forca=.26);clareia(tl,540,880,520,(255,240,190),.22);rap(tl,'animado',1.10+.05*u,(560,1180-14*abs(math.sin((t-W(1))*5))*(t<E(1))),t,i,0,cab=-2+3*ss(0,.3,q))
@plano
def ciganos(tl,t,q,u,i): # isso. é um viva, cheio de alegria.
    v=ss(W(2,1)-.1,W(2,1)+.3,t);g=(3+3*v)*math.sin(t*3.6)*ss(.1,.4,q);revela(tl,t,q,u,i,'cigana',.655,(650,1776),atras=lambda:(chuva(tl,t,[X['rosa0'],X['rosa1']],9,240,4,(.5,.95)),estoura(tl,q,[X['moedinha'],X['rosa0'],X['moedinha']],640,1200,20,18,2100,2400,(.6,1.2)),estoura(tl,t-W(2,1),[X['rosa1'],X['moedinha']],640,1200,18,29,1900,2300,(.6,1.1))),extra=dict(sE=(24*math.sin(t*3.6),0),sD=(24*math.sin(t*3.6+.6),0),s2=(16*math.sin(t*3.6+.3),0)),giro=g*.5)
BAL=[X[f'bala{k}'] for k in range(5)]
@plano
def oni(tl,t,q,u,i): # Oni Beijada!: balas descem mansas
    c=CHAMA['oni'];chao(tl,'c_ere',t,6-6*u,1.05);chuva(tl,t,BAL,12,520,3,(.5,.8));riscos(tl,t,(540,1060),(540,720),76,.018,cor=(20,70,140),forca=.28);ogo(tl,'terno',BO[i],1.50+.10*u,(575,450),(545,1130),t,i,0,-3+5*ss(0,.3,q));chuva(tl,t,BAL,8,760,13,(1.0,1.5),beira=True)
@plano
def pensa2(tl,t,q,u,i): # ele pensa; na janela, a sombra da criança
    chao(tl,'rapaz',t,-3+5*u,1.05,480,1100);riscos(tl,t,(470,1150),(560,700),70,.016,cor=(6,60,72),forca=.22);rap(tl,'confuso',1.10+.04*u,(440-30*(1-sai(q/.18)),1236),t,i,0,b=0,cab=4+2*math.sin(t*1.7));S_=np.zeros_like(tl);chao(S_,'h_ere',t,1.5*math.sin(t),1.02+.03*u,800,800,1.1);quem(S_,'ere',True,.33,(800,1096),t);janela(tl,S_,806,840,262,q+.02);q>.1 and numero(tl,t,'pensa2',1000,1080,.62)
@plano
def seraere(tl,t,q,u,i): # é dos Erês?
    chao(tl,'c_ere',t,3-6*u,1.06,540,1000);chuva(tl,t,BAL,9,300,7,(.45,.7));clareia(tl,540,860,520,(255,246,214),.20);rap(tl,'animado',1.24+.05*u,(520,1230),t,i,0,cab=5*ss(W(4,2)-.1,W(4,2)+.2,t),esp=True)
@plano
def eres(tl,t,q,u,i): # é: dos Erês
    revela(tl,t,q,u,i,'ere',.86,(660,1700),atras=lambda:(chuva(tl,t,BAL,9,260,5,(.5,.9)),estoura(tl,q,BAL,640,1200,20,38,2100,2300,(.5,1.0))))
_e2=np.load(o+'/ere.npz')
def _outro(n,m=(.80,1.04,.92)): # o irmão gêmeo: o mesmo rosto, a roupa de outra cor
    a=_e2[n].astype('float32');h=a.shape[0];lab=cv2.cvtColor((a[...,:3]/np.maximum(a[...,3:],1)).clip(0,1),cv2.COLOR_RGB2LAB);r=cv2.cvtColor((a[...,:3]/np.maximum(a[...,3:],1)).clip(0,1),cv2.COLOR_RGB2HSV);k=np.clip((np.arange(h)-h*.455)/(h*.03),0,1)[:,None]*np.clip((38-r[...,1]*100)/14,0,1)*np.clip((lab[...,0]-46)/12,0,1);k=cv2.GaussianBlur(k.astype('float32'),(0,0),2)[...,None];a[...,:3]*=1-k+k*np.array(m,'float32');return a
G1=_e2['luz_aponta'].astype('float32');G2=_outro('luz_pede')[:,::-1].copy()
@plano
def dois(tl,t,q,u,i): # ele é dois, como os gêmeos: um vira dois
    a=W(5,7)-.06;v=sai((t-a)/.38);chao(tl,'c_ere',t,-4+7*u,1.05,540,1000,.90);chuva(tl,t,BAL,8,240,9,(.45,.8));clareia(tl,540,960,560,(255,246,214),.08);z=.82;y=1090+8*math.sin(t*2.4)
    if t<a:cola(tl,G1,540-30,y,z*(1+.02*math.sin(t*3)),1.5*math.sin(t*2));return
    d=258*v;p=1+.06*math.exp(-(t-a)/.10)*math.cos((t-a)*26);cola(tl,G2,540+d+6,y+6*math.sin(t*2.4+1)+40,z*p*.87,1.5*math.sin(t*2+1));cola(tl,G1,540-d-14,y,z*p,-1.5*math.sin(t*2));aneis(tl,t-a,540,960,(255,250,236),120,1500,.5);flash(tl,t-a,.10,.25);g=t-W(5,8)
    if g>0:[estrela(tl,540+x,y-380+w,56*abs(math.sin(t*3+f)),t*40+f*50) for x,w,f in((-430,0,0),(430,30,1.2),(0,-60,2.3))]
@plano
def quase(tl,t,q,u,i): # essa quase ninguém sabe: ele fala baixo, a luz fecha
    chao(tl,'oga',t,2-4*u,1.05,540,960,.58);clareia(tl,540,720,600,(255,196,120),.26);ogo(tl,'terno',BO[i],1.22+.16*u,(575,450),(540,960+30*u),t,i,0,3*math.sin(t*1.8),luz=(1.0,.95,.92));tl*=VIN_**.8
VIN_=np.clip(1.08-.62*np.clip(np.hypot((xx-540)/760,(yy-930)/1240)-.35,0,1)**1.3,0,1)[...,None]
@plano
def obax(tl,t,q,u,i): # Obá xirê!: o couro responde em anéis de luz
    c=CHAMA['obax'];h=tranco(t,c,12);chao(tl,'c_oba',t,-3-5*u,1.05);[aneis(tl,t-c-.24*k,540,980,(255,214,130),220,1500,.55) for k in range(3)];riscos(tl,t,(540,1060),(520,700),80,.018,cor=(70,10,8),forca=.36);ogo(tl,'desafia',BO[i],1.62+.10*u,(585,440),(540+h[0],1140+h[1]),t,i,0,-2+3*ss(0,.2,q))
@plano
def pensa3(tl,t,q,u,i): # essa ele não sabe
    vulto(tl,t,q,u,'oba',.60,(470,1690));S_=np.zeros_like(tl);chao(S_,'sei',t,5*math.sin(t*1.3),1.05,540,1500);d=720*(1-sai(q/.16));rap(S_,'confuso',.76,(330,1580+d),t,i,0,b=0,cab=-3+2*math.sin(t*1.6),esp=True);painel(tl,S_,PF,q);nuvem_(tl,t,q,800,1500,1.0,1);numero(tl,t,'pensa3',930,1010,.92)
@plano
def naosei(tl,t,q,u,i): # essa eu não sei… me ensina?
    v=ss(W(7,4)-.25,W(7,4)+.25,t);chao(tl,'rapaz',t,3-5*u,1.06,540,1000,1-.10*v);clareia(tl,540,860,600,(255,226,160),.14+.24*v);rap(tl,'confuso',1.12+.06*u+.10*v,(545,1190+24*v),t,i,0,cab=-2+6*v+1.5*math.sin(t*1.6))
@plano
def oba(tl,t,q,u,i): # é de Obá, a guerreira: a luz sobe dos pés à cabeça
    y=lerp(1990,-140,ss(LUZ_-.02,LUZ_+.80,t));z=.655*(1+.03*u);pe=(650,1784);A=np.zeros_like(tl);chao(A,'h_oba',t,1.5*math.sin(t),1.04,620,960);quem(A,'oba',True,z,pe,t,1.1)
    if y>1980:tl[:]=A
    else:
        B_=np.zeros_like(tl);chao(B_,'oba',t,-4+7*u,1.04,620,960);[aneis(B_,t-LUZ_-.62-.26*k,650,1100,(255,236,170),200,1300,.6) for k in range(2)];riscos(B_,t,(640,1080),(560,900),60,.014,cor=(255,250,226),forca=.20);quem(B_,'oba',False,z,pe,t,1.2);m=np.clip((yy-y)/70,0,1)[...,None];tl[:]=A*(1-m)+B_*m;f=np.exp(-((yy-y-30)/70)**2)[...,None];tl+=f*np.array((255,226,150),'float32')*.75
    X_,Y_=pe[0]+(826-571)*z,pe[1]+(425-1875)*z;e=t-(LUZ_+.46);0<e<.7 and (estrela(tl,X_,Y_,150*math.sin(math.pi*min(1,e/.7)),t*60),clareia(tl,X_,Y_,220,(255,244,200),.5*(1-e/.7)))
    q>.12 and cantinho(tl,t,q-.12,i,qual='terno')
@plano
def ultima(tl,t,q,u,i): # a última é com você: ele olha para quem está vendo
    a=W(9,3);k=ss(a-.15,a+.25,t);chao(tl,'oga',t,2-5*u,1.05,540,960,1.0-.24*k);clareia(tl,540,640,700,(255,214,140),.30*k);riscos(tl,t,(540,1020),(560,800),70,.016,cor=(20,6,44),forca=.26+.14*k);ogo(tl,'desafia',BO[i],1.20+.08*u+.36*k,(590,430),(540,900+100*k),t,i,0,-2-2*k,jab=.9*pulso(t,a-.05,a+.08,a+.35,a+.6))
@plano
def xetrua(tl,t,q,u,i): # Xetruá!: o laço gira em volta dele
    chao(tl,'c_boia',t,5-7*u,1.05);riscos(tl,t,(540,1060),(540,740),76,.016,cor=(80,40,8),forca=.30);L=lambda f0,f1:np.array([(540+470*math.cos(a),760+118*math.sin(a)-24*math.cos(a+t*9)) for a in np.linspace(f0,f1,40)]);corda(tl,L(math.pi,2*math.pi),24)
    ogo(tl,'desafia',BO[i],1.46+.12*u,(585,440),(530,1160),t,i,2,1-3*ss(0,.2,q));corda(tl,L(0,math.pi),24)
    for k in range(3):a=t*13+k*2.1;f=.5+.5*math.sin(a);estrela(tl,540+470*math.cos(a),760+118*math.sin(a),40+26*f,a)
PU=[X[f'po{k}'] for k in range(4)]
def nuvens(tl,e,cx,cy,n,seed,vx=520,vy=420,esc=(.5,1.),vida=1.,al=1.,cor=None): # poeira que sai do chão, cresce e some
    if e<=0:return
    r=np.random.default_rng(seed)
    for k in range(n):
        a,b,c,d,f=r.random(5);q=e-.18*b
        if 0<q<vida:g=1-math.exp(-3.2*q);im=PU[k%4] if cor is None else PU[k%4]*np.array((*cor,1),'float32');cola(tl,im,cx+(a-.5)*2*vx*g,cy-(.10+.90*c)*vy*g,lerp(*esc,d)*(.30+.85*g),(f-.5)*12+16*(a-.5)*g,al*(1-ss(.55*vida,vida,q)),1 if k%2 else -1)
def laco_gira(tl,hx,hy,z,t,e=17): # o laço girando em cima da mão dele
    cx,cy,g,a0=hx+120*z,hy-128*z,math.radians(-7),t*8;A=np.linspace(0,2*math.pi,60);f=lambda a:(lambda x,y:(cx+x*math.cos(g)-y*math.sin(g),cy+x*math.sin(g)+y*math.cos(g)))((360+14*math.cos(2*a-a0))*z*math.cos(a),(104+10*math.cos(a-a0))*z*math.sin(a)+15*z*math.cos(a-a0))
    n=f(a0);u=np.linspace(0,1,16);m=((hx+n[0])/2,(hy+n[1])/2+34*z);corda(tl,[((1-v)**2*hx+2*v*(1-v)*m[0]+v*v*n[0],(1-v)**2*hy+2*v*(1-v)*m[1]+v*v*n[1]) for v in u],e*.85);corda(tl,[f(a) for a in A],e);cv2.circle(tl,(int(n[0]),int(n[1])),int(e*1.05),TINTA,-1,cv2.LINE_AA);cv2.circle(tl,(int(n[0]),int(n[1])),int(e*.72),(214,170,104),-1,cv2.LINE_AA)
MAO=(-205,-1552) # a mão que segura o laço, medida a partir dos pés
def mao_(z,pe,t,vida=1.4):return pe[0]+(MAO[0]+7*vida*math.sin(t*2.4+1))*z,pe[1]+(MAO[1]+8*vida*math.sin(t*2.4))*z
# ---------- o sertão no fim da tarde ----------
def _ceu():
    v=np.linspace(0,1,ALT)[:,None];c=np.stack([np.interp(v[:,0],(0,.30,.60,.80,1),z) for z in((122,206,250,255,255),(58,112,176,214,214),(74,62,84,128,128))],1).astype('float32');q=np.repeat(c[:,None],LARG,1);r=cv2.resize(PE['h_boia'].astype('float32').mean(2),(LARG,ALT));r=r/cv2.GaussianBlur(r,(0,0),30);q*=np.clip(r,.90,1.10)[...,None]
    S_=np.zeros((ALT//2,LARG//2),'uint8')
    for k in range(22):a=2*math.pi*k/22;w=.062;P=[(540,1010),(540+2200*math.cos(a-w),1010+2200*math.sin(a-w)),(540+2200*math.cos(a+w),1010+2200*math.sin(a+w))];cv2.fillPoly(S_,[np.round(np.array(P)/2*16).astype('int32')],255,cv2.LINE_AA,4)
    m=cv2.resize(cv2.GaussianBlur(S_,(0,0),2),(LARG,ALT)).astype('float32')[...,None]/255;q+=m*np.array((30,26,14),'float32');return np.clip(q,0,255)
CEU_S=_ceu()
def cacto(tl,x,y,s,seed=0,cor=(58,34,26),rim=(255,190,90)): # mandacaru, no contraluz
    B=((0,0,0,-430),(-1,-150,-104,-330),(1,-205,112,-400),(-1,-300,-60,-452)) if seed%2 else ((0,0,0,-470),(1,-140,110,-350),(-1,-215,-106,-420))
    for e,c in((62,TINTA),(48,rim),(40,cor)):
        d=(4*s if c==cor else 0)
        for k,(l,y0,x1,y1) in enumerate(B):
            P=[(x+d,y),(x+d,y+y1*s)] if k==0 else [(x+d,y+y0*s),(x+d+x1*s*.75,y+(y0-6)*s),(x+d+x1*s,y+(y0-46)*s),(x+d+x1*s,y+y1*s)];cv2.polylines(tl,[np.round(np.array(P)*16).astype('int32')],False,c,max(2,int(e*s*(1 if k==0 else .78))),cv2.LINE_AA,4)
def ave(tl,x,y,s,t,cor=(70,34,30)): # pássaro longe
    a=.35+.30*math.sin(t*7);P=[(x-46*s,y-38*s*a),(x-20*s,y-16*s*a-6*s),(x,y),(x+20*s,y-16*s*a-6*s),(x+46*s,y-38*s*a)];cv2.polylines(tl,[np.round(np.array(P)*16).astype('int32')],False,cor,max(3,int(9*s)),cv2.LINE_AA,4)
def _monte(y,amp,seed,cor): # serra ao longe
    x=np.arange(-20,LARG+30,10);r=np.random.default_rng(seed);f=r.random(6)*6.28;h=y-amp*(.55*np.sin(x/260+f[0])+.30*np.sin(x/118+f[1])+.15*np.sin(x/53+f[2]));return np.round(np.r_[np.c_[x,h],[(LARG+30,ALT+30),(-30,ALT+30)]]*16).astype('int32'),np.round(np.c_[x,h]*16).astype('int32'),cor
SER=[_monte(1420,46,3,(196,110,70)),_monte(1500,34,8,(150,78,52))]
def sertao_(tl,t,z=1.,dy=0): # céu, sol, serra, mandacaru e o chão de terra
    M=np.float32([[z,0,540-z*540],[0,z,1100-z*1100]]);tl[:]=cv2.warpAffine(CEU_S,M,(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);cx,cy=540,1010+dy;clareia(tl,cx,cy,820,(255,220,130),.30+.03*math.sin(t*2));cv2.circle(tl,(cx,int(cy)),int(352*z),(255,206,104),-1,cv2.LINE_AA);cv2.circle(tl,(cx,int(cy)),int(324*z),(255,240,184),-1,cv2.LINE_AA)
    for k in range(3):ave(tl,(170+300*k+36*t*(1+.2*k))%1200-60,650+70*((k*2)%3)+10*math.sin(t+k),.8-.12*k,t+k*.4)
    for (P,L,c) in SER:
        A=lambda q:np.round(((q/16.-np.array((540,1100)))*z+np.array((540,1100+dy*.4)))*16).astype('int32');cv2.fillPoly(tl,[A(P)],c,cv2.LINE_AA,4);cv2.polylines(tl,[A(L)],False,(92,44,34),7,cv2.LINE_AA,4)
    cacto(tl,130-60*(z-1),1640,.86*z,1);cacto(tl,968+60*(z-1),1600,.70*z,0)
    x=np.arange(-20,LARG+21,20);y=1600+7*np.sin(x/97+1)+4*np.sin(x/41);P=np.r_[np.c_[x,y],[(LARG+20,ALT+20),(-20,ALT+20)]];cv2.fillPoly(tl,[np.round(P*16).astype('int32')],(112,64,40),cv2.LINE_AA,4);cv2.polylines(tl,[np.round(np.c_[x,y]*16).astype('int32')],False,TINTA,11,cv2.LINE_AA,4)
    for k in range(10):a=(k*397)%1180-50;b=1640+k*27;cv2.line(tl,(int(a),int(b)),(int(a+90+30*(k%3)),int(b)),(146,90,56),6,cv2.LINE_AA)
@plano
def sertao(tl,t,q,u,i): # ele vem do sertão, de laço na mão
    k=ss(0,2.1,q);sertao_(tl,t,1+.05*u);z=lerp(.36,.60,k);pe=(560,lerp(1650,1840,k)-10*abs(math.sin(t*5.2))*(1-ss(1.8,2.2,q)));nuvens(tl,q+.3,pe[0],pe[1]+20,8,64,420*z*1.6,190*z*1.6,(.35,.7),1.9,.85,(1.,.80,.62));quem(tl,'boia',2,z,pe,t,1.3,luz=(1,1,1));g=ss(W(10,4)-.45,W(10,4)-.05,t);laco_gira(tl,*mao_(z,pe,t,1.3),z*(.25+.75*g),t,17*(.5+.5*g)*(z/.6)**.5);g>.9 and [estrela(tl,x,y,36*abs(math.sin(t*2.6+f)),t*30+f*40) for x,y,f in((150,900,0),(930,860,1.4))]
@plano
def eusei(tl,t,q,u,i): # eu sei! e você?
    v=ss(W(11,2)-.06,W(11,2)+.12,t);chao(tl,'rapaz',t,-3+6*u,1.06,540,1000);riscos(tl,t,(540,1080),(560,760),70,.016,cor=(6,60,72),forca=.28);clareia(tl,540,880,520,(255,240,190),.24);rap(tl,'animado',1.08+.04*u+.16*v,(560,1180+40*v),t,i,0,cab=-2+4*v)
@plano
def fim(tl,t,q,u,i): # Xetruá é de quem? a sombra gira o laço, com o sol atrás
    s=ss(D-.44,D-.08,t);sertao_(tl,t,1.05+.012*math.sin(t*1.3));z=.60*(1+.010*math.sin(t*2.1));pe=(560,1840);quem(tl,'boia',2,z,pe,t,1.4);laco_gira(tl,*mao_(z,pe,t,1.4),z,t);[estrela(tl,x,y,30*abs(math.sin(t*2.2+k)),t*30+k*40) for k,(x,y) in enumerate(((120,930),(966,960)))]
    if s>0:S_=np.zeros_like(tl);ceninha(S_,t-D,0,0,0,1 if t>D-.10 else 0);tl*=1-s;tl+=S_*s
TX=[(CHAMA['optcha']-.02,C['cigano'],'optcha',540,470,1.0,-2),(C['ciganos']+.02,W(2,1)-.05,'cigana',548,470,1.0,-2),(W(2,1)-.03,C['oni'],'optcha',560,466,.86,-2),(CHAMA['oni']-.02,C['seraere'],'oni',540,470,1.0,2),(C['eres']+.02,C['dois'],'ere',560,496,.92,-2),(C['dois']+.02,C['quase'],'oni',540,452,.90,2),(CHAMA['obax']-.02,C['naosei'],'obax',540,470,1.0,-2),(W(8,2)-.05,C['ultima'],'oba',620,470,.78,-2),(CHAMA['xetrua']-.02,C['eusei'],'xetrua',540,476,1.0,2)]
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl);moedas(tl,t,1)
    for a_,z_,g,x,y,s,gi in TX:
        if a_<=t<z_:solta(tl,G[g],t,a_,x,y,s*(1+.010*math.sin(t*4)),gi,.45,5 if n in('optcha','obax','xetrua') else 0)
    if n=='abre':s=ss(b-.14,b-.01,t);cola(tl,NIVEL,540,486-800*s,1+.03*math.exp(-t/.09)*math.cos(t*30),-1.6)
    if n=='fim':
        q=t-a;s=ss(D-.40,D-.20,t);y=-900*s;solta(tl,G['xetrua'],t,a+.02,540,404+y,.80,-1.5,.35);solta(tl,QUEM_,t,a+.34,540,630+y,.90+.014*math.sin(t*8),-1.6,.5,5);e=q-.85;z=q-2.25;f=lambda e:540+1200*(1-sai(e/.18));y_=1530+5*math.sin(t*8)
        if e>0:cola(tl,ESCREVE if z<=0 else MANDA,(f(e)-(1300*ss(-.16,0,z) if z<=0 else 0)) if z<=0 else f(z)+1300*s,y_,1,-1.2)
        if t>D-.20:cola(tl,NIVEL,540,486-800*(1-sai((t-D+.20)/.17)),1,-1.6)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z:carimba(tl,im,t,x,540,y,0,.14)
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL])
