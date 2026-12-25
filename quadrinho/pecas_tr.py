# peças do ponto do Tranca Rua: sala com a cortina fechada, corrente que bate palma, Ogã, médium, Exu com a cartola que desce, sombra e lua
import os,math,sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from comum import *
from comum import _pl
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA,_nuvem
import tempo_tr as TT
AQ=os.path.dirname(os.path.abspath(__file__));QU=os.environ.get('QUADRINHO',AQ+'/../quadrinho')
def guarda(n,f): # calcula uma vez e deixa pronto no disco
    p=f'{AQ}/cache/{n}.npy'
    if not os.path.exists(p):np.save(p+'.tmp.npy',f());os.replace(p+'.tmp.npy',p)
    return np.load(p)
class Boneco(Meio): # igual ao Meio, com as imagens já prontas
    def __init__(s,ims,orig,pts):s.im=ims;s.o=orig;s.n=list(pts);s.p=np.array([complex(*pts[k]) for k in s.n])
tre=lambda k,t:1+.13*math.sin(t*8.7+k*2.1)+.09*math.sin(t*14.9+k*4.3)+.05*math.sin(t*23.1+k*1.7) # tremor da vela
def clareia(tl,x,y,r,cor,f,ry=None,teto=False): # luz que soma (teto: só até a própria cor)
    if f<=0:return
    Y,X=np.mgrid[0:ALT//8,0:LARG//8].astype('float32')*8+4;g=np.exp(-(((X-x)/r)**2+((Y-y)/(ry or r))**2))*f
    if teto:tl+=(np.array(cor,'float32')-tl).clip(0,255)*cv2.resize(g,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None].clip(0,1);return
    tl+=cv2.resize(g,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*np.array(cor,'float32')
def flash(tl,f,cor=(255,240,206)):
    if f>.004:tl+=(np.array(cor,'float32')-tl).clip(0,255)*min(1,f)
# ---------- sala ----------
def _chama(k):
    r=np.random.default_rng(70+k);l=r.uniform(-9,9);h=r.uniform(-6,8);f=Folha(84,140,90+k,2);P=lambda e,dy:curva([(42,124-dy*.25),(42-20*e,112-dy*.2),(42-24*e,92),(42-15*e+l*.3,66+dy*.3),(42+l,14+h+dy),(42+14*e+l*.3,64+dy*.3),(42+25*e,90),(42+19*e,112-dy*.2)],True)
    f.forma(P(1,0),(244,116,28),5,mancha=.03);f.forma(P(.70,24),(255,190,58),0,mancha=.02);f.forma(P(.38,52),(255,248,212),0,mancha=0);return f.pronta(0)
def _mais_chao(A,n=240,m=60): # o desenho acaba no chão: continua por mais n linhas, sem emenda visível (S=3)
    H=A.shape[0]-24;n*=3;m*=3;P=A[H-n-m:H][::-1,::-1].astype('float32') # o mesmo chão, virado nos dois sentidos
    b=lambda x:cv2.GaussianBlur(x,(0,0),90);L=b(A[H-m*2:H].astype('float32')).mean(0,keepdims=True);P=P-b(P)+L*np.linspace(1,.90,n+m)[:,None,None] # textura de um, cor da beirada do outro
    w=np.linspace(0,1,m)[:,None,None]**1.0;w=w*w*(3-2*w);j=A[H-m:H]*(1-w)+P[:m]*w;return np.concatenate([A[:H-m],j.clip(0,255).round().astype('uint8'),P[m:].clip(0,255).round().astype('uint8')])[:(H+n)//6*6]
class Sala:
    def __init__(s):
        A=_mais_chao(np.array(Image.open(AQ+'/amp/cortina3.png').convert('RGB')));h=A.shape[0]//3;s.g=A;s.m=cv2.resize(A,(1512,h*2),interpolation=cv2.INTER_AREA);s.d=cv2.GaussianBlur(cv2.resize(A,(756,h),interpolation=cv2.INTER_AREA),(0,0),3.6);s.ch=np.load(AQ+'/amp/chamas.npy');s.fl=[_chama(k) for k in range(7)]
    sobe=0 # quanto a cortina e as velas sobem na tela: sobra chão livre na frente delas
    def fundo(s,tl,t,z,foco,pos=(540,960),nitido=True,luz=1,tinta=(1,1,1),velas=1):
        pos=(pos[0],pos[1]-s.sobe)
        im,k=((s.g,3) if z>1.75 else (s.m,2)) if nitido else (s.d,1);tl[:]=cv2.warpAffine(im,np.float32([[z/k,0,pos[0]-z*foco[0]],[0,z/k,pos[1]-z*foco[1]]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);tl*=np.array(tinta,'float32')*luz
        Y,X=np.mgrid[0:ALT//8,0:LARG//8].astype('float32')*8+4;g=np.zeros_like(X);L=[(pos[0]+z*(x-foco[0]),pos[1]+z*(y-foco[1]),j) for j,(x,y) in enumerate(s.ch)]
        for x,y,j in L:g+=np.exp(-(((X-x)/(78*z))**2+((Y-y-6*z)/(92*z))**2))*tre(j,t)*.30+np.exp(-(((X-x)/(17*z))**2+((Y-y+8*z)/(20*z))**2))*tre(j+3,t)*.42
        g=np.clip(cv2.resize(g*velas,(LARG,ALT),interpolation=cv2.INTER_LINEAR),0,1.3)[...,None];tl*=1+g*np.array([1.05,.66,.30],'float32');tl+=(np.array([255,184,96],'float32')-tl).clip(0,255)*g*.24 # a vela ilumina sem apagar a cor das coisas
        for x,y,j in L:
            if nitido:cola(tl,s.fl[(int(t*11)+j*3)%7],x,y+4*z,.205*z*(1+.05*math.sin(t*13+j)),5*math.sin(t*6.3+j*1.9),ancora=(42,122))
            elif -80<x<1160 and -80<y<2000:clareia(tl,x,y-6*z,9.5*z,(255,206,128),.62*tre(j,t),13*z,True)
        np.clip(tl,0,255,out=tl)
# ---------- corrente ----------
PES=[(434,179,715,968),(702,113,973,965),(951,133,1232,963),(1209,134,1485,969)];PESCO=[337,299,322,301];MEIO_=[574,838,1092,1346] # caixa, altura do pescoço e meio de cada um
def _corrente():
    A=np.array(Image.open(AQ+'/amp/corrente-canta_424_104.png').convert('RGBA'));H,W=A.shape[:2];B=cv2.warpAffine(np.array(Image.open(AQ+'/amp/corrente-abre_297_73.png').convert('RGBA')),np.float32([[.7,0,-.8],[0,.7,-.8]]),(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
    n,L,S,C=cv2.connectedComponentsWithStats((np.array(Image.open(AQ+'/orig/corrente-canta.png'))[...,3]>128).astype('uint8'));ids=sorted([i for i in range(1,n) if S[i,4]>9000],key=lambda i:C[i][0]);M=[(L==i).astype('uint8') for i in ids];M=[cv2.dilate(m,np.ones((7,7),'uint8'))*(1-sum(cv2.dilate(x,np.ones((3,3),'uint8')) for j,x in enumerate(M) if j!=k).clip(0,1)) for k,m in enumerate(M)]
    R_={}
    for k,(x0,y0,x1,y1) in enumerate(PES):
        X0,Y0=x0-10,y0-10;b=(slice((Y0-104)*4 if Y0>=104 else 0,(y1+6-104)*4),slice(max(0,(X0-424)*4),(x1+10-424)*4));m=cv2.resize(M[k][max(Y0,104):y1+6,max(X0,424):x1+10],None,fx=4,fy=4,interpolation=cv2.INTER_LINEAR)[...,None];a,c=(q[b].astype('float32')*np.dstack([np.ones_like(m)]*3+[m]) for q in(A,B))
        yy_=np.arange(a.shape[0],dtype='float32')[:,None,None]/4+max(Y0,104);g=np.clip((yy_-PESCO[k])/8+.5,0,1)
        for mao,cm in((0,a),(1,c)):
            for bo,cb in((1,a),(0,c)):R_[f'{k}{mao}{bo}']=fecha(cb*(1-g)+cm*g)
    return R_
def _carrega():
    if not os.path.exists(AQ+'/cache/corrente.npz'):np.savez(AQ+'/cache/corrente.npz',**_corrente())
    z=np.load(AQ+'/cache/corrente.npz');return {k:z[k] for k in z.files}
CO=_carrega();ANC=[((MEIO_[k]-max(x0-10,424))*KM,(y1-3-max(y0-10,104))*KM) for k,(x0,y0,x1,y1) in enumerate(PES)] # âncora no chão, entre os pés
def _pinta(im,z,x,y,sk,ex,ey,anc,desf=0,giro=0): # pessoa com o pé preso no chão: inclina, agacha um pouco e volta; devolve (recorte, x0, y0)
    e=z/KM;h,w=im.shape[:2];c,n=math.cos(math.radians(giro)),math.sin(math.radians(giro));A=np.array([[c,-n],[n,c]])@np.array([[e*ex,-sk*e],[0,e*ey]]);M=np.column_stack([A,np.array([x,y])-A@np.array(anc)]);k=np.array([[0,0,1],[w,0,1],[w,h,1],[0,h,1]])@M.T;pa=int(desf*3)+2
    x0,y0=max(0,int(k[:,0].min())-pa),max(0,int(k[:,1].min())-pa);x1,y1=min(LARG,int(k[:,0].max())+pa),min(ALT,int(k[:,1].max())+pa)
    if x1<=x0 or y1<=y0:return None
    M=M.astype('float32');M[0,2]-=x0;M[1,2]-=y0;r=cv2.warpAffine(im,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if e<.5 else cv2.INTER_LINEAR if e<=1 else cv2.INTER_CUBIC).astype('float32')
    if desf:r=cv2.GaussianBlur(r,(0,0),desf)
    return np.clip(r,0,255),x0,y0
def gente(tl,t,k,x,y,z,luz=(1,1,1),desf=0,giro=0,contorno=None,forca=1,canta=None): # uma pessoa da corrente: palma na batida, balanço e boca na letra
    tp=t+(0,.018,-.014,.010)[k];b,q,f=TT.batida(tp);w=q/(q+f+1e-6);lado=(-1)**(b+k//2);sk=forca*.030*lado*math.cos(math.pi*w);ey=1-forca*(.013*math.exp(-q/.07)-.006*math.sin(math.pi*w));bo=TT.canta(tp,(0,.02,.01,.03)[k]) if canta is None else canta
    s=lambda mao:_pinta(CO[f'{k}{mao}{bo}'],z,x,y,sk,1,ey,ANC[k],desf,giro);R_=s(0 if q<.115 else 1)
    if R_ is None:return
    r,x0,y0=R_
    if f<.036 or .115<=q<.148:r=.5*r+.5*s(1 if q<.115 else 0)[0] # um quadro com a mão no caminho
    r[...,:3]*=np.array(luz,'float32')
    if contorno:borda(r,*contorno)
    q_=tl[y0:y0+r.shape[0],x0:x0+r.shape[1]];q_*=1-r[...,3:]/255;q_+=r[...,:3]
def borda(x,dx,dy,cor,f): # luz de recorte: um fio de luz na beirada do desenho
    a=x[...,3];s=cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(a.shape[1],a.shape[0]),borderMode=cv2.BORDER_REPLICATE);e=cv2.GaussianBlur(np.clip(a-s,0,255),(0,0),1.6)[...,None]/255*f;x[...,:3]+=(np.array(cor,'float32')-x[...,:3]).clip(0,255)*e*(a[...,None]/255)
# ---------- médium e Exu ----------
le=lambda n:np.array(Image.open(f'{AQ}/amp/{n}.png').convert('RGBA')).astype('float32')
PTM=dict(topo=(384,330),testa=(384,430),queixo=(384,570),nuca=(300,450),nucd=(462,450),gola=(380,600),ombE=(205,560),ombD=(560,560),cotE=(190,790),cotD=(565,790),peito=(380,720),cint=(380,930),joeE=(100,890),joeD=(660,890),peE=(290,1225),peD=(480,1225));CABM=('topo','testa','queixo','nuca','nucd')
MED=Boneco([guarda(f'med{k}',lambda k=k:fecha(le(f'medium-agacha{k}_0_0'))) for k in(1,2,3)],(0,0),PTM)
PTS=dict(topo=(375,80),queixo=(375,275),orE=(312,185),orD=(440,185),gola=(375,310),ombE=(225,320),ombD=(530,320),maoE=(235,790),maoD=(520,790),peito=(375,480),cint=(375,720),joeE=(300,960),joeD=(450,960),peE=(290,1262),peD=(490,1262));MPE=Boneco([guarda('medpe',lambda:fecha(le('medium_0_0')))],(0,0),PTS);CABS=('topo','queixo','orE','orD')
PTE=dict(copa=(385,70),abaE=(283,165),abaD=(468,150),testa=(378,205),queixo=(380,303),gola=(380,345),ombE=(215,345),ombD=(545,345),cotE=(165,560),maoE=(150,715),beng=(183,1262),costD=(525,590),peito=(378,470),cint=(380,635),barE=(75,1030),barE2=(125,1100),barD=(685,1030),barD2=(625,1105),joeE=(290,930),joeD=(455,930),peE=(270,1258),peD=(490,1258));PE=Boneco([guarda('exupe',lambda:fecha(le('exu-pe_0_0')))],(0,0),PTE)
PTA=dict(copa=(377,75),abaE=(292,172),abaD=(466,172),testa=(378,195),queixo=(376,298),gola=(378,340),ombE=(215,345),ombD=(540,345),cotE=(165,555),cotD=(590,545),maoE=(48,695),maoD=(707,690),capE=(24,970),capE2=(98,1050),capD=(734,970),capD2=(652,1052),meE=(180,1010),meD=(570,1010),peito=(378,470),cint=(380,635),joeE=(290,930),joeD=(455,930),peE=(265,1262),peD=(500,1262));CAPA=Boneco([guarda('exucapa',lambda:fecha(le('exu-capa_0_0')))],(0,0),PTA)
CABX=('copa','abaE','abaD','testa','queixo')
def exu_pe(z,pos,t,g=0,dy=0,beng=0,foco=(378,1262),vento=1): # de pé, com a bengala; beng = quanto ela sobe
    s=lambda k,a=1:a*vento*math.sin(t*2.6+k);return PE.desenha(0,z,foco,pos,dict(beng=(0,-beng),maoE=(0,-beng),cotE=(0,-beng*.45),barE=(7*s(0),2*s(1)),barE2=(9*s(.5),3*s(1)),barD=(7*s(2),2*s(1.4)),barD2=(9*s(2.4),3*s(.3)),peito=(0,-1.6*s(.8))),cabeca=(g,0,dy),piv=(380,330),grupo=CABX)
def exu_capa(z,pos,t,abre=1,g=0,ri=0,foco=(378,1262),vento=1): # abrindo a capa; ri = sacudida da gargalhada
    s=lambda k,a=1:a*vento*math.sin(t*3.1+k);h=ri*math.sin(t*2*math.pi*5.6);f=1-abre;m=dict(maoE=(205*f,-26*f+3*h),maoD=(-205*f,-26*f+3*h),cotE=(60*f,-8*f+2*h),cotD=(-60*f,-8*f+2*h),capE=(170*f+12*s(0),6*s(1)),capE2=(120*f+14*s(.6),6*s(1.5)),capD=(-170*f+12*s(2.2),6*s(3)),capD2=(-120*f+14*s(2.8),6*s(.4)),meE=(40*f+9*s(1.2),4*s(2)),meD=(-40*f+9*s(3.2),4*s(1)),ombE=(0,5*h),ombD=(0,5*h),peito=(0,3*h),gola=(0,4*h));return CAPA.desenha(0,z,foco,pos,m,cabeca=(g+1.2*h*.5,0,6*h),piv=(378,330),grupo=CABX)
# close: cartola separada do rosto, para ele esconder os olhos
ABA=[(82,455),(100,491),(130,511),(160,523),(178,530),(182,492),(198,475),(220,468),(260,464),(300,465),(340,470),(380,474),(420,482),(460,490),(500,498),(540,501),(580,504),(598,507),(600,536),(640,528),(676,513),(700,493),(716,465),(740,440),(740,60),(60,60),(60,440)]
PTC=dict(copa=(410,95),abaE=(85,440),abaD=(715,450),testa=(450,540),orelha=(190,600),queixo=(430,905),mand=(230,790),nariz=(470,690),facD=(590,700),nuca=(205,720),pesc=(390,1010),clE=(250,1090),clD=(568,1070),ombE=(20,960),ombD=(735,1110),peito=(440,1230),baseE=(0,1344),baseD=(755,1344));CABC=('copa','abaE','abaD','testa','orelha','queixo','mand','nariz','facD','nuca')
def _perto(n,parte):
    a=le(f'{n}_0_60');h,w=a.shape[:2];m=_pl([(x*4,(y-60)*4) for x,y in ABA],w,h,1.4)
    if parte=='rosto':a[...,3:]*=1-m
    if parte=='chapeu':a[...,3:]*=m
    return fecha(a)
EP=Boneco([guarda(f'perto-{n}-{p}',lambda n=n,p=p:_perto(n,p)) for n,p in(('exu-perto','tudo'),('exu-ri','tudo'),('exu-perto','rosto'),('exu-ri','rosto'),('exu-perto','chapeu'))],(0,60),PTC)
def exu_perto(b,z,foco,pos,h=0,g=0,dy=0,giro=0): # b=1 rindo; h=1 cartola baixa, cobrindo os olhos
    C=dict(cabeca=(g-1.5*h,0,dy+24*h),piv=(400,985),grupo=CABC,giro=giro)
    if h<.012:return EP.desenha(b,z,foco,pos,**C)
    r=EP.desenha(2+b,z,foco,pos,**C);d=128*h*z;c=EP.desenha(4,z,foco,(pos[0]-4*h*z,pos[1]+d),**C);s=cv2.GaussianBlur(cv2.warpAffine(c[...,3],np.float32([[1,0,0],[0,1,30*z]]),(LARG,ALT)),(0,0),9*z)/255*.62;r[...,:3]*=(1-s)[...,None];return c+r*(1-c[...,3:]/255)
def sombreia(x,cor=(16,7,8)):x[...,:3]=x[...,3:]/255*np.array(cor,'float32');return x # vira silhueta
# ---------- sombra na cortina ----------
def _sdf(arq,aba=None): # distância até a beirada do desenho, na metade do tamanho
    a=np.array(Image.open(arq).convert('RGBA').resize((378,672),Image.LANCZOS))[...,3];m=np.zeros((672+240,378+240),'uint8');m[120:792,120:498]=a>110;aba and cv2.ellipse(m,*aba,1,-1);return (cv2.distanceTransform(m,cv2.DIST_L2,5)-cv2.distanceTransform(1-m,cv2.DIST_L2,5)).astype('float32')
SD=[guarda('sdf-agacha',lambda:_sdf(AQ+'/medium-agacha2.png')),guarda('sdf-capa2',lambda:_sdf(AQ+'/exu-capa.png',((120+189,120+86),(63,8),0,0,360))),guarda('sdf-pe',lambda:_sdf(AQ+'/exu-pe.png'))]
def sombra(tl,t,u,z,foco,pos,forca=.80,para=1,ri=0,base=None,fole=1,cor=(.20,.085,.10)): # sombra que vai do médium (u=0) para o Exu (u=1); ri = ombros sacudindo
    q=6;Y,X=np.mgrid[0:ALT//q,0:LARG//q].astype('float32')*q+q/2;h=ri*math.sin(t*2*math.pi*5.6);ey=1+.016*h+.010*math.sin(t*9.1)*fole;ex=1+.010*math.sin(t*7.3)*fole;yy_=(Y-pos[1])/z/ey+foco[1];xx_=(X-pos[0])/z/ex+foco[0]
    alto=np.clip((900-yy_)/700,0,1);xx_=xx_+alto*(5*math.sin(t*3.1)*fole+7*h)+3.2*np.sin(X/21)*fole;yy_=yy_-6*h*alto;es=lerp(.74,1,ss(.28,1,u));w=ss(0,.42,u);r=[cv2.remap(SD[k],xx_/2+120,(yb/2+120).astype('float32'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=-60) for k,yb in((0,yy_),(para,(yy_-1262)/es+1262))];d=(r[0]*(1-w)+r[1]*w)*2*z;m=1/(1+np.exp(-np.clip(d/7.5,-30,30)))*forca
    if base:m*=np.clip((base-Y)/70,0,1) # some onde a cortina acaba
    m=cv2.resize(m,(LARG,ALT),interpolation=cv2.INTER_CUBIC).clip(0,1)[...,None];tl*=1-m*(1-np.array(cor,'float32'))
# ---------- Ogã ----------
_g=open(QU+'/ogan.py',encoding='utf8').read().split('\n');_t=[l for l in _g if l.startswith(('PTO=','PTB=','CABO='))];exec('\n'.join(_t))
_og=lambda n:guarda('oga-'+n,lambda:fecha(np.array(Image.open(f'{QU}/amp/ogan-{n}_40_100.png').convert('RGBA')).astype('float32')))
OC=(40,100);OGA=Boneco([_og('Af'),_og('Aa')],OC,PTO);OGB=Boneco([_og('Bf'),_og('Ba')],OC,PTB);BRA=_og('braco')
class PO_:GOLPES=TT.GOLPES
_f=lambda n:next(j for j,l in enumerate(_g) if l.startswith(f'def {n}('))
def _pega(n):
    j=_f(n);k=j+1
    while k<len(_g) and _g[k].startswith(' '):k+=1
    return '\n'.join(_g[j:k]).replace('PO.GOLPES','PO_.GOLPES')
for _n in('gira','pose','impacto','golpe'):exec(_pega(_n)) # as mesmas mãos do vídeo do Seu Zé, com o tempo desta música
def ogã(tl,t,bo,z,foco,pos,luz=(1.03,.955,.85),risco=True,contorno=None,desf=0):
    k,q,falta=golpe(t);forte=k%2==0;b=math.exp(-q/.10)*(1 if forte else .5);bb=(k//2)%2*2-1;corpo=dict(couro=(0,7*b),aroE=(0,4*b),aroD=(0,4*b),peito=(0,3*b-2*math.sin(t*6)),ombE=(0,6*b),ombD=(0,6*b),gola=(0,4*b));cab=(bb*2.4*math.cos(math.pi*min(1,q/.22))*.6-1.2*bo,1.5*bb,5*b-4*bo)
    x=pose(k%2,bo,t,q,falta,z,foco,pos,corpo,cab)
    if falta<.034:x=.5*x+.5*pose((k+1)%2,bo,t,0,.3,z,foco,pos,corpo,cab)
    x[...,:3]*=np.array(luz,'float32');contorno and borda(x,*contorno);poe(tl,np.clip(x,0,255) if not desf else cv2.GaussianBlur(np.clip(x,0,255),(0,0),desf))
    if risco:h=(430,672) if k%2==0 else (516,668);impacto(tl,pos[0]+(h[0]-foco[0])*z,pos[1]+(h[1]-foco[1])*z,q,.62*z,k+3)
    return b
# ---------- letreiros ----------
def grito(txt,tam=236,cor=(255,214,66),fora=(176,20,26)): # letra de gibi: contorno preto, miolo vermelho e frente dourada
    z=2;f=FT('Bangers',tam*z);xs=[];x=0
    for c in txt:xs.append(x);x+=f.getlength(c)+(3*z if c!=' ' else 26*z)
    W,H=int(x+150*z),int(tam*z*1.75);L=[Image.new('L',(W,H),0) for _ in range(3)];n=len(txt)
    for i,c in enumerate(txt):
        if c==' ':continue
        w=int(f.getlength(c));u=(i-(n-1)/2)/max(1,(n-1)/2);gi=-7*u+3.5*(-1)**i;dy=int((16*u*u-7*(-1)**i)*z*tam/236);cx,cy=int(75*z+xs[i]+w/2),H//2+dy
        for j,b in enumerate((25,13,0)):
            q=Image.new('L',(w+140*z,H),0);ImageDraw.Draw(q).text((q.width/2,H/2),c,font=f,fill=255,anchor='mm',stroke_width=int(b*z*tam/236));q=q.rotate(-gi,Image.BICUBIC);L[j].paste(255,(cx-q.width//2,cy-H//2),q)
    a,b,c=(np.array(l).astype('float32')/255 for l in L);yy_=np.linspace(0,1,H)[:,None];som=np.zeros_like(a);d=int(9*z);som[d:,d//2:]=a[:-d,:-(d//2)];al=np.maximum(a,som*.65)
    ink=np.array([22,8,8],'float32');ver=np.array(fora,'float32');o1=np.array(cor,'float32')*1.0;o2=np.array([255,246,190],'float32');fr=(o2*(1-np.clip((yy_-.30)/.34,0,1))[...,None]+o1*np.clip((yy_-.30)/.34,0,1)[...,None]);fr=np.broadcast_to(fr,(H,W,3))
    C=ink*al[...,None];C=C*(1-b[...,None])+ver*b[...,None];C=C*(1-c[...,None])+fr*c[...,None];r=np.dstack([C,al*255]);return cv2.resize(r,(W//z,H//z),interpolation=cv2.INTER_AREA)
def solta(tl,im,t,a,x,y,giro=0,forca=.55,treme=0): # entra estourando e assenta
    e=t-a
    if e<0:return
    k=1+forca*math.exp(-e/.055)*math.cos(e*30)*(1-.0) if e<.45 else 1;k*=min(1,.55+e/.05);cola(tl,im,x+treme*math.sin(t*71)*math.exp(-e/.25),y+treme*math.sin(t*83)*math.exp(-e/.25),k,giro+2.4*math.exp(-e/.12)*math.sin(e*34),min(1,e/.034+.3))
# ---------- janela da lua ----------
def _janela():
    r=np.random.default_rng(3);W,H=1240,2140 # um pouco maior que a tela, para a câmera andar
    par=Folha(W,H,21,1);yy_,xx_=np.mgrid[0:H,0:W].astype('float32');n=_nuvem(5,H,W);par.a[:]=1;par.c[:]=np.array([150,84,50],'float32')*(1+.10*n+.02*par.fino)[...,None];d=np.hypot((xx_-620)/760,(yy_-960)/1150);par.c*=(1.06-.62*np.clip(d-.35,0,1))[...,None]
    for k in range(16): # rachaduras do reboco
        x,y=r.random()*W,r.random()*H;P=[(x,y)]
        for _ in range(4+int(r.random()*5)):x+=r.normal()*16;y+=20+r.random()*26;P.append((x,y))
        par.pena(P,3.2,cor=(70,34,22))
    X0,Y0,X1,Y1=250,420,990,1460;ma=(116,70,40);es=(78,44,26)
    def madeira(P,cor=ma,esp=7):
        m=par.forma(reta(P),cor,esp,mancha=.10);x0,y0=np.min(P,0);x1,y1=np.max(P,0);v=(y1-y0)>(x1-x0)
        for j in range(5):
            u=(j+.6)/5.4;Q=[(x0+(x1-x0)*u+3*math.sin(s*5+j),y0+12+(y1-y0-24)*s) if v else (x0+12+(x1-x0-24)*s,y0+(y1-y0)*u+3*math.sin(s*5+j)) for s in np.linspace(.02+.2*r.random(),.98-.2*r.random(),12)];par.pena(Q,2.6,cor=(58,30,18))
        return m
    for lado in(-1,1): # folhas da janela abertas
        a=X0-46 if lado<0 else X1+46;b=a+lado*250;P=[(a,Y0-20),(b,Y0-74),(b,Y1+70),(a,Y1+18)];madeira(P,(98,58,34),8)
        for f_ in(.25,.5,.75):par.pena([(a+(b-a)*f_,Y0-20-54*f_),(a+(b-a)*f_,Y1+18+52*f_)],5,cor=(44,22,14),afina=False)
        for y_ in(Y0+130,Y1-150):madeira([(a,y_),(b,y_-22),(b,y_+34),(a,y_+44)],es,5)
    e=52;madeira([(X0-e,Y0-e),(X1+e,Y0-e),(X1+e,Y0),(X0-e,Y0)]);madeira([(X0-e,Y0-6),(X0,Y0-6),(X0,Y1+6),(X0-e,Y1+6)]);madeira([(X1,Y0-6),(X1+e,Y0-6),(X1+e,Y1+6),(X1,Y1+6)]);madeira([(X0-e-46,Y1),(X1+e+46,Y1),(X1+e+62,Y1+78),(X0-e-62,Y1+78)],(134,82,48),8)
    m=par._m(reta([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)]));mold=np.dstack([par.c*(1-m[...,None]),(1-m)*255]);par.pena(reta([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)]),8,True);mold=np.dstack([par.c,(1-m*(1-0))*255]);mk=(1-m);mold=np.dstack([par.c*mk[...,None],mk*255])
    # céu e lua
    ce=Folha(W,1240,31,1);yy_,xx_=np.mgrid[0:1240,0:W].astype('float32');n=_nuvem(9,1240,W);ce.a[:]=1;v=np.clip(yy_/1240,0,1)[...,None];ce.c[:]=(np.array([14,20,46],'float32')*(1-v)+np.array([52,58,104],'float32')*v)*(1+.16*n[...,None])
    for k in range(70):x,y,s=r.random()*W,r.random()*1100,1.2+2.6*r.random()**3;cv2.circle(ce.c,(int(x*8),int(y*8)),int(s*8),(236,232,214),-1,cv2.LINE_AA,3)
    L=Folha(560,560,33,2);m=L.forma(bola(280,280,232),(248,238,208),9,mancha=.05,beira=.10)
    for x,y,a,b in((205,210,46,40),(330,170,28,24),(352,300,58,50),(232,356,34,30),(180,296,20,17),(300,408,24,18),(262,262,15,13),(390,220,16,14)):q=L._m(bola(x,y,a,b));L._poe((214,196,158),q*m*.75);L.pena(curva([(x-a*.9,y-b*.2),(x-a*.4,y-b*.85),(x+a*.3,y-b*.92)]),3,cor=(150,128,96))
    L.hachura(L._m(bola(280,280,226))*(1-L._m(bola(236,250,236))),45,13,2.4,.5)
    def nuv(seed,w,h):
        r=np.random.default_rng(seed);f=Folha(w,h,seed,1);n=8;B=[(w*(.13+.74*k/(n-1))+r.normal()*10,h*(.66-.24*math.sin(math.pi*(k+.3)/n)-.10*(k%2)),h*(.17+.15*math.sin(math.pi*(k+.5)/n)*(.7+.6*r.random()))) for k in range(n)];B+=[(w*(.10+.80*k/6),h*.74,h*(.10+.05*r.random())) for k in range(7)];m=np.zeros((h,w),'float32')
        for x,y,q in B:m=np.maximum(m,f._m(bola(x,y,q*1.22,q)))
        yy=np.mgrid[0:h,0:w][0].astype('float32')/h;f.tinta(m,(104,108,146),.16,.1);f._poe((50,54,88),m*np.clip((yy-.42)/.42,0,1)*.80);e=np.clip(m-np.roll(np.roll(m,16,0),6,1),0,1);f._poe((214,214,232),cv2.GaussianBlur(e,(0,0),5)*.95*m)
        for x,y,q in B[:n]:f.pena(curva([(x-q*.95,y+q*.10),(x-q*.55,y-q*.50),(x+q*.10,y-q*.62)]),4.5,cor=(30,30,52))
        for c in cv2.findContours((m>.5).astype('uint8'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]:f.pena(c.reshape(-1,2)[::7].astype('float32'),8,True,afina=False)
        return f.pronta()
    return dict(mold=np.clip(mold,0,255).astype('uint8'),ceu=np.clip(ce.c,0,255).astype('uint8'),lua=np.clip(L.pronta(),0,255).astype('uint8'),n1=np.clip(nuv(41,980,470),0,255).astype('uint8'),n2=np.clip(nuv(47,900,430),0,255).astype('uint8'),n3=np.clip(nuv(52,1000,400),0,255).astype('uint8'))
def _abre():
    p=AQ+'/cache/janela.npz'
    if not os.path.exists(p):np.savez(p,**_janela())
    z=np.load(p);return {k:z[k] for k in z.files}
JA=_abre()
def janela(tl,t,z,c): # c = quanto a lua já se escondeu (0 a 1); a janela é vista de perto
    P=lambda x,y,k=1:(540+(x-620)*z*k,900+(y-900)*z*k);T=lambda x,y,k=1:np.float32([[z*k,0,P(x,y,k)[0]],[0,z*k,P(x,y,k)[1]]]);lz=1-.72*c
    tl[:]=cv2.warpAffine(JA['ceu'],T(0,330,.97),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);tl*=.62+.38*lz;mx,my=P(630,790,.97);clareia(tl,mx,my,520*z,(196,206,255),.62*lz);clareia(tl,mx,my,320*z,(255,240,206),.40*lz);cola(tl,JA['lua'].astype('float32'),mx,my,z*.97)
    e=1-(1-c)**1.6
    for n,x0,x1,y,k,s in(('n3',1330,900,1090,1.0,.95),('n1',-210,470,880,1.02,1.02),('n2',1420,800,740,1.04,1.06)):x,yy_=P(x0+(x1-x0)*e+16*math.sin(t*.9+k*40),y,k);cola(tl,JA[n].astype('float32'),x,yy_,z*k*s,al=1)
    tl*=1-.50*c;poe(tl,cv2.warpAffine(JA['mold'],T(0,0,1.0),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101).astype('float32')*np.array([.60+.34*lz,.62+.30*lz,.70+.30*lz,1],'float32'))
