# ---------- as 29 cenas do Preto-Velho ----------
import gente_m as GM
from PIL import ImageDraw,ImageFont
from pecas_dificil import grito
from figura import Figura,brilho_volta
X['mao']=GM.MAO;_V=np.load(o+'/vpv.npz');PV={k:_V[k] for k in _V.files};LEPOS=PV['lepos'];_j=np.load(SC+'trancarua/cache/janela.npz');X['lua']=_j['lua'].astype('float32')
exec('\n'.join(l for l in open(o+'/abertura.py',encoding='utf8').read().split('\n') if l.startswith(('PA=','P1=','P2='))))
AG=[Figura(o+f'/medium-agacha{k}.png',q) for k,q in((1,P1),(2,P2),(3,P3))];MED=Figura(o+'/medium-original.png',PA)
_co=np.load(SC+'trancarua/cache/corrente.npz');GTE={}
for _n in range(4):
    for _p in range(2):
        for _b in range(2):
            _a=cv2.resize(_co[f'{_n}{_p}{_b}'].astype('float32'),None,fx=.66,fy=.66,interpolation=cv2.INTER_AREA)
            if float((_a[::3,::3,:3].max(2)-_a[::3,::3,3]).max())>30:_a[...,:3]*=_a[...,3:]/255
            GTE[f'{_n}{_p}{_b}']=_a.round().clip(0,255).astype('uint8')
FUM=((176,186,202),(238,242,248),(40,46,60));FOU=((236,206,150),(255,246,214),(96,62,28));PRETO=np.array((20,16,22),'float32')
PL=[]
def plano(f):assert f.__name__.rstrip('_')==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
# ---------- o terreiro, a aba do chapéu e as pálpebras ----------
TER=PV['ter'].astype('float32');TERB=[cv2.GaussianBlur(cv2.resize(PV['ter'],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),(0,0),_s).astype('float32') for _s in(2.4,6.5)]
def ter(tl,z,cx,cy,luz=1.,b=0,t=0.): # z = pontos da tela por ponto do desenho (0,72 enche a tela); (cx,cy) = ponto do desenho no meio da tela; b = desfoque
    im,k=(TER,1.) if b==0 else (TERB[b-1],.5);m=z/k;hw,hh=540/z,960/z;cx=min(max(cx,hw+2),1512-hw-2) if hw*2<1508 else 756;cy=min(max(cy,hh+2),2688-hh-2) if hh*2<2684 else 1344
    tl[:]=cv2.warpAffine(im,np.float32([[m,0,540-z*cx],[0,m,960-z*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR if m>.7 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101);tl*=np.array(luz,'float32')
    x,y=540+z*(756-cx),960+z*(1330-cy);clareia(tl,x,y,560*z/.72,(255,196,110),.13+.03*math.sin(t*9.1)+.02*math.sin(t*15.7));return lambda a,b_:(540+z*(a-cx),960+z*(b_-cy))
def aba(tl,t,dy=0):cola(tl,PV['aba'],540+5*math.sin(t*1.1),215-34+dy+5*math.sin(t*1.7),1.0,.5*math.sin(t*1.3)) # quem usa o chapéu vê a aba
_px=np.arange(LARG//4,dtype='float32')*4+2;_py=(np.arange(ALT//4,dtype='float32')*4+2)[:,None]
def palpebra(tl,v): # v = 0 olho aberto, 1 fechado
    if v<=.01:return
    h=1500*(1-v)*np.sqrt(np.clip(1-((_px-540)/900)**2,0,1));f=np.clip((np.abs(_py-960)-h[None])/70+.5,0,1);f=cv2.resize(cv2.GaussianBlur(f.astype('float32'),(0,0),3),(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None];tl*=1-f;tl+=f*np.array((22,12,9),'float32')
def pessoa(tl,n,x,y,h,t,luz=1.,palma=0,boca_=0,giro=0,ex=1): # alguém da corrente, de pé; (x,y) = pés
    a=GTE[f'{n}{palma}{int(bool(boca_))}'];s=h/a.shape[0]*(1+.003*math.sin(t*2+n));a=a.astype('float32')
    if luz!=1:a=np.clip(a*np.append(np.array((luz,)*3 if isinstance(luz,(int,float)) else luz,'float32'),1),0,255)
    cola(tl,a,x,y,s,giro+.5*math.sin(t*1.3+n),1,ex=ex,ancora=(a.shape[1]/2,a.shape[0]-6))
def junto(t,k,bpm=2.35):return int((t*bpm+k*.13)%1>.55) # palmas no compasso
AM,CR,VM,VD=(255,214,66),(255,250,240),(206,46,42),(34,120,70)
TIT=placa('VOCÊ É UM\nPRETO-VELHO',142,AM);SR_=placa('SENHOR',150,CR);PERG=placa('QUE CONSELHO DELE\nVOCÊ GUARDOU?',116,AM);MANDA=placa('MANDA PRA QUEM AMA UM PRETO-VELHO',68,VM,CR);BEN=grito('A BENÇA, VÔ!',210);ADO=[grito('ADOREI',250),grito('AS ALMAS!',250)]
PETB=[]
for _k in range(5):_a=X[f'pet{_k}'].copy();_l=_a[...,:3].max(2,keepdims=True);_a[...,:3]=np.clip(_l*np.array((1.16,1.12,1.02),'float32')+18*_a[...,3:]/255,0,_a[...,3:]);PETB.append(_a);X[f'petb{_k}']=_a
PB=tuple(f'petb{_k}' for _k in range(5))
def pisca(t,*L):return 2 if any(0<=t-a<.13 for a in L) else 0 # fecha os olhos por um instante
OLHO=(563,652) # os olhos dele no desenho
def cena0(tl,t,i,zoom=0.,placa_=TIT,yp=376,al=1.,am=1.): # ele, de frente, olhando para você; zoom = 0 a 1 leva a câmera para dentro dos olhos
    z=1.20*(3.1/1.20)**zoom+.03*math.sin(t*.8)*(1-zoom)*am;ter(tl,.80+.9*zoom,756,1180+90*zoom,(.86,.82,.80),1,t);clareia(tl,540,900,640,(255,214,140),.20);feixes_(tl,t,540,820,14,.20*(1-zoom),(255,206,120))
    ox,oy=563,lerp(700,OLHO[1],zoom);px,py=540,lerp(1100,960,zoom);x=velho('calmo',pisca(t,C['fim']+.55,C['fim']+3.1,C['fim']+4.9),z,(px+(563-ox)*z,py+(700-oy)*z),t,0,2.0*math.sin(t*1.4)*(1-zoom)*am);halo(tl,x,(255,226,160),.75*(1-zoom),60);poe(tl,x);poeira(tl,t,5,26,(60,420,1020,1700),(0,-60),(3,8),ORO,.8*(1-zoom))
    if al>0 and zoom<.6:cola(tl,placa_,540,yp-1100*zoom,1+.012*math.sin(t*3),-2+.6*math.sin(t*2.1),al)
def feixes_(tl,t,cx,cy,n,f,cor,r0=60,r1=1500,seed=0): # raios de luz
    if f<=0:return
    B=np.zeros((ALT//4,LARG//4),'uint8')
    for j in range(n):a=2*math.pi*j/n+.16*t+seed;d=.055+.03*math.sin(j*2.3+t*1.7);P=np.array([(cx+math.cos(a+e_)*r_,cy+math.sin(a+e_)*r_) for e_,r_ in((-d*.4,r0),(d*.4,r0),(d,r1),(-d,r1))]);cv2.fillPoly(B,[np.round(P/4*16).astype('int32')],int(150+100*math.sin(j*1.9+t*2.3)),cv2.LINE_AA,4)
    q=cv2.resize(cv2.GaussianBlur(B,(0,0),4),(LARG,ALT)).astype('float32')[...,None]/255*f;tl+=q*np.array(cor,'float32')
@plano
def abre(tl,t,q,u,i): # você é um Preto-Velho: a câmera entra nos olhos dele
    a=.92;cena0(tl,t,i,ss(a,C['olhos']+.10,t)**1.7)
def roda(tl,t,i,z=1.,strike=None,boca_=0,curva_=0.): # o povo de branco na frente de quem está sentado
    f=ter(tl,.78*z,756,1250,(.92,.88,.86),1,t)
    for n,x,y,h,g in((1,300,1700,1240,1.2),(3,790,1700,1260,-1.2),(0,110,1900,1400,2.0),(2,965,1900,1440,-2.0)):x=540+(x-540)*z;y=960+(y-960)*z;pes(tl,x,y-10,210*z,30*z,.45);pessoa(tl,n,x,y+14*curva_,h*z*(1-.012*curva_),t,1. if n in(0,2) else .90,0,boca_,g*(1+1.6*curva_))
@plano
def olhos(tl,t,q,u,i): # as pálpebras fecham e abrem: agora quem olha é você
    a=.17
    if q<a:cena0(tl,t,i,1.);palpebra(tl,ss(0,a-.03,q)**.8)
    else:roda(tl,t,i,1.05-.03*u);aba(tl,t,-40+40*ss(a,a+.3,q));v=1-ss(a+.05,C['benca']-C['olhos']-.02,q);palpebra(tl,v)
@plano
def benca(tl,t,q,u,i): # e aqui ninguém te chama de senhor
    c=.5+.5*math.sin(t*2.2);roda(tl,t,i,1.02+.04*u,curva_=.4*c);aba(tl,t);a=W(1,6)-.30;b=W(1,6)+.10
    if t>a-.02:
        e=t-b;y=360+(1500*max(0,e-.30)**2 if e>.30 else 0);g=-3+(26*max(0,e-.30) if e>.30 else 0);solta(tl,SR_,t,a,540,y,1.05,g,.5,4)
        if e>-.02:w=min(1,max(0,e+.02)/.13);dy=y-360;L=[(250,410+dy),(250+590*w,410-92*w+dy)];cv2.line(tl,tuple(int(v) for v in L[0]),tuple(int(v) for v in L[1]),(20,10,10),40,cv2.LINE_AA);cv2.line(tl,tuple(int(v) for v in L[0]),tuple(int(v) for v in L[1]),(214,40,38),26,cv2.LINE_AA)
@plano
def vo_(tl,t,q,u,i): # a bença, vô!
    a=W(2)-.02;k=pulso(t,a,a+.16,E(2)-.05,E(2)+.35);ter(tl,1.02,756,1180,(.94,.90,.86),1,t);clareia(tl,540,900,700,(255,220,150),.12+.12*k)
    for n,x,y,h,g in((3,520,2070,1500,0),(1,150,2640,2230,.7),(0,890,2690,2240,-.7)):pessoa(tl,n,x,y+46*k,h*(1+.02*u),t,.86 if n==3 else 1.,0,BP[i],g*(1+2.2*k))
    aba(tl,t);e=t-a;e>-.02 and solta(tl,BEN,t,a,540,338,.90,-4,.8,8)
@plano
def segue(tl,t,q,u,i): # segue o Meu Congá, que hoje a história é sua
    h=tranco(t,APERTA,8);ter(tl,.86,756,1240,(1.0,.96,.92),1,t);clareia(tl,540,760,760,(255,214,130),.16);poeira(tl,t,9,50,(20,200,1060,1880),(-26,-40),(3,9),(255,226,150),.9);ogo(tl,'desafia',BO[i],1.10+.04*u,(585,520),(430+h[0],1260+h[1]),t,i,0,2*math.sin(t*3));cartao(tl,t,APERTA,k=pula(q+.05,.12,.14),h=h);dedo(tl,t,APERTA)
# ---------- a memória ----------
AFR=PV['africa'].astype('float32');FX,FY,FZ=540,1475,.80 # onde a família pisa e o tamanho dela
def africa(tl,z,cy,luz=1.):m=.965*z;tl[:]=cv2.warpAffine(AFR,np.float32([[m,0,540-m*562],[0,m,960-m*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);tl*=np.array(luz,'float32')
def cinza(tl,s,cor=(1.,.95,.86)): # tira a cor do mundo
    if s<=0:return
    g=(tl@np.array((.30,.58,.12),'float32'))[...,None]*np.array(cor,'float32');tl*=1-s;tl+=g*s
def fam(k,z,x,y,dx=0):im=PV[f'fam{k}'].astype('float32');q=np.zeros((ALT,LARG,4),'float32');h,w=im.shape[:2];M=np.float32([[z,0,x-z*w/2+dx],[0,z,y-z*(h-70)]]);return cv2.warpAffine(im,M,(LARG,ALT),flags=cv2.INTER_AREA if z<.6 else cv2.INTER_LINEAR)
def desbota(f,s,luz=1.):g=(f[...,:3]@np.array((.30,.58,.12),'float32'))[...,None]*np.array((1.,.95,.86),'float32');f[...,:3]=(f[...,:3]*(1-s)+g*s)*luz;return f # tira a cor de uma figura
def familia_(tl,t,z=1.,x=FX,y=FY,luz=1.,quem=(0,1,2,3),s=0.):
    for k in quem:poe(tl,np.clip(desbota(fam(k,FZ*z,x,y+2.5*math.sin(t*1.6+k)),s,luz),0,255))
def vento_(tl,t,f,seed=3): # o vento que leva
    if f>0:poeira(tl,t,seed,90,(-60,300,1140,1700),(900,-60),(2,7),(226,196,150),.85*f,2)
@plano
def tudo(tl,t,q,u,i): # em vida, levaram tudo de você: a terra dele, a família dele, e a cor indo embora
    k=ss(W(4,2)-.05,C['terra'],t);z=1.02+.05*u;africa(tl,z,1000);clareia(tl,540,820,700,(255,196,110),.12*(1-k));familia_(tl,t,z,luz=1.04-.10*k);cinza(tl,.62*k);tl*=1-.16*k;vento_(tl,t,ss(W(4,2)-.1,W(4,3),t));tl*=VIN**(.5*k)
def rasga(p): # 1 onde a imagem ainda existe
    n=.5+.5*np.clip(.66*_GR[0][100:100+ALT//2,100:100+LARG//2]+.4*_GR[1][60:60+ALT//2,40:40+LARG//2],-1,1);r=np.hypot((np.arange(LARG//2)[None]*2-540)/900,(np.arange(ALT//2)[:,None]*2-1050)/1150);v=n*.55+(1-np.clip(r,0,1.3)/1.3)*.62;return cv2.resize(v.astype('float32'),(LARG,ALT),interpolation=cv2.INTER_LINEAR)-p*1.16
def vazio(tl,t,x=540,y=1000,f=.34):tl[:]=PRETO;clareia(tl,x,y,620,(150,128,120),f)
@plano
def terra(tl,t,q,u,i): # a terra: a paisagem some e fica só a família
    p=ss(-.02,.92,u);z=1.07+.03*u;africa(tl,z,1000);tl*=.84;cinza(tl,.62+.2*u);a=tl.copy();vazio(tl,t);d=rasga(p);m=np.clip(d/.03+.5,0,1)[...,None];b=np.clip(1-np.abs(d-.03)/.05,0,1)[...,None];tl*=1-m;tl+=a*m;tl*=1-.80*b;tl+=b*np.array((150,88,36),'float32')*.55;familia_(tl,t,z,luz=.86,s=.62);vento_(tl,t,1,5)
@plano
def familia(tl,t,q,u,i): # a família: um por um, e ele fica com a mão no ar
    vazio(tl,t,330,1000,.36);z=1.10+.05*u;a=W(4,9)-.24;dx=60*ss(.35,1,u)
    for k,at in((3,0.),(2,.17),(1,.36)):
        p=1-ss(a+at,a+at+.42,t);f=fam(k,FZ*z,FX,FY,0)
        f=desbota(f,.62,.88)
        if p>=1:poe(tl,np.clip(f,0,255))
        elif p>.02:x_=(860,650,470)[(3,2,1).index(k)];f=fantasma(f,t,FUM,.12+.8*p,(x_,900));f=cv2.warpAffine(f,np.float32([[1,0,170*(1-p)**1.5],[0,1,-60*(1-p)]]),(LARG,ALT));poe(tl,np.clip(f*min(1,p*1.5),0,255))
    f=desbota(fam(0,FZ*z,FX,FY,0),.50,.96);poe(tl,np.clip(f,0,255));vento_(tl,t,1,7);tl*=VIN**.8
@plano
def nome(tl,t,q,u,i): # até o nome: as letras saem do papel
    vazio(tl,t,540,820,.42);s=1.0+.05*u;g=-4+1.2*math.sin(t*2);cx,cy=540,850;cola(tl,PV['papel'],cx,cy,s,g);c,n=math.cos(math.radians(g))*s,math.sin(math.radians(g))*s;a=W(4,10)+.10
    for j in range(7):
        dx,dy=LEPOS[j];x,y=cx+dx*c-dy*n,cy+dx*n+dy*c;e=t-a-.095*j;im=PV[f'le{j}'].astype('float32');cola(tl,im,x,y,s,g,.10 if e>0 else 1)
        if e>0:v=min(1,e/.75);v<1 and cola(tl,im,x+640*v**1.6+40*math.sin(j),y-240*v-60*math.sin(v*5+j),s*(1-.45*v),g+(70 if j%2 else -60)*v,(1-v)**1.2)
    vento_(tl,t,.9,11);tl*=VIN**.7
@plano
def fe(tl,t,q,u,i): # só não levaram a sua fé: no escuro, uma luz no peito dele
    a=W(5,5)-.05;k=ss(W(5,2),a+.25,t);b=1+.10*math.sin((t-a)*2*math.pi*1.1)*ss(a+.3,a+.7,t);vazio(tl,t,540,1100,.10+.16*k);z=1.16+.07*u;l=tuple(lerp(x,y,k) for x,y in zip((.26,.24,.34),(.74,.62,.50)));x=velho('calmo',2,z,(540,900),t,0,-3+2*k,luz=l);halo(tl,x,(255,200,110),.62*k*b,52);poe(tl,x);clareia(tl,540,1310,210+50*k,(255,214,120),.60*k*b);clareia(tl,540,1310,600,(255,170,80),.26*k*b);poeira(tl,t,6,46,(200,360,880,1500),(0,-90),(3,8),ORO,.95*k);tl*=VIN**.9
@plano
def voltou(tl,t,q,u,i): # e você voltou
    a=W(6,2)-.06;p=ss(-.02,.42,q);chao(tl,'ouro',t,3*math.sin(t*.6),1.04,540,840,.96);feixes_(tl,t,540,860,16,.42,(255,236,170));clareia(tl,540,860,700,(255,236,180),.30);z=1.20*(1.05-.05*p)+.03*u;x=velho('calmo',0,z,(540,930),t,0,-2+3*ss(a-.1,a+.2,t));y=fantasma(x,t,FOU,p,(540,860));halo(tl,y,(255,240,190),.95,62);poe(tl,y);aneis(tl,q,540,900,(255,246,214),120,1700,.5);poeira(tl,t,8,40,(40,300,1040,1500),(0,-110),(3,9),ORO,1.);flash(tl,q,.22,.85)
@plano
def cobrar(tl,t,q,u,i): # não pra cobrar
    a=W(6,3);ter(tl,1.0,900,1150,(.56,.54,.62),2,t);g=5.5*math.sin((t-a)*7.2)*ss(a-.05,a+.1,t)*(1-ss(a+.75,a+1.0,t));x=velho('calmo',pisca(t,a-.12),1.42+.05*u,(540+1.6*g,900),t,0,g,luz=(.90,.88,.92));poe(tl,x);tl*=VIN**.6
@plano
def cuidar(tl,t,q,u,i): # pra cuidar: a mão que abençoa
    k=ss(0,.30,q);ter(tl,.86,756,1200,(1.02,.98,.92),1,t);clareia(tl,540,760,680,(255,220,150),.16+.10*k);z=1.02+.05*u;x=velho('bencao',0,z,(560,880),t,0,1.5*math.sin(t*1.8),.6*math.sin(t*3));halo(tl,x,(255,226,160),.80,58);poe(tl,x);mx,my=560+(215-566)*z*1.05,880+(660-440)*z*1.05;clareia(tl,mx,my,230,(255,232,160),.52*k*(1+.12*math.sin(t*7)));aneis(tl,q-.10,mx,my,(255,240,196),70,620,.55);poeira(tl,t,12,46,(20,520,1060,1700),(0,70),(3,8),ORO,.95)
# ---------- a gira ----------
@plano
def gira(tl,t,q,u,i): # hoje tem gira
    f=ter(tl,.74+.05*u,756,1290,(1.02,.98,.94),0,t)
    for n,x,y,h,g,ex in((1,322,1640,960,1,1),(3,762,1640,980,-1,1),(0,120,1840,1260,2,1),(2,962,1840,1290,-2,1)):pes(tl,x,y-8,h*.17,h*.024,.5);pessoa(tl,n,x+6*math.sin(t*4.6+n),y,h,t,.96,junto(t,n),junto(t+.2,n),g*(1+.8*math.sin(t*4.6+n)))
    poeira(tl,t,4,40,(60,300,1020,1500),(0,-60),(3,8),ORO,.9)
BATE=[C['atabaque']+.06+.24*k for k in range(12)]
def ogan_bate(tl,t,z,x,y,luz=1.): # o Ogã no atabaque: uma mão de cada vez; (x,y) = o couro
    k=sum(1 for b in BATE if b<=t);e=t-(BATE[k-1] if k else -9);A,c=(PV['ogA'],(430,1250)) if k%2 else (PV['ogB'],(430,1250));A=A.astype('float32')
    if luz!=1:A=np.clip(A*np.append(np.array((luz,)*3 if isinstance(luz,(int,float)) else luz,'float32'),1),0,255)
    cola(tl,A,x,y+10*math.exp(-e/.06),z,.8*math.sin(t*6),1,ancora=(742,860));return e
@plano
def atabaque(tl,t,q,u,i): # o atabaque chama
    e_=[t-b for b in BATE if t>=b];e=e_[-1] if e_ else 9;h=6*math.exp(-e/.05);ter(tl,1.06,700,1200,(.92,.86,.80),1,t);clareia(tl,640,1080,560,(255,206,120),.16+.18*math.exp(-e/.12));z=1.12+.05*u
    for b in BATE:
        if 0<=t-b<.5:aneis(tl,t-b,655,1310,(255,232,170),150,1900,.46)
    ogan_bate(tl,t,z,650,1130+h)
    poeira(tl,t,5,30,(80,300,1000,1500),(0,-70),(3,8),ORO,.8)
def agacha(tl,k,z,pos,t,tr=1.,luz=None,sobe=0): # o médium agachado, com a mão para trás; tr = quanto treme
    b=math.sin(t*88)*5.2*tr+math.sin(t*131+1)*2.6*tr;r=math.sin(t*5.2);m=dict(topo=(b*1.1,-2*r+3*math.sin(t*97)*tr-sobe),testa=(b*.8,-2*r-sobe),queixo=(b*.5,-1.5*r-sobe),gola=(0,-3*r-sobe),ombE=(b*.5-2*r,-5*r+b*.7-sobe),ombD=(b*.5+2*r,-5*r-b*.7-sobe),cotE=(-5*tr+b*.9,-3*r-.6*sobe),cotD=(5*tr+b*.9,-3*r-.6*sobe),peito=(0,-4*r-.8*sobe),joeE=(-4*tr+b*.35,0),joeD=(4*tr+b*.35,0));x=AG[k].desenha(z,(378,1222),pos,m)
    if luz is not None:x[...,:3]*=np.array(luz,'float32')
    return np.clip(x,0,255)
HU=[grito(c,190,(255,232,150),(150,84,30)) for c in 'HUUM']
@plano
def chega(tl,t,q,u,i): # e você chega devagar, curvado: a luz dele encosta, o médium agacha, põe a mão para trás e geme
    d=ss(DESCE-.12,DESCE+.16,t);g=ss(GEME-.10,GEME+.9,t);fim_=ss(PUF-.30,PUF,t);k=0 if t<DESCE+.16 else(1 if t<GEME else 2);z=.80+.06*u;sx=5*math.sin(t*71)*g;ter(tl,z,756,1420,tuple(lerp(a,b,g) for a,b in zip((.80,.76,.78),(.62,.56,.52))),0,t);clareia(tl,540,1000,640,(255,206,120),.14+.42*g);feixes_(tl,t,540,980,16,.12+.55*g,(255,226,150))
    for n,x,y,h,ex in((1,120,1610,980,1),(3,960,1610,1000,1)):pessoa(tl,n,x,y,h,t,.60,junto(t,n),0)
    pp=(540+sx,1700)
    def luz_dele(x,y,z_,al,p,cab=0): # o Preto-Velho feito de luz
        if al<=.02:return
        v=velho('calmo',0,z_,(x,y),t,0,cab,luz=(1.30,1.20,1.00));v*=np.clip((y+640-_gy)/420,0,1)[...,None];v=fantasma(v,t,FOU,p,(x,y));halo(tl,v,(255,222,150),1.0*al,62);poe(tl,v*al)
    if t<DESCE+.02: # ele em pé, de olhos baixos; a luz vem vindo por trás, devagar
        pes(tl,540,pp[1],220,34,.5);v=ss(0,DESCE-C['chega'],q);luz_dele(540+lerp(-300,0,v),lerp(660,600,v),lerp(.66,1.0,v),lerp(.45,.80,v),lerp(.55,.80,v),lerp(-6,2,v));m=MED.desenha(1.12,(378,1262),(540,pp[1]),dict(topo=(2*math.sin(t*2),2),testa=(2*math.sin(t*2),1)));poe(tl,np.clip(m,0,255))
    else:
        v=ss(DESCE+.10,GEME+.70,t);luz_dele(540,lerp(600,930,v**1.3),lerp(1.0,.80,v),.85*(1-ss(.72,1,v)),lerp(.80,.45,v),2+4*v);x=agacha(tl,k,1.24,(pp[0],pp[1]-30),t,.25+1.1*g,tuple(lerp(a,b,g) for a,b in zip((1.,.97,.92),(1.16,1.04,.80))),4*g);pes(tl,540,pp[1]-24,360,50,.5);b_=brilho_volta(x,56)[...,None];tl[:]=255-(255-np.clip(tl,0,255))*np.exp(-1.25*(b_*(.35+1.0*g)).astype('float32')*np.array((255,206,120),'float32')/255);poe(tl,x)
    if t>GEME-.02:
        e=t-GEME
        for j,c in enumerate(HU):
            ee=e-.24*j
            if 0<ee<1.6:v=ee/1.6;cola(tl,c,(150,300,790,935)[j]+18*math.sin(ee*5+j),(760,560,560,760)[j]-190*v,.95*pula(ee,.12,.2),(-10,-5,6,11)[j]+5*math.sin(ee*4),1-v**3)
    poeira(tl,t,6,50,(120,300,960,1700),(0,-140),(3,9),ORO,.5+.5*g)
    if fim_>0:tl+=(np.array([255,246,220],'float32')-tl)*fim_*.92
def no_toco(tl,t,i,z,pos,b=0,luz=(1.02,.98,.94),cab=0):zz=z;pes(tl,pos[0],pos[1]+740*zz,330*zz,50*zz,.55);x=velho('senta',b,zz,pos,t,0,cab,luz=luz);return x
@plano
def toco(tl,t,q,u,i): # senta no toco
    ter(tl,.80+.04*u,756,1430,(1.,.96,.92),0,t)
    for n,x,y,h in((1,105,1560,940),(3,975,1560,960)):pessoa(tl,n,x,y,h,t,.80,junto(t,n),0)
    e=t-PUF;d=-46*(1-pula(e+.04,.16,.22));x=no_toco(tl,t,i,.86,(540,1010+d));halo(tl,x,(255,226,160),.35+.6*math.exp(-e/.4),56);poe(tl,x);r=np.random.default_rng(3);B=[]
    for j in range(24):a=math.pi*(j/23);v=sai(min(1,e/.7));s=(76+40*r.random())*(1-min(1,e/.8));s>4 and B.append((540+math.cos(a)*(150+330*v),1660-60*math.sin(a)*v-70*r.random(),s))
    B and fofo(tl,B,.80,(236,214,170),(16,14,10),t);poeira(tl,t,6,44,(160,300,920,1600),(0,-90),(3,8),ORO,.9*(1-.5*u));flash(tl,e,.26,.92)
@plano
def cafe(tl,t,q,u,i): # pede um café
    k=sai(min(1,q/.22));z=1.20+.05*u;ter(tl,1.06,640,1240,(.96,.92,.88),1,t);g=.5+.5*math.sin(t*2.2);x=nova('caneca',z,(562,820),(540,900+60*(1-k)),t,0,1.2*math.sin(t*1.5),dict(can=(0,-10*g),maoE=(0,-9*g),maoD=(0,-9*g)));halo(tl,x,(255,226,160),.55,54);poe(tl,x);cx,cy=540+(575-562)*z,900+(935-820)*z
    aroma(tl,[(cx,cy),(cx+70,cy-110),(cx+190,cy-220),(cx+120,cy-380),(cx+250,cy-540),(cx+190,cy-720)],t,CAFE,58,min(1,.25+1.6*q),0,20,1.5,.80,0.)
# ---------- a consulta ----------
@plano
def moca_(tl,t,q,u,i): # e na sua frente, senta uma moça
    a=W(9,4)-.10;k=ss(a,a+.42,t);b=math.exp(-max(0,t-a-.42)/.10)*math.sin(max(0,t-a-.42)*22)*14 if t>a+.42 else 0;ter(tl,.98,756,lerp(1130,1230,k),(.80,.80,.90),1,t);clareia(tl,540,860,600,(214,222,255),.14);y=lerp(700,1080,k)+b;moca(tl,'aflita',0,1.02+.04*u,(540,y),t,i,1.5*math.sin(t*1.7),luz=(.95,.93,.98));aba(tl,t)
@plano
def aguento(tl,t,q,u,i): # vô, eu não aguento mais
    ter(tl,1.15,756,1230,(.62,.64,.80),2,t);clareia(tl,540,820,560,(200,212,255),.12);z=1.36+.16*u;px,py=540,960;moca(tl,'aflita',BM[i],z,(px,py),t,i,-2+3*u,luz=(.93,.92,1.0));lagrima(tl,t,z,px,py);aba(tl,t,-10);tl*=VIN**.5
LAG=((-62,-44,0.35),(58,-46,1.05)) # de onde sai cada lágrima (a partir do meio do rosto) e quando
def lagrima(tl,t,z,px,py):
    for dx,dy,at in LAG:
        e=t-C['aguento']-at
        if e<=0:continue
        v=min(1,e/1.1)**1.3;x=px+(dx*(1+.14*v))*z;y0=py+dy*z;y=y0+150*v*z;m=np.zeros((ALT,LARG),'uint8');n=14;P=[(x-dx*.14*v*z*(1-j/n)+2*math.sin(j*1.3),y0+(y-y0)*j/n) for j in range(n+1)];cv2.polylines(m,[np.round(np.array(P)*16).astype('int32')],False,150,int(5*z),cv2.LINE_AA,4);f=m.astype('float32')[...,None]/255;tl*=1-f*.6;tl+=f*.6*np.array((214,234,255),'float32')
        g=np.array([(x+math.sin(a)*9*z*(1 if math.cos(a)<0 else .8),y-math.cos(a)*13*z) for a in np.linspace(0,2*math.pi,22)]);m[:]=0;cv2.fillPoly(m,[np.round(g*16).astype('int32')],255,cv2.LINE_AA,4);k=cv2.dilate(m,np.ones((5,5),'uint8')).astype('float32')[...,None]/255*.75;tl*=1-k;tl+=k*np.array((40,56,86),'float32');f=m.astype('float32')[...,None]/255;tl*=1-f;tl+=f*np.array((206,232,255),'float32');cv2.circle(tl,(int(x-3*z),int(y+2*z)),int(3*z),(255,255,255),-1,cv2.LINE_AA)
@plano
def milagre(tl,t,q,u,i): # você não promete milagre
    a=W(11,1);g=3.6*math.sin((t-a)*5.6)*ss(a-.1,a+.1,t)*(1-ss(a+1.0,a+1.3,t));ter(tl,1.0,640,1180,(.84,.80,.80),1,t);clareia(tl,540,860,560,(255,214,150),.14);x=velho('calmo',pisca(t,C['milagre']+.10),1.30+.05*u,(540+1.4*g,930),t,0,g-1);halo(tl,x,(255,220,150),.45,54);poe(tl,x);tl*=VIN**.4
MAOS=PV['maos'].astype('float32')
@plano
def mao(tl,t,q,u,i): # segura a mão dela
    k=ss(.0,.35,q);ter(tl,1.3,756,1900,(.74,.70,.70),2,t);clareia(tl,540,900,640,(255,214,140),.16+.22*k);z=.965+.05*u;cola(tl,np.clip(MAOS*np.array((1.02,.98,.93,1),'float32'),0,255),540,960+30*(1-sai(min(1,q/.25))),z*(1.02),.5*math.sin(t*1.5));clareia(tl,545,860,330,(255,226,150),.30*k*(1+.12*math.sin(t*6)));poeira(tl,t,7,40,(160,420,920,1500),(0,-80),(3,8),ORO,.95*k)
@plano
def baixinho(tl,t,q,u,i): # e fala baixinho: tudo se cala
    k=ss(E(11)-.1,E(11)+.6,t);ter(tl,1.15,756,1180,tuple(.80-.42*k*c for c in(1.,1.04,1.0)),2,t);z=1.36+.30*ss(0,1,u);x=velho('calmo',0,z,(540,900+30*u),t,3*u,4*u+1.5*math.sin(t*1.2),luz=(1.0,.95,.90));halo(tl,x,(255,214,140),.40+.25*k,56);poe(tl,x);clareia(tl,540,900,520,(255,206,130),.10*k);poeira(tl,t,6,24,(120,300,960,1500),(0,-36),(3,7),ORO,.8*k);tl*=VIN**(.4+.8*k)
@plano
def fia(tl,t,q,u,i): # fia,
    ter(tl,1.15,756,1180,(.42,.40,.42),2,t);z=1.66+.02*u;x=velho('calmo',BV[i],z,(540,930),t,3,5,luz=(1.02,.97,.90));halo(tl,x,(255,214,140),.65,56);poe(tl,x);clareia(tl,540,900,520,(255,206,130),.10);tl*=VIN**.8
def ferro(tl,t,x0,x1,y,s,e,luz=1.): # a corrente esticada; e = segundos depois de partir: as duas metades caem penduradas, ainda inteiras
    p=118*s;n=int((x1-x0)/p)+2;n+=1-n%2;meio=n//2;EL=[PV['elo0'].astype('float32'),PV['elo1'].astype('float32')]
    if luz!=1:EL=[np.clip(im*np.append(np.array((luz,)*3 if isinstance(luz,(int,float)) else luz,'float32'),1),0,255) for im in EL]
    L=[]
    if e<=0:
        for j in range(n):x=x0+p*j;f=(x-x0)/(x1-x0);L.append((j%2,x,y+46*s*math.sin(math.pi*f)+3.2*math.sin(t*47+j)*min(1,max(0,1.2+e*2)),math.degrees(math.atan2(46*math.pi*math.cos(math.pi*f)*s,(x1-x0)))))
    else:
        for l,ax in((1,x0),(-1,x0+p*(n-1))): # cada metade gira presa na borda da tela; a ponta solta chicoteia
            x,y_=ax,y
            for k in range(meio):
                f=k/max(1,meio-1);g=max(0,e-.05*(1-f));q=min(1,(g/.62)**2);a=math.radians(8+(78*q)+(16*math.sin((g-.62)*9)*math.exp(-(g-.62)/.35)*f if g>.62 else -34*f*math.sin(math.pi*min(1,g/.20))));L.append((k%2,x,y_,l*math.degrees(a)));x+=l*p*math.cos(a);y_+=p*math.sin(a)
        r=np.random.default_rng(5)
        for k in range(3): # três elos se soltam no meio
            d=k-1;v=e*(1-.10*min(1,e));px=(x0+x1)/2+d*110+d*430*v+60*(r.random()-.5);py=y+30-(560-120*abs(d))*v+1750*v*v;py<2050 and L.append((0,px,py,(d or .6)*300*v))
    for par in(1,0): # os elos de lado passam por baixo
        for q,x,y_,g in L:
            if q==par:cola(tl,EL[q],x,y_,s*.80,g)
@plano
def corrente(tl,t,q,u,i): # corrente nenhuma é pra sempre: ela se parte
    e=t-QUEBRA;k=ss(0,.25,e);h=tranco(t,QUEBRA,16);ter(tl,.98,756,1200,tuple(lerp(a,b,k) for a,b in zip((.44,.42,.46),(1.0,.95,.86))),1,t);clareia(tl,540,1100,700,(255,216,130),.10+.34*k);feixes_(tl,t,540,1120,18,.50*k*(1-.45*ss(.6,1.6,e))+(.34*ss(W(12,1),QUEBRA,t)**2 if e<=0 else 0),(255,230,160));z=1.16+.03*u;x=velho('calmo',BV[i],z,(540+h[0],840+h[1]),t,0,2+1.5*math.sin(t*2),luz=tuple(lerp(a,b,k) for a,b in zip((.92,.88,.86),(1.06,1.0,.92))));halo(tl,x,(255,226,150),.45+.5*k,58);poe(tl,x)
    ferro(tl,t,-120+h[0],1200+h[0],1190+h[1],1.0,e,1. if e<0 else 1.1)
    if e<=0: # o elo do meio vai esquentando: a luz cresce até ele não aguentar
        f=ss(W(12,1),QUEBRA,t);f=f*f;ex_,ey_=540+h[0],1236+h[1];clareia(tl,ex_,ey_,70+110*f,(255,226,150),.85*f*(1+.12*math.sin(t*31)));clareia(tl,ex_,ey_,360,(255,170,80),.42*f)
        r=np.random.default_rng(int(t*30)//2)
        for _ in range(int(7*f)):w=r.random()*2*math.pi;d=60+190*r.random();cv2.circle(tl,(int(ex_+d*math.cos(w)),int(ey_+.7*d*math.sin(w))),int(2+4*r.random()),(255,240,190),-1,cv2.LINE_AA)
    if e>0:
        aneis(tl,e,540,1210,(255,244,206),90,1700,.5);[estrela(tl,540+math.cos(a)*(120+520*sai(min(1,e/.6))),1200+math.sin(a)*(90+380*sai(min(1,e/.6))),60*(1-min(1,e/.7)),40*j) for j,a in enumerate(np.linspace(0,6.0,9)) if e<.7];poeira(tl,t,13,70,(40,300,1040,1700),(0,-150),(3,9),ORO,min(1,e/.2));flash(tl,e,.16,.85)
@plano
def leve(tl,t,q,u,i): # ela levanta mais leve
    a=W(13,1)-.10;k=sai(min(1,max(0,t-a)/.75));ter(tl,lerp(.98,.90,k),756,lerp(1260,1150,k),tuple(lerp(x,y,k) for x,y in zip((.86,.84,.86),(1.06,1.02,.94))),1,t);clareia(tl,540,780,700,(255,226,160),.10+.24*k);feixes_(tl,t,540,760,14,.26*k,(255,232,170));y=lerp(1230,900,k)-10*math.sin(max(0,t-a-.6)*3);x=moca(tl,'impressionada',0,1.06+.03*u,(530,y),t,i,1.5*math.sin(t*2),luz=(1.04,1.,.95));poeira(tl,t,6,50,(60,300,1020,1700),(0,-150),(3,9),ORO,k);k>0 and chove(tl,t,PB,9,71,.62,-240,.9*k,60,150,livre=(530,y-120,250));aba(tl,t,-10)
@plano
def terreiro(tl,t,q,u,i): # e o terreiro te saúda:
    v=u;ter(tl,.84,lerp(690,820,v),1260,(1.0,.96,.92),1,t)
    for n,x,y,h,g in((3,300,1760,1330,1.),(1,800,1760,1330,-1.),(2,40,2010,1660,2.),(0,1060,2010,1620,-2.)):x+=lerp(90,-70,v)*(1.4 if n in(0,2) else 1.);pes(tl,x,min(1910,y-8),h*.16,h*.022,.45);pessoa(tl,n,x,y,h,t,.94 if n in(1,3) else 1.,junto(t,n),0,g)
    aba(tl,t);poeira(tl,t,4,36,(40,300,1040,1500),(0,-60),(3,8),ORO,.9)
@plano
def adorei(tl,t,q,u,i): # adorei as almas!
    a,b=W(14)-.04,W(14,2)-.06;h=tranco(t,b,10);ter(tl,.95,756,1240,(1.08,1.03,.95),1,t);clareia(tl,540,820,760,(255,224,150),.24);feixes_(tl,t,540,760,16,.34,(255,232,170));bo=BP[i] if t<E(14)+.05 else junto(t,3)
    for n,x,y,hh,g in((1,352,2060,1310,1),(3,738,2060,1320,-1)):pessoa(tl,n,x+h[0],y+h[1],hh,t,.96,junto(t,n),bo,g)
    for n,x,y,hh,g in((0,128,2330,1590,2),(2,958,2330,1600,-2)):pessoa(tl,n,x+h[0],y+h[1]+8*math.sin(t*5+n),hh,t,1.,junto(t,n),bo,g)
    chove(tl,t,PB,34,33,.70,430,1,60,140,livre=(540,850,590));poeira(tl,t,5,50,(20,260,1060,1700),(0,-70),(3,9),ORO,1.);t>a and solta(tl,ADO[0],t,a,540+h[0],310,.92,-4,.7,8);t>b and solta(tl,ADO[1],t,b,540+h[0],530,.92,3,.8,10);aba(tl,t,-60)
@plano
def fim(tl,t,q,u,i): # qual conselho de Preto-Velho você nunca esqueceu?
    v=ss(D-.34,D-.02,t);a=W(15,1)-.10;cena0(tl,t,i,0.,PERG,376,0,1-ss(D-1.2,D-.1,t))
    if v<1 and t>a:solta(tl,PERG,t,a,540,360,1.,-2+.6*math.sin(t*2.1),.5,4,1-v)
    if v>0:cola(tl,TIT,540,376,1.,-2,v)
    b=E(15)+.45
    if t>b:solta(tl,MANDA,t,b,540,1640,1.,1.4,.4,3,1-v)
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j,(a,_) in enumerate(PL) if a<=t+1e-6) if t<D else len(PL)-1;a,f=PL[k];b=CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z:carimba(tl,im,t,x,540,y,0,.16 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(n,round(c,2)) for n,c in zip(TN.NOMES,CORT)])
