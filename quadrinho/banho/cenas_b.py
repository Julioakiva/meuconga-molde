# ---------- as 20 cenas do banho ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
def raios_sol(tl,t,x,y,f=.5): # feixes de sol abrindo
    m=np.zeros((ALT//4,LARG//4),'uint8')
    for k in range(9):a=.55+k*.27+.05*math.sin(t*1.3+k);w=.035+.02*math.sin(k*2.1)**2;cv2.fillPoly(m,[np.round(np.array([(x,y),(x+2400*math.cos(a-w),y+2400*math.sin(a-w)),(x+2400*math.cos(a+w),y+2400*math.sin(a+w))])/4*16).astype('int32')],255,cv2.LINE_AA,4)
    m=cv2.resize(cv2.GaussianBlur(m,(0,0),4),(LARG,ALT),interpolation=cv2.INTER_LINEAR).astype('float32')[...,None]/255*f;tl*=1-m*.5;tl+=m*np.array((255,226,140),'float32')*.62
def cena0(tl,t,i,u=0,b=None): # praia de sol, Preto-Velho avisa e a arruda na frente
    chao(tl,'praia',t,0,1.0+.03*u);cola(tl,X['guardasol'],890,1150,.80,3+.8*math.sin(t*1.7));cola(tl,X['sol'],902,640,.46*(1+.03*math.sin(t*5)),t*14);raios_sol(tl,t,902,640,.40);clareia(tl,902,640,420,(255,216,120),.34)
    pv(tl,'dedo',.96+.03*u,(430,1010),t,i,b=b,mao=.6+.4*math.sin(t*4),cab=2);cola(tl,X['arruda'],846,1392,.92*(1+.02*u),12+1.6*math.sin(t*2.3))
@plano
def abre(tl,t,q,u,i):cena0(tl,t,i,u) # vai pra praia no dia primeiro?
@plano
def nada(tl,t,q,u,i): # nada de banho de arruda: um X em cima
    e=t-XIS;h=tranco(t,XIS,24);chao(tl,'queima' if e>=0 else 'sol',t,4*t,1.05,540,930);riscos(tl,t,(540,960),(520,760),84,.018,cor=(70,8,6) if e>=0 else (150,60,0),forca=.40);k=sai(q/.16);x=X['arruda']*np.array((1,.92,.90,1),'float32') if e>=0 else X['arruda']
    cola(tl,x,540+h[0],980+h[1]+500*(1-k),1.22+.05*u,2.5*math.sin(t*2.2));caem(tl,t,AR,5,4,420,(.7,1.2));solta(tl,X['xis'],t,XIS,540+h[0],980+h[1],1.42,-3,.7,14);flash(tl,e,.10,.55)
@plano
def queima(tl,t,q,u,i): # arruda com sol queima a pele: o braço vai ficando vermelho
    a,b=W(1,2),W(1,5)-.02;v=ss(a+.05,b+.25,t);chao(tl,'sol',t,-4*t,1.06,300,640,mix_((1,1,1),(1.0,.84,.78),v));s=pula(q+.02,.16,.25);cola(tl,X['sol'],190,520,.58*s*(1+.05*math.sin(t*9)),t*26);raios_sol(tl,t,190,520,.30+.34*ss(a-.1,a+.2,t))
    braco(tl,1.12+.10*u,(792-30*u,900-40*u),t,verm=v,treme=2*v)
    for k,(x0,y0,x1,y1,d) in enumerate(((120,900,330,1150,.00),(420,820,250,1010,.10),(620,1500,470,1250,.18))): # as folhinhas encostam na pele e saem
        w=(q-d)/.55
        if 0<w<1.9:p=sai(min(1,w));cola(tl,AR[k%2],lerp(x0,x1,p),lerp(y0-360,y1,p)+(0 if w<1 else 900*(w-1)**2),1.05,40*k+60*w,1-ss(1.5,1.9,w))
    clareia(tl,300,1180,420,(255,110,60),.30*v*(1+.25*math.sin(t*11)))
mix_=lambda a,b,k:tuple(lerp(x,y,k) for x,y in zip(a,b))
@plano
def mancha(tl,t,q,u,i): # mancha, e dá até bolha: o braço de perto
    a=W(1,10)-.04;e=t-a;h=tranco(t,a,12);chao(tl,'queima',t,3*t,1.1,540,1000);z=1.46+.10*u+.05*math.exp(-max(0,e)/.10)*(e>0);braco(tl,z,(1016+h[0]-10*u,262+h[1]-40*u),t,verm=1,bolha=ss(a-.02,a+.10,t),treme=1.5);clareia(tl,430,1000,520,(255,120,80),.16+.05*math.sin(t*10));flash(tl,q,.10,.35);tl*=VIN**.4
@plano
def ervas(tl,t,q,u,i): # e que ervas eu posso usar, vô?
    chao(tl,'verde',t,-3*t,1.06,540,900);riscos(tl,t,(540,980),(540,760),70,.016,cor=(20,60,36),forca=.28);k=sai(q/.15);mo(tl,'desconfiada',1.10+.05*u,(560,820+120*(1-k)),t,i,giro=-1+2*u)
    for j,(x,y,s,g,d) in enumerate(((170,560,.78,-14,.10),(926,470,.60,12,.24),(120,1010,.44,-24,.36))):solta(tl,INT,t,C['ervas']+d,x,y+10*math.sin(t*3+j),s,g+4*math.sin(t*2.6+j),.6)
@plano
def boas(tl,t,q,u,i): # alecrim e manjericão
    a,b=W(3,0)-.05,W(3,2)-.10;chao(tl,'creme',t,3*t,1.06,540,900);clareia(tl,540,800,640,(255,236,170),.20);pv(tl,'bencao',.88+.03*u,(556,720),t,i,mao=.6+.4*math.sin(t*3),cab=2)
    for n,p,x,t0,g in(('alecrim',NAL,238,a,-7),('manjericao',NMA,846,b,7)):
        e=t-t0
        if e>-.03:v=pula(e+.03,.15,.34);cola(tl,X[n],x,1076+240*(1-min(1,v)),.80*v,g+2*math.sin(t*2.4+x));cola(tl,p,x+(12 if x<540 else -22),1366,.72*pula(e-.06,.14,.3),-2);e<.5 and aneis(tl,e,x,1100,(236,255,210),60,900,.42)
@plano
def assim(tl,t,q,u,i): # faz assim: salva
    chao(tl,'verde',t,4*t,1.05,540,900);riscos(tl,t,(540,980),(520,720),80,.018,cor=(20,60,36),forca=.32);pv(tl,'dedo',1.10+.05*u,(500,1080),t,i,mao=.7,cab=-2)
def bancada(tl,y): # o corpo do fogão até o pé da tela, com a porta do forno
    y=int(y);tl[y:]=np.array((226,222,214),'float32')*(1-.10*np.clip((yy[y:]-y)/700,0,1)[...,None]);cv2.line(tl,(0,y),(LARG,y),TINTA,9,cv2.LINE_AA)
    for a,b,w in((70,1010,9),(126,954,6)):q=[np.round(np.array([(a,y+(90 if w==9 else 176)),(b,y+(90 if w==9 else 176)),(b,ALT+60),(a,ALT+60)])*16).astype('int32')];cv2.fillPoly(tl,q,(206,200,190) if w==9 else (72,70,78),cv2.LINE_AA,4);cv2.polylines(tl,q,True,TINTA,w,cv2.LINE_AA,4)
    cv2.line(tl,(210,y+132),(870,y+132),TINTA,30,cv2.LINE_AA);cv2.line(tl,(210,y+132),(870,y+132),(176,178,184),16,cv2.LINE_AA)
def fundo_agua(tl,t,k=1.):chao(tl,'agua',t,2*t,1.05,540,900)
@plano
def um(tl,t,q,u,i): # banho normal: chuveiro e sabonete
    fundo_agua(tl,t);k=sai(q/.16);x0,y0=560,612-420*(1-k);m=(W(4,1)-.10);f=ss(m,m+.12,t)
    if f>0: # água do chuveiro
        z=np.clip((yy-(y0+70))/30,0,1)*np.clip(1-np.abs(xx-x0+8)/(210+.10*(yy-y0)),0,.16)/.16;a=(fios(t,1900,.10)*z*f*.95*np.clip((y0+90+2600*(t-m)-yy)/60,0,1))[...,None];tl*=1-a;tl+=a*np.array((236,250,255),'float32')
        r=np.random.default_rng(int(t*15))
        for _ in range(14):gota(tl,x0+(r.random()-.5)*460,y0+260+900*r.random(),.34+.30*r.random(),0,.95*f)
    cola(tl,X['chuveiro'],x0,y0-60,1.10,1.2*math.sin(t*2));a=W(4,3)-.05;e=t-a;s=pula(e,.16,.35);sx,sy=520+34*math.sin(t*6),1180+14*math.sin(t*12);cola(tl,X['sabonete'],sx,sy,1.02*s,-8+5*math.sin(t*6))
    r=np.random.default_rng(8)
    for j in range(22): # espuma e bolhas
        a1,b1,c1,d1=r.random(4);v=(t*(.35+.4*c1)+d1)%1;w=ss(0,.3,e)
        if w>0 and s>0:cola(tl,X['bolha'],sx+(a1-.5)*620*(.4+.6*v),sy+60-560*v,(.30+.75*b1)*w*(.5+.5*math.sin(math.pi*v)),0,.92*(1-ss(.8,1,v)))
@plano
def dois(tl,t,q,u,i): # ferve a água, desliga
    h=tranco(t,APAGA,10);on=1-ss(APAGA-.02,APAGA+.10,t);chao(tl,'creme',t,-2*t,1.05,540,900,mix_((1,.98,.95),(1,.92,.82),on));z=1.02+.03*u;x,y=540+h[0],890+h[1];s=.94*z;fy=y+252*s;bancada(tl,fy+128+140);cola(tl,X['fogao'],540,fy+128,1.02);g=ss(C['dois'],W(5,1)+.10,t)
    if on>.02:
        for d in(-130,130):cola(tl,X[f"fogo{int(t*14+d)%3}"],x+d,fy-8,.62*(.9+.1*math.sin(t*31+d)),0,on,1,on*(1.15+.12*math.sin(t*23)))
        clareia(tl,x,fy,300,(90,150,255),.30*on)
    panela(tl,x,y,s,t,0,ferve=g*(1 if on>.5 else on))
    vapor(tl,x,y-150*s,t,5,430,420*s,.62*g);cola(tl,X['botao'],864,fy+186,.86,90*on);e=t-APAGA;0<=e<.4 and aneis(tl,e,864,fy+186,(255,250,240),50,620,.36)
@plano
def tampa(tl,t,q,u,i): # põe as ervas e tampa: 10 minutos
    e=t-TAMPA;h=tranco(t,TAMPA,18);chao(tl,'creme',t,2*t,1.05,540,1000);riscos(tl,t,(540,1020),(560,700),70,.016,cor=(150,100,40),forca=.24);x,y,s=540+h[0],1010+h[1],1.08;v=ss(W(5,6),W(5,8)+.15,t);ty=y-134*s;bancada(tl,y+252*s+122+150);cola(tl,X['fogao'],540,y+252*s+122,1.10)
    L=[];r=np.random.default_rng(6);D0=C['tampa']+.02
    for k in range(13):
        a,b,c=r.random(3);t0=D0+.055*k;p=(t-t0)/.42
        if p>0:
            X_=x+(a-.5)*430*s;Y1=ty+(b-.5)*44*s
            if p<1:L.append((FO[k%4],X_+60*(1-p)*math.sin(k),lerp(-120,Y1,p*p),1.0,c*360+300*p))
            else:L.append((FO[k%4],X_+6*math.sin(t*2+k),Y1+3*math.sin(t*3+k),.86,c*360,1,1,.55))
    cai=[l for l in L if len(l)==5];boia_=[l for l in L if len(l)>5];panela(tl,x,y,s,t,v,ferve=.25*(1-v),folhas=[(*l,) for l in boia_]);[cola(tl,*l) for l in cai];vapor(tl,x,y-150*s,t,4,360,380*s,.46*(1-ss(0,.1,e)))
    if e>-.13:k=min(1,(e+.13)/.13);yt=y-262*s+14;cola(tl,X['tampa'],x,lerp(-200,yt,k*k)-(20*abs(math.sin(e*20))*math.exp(-e/.10) if e>0 else 0),s*.985,-5*math.exp(-max(0,e)/.14)*math.cos(max(0,e)*30))
    if e>0:vapor(tl,x-470,y-120*s,t,2,150,60,.6*math.exp(-e/.8),1);vapor(tl,x+470,y-120*s,t,2,150,60,.6*math.exp(-e/.8),2);solta(tl,DEZ,t,TAMPA+.14,540,440,1.0,-2,.5,8)
@plano
def coa(tl,t,q,u,i): # coa, espera amornar
    m=W(6,2)-.10;k2=ss(m,m+.8,t);chao(tl,'agua',t,-2*t,1.05,540,900);cx,cy,s=596,936,.92;bx=cx-70*s;px,py,ps=228,560,.60;a0=W(6,1)-.22;g=38*ss(C['coa'],a0+.05,t)*(1-ss(m-.10,m+.25,t));f=ss(a0,a0+.10,t)*(1-ss(m-.12,m+.02,t));lx,ly=px+354*ps*1.02,py+91*ps
    cola(tl,X['bacia'],540,1318,.74);nv=ss(a0+.2,m+.3,t);cv2.ellipse(tl,(540,int(1236+30*(1-nv))),(int(270+40*nv),int(20+16*nv)),0,0,360,CHA,-1,cv2.LINE_AA) if nv>.05 else None
    ff=ss(a0+.10,a0+.22,t)*(1-ss(m,m+.5,t))
    if ff>.02:
        for j,(dx,w) in enumerate(((-96,15),(-40,20),(14,24),(70,18),(120,12))):jato(tl,[(bx+dx+4*math.sin(y_*.02+t*9+j),y_) for y_ in np.linspace(cy+130*s,1236,16)],w*ff,w*.7*ff,t+j*.2,borda=6)
    cola(tl,X['coa_tras'],cx,cy,s);f>.02 and jato(tl,[(lx+(bx-lx)*v**.6,ly+(cy-60*s-ly)*v**1.4) for v in np.linspace(0,1,18)],58*f,40*f,t)
    r=np.random.default_rng(16)
    for j in range(12):
        a,b,c=r.random(3);t0=a0+.05*j+.08
        if t>t0:p=min(1,(t-t0)/.18);cola(tl,FO[j%4],bx+(a-.5)*330*s,lerp(cy-150,cy+(26+70*b)*s,p),.72,c*360)
    cola(tl,X['coa_frente'],cx,cy,s);xp=px-620*ss(m-.05,m+.35,t);panela(tl,xp,py,ps,t,1,giro=g)
    vapor(tl,540,1210,t,5,340,420,.62*nv*(1-.85*k2));t>m and solta(tl,MORNO,t,W(6,3)-.05,540,452,1.0,-1.6,.5,6)
@plano
def joga(tl,t,q,u,i): # joga do pescoço pra baixo
    fundo_agua(tl,t);z=.90+.02*u;pos=(400,800);x=mo(tl,'impressionada',z,pos,t*.8,i,b=0,so=True,giro=0);k=z*1.05;ny=pos[1]+(1010-690)*k;m=W(6,5)-.12;f=ss(m,m+.18,t);poe(tl,x)
    ny_=ny+40*((xx-(pos[0]+85*k))/(330*k))**2;corre=np.clip((ny_+2400*(t-m)-yy)/90,0,1)*np.clip((yy-ny_)/14,0,1)
    if f>0:
        al=x[...,3]/255;a=(al*corre*(.34+.62*fios(t,1300,.30)))[...,None]*f;tl*=1-a;tl+=a*np.array((206,232,150),'float32')*(.86+.14*fios(t+.3,1500,.5)[...,None]);ex,ey=pos[0]+(970-505)*k,pos[1]+(1080-690)*k;jx,jy=ex+60,ey-250;jato(tl,[(jx-30+(ex-70-jx)*v**.7,jy+40+(ey-30-jy)*v**1.3) for v in np.linspace(0,1,16)],74*f,96*f,t);respingo(tl,(t*1.7)%.5,ex-70,ey-20,7,int(t*1.7/.5),CHA,520,.8)
        for j in range(6):e=(t*1.3+j/6)%1;gota(tl,(150 if j%2 else 800)+30*math.sin(j*3),1180+700*e*e,.5,0,f*(1-e*.5))
    cola(tl,X['jarra'],pos[0]+(970-505)*k+128,pos[1]+(1080-690)*k-330+260*(1-sai(q/.16))*-1,.58,-52*ss(m-.15,m+.05,t),1,-1);P=[(x_,ny+40*((x_-(pos[0]+85*k))/(330*k))**2) for x_ in np.linspace(pos[0]-250*k,pos[0]+420*k,41)]
    for j in range(0,40,4):w_=ss(m-.05,m+.20,t);j/40<w_ and [cv2.line(tl,(int(P[j][0]),int(P[j][1])),(int(P[j+2][0]),int(P[j+2][1])),c_,g_,cv2.LINE_AA) for c_,g_ in((TINTA,20),((255,236,120),11))]
    for j in range(3): # setas descendo
        e=(t*1.6+j/3)%1;y_=1130+330*e;a=math.sin(math.pi*e)*f;q_=[np.round(np.array([(52,y_),(100,y_+44),(148,y_)])*16).astype('int32')];B=tl.copy();cv2.polylines(B,q_,False,TINTA,32,cv2.LINE_AA,4);cv2.polylines(B,q_,False,(255,236,120),18,cv2.LINE_AA,4);tl*=1-a;tl+=B*a
    solta(tl,PESC,t,W(6,7)-.10,540,404,1.0,-1.6,.5,6)
@plano
def cabeca(tl,t,q,u,i): # e na cabeça?
    chao(tl,'mel',t,4*t,1.08,540,820);riscos(tl,t,(560,900),(500,680),80,.018,cor=(130,70,10),forca=.32);k=sai(q/.14);mo(tl,'animada',1.02+.05*u,(600,880+90*(1-k)),t,i);solta(tl,INT,t,W(7,2)-.05,250,560,.80,-10+5*math.sin(t*5),.6)
def sala_(tl,luz):terreiro(tl,1.7,756,1180,540,960,luz,1)
@plano
def sagrada(tl,t,q,u,i): # cabeça é sagrada: a luz na cabeça dela e a bênção dele
    sala_(tl,(.92,.86,.80));clareia(tl,540,700,760,(255,214,150),.16);cx,cy=850,1050;g=ss(W(8,0)-.05,W(8,1)+.1,t);S_=mo(tl,'impressionada',.74,(cx,cy),t*.7,i,b=0,so=True);h_=S_.copy();h_[int(cy+130):]=0;clareia(tl,cx+30,cy-70,430,(255,214,110),.62*g);halo(tl,h_,(255,216,110),2.1*g*(1+.08*math.sin(t*4)),64);halo(tl,h_,(255,240,190),1.2*g,18);poe(tl,S_)
    poe(tl,pv(tl,'bencao',.90+.03*u,(1080-272,790),t,i,mao=.5+.3*math.sin(t*2),cab=3,so=True)[:,::-1])
    for k in range(7):a=-.4-2.35*k/6+.05*math.sin(t*2+k);e=(t*.8+k*.31)%1;estrela(tl,cx+30+math.cos(a)*(250+70*e),cy-60+math.sin(a)*(290+70*e),(30+18*math.sin(k*2.)**2)*math.sin(math.pi*e)*g,t+k)
    petalas_(tl,t,7,12,.8*g);tl*=VIN**.5
FILA=((1,436,1548,860),(3,812,1552,870),(0,262,1590,850),(2,634,1592,860)) # pessoa, x, pés, altura
@plano
def casa(tl,t,q,u,i): # só com o seu terreiro: a casa cheia
    z=1.03+.05*u;terreiro(tl,1.05*z,756,1330,540,960,(1.05,1.0,.95))
    for x,y in((300,770),(770,770),(540,560)):clareia(tl,540+(x-540)*z,960+(y-960)*z,(78+8*math.sin(t*9+x)),(255,176,84),.42+.06*math.sin(t*12+x))
    for p,x,y,H_ in FILA:pessoa(tl,p,540+(x-540)*z,960+(y-960)*z,H_*z,t,luz=(1.02,1.,.96),anda=.5)
    tl*=VIN**.4
def vento(tl,t,m,L,al=.75): # riscos de vento que atravessam a tela
    for j,y0 in enumerate(L):
        e=((t-m)*.62+j*.31)%1;w=ss(m-.05,m+.25,t)*math.sin(math.pi*e)*al
        if w<.03:continue
        P=np.array([(-300+1500*e+s_*360,y0+26*math.sin(s_*5+j+t*2)) for s_ in np.linspace(0,1,18)]);B=tl.copy();cv2.polylines(B,[np.round(P*16).astype('int32')],False,(255,255,255),12,cv2.LINE_AA,4);tl*=1-w;tl+=B*w
@plano
def quatro(tl,t,q,u,i): # deixa o corpo secar sozinho: sem toalha
    chao(tl,'ceu',t,2*t,1.06,540,900,(1.02,1.02,1.0));clareia(tl,250,420,520,(255,232,160),.30);m=W(9,4)-.05;pos=(420,850);S_=mo(tl,'impressionada',.96+.02*u,pos,t*.8,i,b=0,so=True);vento(tl,t,m,(560,700,980));poe(tl,S_);vento(tl,t,m,(1270,1390),.6);k=1-ss(m,m+1.0,t);f=ss(0,.2,q)
    r=np.random.default_rng(14)
    for j in range(26): # as gotas vão embora sozinhas
        a,b,c,d=r.random(4);X_,Y_=110+640*a,1200+400*b;v=ss(m+.6*c,m+.6*c+.7,t);Y2=Y_-240*v+16*((t*(.3+c)+d)%1);al=S_[min(ALT-1,int(Y_)),min(LARG-1,int(X_)),3]/255
        if al>.5:gota(tl,X_+26*math.sin(t*3+j)*v,Y2,(.30+.26*c)*(1-.5*v),0,f*(1-v))
    x0,y0=884,900;s=pula(q-.05,.16,.25);cola(tl,X['toalha'],x0,y0,.62*s,3*math.sin(t*2));solta(tl,X['xis'],t,m,x0,y0,.70,-4,.7,10);t>m+.1 and solta(tl,SEMT,t,m+.16,540,420,.92,-1.8,.5,6)
    e=t-(W(9,5)+.05);e>0 and [estrela(tl,x,y,46*abs(math.sin(e*3+f_)),t+f_) for x,y,f_ in((140,520,0.),(700,560,1.),(110,980,2.1))]
def chao_folhas(tl,t,te=None,al=1.): # as folhas já pousadas na terra
    r=np.random.default_rng(23)
    for k in range(17):
        a,b,c=r.random(3);t0=W(10,1)-.05+.075*k;p=(t-t0)/.62 if te is None else 2.;X_=lerp(330,860,a);Y_=1262+120*b
        if p>=1:cola(tl,FO[k%4],X_,Y_,.92,c*360,al,1,.52)
        elif p>0:cola(tl,FO[k%4],lerp(470,X_,p)+44*math.sin(p*9+k),lerp(800,Y_,p**1.5),.96,c*360+260*p)
@plano
def cinco(tl,t,q,u,i): # devolve as folhas pra terra
    chao(tl,'terra',t,0,1.0+.03*u,540,1200);clareia(tl,820,420,520,(255,240,190),.30);k=ss(0,.30,q);x,y=lerp(-300,320,sai(q/.3)),690;g=74*ss(W(10,0)+.1,W(10,1)+.05,t)
    chao_folhas(tl,t);cola(tl,X['coa_tras'],x,y,.86,g,1,-1);r=np.random.default_rng(16);v=ss(W(10,1),W(10,3)+.2,t)
    for j in range(8):
        a,b,c=r.random(3)
        if j/8>v:ga=math.radians(g);dx,dy=(a-.5)*250+60,20+60*b;cola(tl,FO[j%4],x+dx*math.cos(ga)-dy*math.sin(ga),y+dx*math.sin(ga)+dy*math.cos(ga),.72,c*360)
    cola(tl,X['coa_frente'],x,y,.86,g,1,-1)
@plano
def agradece(tl,t,q,u,i): # e agradece: nasce um broto
    chao(tl,'terra',t,0,1.03+.04*u,540,1200);clareia(tl,700,900,620,(255,240,190),.34);chao_folhas(tl,t,1);v=ss(.05,.75,q);k=pula(q-.05,.35,.12);cola(tl,X['broto'],700,1300,1.02*max(.02,k),3*math.sin(t*2.4),1,1,1,ancora=(210,552));cola(tl,X['sm0'],650,1318,.8,20,1,1,.5);cola(tl,X['sl1'],760,1322,.8,200,1,1,.5)
    pv(tl,'bencao',.90,(300,800),t,i,mao=.5+.3*math.sin(t*2),cab=5,dy=8*ss(0,.4,q));[estrela(tl,700+math.cos(a)*(190+90*v),1020+math.sin(a)*(230+90*v),44*math.sin(math.pi*min(1,q/1.1)),t*2+a) for a in(-.2,-1.0,-1.9,-2.8)]
FRENTE=((1,150,1905,985,0.),(2,424,1925,960,.7),(0,690,1915,930,1.9),(3,950,1905,990,2.6))
FUNDO=[(3,60,1330,262,.2),(0,150,1322,250,1.1),(1,238,1332,268,2.),(2,330,1326,256,.6),(3,420,1334,266,1.5),(1,512,1322,262,.9),(0,600,1332,250,2.4),(2,690,1326,258,.1),(3,782,1334,268,1.8),(1,872,1324,262,.4),(2,960,1332,256,1.3),(0,1040,1326,250,2.2),(2,110,1440,398,.5),(1,262,1448,410,1.6),(3,410,1442,412,.3),(0,560,1450,392,2.1),(2,704,1442,400,1.2),(1,852,1450,414,.8),(3,990,1444,410,1.9),(0,40,1610,610,1.4),(3,300,1622,640,.2),(1,556,1614,632,2.3),(2,808,1622,612,.9),(0,1048,1612,606,1.7)]
@plano
def manda(tl,t,q,u,i): # manda pra quem vai passar a virada na praia: o aviãozinho voa até eles
    praia(tl,cam(562,1050,1.14),t,1.2,.98,1.,1.);fogos(tl,t,((190,520,250,.2,1.35),(880,470,270,.8,1.5),(540,640,230,1.2,1.7)),.95,820)
    for p,x,y,h,f in FUNDO:z=1+.05*q;pessoa(tl,p,540+(x-540)*z,1150+(y-1150)*z,h*z,t+f,anda=1.,esp=bool(int(x)%2),luz=(.86,.91,1.05))
    e=ss(.05,1.5,q);f=lambda v:(lerp(-160,1000,v),900-420*v+110*math.sin(v*5.2)*(1-v*.4));P=[f(max(0,e-.030*k)) for k in range(26)];x,y=f(e);dx,dy=f(e+.01)[0]-x,f(e+.01)[1]-y
    for k in range(2,26,2):a=(1-k/26);cv2.circle(tl,(int(P[k][0]),int(P[k][1])),int(4+9*a),(255,250,236),-1,cv2.LINE_AA)
    cola(tl,X['aviao'],x,y,.74*(1-.18*e),math.degrees(math.atan2(dy,dx))+26);pv(tl,'dedo',.64,(196,1232+40*(1-sai(q/.2))),t,i,mao=.6,cab=3,luz=(.96,.95,1.0))
@plano
def fim(tl,t,q,u,i): # a receita na tela e a pergunta
    s=ss(D-.46,D-.10,t);chao(tl,'verde',t,3*t,1.06,540,860);riscos(tl,t,(540,860),(560,760),70,.016,cor=(20,60,36),forca=.26);k=pula(q+.02,.18,.12);v=pula(q-.22,.16,.3);cola(tl,X['alecrim'],92,1130,.74*v,-15+2*math.sin(t*2.2));cola(tl,X['manjericao'],988,1130,.74*v,15+2*math.sin(t*2.2+1))
    cola(tl,X['receita'],540,860+700*(1-min(1,k)),.90*(1+.006*math.sin(t*3)),-1.2+.5*math.sin(t*1.3))
    if s>0:S_=np.zeros_like(tl);cena0(S_,t-D,0,0,1 if t>D-.10 else 0);tl*=1-s;tl+=S_*s
def passos(tl,t): # os cinco passos lá em cima: em que ponto a gente está
    a0=C['assim']+.10;z0=C['manda']
    if not a0<=t<z0:return
    P=[W(4),W(5),W(6),W(9),W(10)];at=sum(t>=p-.02 for p in P)
    for k in range(5):
        x,y=540+(k-2)*150,246;s=.60;e0=t-a0-.075*k
        if e0<0:continue
        n=k+1;e=t-(P[k]-.02);im=X['feito'] if (n<at or t>=C['agradece']) else X[f'n{n}'] if n==at else X[f'c{n}'];s*=pula(e0+.01,.12,.35)
        if n==at and e<.62 and t<C['agradece']:q=ss(.22,.58,e);x,y,s=lerp(540,x,q),lerp(470,y,q),lerp(2.0*pula(e+.03,.12,.35),.72,q)
        elif n==at and t<C['agradece']:s*=1.20*(1+.04*math.sin(t*8))
        elif n<at or t>=C['agradece']:e2=t-(P[k+1] if k<4 else C['agradece']);s*=1+.35*math.exp(-max(0,e2)/.10)*math.cos(e2*24)
        cola(tl,im,x,y,s,3*math.sin(t*2+k))
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    if n in('abre','nada'):cola(tl,TIT,540,364-720*ss(C['queima']-.14,C['queima'],t),(1+.05*math.exp(-t/.09)*math.cos(t*30)),-1.6)
    if n=='assim':solta(tl,SALVA,t,C['assim']+.06,540,484,1.0,-1.8,.5,8)
    passos(tl,t)
    if n=='fim':
        q=t-a;s=ss(D-.42,D-.20,t);solta(tl,SALVA,t,a+.10,540,330-900*s,.86,-1.6,.5,6);solta(tl,PERG,t,a+.55,540,1424+900*s,.90*(1+.012*math.sin(t*8)),-1.2,.6,8)
        if t>D-.22:cola(tl,TIT,540,364-720*(1-ss(D-.22,D-.03,t)),1,-1.6)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z and n!='fim':carimba(tl,im,t,x,540,y,0,.18 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR_[1]+AR_[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL])
