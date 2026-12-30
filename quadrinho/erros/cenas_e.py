# ---------- as 24 cenas dos 5 erros ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
def cena0(tl,t,i,u=0,b=None): # a moça toda pronta, com os cinco erros na cena
    chao(tl,'azul',t,-4+5*u,1.05,600,900);riscos(tl,t,(600,980),(560,760),70,.016,cor=(16,60,110),forca=.24);clareia(tl,600,820,620,(255,236,180),.18)
    mo(tl,'animada',1.0+.03*u,(652,908),t,i,b=b,giro=1.2*math.sin(t*2.2));cola(tl,X['trincado'],196+4*math.sin(t*3),862+10*math.sin(t*4.4),.44,-7+3*math.sin(t*4.4));k=math.sin(t*4.4);k>.75 and estrela(tl,250,740,60*(k-.75)*4,t*2)
    mesa(tl,1330);cola(tl,X['frango'],206,1322,.40,0);[vela(tl,474+66*j,1392+(6 if j%2 else 0),.46,t,j) for j in range(7)];fone(tl,'planos',976,1262,.24,9);cola(tl,OI,930+3*math.sin(t*5),1062+5*math.sin(t*3.7),.50,-6+3*math.sin(t*4))
@plano
def abre(tl,t,q,u,i):cena0(tl,t,i,u) # tô pronta pra virada!
@plano
def nada(tl,t,q,u,i): # tá nada. cinco erros.
    a=W(1,2)-.04;h=tranco(t,a,18);chao(tl,'fogo',t,5-9*u,1.06,540,900);riscos(tl,t,(540,960),(520,680),84,.018,cor=(120,40,8),forca=.40);ogo(tl,'desafia',BO[i],1.22+.05*u,(585,440),(500+h[0],880+h[1]),t,i,0,-2.5*math.sin(t*5) if t<a else 1.5*math.sin(t*4),jab=.7*math.exp(-max(0,t-a)/.2)*(t>a));solta(tl,CINCO,t,a,540,360,1.05,-3,.6,12)
@plano
def cinco(tl,t,q,u,i): # cinco?!
    chao(tl,'roxo',t,4*t,1.08,540,820);riscos(tl,t,(540,820),(440,560),90,.02,cor=(40,14,80),forca=.45);k=sai(q/.10);mo(tl,'aflita',(1.34+.08*u)*(.86+.14*k),(540,860),t,i,giro=1.6*math.sin(t*9)*math.exp(-q/.3))
def copao(tl,t,x,y,s,g,quebra): # o copo: inteiro até a palavra, depois trinca
    e=t-quebra;cola(tl,X['trincado' if e>=0 else 'copo'],x,y,s*(1+.05*math.exp(-max(0,e)/.08)*math.cos(e*30)*(e>=0)),g);flash(tl,e,.08,.45)
@plano
def copo(tl,t,q,u,i): # copo trincado?
    a=W(3,1)+.06;h=tranco(t,a,16);chao(tl,'verde',t,-4*t,1.06,560,920);riscos(tl,t,(560,920),(480,660),84,.018,cor=(20,70,40),forca=.34);k=pula(q+.03,.15,.25);copao(tl,t,590+h[0],880+h[1]+300*(1-min(1,k)),(1.06+.05*u)*max(.05,k),3*math.sin(t*3),a);0<=t-a<.5 and cola(tl,X['crec'],850,470,.62*pula(t-a+.02,.10,.4),10);selo(tl,t,1,C['copo']+.05)
@plano
def lixo(tl,t,q,u,i): # lixo.
    a=LIXO;e=t-a;h=tranco(t,a,18);chao(tl,'verde',t,5*t,1.06,560,1100);riscos(tl,t,(680,1000),(420,520),70,.018,cor=(20,70,40),forca=.34);p=min(1,(q+.02)/(a-C['lixo']+.02));x,y=lerp(380,752,p),lerp(560,880,p*p)-150*math.sin(math.pi*p)
    if e<0:cola(tl,X['trincado'],x,y,lerp(.58,.42,p),260*p)
    piso(tl,1548,(74,122,84));cola(tl,X['lixo'],540+h[0],1150+h[1]+(16*math.exp(-e/.06) if e>0 else 0),1.12,2.4*math.exp(-max(0,e)/.10)*math.sin(e*40)*(e>0));e>0 and cacos(tl,e,770,850,9,5,820,.40);e>0 and aneis(tl,e,770,870,(255,250,236),70,900,.34);selo(tl,t,1,-1)
@plano
def ceia(tl,t,q,u,i): # e o frango da ceia?!
    chao(tl,'mel',t,4*t,1.06,540,880);riscos(tl,t,(540,900),(540,700),80,.018,cor=(130,70,10),forca=.30);k=sai(q/.15);mo(tl,'impressionada',.98+.04*u,(540,740),t,i,giro=1.5*math.sin(t*3));cola(tl,X['frango'],540,1236+360*(1-k),.98,1.5*math.sin(t*3.2));[estrela(tl,540+x,1130+y,54*abs(math.sin(t*3+f)),t+f) for x,y,f in((-330,-60,0),(300,-120,1.1),(60,-170,2.2))]
def torroes(tl,t,x,y,ch,n=16): # terra jogada para trás a cada ciscada
    r=np.random.default_rng(8)
    for c in ch:
        e=t-c
        if not 0<e<.75:continue
        for k in range(n):
            a,b,d=r.random(3);v=700+700*a;X_=x-v*e;Y_=y-(220+620*b)*e+1500*e*e;R_=int(9+20*d);Y_<ALT and (cv2.circle(tl,(int(X_*8),int(Y_*8)),(R_+5)*8,TINTA,-1,cv2.LINE_AA,3),cv2.circle(tl,(int(X_*8),int(Y_*8)),R_*8,(150,96,56) if k%3 else (112,68,38),-1,cv2.LINE_AA,3))
CIS=[W(5,0)-.02+.30*k for k in range(6) if W(5,0)-.02+.30*k<C['troca']+.05]
@plano
def cisca(tl,t,q,u,i): # cisca pra trás.
    chao(tl,'ceu',t,2*t,1.05,540,800);clareia(tl,860,420,460,(255,236,170),.30);terra(tl,1330);n=max([c for c in CIS if c<=t],default=-9);e=t-n;pe=1 if e<.17 else 0;x,y=620-16*(pe),1080-10*math.sin(min(1,e/.17)*math.pi)*(e<.17);cola(tl,X[f'galinha{pe}'],x,y,.94,-5*pe);torroes(tl,t,470,1290,CIS);selo(tl,t,2,C['cisca']+.05)
    a=W(5,1)-.02;k=pula(t-a,.14,.3)
    if k>0:cola(tl,TRAS,392,600,.86*k,-3);q_=[np.round((np.array([(70,740),(210,660),(210,706),(470,706),(470,774),(210,774),(210,820)])+np.array((-26*abs(math.sin(t*9)),0)))*16).astype('int32')];cv2.polylines(tl,q_,True,TINTA,22,cv2.LINE_AA,4);cv2.fillPoly(tl,q_,(255,214,66),cv2.LINE_AA,4)
@plano
def troca(tl,t,q,u,i): # troca.
    a=TROCA;e=t-a;p=sai((e+.02)/.20);chao(tl,'mel',t,-5*t,1.06,540,900);riscos(tl,t,(540,940),(520,660),84,.018,cor=(130,70,10),forca=.36);cola(tl,X['frango'],540-1150*p,960,.98,-24*p);cola(tl,X['lentilha'],540+1150*(1-p),980,1.12*(1+.05*math.exp(-max(0,e-.18)/.08)*math.cos(e*28)),10*(1-p));e>.16 and vapor(tl,540,820,t,4,300,360,.5);solta(tl,LENT,t,a+.20,560,1330,.92,-2,.5,6);e>.18 and [estrela(tl,540+430*math.cos(w),900+330*math.sin(w),60*(1-ss(.4,.7,e-.18)),t+w) for w in(-.3,-1.1,-2.0,-2.8)];selo(tl,t,2,-1)
@plano
def velas(tl,t,q,u,i): # prometi sete velas!
    chao(tl,'roxo',t,4*t,1.06,540,860,(.86,.86,.96));clareia(tl,540,1150,620,(255,196,100),.26);mo(tl,'animada',.98+.03*u,(600,720),t,i,giro=1.2*math.sin(t*3));mesa(tl,1392);b=W(6,1)-.06
    for j in range(7):
        k=pula(q-.03-.05*j,.12,.3);k>0 and vela(tl,136+134*j,1440+(8 if j%2 else 0),.98*k,t,j,acesa=ss(b+.045*j,b+.045*j+.08,t))
    solta(tl,SETE,t,b+.10,276,452,.98,-4,.5,6)
@plano
def janeiro(tl,t,q,u,i): # pagou as de janeiro?
    b=W(7,3)-.02;h=tranco(t,b,16);chao(tl,'ogac',t,-4*t,1.06,540,900);riscos(tl,t,(540,900),(540,700),80,.018,cor=(90,40,10),forca=.34);ogo(tl,'desafia',BO[i],1.02+.04*u,(585,440),(300+h[0],1010+h[1]),t,i,0,-2+2*math.sin(t*4));k=pula(q+.02,.15,.22);g=5+2*math.sin(t*3);cola(tl,X['mes0'],738+h[0],640+h[1],.80*k,g);selo(tl,t,3,C['janeiro']+.05)
    for j in range(7):k2=pula(q-.10-.03*j,.10,.3);k2>0 and vela(tl,560+72*j,1206+(8 if j%2 else 0),.50*k2,t,j,acesa=0,giro=4*math.sin(j*2.))
    solta(tl,NPG,t,b,722,700,.92,-9,.9,12)
@plano
def postei(tl,t,q,u,i): # já postei meus planos!
    chao(tl,'ceu',t,3*t,1.06,540,860);riscos(tl,t,(540,900),(540,700),80,.018,cor=(20,70,120),forca=.26);k=pula(q+.02,.15,.18);mo(tl,'animada',1.0+.03*u,(702,900),t,i,giro=1.4*math.sin(t*3));fone(tl,'planos',290,860+400*(1-min(1,k)),.80*max(.05,k),-6+2*math.sin(t*2.6));r=np.random.default_rng(4)
    for j in range(12):a,b,c,d=r.random(4);v=(t*(.7+.5*c)+d)%1;cola(tl,X['coracao'],120+420*a+30*math.sin(t*4+j),1180-900*v,(.20+.24*b),14*math.sin(t*3+j),min(1,v*8)*(1-ss(.75,1,v)))
@plano
def apaga(tl,t,q,u,i): # apaga.
    a=W(9)+.06;e=t-a;h=tranco(t,a,20);chao(tl,'fogo',t,5*t,1.06,560,900);riscos(tl,t,(560,900),(480,680),84,.018,cor=(120,40,8),forca=.40);fone(tl,'planos',590+h[0],880+h[1],.98,-3+3*math.exp(-max(0,e)/.1)*math.sin(e*40)*(e>0));solta(tl,APG,t,a,590+h[0],880+h[1],1.12,-14,.9,14);selo(tl,t,4,C['apaga']+.04)
@plano
def conta(tl,t,q,u,i): # conta quando der certo: dedo na boca
    chao(tl,'azul',t,-4*t,1.06,540,860,(.86,.90,.98));riscos(tl,t,(540,860),(500,640),80,.018,cor=(10,40,80),forca=.34);ogo(tl,'psiu',BO[i],1.26+.07*u,(585,440),(520,860),t,i,0,2*math.sin(t*3));selo(tl,t,4,-1)
@plano
def quinto(tl,t,q,u,i): # e o quinto?
    chao(tl,'roxo',t,5*t,1.08,540,820);riscos(tl,t,(560,900),(500,640),84,.018,cor=(40,14,80),forca=.40);mo(tl,'desconfiada',1.12+.05*u,(600,880),t,i,giro=-1+2*u);e=t-(W(10,2)-.05);solta(tl,X['e5'],t,C['quinto']+.06,196,560,1.0,-6+5*math.sin(t*5),.7);solta(tl,INT,t,W(10,2)-.02,352,500,.50,12+6*math.sin(t*6),.7)
@plano
def segue(tl,t,q,u,i): # segue o Meu Congá, que eu conto.
    h=tranco(t,APERTA,12);chao(tl,'mel',t,5-9*u,1.06);riscos(tl,t,(540,1040),(500,660),84,.018,cor=(120,62,30),forca=.42);ogo(tl,'desafia',BO[i],1.10+.04*u,(585,520),(430+h[0],1260+h[1]),t,i,0,2.5*math.sin(t*5),jab=.6*ss(W(11,3)-.05,W(11,3)+.06,t)*(1-ss(W(11,3)+.3,W(11,3)+.5,t)));cartao(tl,t,APERTA,k=pula(q+.05,.12,.14),h=h);dedo(tl,t,APERTA)
@plano
def seguindo(tl,t,q,u,i): # já tô seguindo!
    chao(tl,'verde',t,4*t,1.06,540,900);riscos(tl,t,(540,1100),(520,680),84,.018,cor=(20,70,40),forca=.36);mo(tl,'animada',.98+.04*u,(596,1010),t,i,giro=1.6*math.sin(t*5));cartao(tl,t,APERTA,k=1)
@plano
def todos(tl,t,q,u,i): # o quinto todo mundo faz: chega perto, falando baixo
    chao(tl,'vinho',t,-3*t,1.06,540,860,(.92,.92,.96));riscos(tl,t,(540,860),(480,620),84,.018,cor=(50,8,20),forca=.40);ogo(tl,'terno',BO[i],1.24+.12*u,(570,440),(540,880),t,i,0,3*math.sin(t*2.4));selo(tl,t,5,C['todos']+.05)
@plano
def oi(tl,t,q,u,i): # é só um oi pro meu ex!
    a=W(14,3)-.05;chao(tl,'ceu',t,3*t,1.06,540,860,(.94,.92,1.02));riscos(tl,t,(540,900),(540,700),80,.018,cor=(20,40,110),forca=.28);mo(tl,'arranca',1.02+.03*u,(800,860),t,i,giro=1.2*math.sin(t*3));e=t-a;fone(tl,'ex' if e>=0 else 'ex0',286,880,.84*(1+.05*math.exp(-max(0,e)/.08)*math.cos(e*30)*(e>=0)),-5+2*math.sin(t*2.5));e>=0 and aneis(tl,e,340,1030,(200,255,190),40,700,.36);selo(tl,t,5,-1,176,316,.60)
def porta_(tl,z,cx,cy,x,y,luz):tl[:]=cv2.warpAffine(PE['porta'].astype('float32'),np.float32([[z,0,x-z*cx],[0,z,y-z*cy]]),(LARG,ALT),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)*np.array(luz,'float32')
NOI=(.66,.67,.90)
@plano
def tranca(tl,t,q,u,i): # silêncio: a chave vira no cadeado
    a=C['tranca']+.26;v=ss(a,a+.14,t);p=sai(q/.20);porta_(tl,2.5+.10*u,794,1090,540,900,NOI);clareia(tl,540,860,520,(255,190,110),.34);cola(tl,X['chave']*np.array((1.25,1.22,1.1,1),'float32'),540+20+620*(1-p)+400,952,.92,90,1,1-.70*math.sin(math.pi*v),1);e=t-(a+.12);0<e<.4 and (aneis(tl,e,540,940,(255,240,200),60,900,.36),cola(tl,X['clec'],300,560,.80*pula(e+.02,.10,.4),-9));tl*=VIN**.6
@plano
def porta(tl,t,q,u,i): # Exu fechou essa porta.
    z=1.0+.05*u;porta_(tl,z,540,960,540,960,NOI);clareia(tl,540,900,760,(255,176,96),.20+.03*math.sin(t*9));B=np.zeros((ALT//4,LARG//4),'uint8');cv2.ellipse(B,(135,432),(92,12),0,0,360,255,-1,cv2.LINE_AA);tl*=1-.55*cv2.resize(cv2.GaussianBlur(B,(0,0),4),(LARG,ALT))[...,None].astype('float32')/255;x=G.exu_pe(1.06*z,(540,1724),t,g=2*math.sin(t*2),beng=10*max(0,math.sin(t*4)));x=np.clip(x,0,255);halo(tl,x,(255,190,100),1.1,44);poe(tl,G.tinge(x,(1.02,.98,.98)));vela(tl,150,1730,.80,t,0);vela(tl,930,1736,.72,t,1);tl*=VIN**.4
@plano
def abrir(tl,t,q,u,i): # vai abrir de novo? ele tira a aba dos olhos, olha para quem vê e ri
    porta_(tl,1.7+.06*u,560,900,540,900,tuple(v*.9 for v in NOI));clareia(tl,560,860,760,(255,176,96),.24+.03*math.sin(t*9));e=t-RI;r=e>0;v=ss(W(15,6)-.05,E(15)-.02,t);s=math.sin(t*2*math.pi*5.4) if r else 0;exu(tl,(2 if (e*5.4)%1<.62 else 1) if r else 0,1.52+.10*u,(612+(6*s if r else 0),960-(10*abs(s) if r else 0)),1-v,(3*math.sin(t*2) if not r else 2.5*s),-6*abs(s))
    if r:
        for j,(x,y,sc,g) in enumerate(((190,470,.62,-14),(900,430,.58,12),(170,1330,.54,-9),(930,1300,.58,10))):k=pula(e-.02-.13*j,.10,.35);k>0 and cola(tl,X[f'gr{j%3}'],x+6*s,y,sc*k,g+3*s)
    tl*=VIN**.5
@plano
def apaguei(tl,t,q,u,i): # apaguei!
    a=C['apaguei']+.06;e=t-a;h=tranco(t,a,16);chao(tl,'azul',t,6*t,1.08,540,860);riscos(tl,t,(560,900),(480,620),90,.02,cor=(16,60,110),forca=.42);mo(tl,'aflita',1.08+.05*u,(690,850),t,i,giro=2*math.sin(t*22)*math.exp(-q/.4));fone(tl,'ex0',256+h[0],930+h[1],.74,-8);e>0 and e<.5 and cola(tl,X['puf'],300,1010,.72*pula(e+.02,.10,.4),-8,1-ss(.35,.5,e))
@plano
def manda(tl,t,q,u,i): # manda pra quem faz o cinco!
    chao(tl,'fogo',t,-4+8*u,1.06,540,900);riscos(tl,t,(540,960),(520,680),84,.018,cor=(120,40,8),forca=.40);b=W(17,5)-.05;ogo(tl,'desafia',BO[i],1.16+.05*u,(585,440),(470,960),t,i,0,2*math.sin(t*4),jab=.8*ss(b-.05,b+.05,t)*(1-ss(b+.25,b+.45,t)));solta(tl,X['e5'],t,b,850,640,1.05,8+3*math.sin(t*4),.8,12)
    e=ss(.05,.95,u);f=lambda v:(lerp(-160,1000,v),700-330*v+130*math.sin(v*5.));P=[f(max(0,e-.03*k)) for k in range(22)];x,y=f(e);dx,dy=f(e+.01)[0]-x,f(e+.01)[1]-y;[cv2.circle(tl,(int(P[k][0]),int(P[k][1])),int(4+9*(1-k/22)),(255,250,236),-1,cv2.LINE_AA) for k in range(2,22,2)];cola(tl,X['aviao'],x,y,.66,math.degrees(math.atan2(dy,dx))+26)
@plano
def fim(tl,t,q,u,i): # os cinco na lista e a pergunta
    s=ss(D-.42,D-.08,t);chao(tl,'azul',t,3*t,1.06,540,860);riscos(tl,t,(540,860),(560,760),70,.016,cor=(16,60,110),forca=.26);k=pula(q+.02,.18,.12);n=int(max(0,q-.7)/.46)%5;cola(tl,LISTA,540,928+700*(1-min(1,k)),.98*(1+.006*math.sin(t*3)),-1.0+.5*math.sin(t*1.3))
    if q>.7: # o olho corre pelos cinco números
        y=928+(-430+62+72+150*n)*.98;x=540+(-450+118)*.98;v=(max(0,q-.7)%.46)/.46;cv2.circle(tl,(int(x-5),int(y)),int(64+16*v),(255,214,66),max(2,int(12*(1-v))),cv2.LINE_AA)
    if s>0:S_=np.zeros_like(tl);cena0(S_,t-D,0,0,1 if t>D-.10 else 0);tl*=1-s;tl+=S_*s
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    if n=='abre':cola(tl,TIT,540,356-720*ss(C['nada']-.10,C['nada'],t),(1+.05*math.exp(-t/.09)*math.cos(t*30)),-1.6)
    if n=='fim':
        q=t-a;s=ss(D-.40,D-.18,t);solta(tl,PERG,t,a+.16,540,360-800*s,.98*(1+.012*math.sin(t*8)),-1.6,.6,8);solta(tl,NUMC,t,a+.62,540,1452+900*s,.92*(1+.012*math.sin(t*8+1)),1.4,.6,8)
        if t>D-.20:cola(tl,TIT,540,356-720*(1-ss(D-.20,D-.03,t)),1,-1.6)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z and n!='fim':carimba(tl,im,t,x,540,y,0,.18 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR_[1]+AR_[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL])
