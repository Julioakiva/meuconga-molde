# ---------- as 18 cenas de "Chamaram meu nome!" ----------
from pecas_dificil import grito
X['mao']=GM.MAO
AM,CR,VM,VD,AZ,NT=(255,214,66),(255,250,240),(206,46,42),(34,140,84),(36,92,168),(30,36,84);DOU=(255,222,150)
_vl=open(SC+'vpv/cenas_v.py',encoding='utf8').read().split('\n');_V=np.load(SC+'vpv/vpv.npz');PV={'ter':_V['ter']}
TER=PV['ter'].astype('float32');TERB=[cv2.GaussianBlur(cv2.resize(PV['ter'],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),(0,0),_s).astype('float32') for _s in(1.6,5.)]
_px=np.arange(LARG//4,dtype='float32')*4+2;_py=(np.arange(ALT//4,dtype='float32')*4+2)[:,None]
for _n in('ter','feixes_','palpebra'):exec(_pega(_vl,_n))
_pp=open(SC+'pipoca/cenas_p.py',encoding='utf8').read().split('\n')
for _n in('folha','brilhos'):exec(_pega(_pp,_n))
_hh=open(SC+'historia/cenas_h.py',encoding='utf8').read().split('\n')
for _n in('lugar','borra'):exec(_pega(_hh,_n))
_hm=open(SC+'historia/historia.py',encoding='utf8').read().split('\n');exec(_mac[_mac.index('def _cartao(foi)'):_mac.index('@plano\ndef segue(')])
for _n in('cartao','dedo'):exec(_pega(_hm,_n))
_ci=open(SC+'canela/impossivel.py',encoding='utf8').read().split('\n');exec(_pega(_ci,'balao'))
_cv=open(SC+'olhavela/vela.py',encoding='utf8').read().split('\n');exec(_pega(_cv,'chama'))
PL=[]
def plano(f):assert f.__name__.rstrip('_')==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
# ---------- os cenários que ele desenhou ----------
CN={}
for _n,_a in(('corr','corredor'),('nig','nigeria')):_c=np.load(DS+f'c-{_a}.npy');CN[_n]=[(1125,cv2.resize(_c,(1125,2000),interpolation=cv2.INTER_AREA)),(1600,cv2.resize(_c,(1600,2844),interpolation=cv2.INTER_AREA)),(2250,_c)]
VAO=(601,915);NOITE=(.66,.72,.96)
def corredor(tl,z,cx,cy,t,luz=(1,1,1),b=0,porta=1.,h=(0,0)): # o corredor; porta = quanto a luz do quarto vaza
    P=lugar(tl,'corr',z,cx,cy,luz,b,h);f=porta*(1+.05*math.sin(t*3.1)+.03*math.sin(t*7.7));clareia(tl,*P(*VAO),210*z,(255,214,130),.26*f);clareia(tl,*P(610,1420),230*z,(255,196,110),.13*f);return P
# ---------- a moça que escuta (desenho dele) ----------
_e=np.load(DS+'escuta.npz');ES=flow.Boneco([_e[f'f{k}'] for k in range(4)],3,dict(topo=(330,25),testa=(400,170),queixo=(415,400),orelha=(290,262),face=(485,280),rabo=(182,430),mao=(212,330),dedos=(236,238),pulso=(225,445),pesc=(385,470),omE=(150,520),omD=(612,505),cotE=(85,760),cotD=(640,860),peito=(390,660),cint=(390,920),bE=(215,1024),bD=(590,1024)),('topo','testa','queixo','orelha','face','mao','dedos'),(385,455))
ROS=(405,275);OUV=(270,300) # o meio do rosto; a orelha
def escuta(tl,b,z,x,y,t,cab=None,luz=(1.,.97,.95),f=.55,cor=(255,214,150),dy=0,mao=0.,bl=44): # (x,y) = onde fica o meio do rosto
    c=1.1*math.sin(t*1.9) if cab is None else cab;m=dict(rabo=(5*math.sin(t*2.7),3*math.sin(t*2.1)),dedos=(-4*mao+1.6*math.sin(t*5.1),0),cotE=(0,3*math.sin(t*2.2)));q=ES.desenha(b,z,ROS,(x,y),0,(c,0,dy),m,.0030*math.sin(t*2.2));q=np.clip(q*np.append(np.array(luz,'float32'),1),0,255)
    if f:halo(tl,q,cor,f,bl)
    poe(tl,q);return lambda a,b_:(x+z*(a-ROS[0]),y+z*(b_-ROS[1]))
def nossa(tl,qual,b,z,x,y,t,giro=0,luz=(1.,.97,.95),f=.5,cor=(255,214,150),**k): # a mesma moça, nas outras poses
    q=MN.figura(qual,b,z,(x,y),giro,-9*EN[min(int(t*FPS),N)]*z,t,**k);q=np.clip(q*np.append(np.array(luz,'float32'),1),0,255)
    if f:halo(tl,q,cor,f,44)
    poe(tl,q)
# ---------- o nome que vem pelo ar ----------
LETRA=ImageFont.truetype(SC+'saudade/fontes2/LaBelleAurore.ttf',330)
def _nome(txt): # a palavra em letra de mão, só a forma (com a luz em volta)
    b_=txt.rstrip('…');lw=int(LETRA.getlength(b_));im=Image.new('L',(lw+360,620),0);d=ImageDraw.Draw(im);d.text((90,330),b_,font=LETRA,fill=255,anchor='lm',stroke_width=7,stroke_fill=255);yb=np.where(np.asarray(im)[:,90+int(lw*.86):90+lw].max(1)>60)[0].max()-10;[d.ellipse([90+lw+20+k*46-13,yb-13,90+lw+20+k*46+13,yb+13],fill=255) for k in range(3)];a=np.asarray(im);ys,xs=np.where(a>20);a=a[max(0,ys.min()-60):ys.max()+60,max(0,xs.min()-60):xs.max()+60].astype('float32');g=cv2.GaussianBlur(a,(0,0),15);g=np.clip(g*2.0,0,255);return np.dstack([a,g])
NM={n:_nome(n) for n in('Ana…','Ada…')}
def caminho(P,n=26):Q=curva(P,False,n);return Q,np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]
def no_ar(tl,txt,P,s0,esc,al=1.,cor=(255,250,232),luz=(255,196,96),onda=0.,t=0.,borda=True): # a palavra segue a curva P; s0 = 0 a 1, onde está o meio dela
    if al<=.01 or esc<=.02:return
    A=NM[txt];h,w=A.shape[:2];Q,d=caminho(P);L=d[-1];n=90;c=s0*L;s=np.linspace(c-w*esc*.62,c+w*esc*.62,n);x=np.interp(s,d,Q[:,0]);y=np.interp(s,d,Q[:,1]);ini=(Q[1]-Q[0])/max(1e-3,d[1]);fim=(Q[-1]-Q[-2])/max(1e-3,d[-1]-d[-2]);a=s<0;x[a]=Q[0,0]+ini[0]*s[a];y[a]=Q[0,1]+ini[1]*s[a];a=s>L;x[a]=Q[-1,0]+fim[0]*(s[a]-L);y[a]=Q[-1,1]+fim[1]*(s[a]-L)
    y=y+onda*np.sin(s/95-t*7);tx,ty=np.gradient(x),np.gradient(y);m=np.hypot(tx,ty)+1e-6;tx/=m;ty/=m
    if tx.mean()<0:x,y,s=x[::-1],y[::-1],-s[::-1];tx,ty=-tx[::-1],-ty[::-1];c=-c # escrita sempre da esquerda para a direita
    r=h*esc*.62;x0,x1=int(max(0,x.min()-r)),int(min(LARG,x.max()+r));y0,y1=int(max(0,y.min()-r)),int(min(ALT,y.max()+r))
    if x1-x0<8 or y1-y0<8:return
    gx,gy=np.meshgrid(np.arange(x0,x1+8,8,'float32'),np.arange(y0,y1+8,8,'float32'));k=((gx[...,None]-x)**2+(gy[...,None]-y)**2).argmin(2);dx,dy=gx-x[k],gy-y[k];u=(s[k]+dx*tx[k]+dy*ty[k]-c)/esc+w/2;v=(-dx*ty[k]+dy*tx[k])/esc+h*.52
    M=np.float32([[8,0,0],[0,8,0]]);f=lambda q:cv2.warpAffine(q.astype('float32'),M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);R=cv2.remap(A.astype('float32'),f(u),f(v),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)/255*al;g=tl[y0:y1,x0:x1]
    g[:]=255-(255-np.clip(g,0,255))*np.exp(-1.15*R[...,1:]*np.array(luz,'float32')/255)
    if borda:b=np.clip(cv2.GaussianBlur(R[...,0],(0,0),max(2.,9*esc))*2.4,0,1)[...,None]*.80;g*=1-b;g+=b*np.array((70,30,10),'float32')
    a=R[...,:1];g*=1-a;g+=a*np.array(cor,'float32')
def fio(tl,P,t,a=0.,b=1.,larg=26,al=1.,cor=(255,206,120)): # o som viajando: uma onda de luz ao longo do caminho, de a até b
    if al<=.01 or b-a<.01:return
    Q,d=caminho(P);s=np.linspace(a,b,150);x=np.interp(s*d[-1],d,Q[:,0]);y=np.interp(s*d[-1],d,Q[:,1]);tx,ty=np.gradient(x),np.gradient(y);m=np.hypot(tx,ty)+1e-6;nx,ny=-ty/m,tx/m;u=(s-a)/(b-a);env=np.sin(math.pi*np.clip(u,0,1))**.6;M=np.zeros((ALT//2,LARG//2),'uint8');F=np.zeros_like(M)
    for j,(k,f_,v,w) in enumerate(((1.,d[-1]/210,9.,3),(-.72,d[-1]/150,11.,2),(.45,d[-1]/105,14.,2))):o_=larg*k*env*np.sin(s*f_*2*math.pi-t*v+j*1.3);p=np.round(np.c_[x+nx*o_,y+ny*o_]/2*16).astype('int32');cv2.polylines(M,[p],False,255 if j==0 else 190,w,cv2.LINE_AA,4)
    g=cv2.GaussianBlur(cv2.resize(M,(LARG//4,ALT//4),interpolation=cv2.INTER_AREA).astype('float32'),(0,0),6)*2.6;g=cv2.resize(np.clip(g,0,255),(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]/255*al;tl[:]=255-(255-np.clip(tl,0,255))*np.exp(-1.0*g*np.array(cor,'float32')/255);k=cv2.resize(M,(LARG,ALT),interpolation=cv2.INTER_LINEAR).astype('float32')[...,None]/255*.86*al;tl*=1-k;tl+=k*np.array((255,246,220),'float32')
def fagulha(tl,P,t,n,seed,a=0.,b=1.,al=1.,esp=46): # pontinhos de luz que acompanham o fio
    Q,d=caminho(P);r=np.random.default_rng(seed);L=[]
    for j in range(n):
        p,o_,v,w=r.random(4);s=a+(b-a)*((p+t*(.25+.35*v))%1);x=np.interp(s*d[-1],d,Q[:,0])+esp*(o_-.5)*2+8*math.sin(t*3+j);y=np.interp(s*d[-1],d,Q[:,1])+esp*(w-.5)*2+8*math.cos(t*2.6+j);L.append((float(x),float(y),9+13*w,(255,226,160),al*(.55+.45*math.sin(t*9+j*2.1))))
    brilhos(tl,L)
TIT=placa('CHAMARAM\nMEU NOME!',142,AM);RESP=placa('VOCÊ\nRESPONDEU?',142,AM);LN=NM['Ana…'].shape[1];NIG=placa('NIGÉRIA',176,VD,CR)
# ---------- 1 e 2: ela escuta ----------
def cena0(tl,t,q,i,perto=0.,placa_=TIT,nome=None,bo=0,al=1.,yp=366): # o rosto de um lado, a porta acesa do outro; nome = o tempo do sussurro
    z=lerp(1.90,2.16,perto)*(1+.022*q);fx,fy=lerp(438,455,perto),lerp(1030,1092,perto);zc=1.50+.10*perto+.03*q;P=corredor(tl,zc,360,lerp(915,930,perto),t,(.66,.70,.92),1.3,.85);porta=P(*VAO);e=None if nome is None else t-nome
    R=lambda a,b_:(fx+z*(a-ROS[0]),fy+z*(b_-ROS[1]));oux,ouy=R(*OUV);w=0 if e is None else sai(max(0,e+.22)/.62);xn,yn=lerp(porta[0],856,w),porta[1]+20-235*w;ln=lerp(210,455,w);V=[(xn-.30*ln,yn+18),(xn-.52*ln,yn+30),(min(xn-.60*ln,fx+205),fy-190),(fx+110,fy-215),(fx-60,fy-215),(fx-330,fy-165),(oux-205,ouy-60),(oux-120,ouy+70),(oux-6,ouy+10)]
    if e is not None and e>-.3:k=ss(-.12,.50,e);a_=max(0,1-ss(.75,1.25,e));fio(tl,V,t,ss(.45,1.15,e)*.75,max(.03,k),26,a_);fagulha(tl,V,t,14,3,0,max(.05,k),.8*a_)
    escuta(tl,bo,z,fx,fy,t,None if perto==0 else 1.3*math.sin(t*4.2)*(1 if bo else .5),(1.,.97,.95),.62,(255,206,130),-7*EN[min(i,N)]*(1 if bo else .0),1.)
    if e is not None and e>-.3: # a ponta do fio passa pela frente da mão e entra na orelha; o nome voa da porta para perto dela
        a_=max(0,1-ss(.75,1.25,e));k=ss(.10,.60,e);k>.02 and fio(tl,V[6:],t,0,k,17,a_);clareia(tl,oux,ouy,120,(255,220,140),.55*a_*k);no_ar(tl,'Ana…',[(xn-190,yn+34),(xn,yn),(xn+190,yn+22)],.5,ln/LN*(1+.03*math.sin(t*5)),min(1,(e+.3)/.12)*(1-ss(.72,1.1,e)),onda=7,t=t)
    if placa_ is not None and al>0:cola(tl,placa_,540,yp,1+.010*math.sin(t*3),-2+.5*math.sin(t*2.1),al)
@plano
def ana(tl,t,q,u,i):cena0(tl,t,q,i,0.,TIT,W(0)) # Ana…
@plano
def mae(tl,t,q,u,i):cena0(tl,t,q,i,1.,TIT,W(0),BM[i]) # mãe, me chamou?
BAL=[balao('EU?',190,ponta=(.10,.95),seed=1),balao('NÃO.',210,ponta=(.16,.95),seed=2)]
@plano
def nao(tl,t,q,u,i): # eu? não. (a voz da mãe vem do quarto)
    b=W(2,1)-.05;z=1.02+.20*sai(u);P=corredor(tl,z,560,lerp(930,905,u),t,(1.,1.,1.05),0,1.0+.45*max(0,EN[min(i,N)]));x,y=P(*VAO)
    for k,(a,im,d_) in enumerate(((W(2)-.05,BAL[0],b),(b,BAL[1],99))):
        if a<=t<d_:cola(tl,im,x-30+10*k,y-345*z+5*math.sin(t*5),pula(t-a+.03,.13,.30),1.6*math.sin(t*3.4))
ECO=[(212,430,330,-8,.05),(858,470,360,8,.30),(150,800,250,6,.60),(938,850,250,-8,.86)]
@plano
def quem(tl,t,q,u,i): # então… quem foi?
    P=corredor(tl,1.22+.05*u,560,960,t,(.62,.70,1.02),1.5,.9)
    for x,y,s,g,a in ECO:e=q-a;e>0 and no_ar(tl,'Ana…',[(x-170,y+30+g*2-26*e),(x,y-26*e),(x+170,y+30-g*2-26*e)],.5,s/LN*(1+.14*e),min(1,e/.14)*(1-ss(.55,1.0,e))*.95,onda=6,t=t+a)
    nossa(tl,'aflita',BM[i],1.12+.05*u,552,930,t,1.6*math.sin(t*1.7),(.98,.97,1.02),.62,(255,206,130))
@plano
def respondeu(tl,t,q,u,i): # silêncio; você respondeu?
    a=W(4)-.03;z=1.34+.20*ss(0,a-C['respondeu'],q)+.03*u;h=tranco(t,W(4,1),6) if t>=W(4,1) else (0,0);ter(tl,1.25,756,1230,(.50,.47,.60),2,t);clareia(tl,540,820,560,(255,200,120),.20);ogo(tl,'desafia',BO[i],z,(585,420),(540+h[0],800+h[1]),t,i,0,1.6*math.sin(t*1.5),luz=(.98,.94,.92))
@plano
def podia(tl,t,q,u,i): # não podia?
    corredor(tl,1.36+.04*u,470,960,t,(.70,.76,1.0),1.5,1.);nossa(tl,'desconfiada',BM[i],1.22+.05*u,500,915,t,-1.2+2.0*u,(1.,.97,.96),.62,(255,206,130))
# ---------- na Nigéria ----------
MAE_,DEDO_,FILHA=(451,946),(494,1018),(597,1072);LAMP=(741,892)
def varanda(tl,t,z,cx,cy,luz=(1,1,1)): # a varanda: o lampião treme, as estrelas piscam, as duas respiram
    P=lugar(tl,'nig',z,cx,cy,luz);tr=1+.16*math.sin(t*9.3)+.09*math.sin(t*15.1);clareia(tl,*P(*LAMP),150*z,(255,190,90),.30*tr);clareia(tl,*P(600,1010),330*z,(255,186,104),.10*tr)
    X0,Y0=P(*MAE_);X1,Y1=P(*FILHA);g=lambda x,y,r:np.exp(-(((_gx[::8,::8]-x)**2+(_gy[::8,::8]-y)**2)/(r*r)));a=g(X0,Y0,120*z)*2.6*z*math.sin(t*1.9);b=g(X1,Y1,85*z)*2.4*z*math.sin(t*2.2+1.1);e=cv2.resize((a+b).astype('float32'),(LARG,ALT),interpolation=cv2.INTER_LINEAR);f=cv2.resize((a*.5-b*.6).astype('float32'),(LARG,ALT),interpolation=cv2.INTER_LINEAR);tl[:]=cv2.remap(tl,_gx+f,_gy+e,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return P
EST=[(66,166),(298,258),(690,230),(905,300),(560,420),(1020,140),(160,90),(780,90),(420,60),(860,420)]
@plano
def nigeria(tl,t,q,u,i): # na Nigéria, as mães ensinam
    z=1.0+.17*sai(u*1.1);P=varanda(tl,t,z,540,lerp(960,1010,u),(1.06,1.03,1.02));brilhos(tl,[(*P(x,y),13*z,(210,226,255),.5*max(0,math.sin(t*(2.1+.3*(j%4))+j*1.7))) for j,(x,y) in enumerate(EST)]);solta(tl,NIG,t,C['nigeria']+.10,540,352,1.0,-2,.45,4)
    e=t-W(6,2)+.10;k=sai(e/.95) if e>0 else 0;xn,yn=lerp(1230,884,k),lerp(900,1052,k);V=[(1230,820),(1090,930),(960,1010),(800,1040),P(FILHA[0]+66,FILHA[1]-4)]
    if e>0:fio(tl,V,t,0,ss(0,.8,e),18,.75);no_ar(tl,'Ada…',[(xn-150,yn+20),(xn,yn),(xn+150,yn+14)],.5,lerp(200,340,k)/NM['Ada…'].shape[1],min(1,e/.15),onda=5,t=t)
@plano
def primeiro(tl,t,q,u,i): # primeiro vê quem chamou: o dedo nos lábios
    z=2.20+.16*u;P=varanda(tl,t,z,566,lerp(968,978,u),(1.10,1.05,1.0));V=[(1130,1120),(1000,1060),(905,1090),P(FILHA[0]+70,FILHA[1]-6)];a=1-ss(1.05,1.5,q);fio(tl,V,t,0,1,20,.8*a);no_ar(tl,'Ada…',[(470,700),(650,664),(830,690)],.5+.02*math.sin(t*2),430/NM['Ada…'].shape[1],a,onda=7,t=t)
@plano
def depois(tl,t,q,u,i): # depois responde
    z=3.05+.14*u;P=varanda(tl,t,z,586,lerp(1052,1060,u),(1.14,1.07,1.0));poeira(tl,t,9,14,(40,380,1040,1500),(0,-40),(3,7),ORO,.5)
@plano
def calma(tl,t,q,u,i): # mas calma
    ter(tl,1.15,756,1230,(.86,.80,.80),2,t);clareia(tl,540,820,620,(255,214,140),.26);ogo(tl,'psiu',BO[i],1.34+.06*u,(585,520),(540,900),t,i,0,2.0*math.sin(t*2.0),luz=(1.,.97,.94))
@plano
def sono(tl,t,q,u,i): # pode ser o sono chegando: os olhos dela pesam
    d=C['desperta']-C['sono'];a=.20;b=.58*d;f=0 if q<a else 2 if q<b else 3;s=ss(.2,d,q);P=corredor(tl,1.50,360,930,t,(.50,.56,.92),2.4,.55);escuta(tl,f,2.10+.10*u,470,1040+34*s,t,3.4*s+1.0*math.sin(t*1.3),(.82,.84,1.0),.45,(150,180,255),6*s);palpebra(tl,ss(d-.50,d-.02,q)*1.0 if q>d-.5 else .20*max(0,math.sin(math.pi*min(1,max(0,(q-.30)/.5)))))
def doura(tl,f):l=tl.mean(2,keepdims=True);tl*=1-f;tl+=l*f*np.array((1.44,1.0,.55),'float32')
_pv=np.load(SC+'virada-story/fig-pretovelho.npy');PVL=_pv.astype('float32')
@plano
def desperta(tl,t,q,u,i): # ou a mediunidade acordando: os olhos abrem e o corredor é luz
    z=1.06+.16*sai(u);P=corredor(tl,z,560,lerp(1000,980,u),t,(1.16,1.06,.92),0,1.7);doura(tl,.80);x,y=P(556,1398);feixes_(tl,t,*P(560,900),18,.40,(255,226,150),60,1700);clareia(tl,*P(560,1000),620,(255,222,150),.42);s=.475*z*(1+.012*math.sin(t*1.5));pes(tl,x,y-20,430*s*2,64,.45);f=folha(PVL,x,y,s,0,1,(770,1800),(1.04,1.02,1.0));p=ss(.05,.85,q);f=fantasma(f,t,((255,214,140),(255,246,216)),p,(x+10,y-1500*s)) if p<1 else f;f=f*min(1,.25+q/.30) if q<.30 else f;halo(tl,f,(255,232,170),1.0,70);poe(tl,np.clip(f,0,255));clareia(tl,x-30*s+.0,y-370*s,60,(255,200,110),.20*(1+.3*math.sin(t*11)))
    poeira(tl,t,11,30,(40,380,1040,1700),(0,-70),(3,8),ORO,.9);palpebra(tl,1-ss(.0,.42,q))
# ---------- a vela ----------
_ve=np.load(SC+'olhavela/vela.npz');_g=np.linspace(1,0,1240,dtype='float32')[:,None,None]**.8;VELA_=np.clip(_ve['corpo'].astype('float32')*np.concatenate([_g*np.array((1.04,.97,.84),'float32')+(1-_g)*np.array((.74,.56,.44),'float32'),np.ones((1240,1,1),'float32')],2),0,255)
@plano
def prece(tl,t,q,u,i): # faz a sua prece
    corredor(tl,1.30,620,980,t,(.78,.74,.86),2.2,.8);clareia(tl,820,1010,620,(255,190,100),.34);x=nova('cheira',1.16+.05*u,(540,780),(478,920),t,-1,-1.0+1.0*math.sin(t*1.5),{},None,(1.06,.98,.88));halo(tl,x,(255,206,130),.7,48);poe(tl,x);k=.40;vx,vy,ey=934,2010,1.62;cola(tl,VELA_,vx,vy,k,0,1,1,ey,ancora=(260,1196));chama(tl,vx+1,vy+(100-1196)*k*ey+6,170*(1+.05*math.sin(t*8.3)+.03*math.sin(t*21)),44,7*math.sin(t*2.1),t)
@plano
def terreiro(tl,t,q,u,i): # e conta no terreiro
    ter(tl,1.02+.03*u,756,1230,(1.,.96,.94),1,t);clareia(tl,540,900,700,(255,214,140),.22);ogo(tl,'terno',0,1.02+.03*u,(585,520),(782,800),t,i,0,1.5*math.sin(t*2.2)+2*math.sin(t*6)*.3,luz=(1.,.97,.94));nossa(tl,'animada',int(t*6.5)%2,.94+.03*u,290,960,t,1.2*math.sin(t*2.2),(1.,.98,.95),.5)
# ---------- o telefone ----------
def _bez(P,n=14):t=np.linspace(0,1,n)[:,None];a,b,c,d=[np.array(p,'float64') for p in P];return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
def _gancho(d,cx,cy,r,cor,giro): # o fone do telefone, girado
    p=np.array((6.62,10.79));L=[p]
    for k,v in(('c',(1.44,2.83,3.76,5.14,6.59,6.59)),('l',(2.2,-2.2)),('c',(.27,-.27,.67,-.36,1.02,-.24)),('c',(1.12,.37,2.33,.57,3.57,.57)),('c',(.55,0,1,.45,1,1)),('l',(0,3.49)),('c',(0,.55,-.45,1,-1,1)),('c',(-9.39,0,-17,-7.61,-17,-17)),('c',(0,-.55,.45,-1,1,-1)),('l',(3.5,0)),('c',(.55,0,1,.45,1,1)),('c',(0,1.25,.2,2.45,.57,3.57)),('c',(.11,.35,.03,.74,-.25,1.02)),('l',(-2.2,2.2))):
        if k=='l':p=p+v;L.append(p)
        else:q=_bez([p,p+v[:2],p+v[2:4],p+v[4:]]);L+=list(q[1:]);p=q[-1]
    Q=(np.array(L)-12)/9*r;g=math.radians(giro);c,n=math.cos(g),math.sin(g);d.polygon([(cx+x*c-y*n,cy+x*n+y*c) for x,y in Q],fill=cor)
def _fone(n): # o aparelho com a chamada: n = quantos pontinhos
    z=2;w,h=760,1420;im=Image.new('RGBA',((w+40)*z,(h+40)*z),(0,0,0,0));d=ImageDraw.Draw(im);R=lambda x0,y0,x1,y1,r,c:d.rounded_rectangle([x0*z,y0*z,x1*z,y1*z],r*z,fill=c);R(20,20,w+20,h+20,104,(18,12,14,255));R(32,32,w+8,h+8,94,(70,72,86,255));R(44,44,w-4,h-4,84,(18,12,14,255))
    sw,sh=w-72,h-72;g=np.linspace(0,1,sh*z)[:,None,None];c=(np.array((26,92,84))*(1-g)+np.array((16,26,62))*g).repeat(sw*z,1);yy,xx_=np.mgrid[0:sh*z,0:sw*z];c+=np.exp(-(((xx_-sw*z/2)/(300*z))**2+((yy-400*z)/(300*z))**2))[...,None]*np.array((60,70,30));tela=Image.fromarray(np.clip(c,0,255).astype('uint8')).convert('RGBA');m=Image.new('L',tela.size,0);ImageDraw.Draw(m).rounded_rectangle([0,0,sw*z-1,sh*z-1],70*z,fill=255);im.paste(tela,(56*z,56*z),m)
    cx=(w+40)/2;R(cx-110,80,cx+110,112,16,(10,8,12,255));B=lambda x,y,r,c:d.ellipse([(x-r)*z,(y-r)*z,(x+r)*z,(y+r)*z],fill=c);B(cx,420,190,(255,203,74,255));B(cx,420,176,(24,14,10,255))
    ic=Image.open('/home/user/meuconga/www/icone_192.png').convert('RGB').crop((8,8,184,184)).resize((336*z,336*z),Image.LANCZOS);m=Image.new('L',(336*z*2,)*2,0);ImageDraw.Draw(m).ellipse([0,0,336*z*2-1,336*z*2-1],fill=255);im.paste(ic,(int((cx-168)*z),252*z),m.resize(ic.size,Image.LANCZOS))
    d.text((cx*z,712*z),'MEU CONGÁ',font=FT('Bangers',150*z),fill=(255,250,240,255),anchor='mm');t_='chamando';L=FT('Kalam-Bold',78*z).getlength(t_+'...');d.text((cx*z-L/2,826*z),t_+'.'*n,font=FT('Kalam-Bold',78*z),fill=(255,222,140,255),anchor='lm')
    for x,y,r,c,g in((212,1100,92,(206,46,42,255),135),(588,1100,112,(38,170,92,255),0)):B(x,y,r+9,(18,12,14,255));B(x,y,r,c);_gancho(d,x*z,(y+(r*.20 if g else 0))*z,r*.54*z,(255,250,240,255),g)
    im=im.resize((w+40,h+40),Image.LANCZOS);a=np.array(im).astype('float32');a[...,:3]*=a[...,3:]/255;return a
FONE=[_fone(n) for n in(1,2,3)];VERDE_=(588-400,1100-730) # o botão verde, a partir do meio do aparelho
def fone(tl,t,x,y,s,g,luz=1.):
    im=FONE[int(t*3)%3];cola(tl,im if luz==1. else im*np.array((luz,luz,luz,1),'float32'),x,y,s,g);a=math.radians(g);return x+s*(VERDE_[0]*math.cos(a)-VERDE_[1]*math.sin(a)),y+s*(VERDE_[0]*math.sin(a)+VERDE_[1]*math.cos(a))
def _toca(q):return 1. if (q%.95)<.58 else 0. # toca, para, toca
def _fundo_fone(tl,t):chao(tl,'azul',t,4*t,1.06);clareia(tl,540,820,640,(140,230,190),.22)
@plano
def chamado(tl,t,q,u,i): # esse chamado você pode atender
    _fundo_fone(tl,t);v=_toca(q);k=pula(q+.05,.14,.14);x,y=540+6*v*math.sin(t*88),826+4*v*math.sin(t*71);g=-3+2.0*v*math.sin(t*76);s=.88*k*(1+.03*u);bx,by=fone(tl,t,x,y,s,g)
    for j in range(3):e=(q*1.05+j/3)%1;aneis(tl,e*.42,bx,by,(150,255,190),70,520,.42)
    dedo(tl,t,APERTA,bx,by+30)
@plano
def segue(tl,t,q,u,i): # segue o Meu Congá! atendeu: vira SEGUINDO
    e=t-APERTA;_fundo_fone(tl,t);h=tranco(t,APERTA,8) if e>=0 else (0,0);k=ss(.06,.34,e);s=.88*1.03;bx,by=fone(tl,t,540+h[0],826+h[1]+70*k,s*(1-.06*k),-3,1-.42*k)
    if e>=0:clareia(tl,bx,by,420,(150,255,190),.9*math.exp(-e/.16));c=e-.10;c>.02 and cartao(tl,t,APERTA+.10,540,786,1.08*pula(c,.13,.20))
    dedo(tl,t,APERTA,bx+620*ss(.16,.50,e),by+30+120*ss(.16,.50,e))
# ---------- o fim ----------
@plano
def voce(tl,t,q,u,i): # e você?
    ter(tl,1.15,756,1230,(.70,.64,.70),2,t);clareia(tl,540,820,620,(255,214,140),.26);ogo(tl,'terno',BO[i],1.22+.07*u,(585,520),(520,1030),t,i,0,1.8*math.sin(t*2.0),luz=(1.,.97,.94));solta(tl,RESP,t,C['voce']+.04,540,366,1.0,-2,.40,4)
VOLTA=D-.86 # quando o nome volta pelo ar
@plano
def fim(tl,t,q,u,i): # respondeu? o nome volta, e emenda com o começo
    v=ss(D-.30,D-.01,t);a=ss(D-.30,D-.17,t);b=sai((t-D+.17)/.15);cena0(tl,t,q*(1-v),i,0.,None,VOLTA);a<1 and cola(tl,RESP,540,366-640*a,1+.010*math.sin(t*3),-2+.5*math.sin(t*2.1));b>0 and cola(tl,TIT,540,366-640*(1-b),1,-2)
EMPURRA={'mae','nao','quem','respondeu','podia','nigeria','primeiro','depois','calma','sono','prece','terreiro','chamado','voce'}
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j,(a,_) in enumerate(PL) if a<=t+1e-6) if t<D else len(PL)-1;a,f=PL[k];b=CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl);q=t-a
    if q<.15 and TN.NOMES[k] in EMPURRA:z=1+.050*(1-q/.15)**2;tl=cv2.warpAffine(tl,np.float32([[z,0,540*(1-z)],[0,z,900*(1-z)]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z:carimba(tl,im,t,x,540,y,0,.16 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(n,round(c,2)) for n,c in zip(TN.NOMES,CORT)])
