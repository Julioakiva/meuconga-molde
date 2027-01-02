# ---------- cenas ----------
PL=[]
def plano(f):assert f.__name__.rstrip('_')==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
GR=('grao0','grao1','grao2');PT=('pet0','pet1','pet2','pet3','pet4');BL=('bala0','bala1','bala2','bala3','bala4');FH=('folha0','folha1','folha2','folha3')
CY=352 # altura das placas de cada guia
def cartao(tl,n,t,a,x=540,y=CY,esc=1.04,giro=-2):solta(tl,X['c_'+n],t,a,x,y,esc,giro,.5,6)
def cena0(tl,t,i): # o cheiro entra pela cozinha e chega no nariz dela
    u=t/1.03;cozinha(tl,cam(600,980,1.16+.06*u,-1.2),t,.84);h=tranco(t,.02,9)
    aroma(tl,[(1230,1240),(1080,1160),(960,1010),(1010,840),(900,700),(960,560)],t,CAFE,92,1.,0,26,1.6,.62,2.)
    moca(tl,'aflita',1 if i<5 else BM[i],1.16+.05*u,(590+h[0],985+h[1]),t,i,-2+2.5*math.sin(t*5))
    aroma(tl,[(-160,1640),(60,1560),(220,1420),(230,1250),(300,1110),(430,1040),(546,1004)],t,CAFE,104,1.,0,22,1.7,.92,0.)
@plano
def cheiro(tl,t,q,u,i):cena0(tl,t,i)
@plano
def bule(tl,t,q,u,i): # e ninguém fez café: vira o bule e só sai uma mariposa
    tl[:]=F2*1.05;clareia(tl,470,840,620,(255,206,130),.22);k=sai((q-.06)/.20);g=lerp(8,-150,k);b=W(0,5)-.02;m_=max(0,1-abs(q-.50)/.22);h=[8*math.sin(t*46)*m_,14*math.sin(t*52)*m_];x,y=500+h[0],850+h[1]
    cola(tl,X['bule'],x,y,.86*pula(q+.05,.13,.14),g);e=q-.10;0<e<.8 and cola(tl,X['tampa'],420-300*e-100*e*e,640-520*e+2300*e*e,.95,-30-520*e)
    e=t-b
    if e>0:cola(tl,X['traca'],330-150*e+80*math.sin(e*7),1110-330*e+36*math.sin(e*11),1.15*min(1,e/.08+.4),12*math.sin(e*9),1,ex=.45+.55*abs(math.cos(e*26)))
    for j in range(2):e=q-.36-.16*j;0<e<.5 and gota(tl,352+26*j,1080+1500*e*e+60*e,.36,0,1)
    d=-560*(1-sai(q/.14));S_=F1.copy();moca(S_,'aflita',BM[i],.90,(838-d,1240),t,i,2*math.sin(t*4));quadrinho(tl,S_,[(x_-d,y_) for x_,y_ in((640,960),(1110,908),(1110,1440),(596,1422))],.85)
@plano
def veio(tl,t,q,u,i): # então ele veio te ver
    k=sai(q/.16);tl[:]=F1*lampada(t)*(1-.25*ss(.5,1.1,q));clareia(tl,540,760,620,(255,206,130),.16);ogo(tl,'terno',BO[i],1.46+.08*u,(575,470),(lerp(660,520,k),900),t,i,0,-3+4*u)
@plano
def quem(tl,t,q,u,i): # ele quem?! atrás dela passa uma sombra de chapéu, feita de fumaça
    tl[:]=F3*.80;clareia(tl,800,700,460,(255,206,130),.40);x=velho('calmo',0,1.04,(lerp(970,806,ss(0,.75,q)),700-14*math.sin(q*4)),t,luz=(1,1,1));y=fantasma(x,t,CAFE,.0);halo(tl,y,(255,206,130),.9,60);poe(tl,y*.92);moca(tl,'desconfiada',BM[i],1.16+.05*u,(320,1080),t,i,-3+3*u)
@plano
def antigos(tl,t,q,u,i): # os antigos dizem
    k=sai(q/.15);tl[:]=F2*lampada(t);clareia(tl,540,980,560,(255,190,110),.24);aroma(tl,[(1200,1300),(980,1180),(1020,980),(860,820),(940,640),(820,470)],t,CAFE,70,min(1,.25+1.1*q),0,24,2.0,.78,1.);ogo(tl,'psiu',BO[i],1.44+.08*u,(575,480),(lerp(420,500,k),930),t,i,0,4-6*u)
@plano
def velho_(tl,t,q,u,i): # café é Preto-Velho: a fumaça vira ele
    p=ss(.16,.62,q);chao(tl,'mel',t,2*math.sin(t*.6),1.02,540,860,.86);k=ss(.10,.60,q);tl[:]=F2*.72*(1-k)+tl*k;clareia(tl,540,820,640,(255,226,160),.30*(.5+.5*k));a=1.16+.05*u
    aroma(tl,[(-120,1500),(140,1420),(210,1180),(60,980),(190,760),(110,560),(240,430)],t,CAFE,96,1.,0,34,1.9,.72,.5,ponta=False);aroma(tl,[(1200,1560),(960,1440),(890,1200),(1030,980),(900,760),(1000,560),(880,430)],t,CAFE,96,1.,0,34,1.9,.72,2.4,ponta=False)
    x=velho('calmo',0,a*(1.06-.06*p),(540,930),t,0,3*math.sin(t*1.8),0);y=fantasma(x,t,CAFE,p);halo(tl,y,(255,232,180),.85,60);poe(tl,y);poeira(tl,t,5,26,(90,480,990,1430),(0,-90),(3,8),ORO,.8*p);cartao(tl,'cafe',t,W(3,5)-.05)
NAR=(-42,26) # onde fica o nariz, a partir do centro do rosto (no desenho)
def cheirando(tl,t,q,cor,ims,n,fundo,esc=.6,larg=86,seed=3,z=1.32): # ela fareja: a fita entra e vai para o nariz
    tl[:]=fundo;clareia(tl,430,780,560,cor[1],.16);h=min(1.,.30+q/.26);X_,Y_=590+5*math.sin(t*26),900;nx,ny=X_+NAR[0]*z,Y_+NAR[1]*z;f_=max(0,math.sin((q-.03)*15.7))**1.2*(q<.44);x=nova('cheira',z,(540,780),(X_,Y_),t,-2,-2.5-3.5*f_,dict(ombE=(0,-16*f_),ombD=(0,-16*f_),topo=(0,-6*f_)));poe(tl,x);p=aroma(tl,[(-160,1580),(60,1500),(170,1340),(90,1180),(190,1060),(lerp(190,nx,.55),ny+30),(nx-14,ny+8)],t,cor,larg,h,0,24,2.1,.90,0.);carrega(tl,p,t,ims,n,h,0,esc,seed,.42,34)
def pergunta(tl,t,q,i,pose,cor,ims,fundo,z,pos,esc,seed,giro=0): # ela pergunta, com o cheiro em volta
    tl[:]=fundo;clareia(tl,540,820,620,cor[1],.14);aroma(tl,[(1230,1500),(960,1420),(900,1180),(1030,960),(930,700),(1010,480)],t,cor,78,1.,0,28,2.0,.70,2.,ponta=False);chove(tl,t,ims,7,seed,esc*.8,300,1,-90);moca(tl,pose,BM[i],z,pos,t,i,giro);chove(tl,t,ims,4,seed+9,esc*1.5,560,1,-160)
QR=.36
@plano
def rosa(tl,t,q,u,i): # e cheiro de rosa?
    if q<QR:cheirando(tl,t,q,ROSA,PT,8,F1*np.array([1.06,.98,1.0],'float32'),.9)
    else:pergunta(tl,t,q-QR,i,'impressionada',ROSA,PT,F2*np.array([1.10,.96,1.0],'float32'),1.30+.05*u,(500,960),1.0,5,-2+3*u)
@plano
def gira(tl,t,q,u,i): # Pomba Gira passou
    chao(tl,'vinho',t,5*math.sin(t*.8),1.04,540,860,1.0);clareia(tl,540,820,600,(255,130,110),.26);chove(tl,t,PT,12,21,1.0,420,1,-260);x0=lerp(-520,560,sai(q/.34)) if q<1.12 else lerp(560,1720,((q-1.12)/.36)**2);z=.84;g=9*math.sin(t*4.2);p=ss(.04,.34,q);x=dama('gira',1 if math.sin(t*9)>-.2 else 0,z,(x0,994+14*math.sin(t*5)),t,g,0,0,.8);halo(tl,x,(255,150,120),.70,54);poe(tl,fantasma(x,t,ROSA,p) if p<1 else x)
    aroma(tl,[(-160,1500),(200,1560),(540,1470),(880,1560),(1240,1460)],t,ROSA,84,1.,0,34,2.0,.80,1.,ponta=False,v=9);chove(tl,t,PT,9,31,1.7,760,1,-520,livre=(x0,600,250));cartao(tl,'rosa',t,W(5)-.02)
@plano
def doce(tl,t,q,u,i): # de doce?
    if q<QR-.04:cheirando(tl,t,q,DOCE,BL,6,F1*np.array([1.02,.98,1.08],'float32'),.60,z=1.52)
    else:pergunta(tl,t,q,i,'animada',DOCE,BL,F2*np.array([1.02,.98,1.12],'float32'),1.12+.05*u,(545,960),.62,7,2-3*u)
def _hihi(tl,t,t0,x,y,s=1,n=4):
    for k in range(n):e=t-t0-.12*k;0<e<.55 and cola(tl,X[f'hi{k%2}'],x+130*k,y-30*k-60*e-40*math.sin(math.pi*min(1,e/.2)),s*(.7+.3*min(1,e/.07)),(-10,8)[k%2],1-ss(.40,.55,e))
@plano
def ere(tl,t,q,u,i): # Erê aprontando
    chao(tl,'rosa',t,4*math.sin(t*.8),1.03,540,900,.98);k=pula(q+.02,.15,.18);y=lerp(1900,860,min(1.08,k));estoura(tl,q-.06,540,1500,BL,20,4,2100,2300,(.6,1.05));crianca(tl,'ri',540,y,1.22+.02*math.sin(t*8),t,4*math.sin(t*7));chove(tl,t,BL,6,41,1.0,640,1,60);_hihi(tl,t,C['ere']+.30,150,700,.80);cartao(tl,'doce',t,W(7)-.02,540,CY,1.16)
@plano
def mato(tl,t,q,u,i): # de mato?
    if q<QR-.06:cheirando(tl,t,q,MATO,FH,8,F1*np.array([.96,1.04,.98],'float32'),.62,z=1.74)
    else:pergunta(tl,t,q,i,'desconfiada',MATO,FH,F3*np.array([.96,1.08,1.0],'float32'),1.30+.05*u,(560,970),.70,9,-2+3*u)
@plano
def caboclo(tl,t,q,u,i): # Caboclo na porta: o vento e o luar entram antes dele
    c=cam(330,1000,1.40+.07*u);cozinha(tl,c,t,.70,(.84,.98,1.08),.35);x_,y_=tela(c,*PORTA);clareia(tl,x_,y_-60,460,(190,226,255),.60);feixes_(tl,t,x_-60,y_-220,12,.34,(90,120,104));x,y=tela(c,330,1470);z=.47*c['s'];p=ss(.06,.40,q);w=math.sin(t*3.1)
    if p>.3:pes(tl,x,y-8,190*z/.63,34*z/.63,.5*ss(.3,.8,p))
    f=nova('caboclo',z,(560,1905),(x,y),t,0,1.0*math.sin(t*1.5),dict(pena=(5*w,0),penE=(4*w,0),penD=(5*w,2*w),arcT=(3*w,0)));y_f=fantasma(f,t,MATO,p,(x,y-1500*z));halo(tl,y_f,(206,246,214),.85,54);poe(tl,y_f)
    chove(tl,t,FH,14,51,.80,300,1,560,140,livre=(x,y-1500*z,170));chove(tl,t,FH,6,53,1.5,420,1,900,160,livre=(x,y-1450*z,300));cartao(tl,'mato',t,W(9)-.02)
def feixes_(tl,t,cx,cy,n,f,cor,r0=60,r1=1500,seed=0): # raios de luz
    B=np.zeros((ALT//4,LARG//4),'uint8')
    for j in range(n):a=2*math.pi*j/n+.16*t+seed;d=.055+.03*math.sin(j*2.3+t*1.7);P=np.array([(cx+math.cos(a+e_)*r_,cy+math.sin(a+e_)*r_) for e_,r_ in((-d*.4,r0),(d*.4,r0),(d,r1),(-d,r1))]);cv2.fillPoly(B,[np.round(P/4*16).astype('int32')],int(150+100*math.sin(j*1.9+t*2.3)),cv2.LINE_AA,4)
    q=cv2.resize(cv2.GaussianBlur(B,(0,0),4),(LARG,ALT)).astype('float32')[...,None]/255*f;tl+=q*np.array(cor,'float32')
def fumo(tl,t,x,y,n,larg,alto,al,seed=0,r=(60,150)): # fumaça preta subindo
    B=[]
    for k in range(n):p=(k/n+t*.42)%1;B.append((x+larg*p*math.sin(k*2.4+t*1.3+seed)+60*p*math.sin(t*2+k),y-alto*p,(r[0]+(r[1]-r[0])*p)*min(1,p/.12)))
    fofo(tl,B,al,(52,46,52),(34,32,34),t+seed)
def queimado(tl,t,q,u,i): # e de queimado?!
    if q<QR-.04:cheirando(tl,t,q,QUEI,('fum',),0,F1*.92,.6,104,z=2.0)
    else:
        h=[5*math.sin(t*50),5*math.sin(t*61)];tl[:]=F2*np.array([1.0,.86,.82],'float32');clareia(tl,960,1200,520,(255,120,50),.26+.06*math.sin(t*17));fumo(tl,t,1010,1560,16,300,1500,.92,2);moca(tl,'aflita',BM[i],1.24+.06*u,(500+h[0],960+h[1]),t,i,-2+3*u);fumo(tl,t,-10,1960,12,150,1500,.85,5,(80,170))
def panela(tl,t,q,c,forca=1.): # o feijão no fogo, de perto: fumaça, fogo e brasa
    x,y=tela(c,*FOGAO);s=c['s'];clareia(tl,x,y+40,330*s,(255,120,40),(.40+.08*math.sin(t*19)+.05*math.sin(t*31))*forca);fumo(tl,t,x,y-10*s,20,300,1300,.95*forca,1,(56,190))
    for j in range(14):r=((j*.618)%1);p=(t*(.9+.5*r)+r)%1;X_,Y_=x+(r-.5)*300*s*.5+60*math.sin(p*7+j),y-p*760;cv2.circle(tl,(int(X_),int(Y_)),int((1-p)*8+2),(255,int(150+80*(1-p)),60),-1,cv2.LINE_AA)
def feijao(tl,t,q,u,i): # aí é o seu feijão, moça!
    b=W(11,5)-.05;h=[4*math.sin(t*57),4*math.sin(t*43)];c=cam(FOGAO[0]+h[0]*.4,FOGAO[1]-90+h[1]*.4,1.95+.18*u);cozinha(tl,c,t,.80,(1.04,.90,.84),.2);panela(tl,t,q,c);solta(tl,X['fum'],t,C['feijao']+.20,300,700,1.1+.1*math.sin(t*9),-8,.5,8)
    d=-620*(1-sai(q/.15));S_=F1.copy();ogo(S_,'desafia',BO[i],.98,(585,520),(260+d,1190),t,i,0,0,jab=.9*pulso_(t,W(11)-.05,W(11,3)));quadrinho(tl,S_,[(x_+d,y_) for x_,y_ in((-30,900),(494,850),(556,1430),(-30,1460))],.85);cartao(tl,'fogo',t,W(11,4)-.04)
def pulso_(t,a,b):return ss(a,a+.10,t)*(1-ss(b,b+.2,t))
def corre(tl,t,q,u,i): # meu feijão!
    cozinha(tl,cam(620,980,1.35+.25*u,2),t,.80,(1.03,.92,.88));riscos(tl,t,(540,900),(470,700),90,.022,cor=(20,14,14),forca=.55);k=ss(.52,1.0,q);z=1.34+.30*u+1.5*k*k;fumo(tl,t,1040,1500,14,260,1400,.80,3);moca(tl,'aflita',BM[i],z,(530+18*math.sin(t*30)+900*k*k,980+22*abs(math.sin(t*15))-60*k),t,i,-6+10*math.sin(t*15)*.5)
def assenta(tl,t,c,al): # restinho de fumaça na cozinha
    if al>0:x,y=tela(c,*FOGAO);fumo(tl,t,x,y,12,220,900,.62*al,1,(50,150))
VX,VB,VZ=432,1690,.56;CAN=(14,908) # Preto-Velho sentado: lugar, base e tamanho no desenho da cozinha; caneca: ao lado e acima dos pés
def camV(t): # a câmera sai do fogão, passa pela cozinha vazia e chega perto dele
    k=ss(TN.VAZIO+.30,TN.CANECA+.10,t);a=ss(TN.CANECA+.55,C['fim']+.45,t);return cam(lerp(lerp(FOGAO[0]-60,VX+70,k),VX,a),lerp(lerp(FOGAO[1]-70,1180,k),1074,a),lerp(lerp(1.62,1.16,k),1.58,a)+.02*max(0,t-C['fim']-.45))
def sentado(tl,t,c,p=1.): # Preto-Velho com a caneca fumegando; p = quanto ele já saiu do vapor
    x,y=tela(c,VX,VB);z=VZ*c['s'];pes(tl,x,y-12*z,400*z,70*z,.55*ss(.2,.9,p));g=ss(TN.CANECA+.95,TN.CANECA+1.25,t)*(1-ss(TN.CANECA+1.55,TN.CANECA+1.9,t));f=nova('caneca',z,(562,1865),(x,y),t,0,1.2*math.sin(t*1.3)+2.2*g,dict(can=(0,-46*g),maoE=(0,-44*g),maoD=(0,-44*g)));f=fantasma(f,t,CAFE,p,(x,y-1370*z));halo(tl,f,(255,226,170),.60,60);poe(tl,f);return x+CAN[0]*z,y-(CAN[1]+46*g)*z,z
def vapor(tl,x,y,t,s,al=.85,cresce=1.): # vapor da caneca: sobe para o lado, sem passar no rosto dele
    for j,(dx,h,l) in enumerate(((0,1.,30),(18,.74,22),(-16,.56,18))):aroma(tl,[(x+dx*s,y),(x+(dx+46+8*math.sin(t*1.3+j))*s,y-95*h*cresce*s),(x+(dx+16)*s,y-200*h*cresce*s),(x+(dx+92+12*math.sin(t*1.1+j))*s,y-310*h*cresce*s),(x+(dx+150)*s,y-430*h*cresce*s)],t,CAFE,l*s,1.,0,9*s,1.4,al*(.9,.75,.7)[j],j*2.,4.)
def nevoa(tl,t,x,y,al,larg=300,alto=1000,seed=0,n=22): # névoa de café subindo
    B=[]
    for k in range(n):p=(k/n+t*.35)%1;a=k*2.4+seed;B.append((x+larg*(.35+.65*p)*math.sin(a+t*.8),y-alto*p,(70+70*math.sin(math.pi*p))*min(1,p/.1)*min(1,(1-p)/.25)))
    fofo(tl,B,al,(242,222,190),(13,17,24),t+seed)
@plano
def vazio(tl,t,q,u,i): # a cozinha ficou vazia
    c=camV(t);cozinha(tl,c,t,.86)
@plano
def caneca(tl,t,q,u,i): # do nada, o vapor vira ele, tomando o café
    c=camV(t);cozinha(tl,c,t,.90);x0,y0=tela(c,VX,VB);k=ss(0,.30,q)*(1-ss(.5,.9,q))
    nevoa(tl,t,x0,y0+10,.85*k,260,1150,1)
    if q>.06:
        x,y,z=sentado(tl,t,c,ss(.16,.62,q))
        if q>.5:vapor(tl,x,y,t,z,.85*ss(.5,.8,q),ss(.45,1.0,q))
    poeira(tl,t,9,20,(160,420,920,1400),(0,-60),(3,8),ORO,.7*ss(.3,.9,q))
OP=(('cafe','CAFÉ'),('rosa','ROSA'),('doce','DOCE'),('mato','MATO'));OPI=[legenda(n,(255,250,238,255),84) for _,n in OP]
def cenaf(tl,t,q,u,i): # qual cheiro já visitou sua casa?
    c=camV(t);cozinha(tl,c,t,.88);x,y,z=sentado(tl,t,c);vapor(tl,x,y,t,z,.85);poeira(tl,t,9,20,(160,420,920,1400),(0,-60),(3,8),ORO,.7)
@plano
def fim(tl,t,q,u,i):
    cenaf(tl,t,q,u,i);s=(t-(D-.52))/.50
    if s>0: # o vapor cresce, toma a tela e o cheiro começa de novo
        A=np.zeros_like(tl);cena0(A,0,0);y=lerp(ALT+420,-520,min(1,s)**1.1);X_=_gx[0];cr=y+70*np.sin(X_/160+t*4)+44*np.sin(X_/71-t*3);m=np.clip((_gy-cr[None]-300)/70,0,1)[...,None];tl[:]=tl*(1-m)+A*m;B=[]
        for k in range(16):xx_=k/15*1180-50;B+=[(xx_,y+40*math.sin(k*2.1)+60,150+40*math.sin(k*1.7)),(xx_+30,y+250+30*math.sin(k*1.3),170)]
        nuvem(tl,B,CAFE)
def nuvem(tl,B,cor): # nuvem de gibi com um contorno só
    M=np.zeros((ALT//2,LARG//2),'uint8');[cv2.circle(M,(int(x*8),int(y*8)),max(1,int(r*8)),255,-1,cv2.LINE_AA,4) for x,y,r in B];d=cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)));L_=np.zeros_like(M);[cv2.circle(L_,(int((x-r*.12)*8),int((y-r*.16)*8)),max(1,int(r*.74*8)),255,-1,cv2.LINE_AA,4) for x,y,r in B];U=lambda z:cv2.resize(z,(LARG,ALT),interpolation=cv2.INTER_LINEAR).astype('float32')[...,None]/255
    for m,c_ in((d,TINTA),(M,cor[0]),(cv2.GaussianBlur(L_,(0,0),5),cor[1])):k=U(m);tl*=1-k;tl+=k*np.array(c_,'float32')
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=TN.NOMES[k];f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    if n in('cheiro','bule'):cola(tl,TIT,540,344,1+.05*math.exp(-t/.09)*math.cos(t*30),-1.6)
    if n=='fim':
        q=t-a;s=(t-(D-.52))/.50;y=lerp(ALT+420,-520,min(1,max(0,s))**1.1);tr=s>0 and y+260<344
        if not tr:solta(tl,PERG,t,a+.10,540,344,1+.012*math.sin(t*5),-1.6,.5,6)
        else:cola(tl,TIT,540,344,1.05,-1.6)
        for j,(ic,_) in enumerate(OP): # quatro cheiros para escolher
            e=q-.62-.14*j
            if e>0 and y>1380+300*(s>0)-300:
                w=max(0,math.sin((q-1.3)*2.6-j*.9))**6 if q>1.3 else 0;x=162+252*j;solta(tl,X['i_'+ic],t,a+.62+.14*j,x,1410-16*w,.88*(1+.14*w),(-4,3,-3,4)[j],.6,5);solta(tl,OPI[j],t,a+.68+.14*j,x,1556-8*w,1+.10*w,(-2,2,-2,2)[j],.4,3)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z and n!='fim':carimba(tl,im,t,x,540,y,0,.18 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(n,round(c,2)) for n,c in zip(TN.NOMES,CORT)])
