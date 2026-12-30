# "Iemanjá devolveu meu presente!": o mar devolve plástico, isopor e vidro; Iemanjá só quer flor, pedido e ver a filha bem
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image
o=sys.argv[1];sys.path.insert(0,o)
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_iemanja as TN
from tempo_iemanja import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,SOBE
import flow,gente_i as G
DS=o+'/desenhos/'
# ---------- voz e boca ----------
_wv=wave.open(TN.AUD+'conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 else float(_rm[min(len(_rm)-1,int(a*100))])
fala_=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-4),d=b-a) for f,F in enumerate(FALAS) if QUEM[f]==q for p,a,b in F],lambda t:fala_(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(len(FALAS))) else 0,N+2)
BM,BO=_bocas('M'),_bocas('O');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N+2)],np.hanning(9)/np.hanning(9).sum(),'same')
BM=[1 if i<5 else b for i,b in enumerate(BM)] # o primeiro quadro já fala
# ---------- efeitos que já existem ----------
def _pega(L,n):
    j=next(j for j,l in enumerate(L) if l.startswith(f'def {n}('));k=j+1
    while k<len(L) and L[k].startswith(' '):k+=1
    return '\n'.join(L[j:k])
_f=open(o+'/dificil.py',encoding='utf8').read().split('\n');_src='\n'.join(_f);_est=estrela;exec('\n'.join(l for l in _f if l.startswith(('amola=','pula=','yy8,'))))
for _n in('estrela','clareia','flash','bate_em','chao','quadrinho','solta','aneis'):exec(_pega(_f,_n))
exec(_src[_src.index('_c=dict(omE=(240,650)'):_src.index('# ---------- mãos no couro')])
_ri=np.load(o+'/oga_ri.npz');OGA['terno']=flow.Boneco([_ri['me0'],_ri['me1']],1.7,dict(_c,topo=(520,215),testa=(560,300),orelha=(420,390),queixo=(575,550),face=(640,420),gola=(520,610),dedo=(830,700),mao=(830,790),cotD=(875,960)),_CB,(515,590))
_cp=open('/tmp/claude-0/s/549310663634/scratchpad/copo/copo.py',encoding='utf8').read().split('\n')
for _n in('poeira','respingo','jato'):exec(_pega(_cp,_n).replace('cor=ORO','cor=(255,226,150)'))
_Z=np.load(o+'/macumba.npz');PE={n:_Z['f_'+n] for n in('azul','mel','ceu','roxo','ouro')}
_Y=np.load(o+'/iemanja.npz');X={k:_Y[k].astype('float32') for k in _Y.files}
def contorno(im,p=5): # traço de nanquim em volta da peça
    b=int(p*2+4);q=cv2.copyMakeBorder(im,b,b,b,b,cv2.BORDER_CONSTANT);a=cv2.GaussianBlur(cv2.dilate(q[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*p+1,2*p+1))),(0,0),.8);r=np.dstack([np.zeros_like(q[...,:3])+np.array(TINTA,'float32')*(a/255)[...,None],a]);return r*(1-q[...,3:]/255)+q
X['flor']=contorno(X['flor'],4)
PRATA=np.array([214,232,255],'float32');ORO=np.array([255,216,140],'float32')
# ---------- a praia ----------
HZ=735.;P2=np.clip(G.dois('praia'),0,255).round().astype('uint8');P1=cv2.resize(P2,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
def cam(cx,cy,z,giro=0):
    s=.96*z;hw,hh=540/s+abs(giro)*4,960/s+abs(giro)*4;f=lambda c,a,b,h:min(max(c,a+h),b-h) if b-a>2*h else (a+b)/2;return dict(s=s,cx=f(cx,16,1109,hw),cy=f(cy,4,1990,hh),g=giro)
def tela(c,x,y):a=math.radians(c['g']);co,si=math.cos(a)*c['s'],math.sin(a)*c['s'];x,y=x-c['cx'],y-c['cy'];return 540+co*x-si*y,960+si*x+co*y
_sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def _agua(u,v,t,ag): # quanto cada ponto do mar anda
    m=_sm(HZ+3,HZ+50,v)*(1-_sm(1250,1360,v));p=np.clip((v-HZ)/450,0,1);b=_sm(1030,1120,v)*(1-_sm(1300,1400,v));dx=ag*m*(1.6+6*p)*np.sin(v/(6+17*p)+t*2.3+np.sin(u/70));dy=ag*(m*(.5+3.4*p)*np.sin(u/(36+70*p)-t*1.9+v/21)+b*9*np.sin(t*1.5+.6*np.sin(u/260)));return dx,dy
xx8_,yy8_=np.meshgrid(np.arange(0,LARG+8,8,dtype='float32'),np.arange(0,ALT+8,8,dtype='float32'))
def _solta(tl,u,v,t,ag,s): # u,v = de que ponto do desenho vem cada ponto da tela (grade de 8 em 8)
    dx,dy=_agua(u,v,t,ag);q=2 if s>1.02 else 1;im=P2 if q==2 else P1;z=lambda a:cv2.resize(((a+0.)*q-(0 if q==2 else 0)).astype('float32'),(LARG+8,ALT+8),interpolation=cv2.INTER_LINEAR)
    M=np.float32([[8,0,0],[0,8,0]]);w=lambda a:cv2.warpAffine((a*q).astype('float32'),M,(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);tl[:]=cv2.remap(im,w(u+dx),w(v+dy),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
VEL=((113,1600),(202,1665),(172,1722),(263,1768),(958,1620),(1040,1585),(888,1715),(1007,1730))
def praia(tl,c,t,ag=1.,luz=1.,vela=1.,lua=1.):
    a=math.radians(-c['g']);co,si=math.cos(a)/c['s'],math.sin(a)/c['s'];x,y=xx8_-540,yy8_-960;_solta(tl,c['cx']+co*x-si*y,c['cy']+si*x+co*y,t,ag,c['s'])
    if luz!=1:tl*=luz
    cintila(tl,lambda u,v:tela(c,u,v),c['s'],t,lua)
    for k,(u,v) in enumerate(VEL):
        X_,Y_=tela(c,u,v)
        if vela>0 and -80<X_<1160 and -80<Y_<2000:clareia(tl,X_,Y_,(84+12*math.sin(t*9+k*2))*c['s'],(255,170,70),vela*(.40+.10*math.sin(t*13+k*3.1)))
_gl=np.random.default_rng(12).random((90,5))
def cintila(tl,f,s,t,al=1,x0=562): # brilho da lua na água
    if al<=0:return
    B=np.zeros((ALT//2,LARG//2),'uint8')
    for a,b,c_,d,e in _gl:
        p=b**1.25;v=HZ+8+p*395;u=x0+(a+c_-1)*(60+175*p);k=math.sin(t*(3.2+3*d)+e*20);X_,Y_=f(u,v)
        if k>.15 and -40<X_<1120 and -20<Y_<1940:w=(5+15*p)*s*(.5+.6*d)*k;cv2.ellipse(B,(int(X_*4),int(Y_*4)),(max(4,int(w*4)),max(3,int(w*.9))),0,0,360,int(255*k*al),-1,cv2.LINE_AA,3)
    q=cv2.resize(cv2.GaussianBlur(B,(0,0),.9),(LARG,ALT),interpolation=cv2.INTER_LINEAR).astype('float32')[...,None]/255*.85;tl*=1-q;tl+=q*np.array([255,253,240],'float32')
def mar(tl,t,hz,zc,zm,ag=1.,lx=540,luz=1.,lua=1.,cint=1.): # de frente para o mar: céu e água com aproximação própria
    y=yy8_;ce=y<hz;v=np.where(ce,HZ-(hz-y)/zc,HZ+(y-hz)/zm);u=562+(xx8_-lx)/np.where(ce,zc,zm);Y=np.arange(ALT,dtype='float32');vv=np.where(Y<hz,HZ-(hz-Y)/zc,HZ+(Y-hz)/zm);zz=np.where(Y<hz,zc,zm);XX=np.arange(LARG,dtype='float32')
    dx,dy=_agua(u,v,t,ag);M=np.float32([[8,0,0],[0,8,0]]);w=lambda a:cv2.warpAffine(a.astype('float32'),M,(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);mx=562+(XX[None]-lx)/zz[:,None]+w(dx);my=np.clip(vv,2,1996)[:,None]+w(dy);tl[:]=cv2.remap(P2,(mx*2).astype('float32'),(my*2).astype('float32'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if luz!=1:tl*=luz
    cintila(tl,lambda u_,v_:(lx+(u_-562)*zm,hz+(v_-HZ)*zm),zm,t,cint)
def _borrado(c,s,luz):q=np.zeros((ALT,LARG,3),'float32');praia(q,c,.4,1,1,.6);q=cv2.resize(cv2.GaussianBlur(cv2.resize(q,(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),s),(LARG,ALT),interpolation=cv2.INTER_CUBIC);return np.clip(q*np.array(luz,'float32'),0,255)
F1=_borrado(cam(562,900,1.25),2.6,(.86,.90,1.0));F2=_borrado(cam(562,1560,1.55),2.8,(.80,.78,.80))
def onda_(tl,k,x,y,esc=1.,t=0,al=1.,amp=30,luz=1.): # crista de onda na frente (y = altura da crista)
    if al<=0 or y>ALT+60:return
    im=X[f'onda{k}'];im=im if luz==1 else im*np.array([luz,luz,luz,1],'float32');cola(tl,im,x+amp*math.sin(t*1.5+k*2),y+6*math.sin(t*2.6+k),esc,1.4*math.sin(t*1.3+k),al,1,max(1.,(ALT+60-y)/(880*esc)),ancora=(750,205))
def splash(tl,k,x,y,esc,e,dur=.55,al=1.): # respingo que abre e some
    if 0<=e<dur:u=e/dur;cola(tl,X[f'resp{k}'],x,y+60*u*u,esc*(.55+.45*sai(u*2.2)),0,al*(1-ss(.55,1,u)),1,(.72+.28*sai(u*2.4))*(1-.35*u),ancora=(600,905))
def pingos(tl,t0,t,x,y,n,seed,v=900,g=2200,r=(7,16),abre=1.25): # gotas arremessadas
    e=t-t0
    if not 0<e<.95:return
    z=np.random.default_rng(seed)
    for k in range(n):
        a,b,c_=z.random(3);A=-math.pi/2+(a-.5)*2*abre;s=v*(.45+.8*b);X_,Y_=x+math.cos(A)*s*e,y+math.sin(A)*s*e+.5*g*e*e;q=(r[0]+(r[1]-r[0])*c_)*(1-.5*e)
        if Y_<ALT+30:gota(tl,X_,Y_,q/60*1.3,math.atan2(math.cos(A)*s,-(math.sin(A)*s+g*e))*.9,1)
# ---------- pessoas ----------
BN=G.bonecos();NOI=(.95,.97,1.03)
def gente(tl,n,b,z,foco,pos,t,i,giro=0,cab=None,dy=0,luz=NOI,mexe=None,resp=None,al=1.,so=None):
    e=EN[min(i,N)] if so is None else 0;g=(1.1*math.sin(t*2.3+.6) if cab is None else cab)-1.4*e;m=dict(mexe or {});r=.0035*math.sin(t*2.6) if resp is None else resp
    x=BN[n].desenha(b,z,foco,pos,giro,(g,0,dy-5*e),m,r)
    if luz is not None:x=x*np.append(np.array(luz,'float32'),1)
    if al<1:x=x*al
    x=np.clip(x,0,255)
    if so is not None:return x
    poe(tl,x)
def mo(tl,t,i,z,foco,pos,b=None,giro=0,cab=None,dy=0,luz=NOI,mao=1.): # a moça encharcada
    s=math.sin;gente(tl,'mo',BM[i] if b is None else b,z,foco,pos,t,i,giro,cab,dy,luz,dict(maoE=(0,8*mao*s(t*8)),maoD=(0,8*mao*s(t*8+1)),cotE=(0,3*mao*s(t*8)),cotD=(0,3*mao*s(t*8+1)),rab2=(5*s(t*3.1),0),rabo=(3*s(t*3.1+.5),0)))
def ie(t,z,foco,pos,luz=(1.04,1.05,1.06),so=True,bracos=0.): # Iemanjá: cabelo e vestido ondulando
    s=math.sin;m=dict(cE=(7*s(t*1.7),3*s(t*2.1)),cD=(7*s(t*1.7+.8),3*s(t*2.1+1)),cE2=(10*s(t*1.6+.5),0),cD2=(10*s(t*1.6+1.2),0),mecha=(5*s(t*1.9),0),saiaE=(5*s(t*1.5),0),saiaD=(5*s(t*1.5+.6),0),maoE=(-10*bracos,-26*bracos+4*s(t*1.4)),maoD=(10*bracos,-26*bracos+4*s(t*1.4+.4)),cotE=(-4*bracos,-8*bracos),cotD=(4*bracos,-8*bracos),peito=(0,-2*s(t*2.0)))
    return np.clip(BN['ie'].desenha(0,z,foco,pos,0,(.8*s(t*1.2),0,0),m,.003*s(t*2.0))*np.append(np.array(luz,'float32'),1),0,255)
def halo(tl,x,cor,f,b=46): # luz em volta de uma figura
    a=cv2.GaussianBlur(cv2.resize(x[...,3],(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),b/4)/255;a=cv2.resize(a,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*f;tl[:]=255-(255-np.clip(tl,0,255))*np.exp(-1.35*a*np.array(cor,'float32')/255)
def perolas(tl,t,z,foco,pos,n=9,al=1.): # pérolas que caem das mãos dela
    for s_,(u,v) in enumerate(((216,1070),(908,1070))):
        for k in range(n):p=(t*.62+k/n+.37*s_)%1;X_,Y_=pos[0]+(u+(9*math.sin(k*5+s_))*(1+p)-foco[0])*z,pos[1]+(v+10+430*p**1.6-foco[1])*z;cola(tl,X['perola'],X_,Y_,.30*z*(1.1-.3*p)*1.25,0,al*(1-ss(.82,1,p))*ss(0,.06,p))
def petalas_(tl,t,n,seed,al=1.,y0=-60,vy=230):
    r=np.random.default_rng(seed)
    for k in range(n):a,b,c_,d=r.random(4);y=(b*2100+vy*(.7+.6*c_)*t)%2100+y0;x=a*1180-50+60*math.sin(t*1.7+k*2);cola(tl,X['petala'],x,y,.26+.24*d,40*math.sin(t*2.2+k)+k*50,al,1,.40+.60*abs(math.cos(t*2.0+k)))
def ogo(tl,q,b,z,foco,pos,t,i,giro=0,cab=0,**k):ogao(tl,q,b,z,foco,pos,t,i,giro,cab,luz=(.96,.95,1.0),**k)
# ---------- letreiros ----------
TIT=placa('IEMANJÁ DEVOLVEU\nMEU PRESENTE!',122);PERG=placa('SEU PEDIDO PRA IEMANJÁ,\nEM UMA PALAVRA',100,(66,140,206),(250,250,246))
OURO=(255,211,77,255);BRANCO=(255,250,240,255);LARANJA=(255,190,110,255);COR=dict(M=BRANCO,O=LARANJA)
LE={(1,0,4):'Deu o quê*160|pra ela?*176',(2,0,1):'Um pente!*180',(3,0,1):'De plástico?*166',(3,2,2):'Volta.*204',(4,0,2):'E o barquinho?!*138',(5,0,0):'Isopor?*192',(5,1,1):'Volta.*204',(6,0,2):'E o perfume?!*150',(7,0,2):'Derrama*180|o cheiro.*170',(7,3,5):'O vidro*180|volta.*204',(8,0,4):'Então o que*150|ela quer?!*180',(9,0,1):'Flor branca,*160',(9,2,3):'sem plástico.*150',(9,4,6):'E um pedido.*158',(10,0,1):'Só isso?*190',(11,0,3):'Mãe não quer*142|presente,*180',(11,4,4):'moça.*196',(11,5,8):'Quer te ver*156|bem.*224',(12,0,0):'Olha!*212',(12,1,2):'Ela devolveu!*146',(13,0,4):'Esse é dela*156|pra você.*180'}
LEG=[]
for (f,a_,b_),tx in LE.items():
    i_=a_
    for c_ in tx.split('|'):
        c_,tam=c_.split('*');n_=len(c_.split());a=W(f,i_)-.03;i_+=n_;z=W(f,i_)-.03 if i_<=b_ else E(f,b_)+.24
        if i_<=b_ and z-E(f,i_-1)>.40:z=E(f,i_-1)+.26
        z=min([z]+[c for c in CORT if E(f,i_-1)-.06<=c<z]);LEG.append((a,z,c_,COR[QUEM[f]],int(tam),1530))
    assert i_==b_+1,(f,i_)
LEG=[(a,min(z,LEG[k+1][0]) if k+1<len(LEG) else z,*r) for k,(a,z,*r) in enumerate(LEG)];LI=[legenda(x[2],x[3],x[4]) for x in LEG]
for f,F in enumerate(FALAS):assert f==0 or sorted(w for (g,a,b) in LE if g==f for w in range(a,b+1))==list(range(len(F))),('legenda',f)
from entrega import arroba
_ar=np.array(arroba(o)).astype('float32')[:260];AR=(_ar[...,:3]*_ar[...,3:]/255,1-_ar[...,3:]/255)
exec(open(o+'/cenas.py',encoding='utf8').read())
