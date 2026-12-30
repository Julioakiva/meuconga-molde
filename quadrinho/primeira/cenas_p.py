# ---------- as 24 cenas da primeira palavra ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
def halo_(tl,im,x,y,s,giro,cor=(255,214,110),f=.9,r=26): # peça com luz em volta
    q=np.zeros((ALT,LARG,4),'float32');h,w=im.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),-giro,s);M[0,2]+=x-w/2;M[1,2]+=y-h/2;q=cv2.warpAffine(im,M,(LARG,ALT),flags=cv2.INTER_LINEAR);halo(tl,q,cor,f,r);poe(tl,np.clip(q,0,255))
def cena0(tl,t,i,u=0,b=None): # três, dois, um!
    ceu(tl,t+.35,1.06,1.,mais=1);clareia(tl,650,900,620,(255,226,160),.18);rap(tl,'animado',.95+.03*u,(676,1096),t,i,giro=1.3*math.sin(t*2.6),b=b);fone(tl,'r2359',146,1236,.39,-7+1.5*math.sin(t*3))
    n=3 if t<W(0,1)-.07 else 2 if t<W(0,2)-.07 else 1;a={3:-.4,2:W(0,1)-.07,1:W(0,2)-.07}[n];e=t-a;aneis(tl,e,226,716,(255,240,200),90,1000,.34);cola(tl,NUM[n],226,716,.62*(1+.45*math.exp(-max(0,e)/.07)),-5+3*math.sin(t*4))
@plano
def abre(tl,t,q,u,i):cena0(tl,t,i,u)
@plano
def feliz(tl,t,q,u,i): # Feliz… a palavra sai voando da boca dele
    ceu(tl,t,1.08,1.,mais=1);clareia(tl,560,1000,700,(255,226,160),.26);rap(tl,'animado',1.16+.06*u,(590,1190),t,i,giro=2*math.sin(t*9));k=sai(min(1,q/.40));cola(tl,X['feliz'],lerp(560,540,k),lerp(1120,540,k),lerp(.12,1.34,k),-5+3*math.sin(t*12))
@plano
def espera(tl,t,q,u,i): # espera!
    a=C['espera']+.03;h=tranco(t,a,24);chao(tl,'fogo',t,5,1.06,540,960);riscos(tl,t,(540,980),(480,640),90,.02,cor=(120,40,8),forca=.46);ogo(tl,'grita',BO[i],1.22+.06*u,(585,440),(540+h[0],1030+h[1]),t,i,0,2*math.sin(t*20)*math.exp(-q/.2));cola(tl,X['feliz'],540+h[0],478+h[1],1.0,-5+9*math.exp(-q/.16)*math.sin(q*52));flash(tl,t-a,.08,.5)
@plano
def para(tl,t,q,u,i): # tudo parado no ar: só a palavra cai
    T0=C['para'];ceu(tl,t);rap(tl,'animado',1.06,(600,1130),T0,i,b=1 if q<.40 else 0,luz=(.80,.84,1.0));e=q-.05;y=478+.5*24000*max(0,e)**2;c=.285
    if e>c:v=e-c;y=1452-190*abs(math.sin(min(1,v/.24)*math.pi))*(1 if v<.24 else 0)-60*(abs(math.sin(min(1,(v-.24)/.14)*math.pi)) if .24<=v<.38 else 0)
    g=-5 if e<0 else lerp(-5,-13,min(1,e/c)) if e<c else -13+22*min(1,(e-c)/.24);cola(tl,X['feliz'],540,min(y,1452),1.0*(1+.10*math.exp(-max(0,e-c)/.05)*(e>c)),g);0<=e-c<.4 and aneis(tl,e-c,540,1590,(230,236,255),120,1100,.36)
@plano
def oque(tl,t,q,u,i): # esperar o quê?!
    chao(tl,'azul',t,4*t,1.06,540,860);riscos(tl,t,(560,860),(480,620),84,.018,cor=(16,60,110),forca=.36);k=sai(q/.12);rap(tl,'confuso',(1.16+.05*u)*(.9+.1*k),(520,1060),t,i,giro=2*math.sin(t*7)*math.exp(-q/.4))
@plano
def meia(tl,t,q,u,i): # é meia-noite!
    a=C['meia']+.14;e=t-a;h=tranco(t,a,14);chao(tl,'roxo',t,-4*t,1.06,640,860);riscos(tl,t,(640,900),(480,640),84,.018,cor=(40,14,80),forca=.40);rap(tl,'assustado',.98+.05*u,(706+h[0],1040+h[1]),t,i);k=1 if e>=0 else 0;fone(tl,'r0000' if k else 'r2359',236+h[0],1040+h[1],.70*(1+.12*math.exp(-max(0,e)/.07)*k),-8+2*math.sin(t*4));k and aneis(tl,e,236,960,(255,240,200),120,1100,.36)
@plano
def naoe(tl,t,q,u,i): # a primeira palavra do ano não é essa.
    a=W(3,5)-.04;h=tranco(t,a,16);chao(tl,'mel',t,-4*t,1.06,540,900);riscos(tl,t,(540,980),(520,680),84,.018,cor=(130,70,10),forca=.34);ogo(tl,'desafia',BO[i],1.10+.05*u,(585,440),(500+h[0],1080+h[1]),t,i,0,2.5*math.sin(t*4),jab=.7*ss(a-.04,a+.05,t)*(1-ss(a+.3,a+.5,t)));k=pula(q+.03,.14,.2);cola(tl,X['feliz'],540+h[0],478+h[1],1.10*max(.05,k),-4+1.5*math.sin(t*3));solta(tl,X['xis'],t,a,540,478,ESX,-4,.9,14)
ESX=430/max(X['xis'].shape[:2])
@plano
def qual(tl,t,q,u,i): # e qual é?
    chao(tl,'verde',t,5*t,1.08,540,820);riscos(tl,t,(560,860),(480,620),84,.018,cor=(20,70,40),forca=.38);rap(tl,'confuso',1.30+.05*u,(570,1090),t,i,giro=-2+3*u);solta(tl,INT,t,C['qual']+.10,196,560,.86,-12+6*math.sin(t*6),.7)
@plano
def portao(tl,t,q,u,i): # a virada é um portão.
    portao_(tl,t,0,.90+.16*u,540,900,.96,.46+.06*math.sin(t*3),.62);tl*=VIN**.35
@plano
def quem(tl,t,q,u,i): # quem abre?
    portao_(tl,t,0,2.2,540,930,.74,.40,0,cad=0,chac=math.exp(-q/.25));s=1.16+.08*u;sh=math.exp(-q/.22);cola(tl,X['cadeado'],540+14*sh*math.sin(t*50),930,s,7*sh*math.sin(t*44));solta(tl,INT,t,C['quem']+.16,846,520,.80,12+6*math.sin(t*6),.7);tl*=VIN**.4
@plano
def exu_(tl,t,q,u,i): # Exu! atrás dele cresce a sombra da cartola
    a=W(6)-.03;h=tranco(t,a,14);chao(tl,'roxo',t,4*t,1.08,600,820);riscos(tl,t,(600,820),(520,680),90,.02,cor=(40,14,80),forca=.44);x=G.exu_perto(0,1.56+.06*u,(430,640),(612,1010+240*(1-sai(q/.22))),1,2*math.sin(t*2),0,0);halo(tl,x,(255,200,110),1.25,48);poe(tl,G.tinge(x,(.13,.10,.20)));rap(tl,'animado',.98+.04*u,(620+h[0],1330+h[1]),t,i,giro=1.6*math.sin(t*8))
def exupe(tl,t,x,y,z,ri=0,beng=None,luz=(1.02,.98,.98)): # Seu Tranca Rua de corpo inteiro, com luz em volta
    B=np.zeros((ALT//4,LARG//4),'uint8');cv2.ellipse(B,(int(x/4),int((y+4)/4)),(int(80*z),int(11*z)),0,0,360,255,-1,cv2.LINE_AA);tl*=1-.5*cv2.resize(cv2.GaussianBlur(B,(0,0),4),(LARG,ALT))[...,None].astype('float32')/255;q=np.clip(G.exu_pe(z,(x,y),t,g=1.6*math.sin(t*2),beng=10*max(0,math.sin(t*4)) if beng is None else beng),0,255);halo(tl,q,(255,196,110),1.1,40);poe(tl,G.tinge(q,luz))
@plano
def fala(tl,t,q,u,i): # então fala com ele primeiro.
    portao_(tl,t,0,1.02+.04*u,540,900,.92,.50,.6,cad=1);exupe(tl,t,770,1600,.98+.03*u);ogo(tl,'desafia',BO[i],.96+.02*u,(585,440),(236,1236),t,i,0,3*math.sin(t*4),jab=.7*ss(W(7,2)-.05,W(7,2)+.06,t)*(1-ss(W(7,2)+.35,W(7,2)+.55,t)))
@plano
def mae(tl,t,q,u,i): # antes de abraçar minha mãe?! a mãe aparece no pensamento dele
    portao_(tl,t,0,1.12+.05*u,540,960,.84,.44,0,cad=0);rap(tl,'assustado',1.02+.04*u,(600,1290),t,i,giro=1.5*math.sin(t*4));k=pula(q-.06,.16,.2)
    for x,y,r,d in((560,790,20,.0),(500,742,32,.04)):
        if q>d:cv2.circle(tl,(x,int(y)),r+7,TINTA,-1,cv2.LINE_AA);cv2.circle(tl,(x,int(y)),r,(255,246,222),-1,cv2.LINE_AA)
    k>0 and cola(tl,PENSA,384,470,.86*k,1.5*math.sin(t*2.6))
@plano
def uma(tl,t,q,u,i): # é uma palavra só.
    chao(tl,'azul',t,-3*t,1.06,540,860,(.92,.94,1.0));riscos(tl,t,(540,860),(480,620),84,.018,cor=(10,40,80),forca=.34);ogo(tl,'terno',BO[i],1.26+.07*u,(570,440),(540,900),t,i,0,2.5*math.sin(t*2.6))
@plano
def ela(tl,t,q,u,i): # ela espera: do lado de lá a festa já começou, e a mãe bate palma
    r=np.random.default_rng(6);ceu(tl,t+3.,.86,1.,mais=1,vivo=1);clareia(tl,540,900,760,(255,206,120),.42);k=sai(q/.16)
    for j in range(9):a,b,c,d=r.random(4);v=(q*.8+d)%1;cola(tl,X['coracao'],90+900*a+20*math.sin(t*4+j),1240-900*v,.28+.20*b,14*math.sin(t*3+j),min(1,v*8)*(1-ss(.75,1,v)))
    mamae_(tl,540,2720+160*(1-k),2130+60*u,t,b=0,giro=1.6*math.sin(t*3.4))
def deitudo(tl,t,z,b,i,f): # ele de frente para o portão; f = quanto a luz dourada já chegou
    ceu(tl,t,.62,.7);clareia(tl,560,1500,900,(255,206,110),.10+.42*f);f>.02 and raios(tl,560,1760,t,.34*f);rap(tl,'animado',z,(600,1110),t,i,b=b,giro=.8*math.sin(t*2),luz=tuple(lerp(a,c,f) for a,c in((.70,1.06),(.74,1.0),(.96,.94))))
@plano
def quieto(tl,t,q,u,i):deitudo(tl,t,1.02+.03*u,0,i,0);tl[:]*=VIN**.6
@plano
def laroie(tl,t,q,u,i): # Laroiê, Exu!
    a=W(10,1)-.04;f=ss(0,.9,q);deitudo(tl,t,1.05+.12*u,None,i,f);k=sai(min(1,max(0,q-.10)/.55));h=tranco(t,a,12);k>0 and halo_(tl,X['laroie'],lerp(570,540,k)+h[0],lerp(1060,486,k)+h[1],lerp(.10,1.20,k)*(1+.10*math.exp(-max(0,t-a)/.08)*(t>a)),-4+1.5*math.sin(t*3),f=1.1);t>a and aneis(tl,t-a,540,486,(255,236,170),160,1500,.45);tl[:]*=VIN**(.6*(1-f))
@plano
def clec(tl,t,q,u,i): # o cadeado solta
    e=t-CLEC;h=tranco(t,CLEC,16);portao_(tl,t,0,2.2,540,930,.86,.60+.3*(e>0),0,cad=0);k=e>=0;clareia(tl,540,930,460,(255,226,140),.30+.35*k);cola(tl,X['aberto' if k else 'cadeado'],540+h[0],930+h[1]+(20*math.sin(min(1,e/.12)*math.pi) if k else 0),1.22*(1+.08*math.exp(-max(0,e)/.06)*k),8*math.sin(e*30)*math.exp(-e/.1) if k else 0)
    if k:
        cola(tl,X['clec'],800,560,.86*pula(e+.02,.10,.4),9);aneis(tl,e,540,930,(255,240,200),120,1400,.36)
        for j in range(8):w=2*math.pi*j/8+.2;s=1-ss(.18,.36,e);s>0 and estrela(tl,540+(260+500*sai(e/.4))*math.cos(w),930+(260+500*sai(e/.4))*math.sin(w),64*s,20*j)
@plano
def luz(tl,t,q,u,i): # o portão abre
    e=t-ABRE;v=ss(0,.72,e);portao_(tl,t,v,1.10-.12*sai(min(1,max(0,e)/.9)),540,900,1.0,.46+.20*v,.55+.45*ss(.10,.35,e),cad=0,atras=lambda px,py,z:v>.12 and mamae_(tl,px(500),py(1500),760*z*(.86+.14*v),t,al=ss(.12,.4,v)));exupe(tl,t,868,1690,.90,beng=0 if e<.1 else None);flash(tl,e-.10,.22,.55)
    for j in range(9):w=-math.pi*(.06+.11*j);r=300+900*sai(max(0,e-.15)/.8);s=1-ss(.5,.95,e);e>.15 and s>0 and estrela(tl,540+r*math.cos(w),980+r*math.sin(w),56*s,30*j)
@plano
def passa(tl,t,q,u,i): # agora, sim. pode passar.
    m=W(11,2)-.14
    if t<m:portao_(tl,t,1,1.35,540,728,.94,.60,1.0,cad=0);tl*=.90;ogo(tl,'ri',BO[i],1.18+.05*u,(585,440),(500,960),t,i,0,2.5*math.sin(t*5),luz=(1.05,1.0,.95))
    else:
        v=ss(m+.05,m+.42,t);portao_(tl,t,1,1.7,300,900,.94,.60,0,cad=0);tl*=.88;exu(tl,2 if v>.55 else 0,1.50+.06*u,(612,985),1-v,2*math.sin(t*2.4))
@plano
def mamae(tl,t,q,u,i): # mãe! ele passa correndo
    ceu(tl,t,.92,1.,mais=1);raios(tl,540,900,t,.52,(255,206,112));riscos(tl,t,(560,900),(420,560),70,.016,cor=(255,240,200),forca=.34);k=sai(q/.18);rap(tl,'animado',(1.30+.10*u)*(.80+.20*k),(600+14*math.sin(t*16),1120-22*abs(math.sin(t*13))),t,i,giro=3*math.sin(t*13))
@plano
def novo(tl,t,q,u,i): # feliz ano novo! os dois juntos, e a palavra volta
    ceu(tl,t,.90,1.,mais=1);raios(tl,540,1080,t,.46,(255,206,112));clareia(tl,540,1000,700,(255,206,120),.22);k=sai(q/.26);r=np.random.default_rng(9)
    for j in range(10):a_,b,c,d=r.random(4);v=(q*.6+d)%1;cola(tl,X['coracao'],80+920*a_+24*math.sin(t*4+j),1300-560*v,.22+.20*b,14*math.sin(t*3+j),min(1,v*8)*(1-ss(.7,1,v)))
    mamae_(tl,322-260*(1-k),2590,1940,t,giro=5*k+1.5*math.sin(t*4));x=rap(tl,'animado',.86,(1080-742-260*(1-k),1200-10*abs(math.sin(t*7))),t,i,giro=4*k,so=True);poe(tl,x[:,::-1])
    a=C['novo']+.16;solta(tl,X['feliz'],t,a,392,372,.92,-5+1.5*math.sin(t*4),.7,8);solta(tl,X['a27'],t,a+.14,700,548,.56,3+1.5*math.sin(t*4+1),.7,8)
@plano
def sua(tl,t,q,u,i): # e a sua primeira palavra, qual vai ser?
    a=W(13,5)-.10;v=ss(a,a+.16,t);portao_(tl,t,1,1.35,540,728,.94,.56,1.0,cad=0);tl*=.86;ogo(tl,'desafia',BO[i],1.12+.05*u+.16*v,(585,440),(500,980),t,i,0,2.5*math.sin(t*4),jab=.8*ss(W(13,2)-.05,W(13,2)+.05,t)*(1-ss(W(13,2)+.3,W(13,2)+.5,t)),luz=(1.04,1.0,.96));v>0 and solta(tl,INT,t,a+.04,206,560,.86,-12+6*math.sin(t*6),.7)
@plano
def fim(tl,t,q,u,i): # a pergunta e o campo para escrever
    s=ss(D-.42,D-.08,t);ceu(tl,t,.74,1.,mais=1);clareia(tl,540,1300,700,(255,206,120),.20);ogo(tl,'terno',0,.86,(570,440),(540,1420),t,i,0,3*math.sin(t*2.2));k=pula(q-.30,.16,.18);y=690
    if k>0:
        cola(tl,CAMPO,540,y,.96*k,0);v=max(0,q-.62);n=int(v/.74)%len(PAL);p=PAL[n];m=int(min(len(p),max(0,(v%.74-.04)/.05)));x0=140
        if m:im=escrito(p[:m],96,(60,40,30));cola(tl,im,x0+im.shape[1]*.5,y+10,1.0)
        w=(escrito(p[:m],96,(60,40,30)).shape[1]-60 if m else 0);q>.58 and (int(t*4)%2==0 or 0<m<len(p)) and cv2.line(tl,(int(x0+36+w),y-44),(int(x0+36+w),y+44),(206,46,42),9,cv2.LINE_AA)
    if s>0:S_=np.zeros_like(tl);cena0(S_,t-D,0,0,1 if t>D-.10 else 0);tl*=1-s;tl+=S_*s
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    if n in('abre','feliz'):cola(tl,TIT,540,364-720*ss(C['feliz']-.02,C['feliz']+.10,t),(1+.05*math.exp(-t/.09)*math.cos(t*30)),-1.6)
    if n=='fim':
        q=t-a;s=ss(D-.40,D-.18,t);solta(tl,PERG,t,a+.12,540,366-800*s,.98*(1+.012*math.sin(t*8)),-1.6,.6,8);solta(tl,COM,t,a+.80,540,884+1300*s,.92*(1+.014*math.sin(t*8+1)),1.4,.6,8);z=ss(a+1.1,a+1.4,t)*(1-s);z>0 and cola(tl,CASA,540,1030,1.0,0,z)
        if t>D-.20:cola(tl,TIT,540,364-720*(1-ss(D-.20,D-.03,t)),1,-1.6)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z and n!='fim':carimba(tl,im,t,x,540,y,0,.18 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR_[1]+AR_[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL])
