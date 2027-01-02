# "Chamaram meu nome!": a moça ouve o nome, não tem ninguém, e o Ogã explica (domingo 3/1, 10h)
import sys,json,math,os,wave,numpy as np,cv2
import gente_m as GM
from PIL import Image,ImageDraw,ImageFont
o=sys.argv[1];sys.path.insert(0,o)
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_c as TN
from tempo_c import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,APERTA
import flow,moca_nova as MN
DS=o+'/desenhos/'
# ---------- voz e boca ----------
_wv=wave.open(TN.AUD+'conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 else float(_rm[min(len(_rm)-1,int(a*100))])
fala_=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-4),d=b-a) for f,F in enumerate(FALAS) if QUEM[f]==q for p,a,b in F],lambda t:fala_(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(len(FALAS))) else 0,N+2)
BM,BO=(_bocas(_q) for _q in 'MO');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N+2)],np.hanning(9)/np.hanning(9).sum(),'same')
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
ORO=np.array([255,216,140],'float32');exec(_pega(_cp,'poeira'));exec('\n'.join(l for l in _cp if l.startswith('def _gran(')));exec('\n'.join(l for l in _cp if l.startswith('_GR=')));exec(_pega(_cp,'fofo'))
_Z=np.load(o+'/macumba.npz');PE={n:_Z['f_'+n] for n in('azul','mel','ceu','roxo','ouro','fogo','vinho')}
_Y=np.load(o+'/cheiro.npz');X={k:_Y[k].astype('float32') for k in _Y.files}
def halo(tl,x,cor,f,b=46): # luz em volta de uma figura
    a=cv2.GaussianBlur(cv2.resize(x[...,3],(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),b/4)/255;a=cv2.resize(a,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*f;tl[:]=255-(255-np.clip(tl,0,255))*np.exp(-1.35*a*np.array(cor,'float32')/255)
_gx,_gy=np.meshgrid(np.arange(LARG,dtype='float32'),np.arange(ALT,dtype='float32'))
def fantasma(x,t,cor,p,centro=(540,860)): # a figura feita de fumaça (p=0) que vira desenho (p=1), a partir do rosto
    if p>=1:return x
    n=.5+.5*np.clip(.62*_GR[0][100:100+ALT//2,100:100+LARG//2]+.4*_GR[1][60:60+ALT//2,40:40+LARG//2],-1,1);n=cv2.resize(n,(LARG,ALT),interpolation=cv2.INTER_LINEAR)
    k=(1-p)**1.5;dx=(k*(18*np.sin(_gy/52+t*5)+8*np.sin(_gy/21-t*7))).astype('float32');y=cv2.remap(x,_gx+dx,_gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);a=y[...,3:]/255;c0,c1=np.array(cor[0],'float32'),np.array(cor[1],'float32');S_=(c0+(c1-c0)*np.clip(n[...,None]*1.1-.05,0,1))*a
    m=np.clip((p*1.9-np.hypot(_gx-centro[0],(_gy-centro[1])*.8)/900)/.55,0,1);m=(m*m*(3-2*m))[...,None];r=np.empty_like(x);r[...,:3]=S_*(1-m)+y[...,:3]*m;r[...,3:]=y[...,3:];return r
def ogo(tl,q,b,z,foco,pos,t,i,giro=0,cab=0,luz=(.96,.93,.92),**k):ogao(tl,q,b,z,foco,pos,t,i,giro,cab,luz=luz,**k)
SC='/tmp/claude-0/s/549310663634/scratchpad/'
_mac=open(SC+'macumba/macumba.py',encoding='utf8').read()
import gente_c as GC
_BN=GC.bonecos()
def nova(n,z,foco,pos,t,giro=0,cab=0,mexe=None,resp=None,luz=(1.,.97,.94)):x=_BN[n].desenha(0,z,foco,pos,giro,(cab,0,0),mexe or {},.0035*math.sin(t*2.2) if resp is None else resp);return np.clip(x*np.append(np.array(luz,'float32'),1),0,255)
# ---------- letreiros ----------
OURO=(255,211,77,255);BRANCO=(255,250,240,255);LARANJA=(255,190,110,255);AZUL=(196,226,255,255);COR=dict(M=BRANCO,O=LARANJA,T=AZUL);MUDA={(0,0,0),(2,0,0),(2,1,1),(10,2,2)} # o nome vem pelo ar, a mãe fala no balão, e no fim a placa já diz
LE={(0,0,0):'Ana…*240',(1,0,2):'Mãe,*240|me chamou?*196',(2,0,0):'Eu?*240',(2,1,1):'Não.*240',(3,0,0):'Então…*230',(3,1,2):'quem foi?*216',(4,0,1):'Você*240|respondeu?*200',(5,0,1):'Não podia?*200',
 (6,0,4):'Na Nigéria,*190|as mães*226|ensinam:*226',(6,5,8):'primeiro*226|vê quem*230|chamou.*236',(6,9,10):'Depois*240|responde.*220',(7,0,1):'Mas calma.*200',(7,2,6):'Pode ser*226|o sono*236|chegando.*216',(7,7,10):'Ou a*240|mediunidade*172|acordando.*200',
 (8,0,3):'Faz a sua*210|prece,*240',(8,4,7):'e conta*230|no terreiro.*182',(9,0,4):'Esse chamado*156|você pode*206|atender:*230',(9,5,8):'segue*240|o Meu Congá!*170',(10,0,1):'E você?*236',(10,2,2):'Respondeu?*200'}
LEG=[]
for (f,a_,b_),tx in LE.items():
    i_=a_
    for c_ in tx.split('|'):
        c_,tam=c_.split('*');n_=len(c_.split());a=W(f,i_)-.03;i_+=n_;z=W(f,i_)-.03 if i_<=b_ else E(f,b_)+.24
        if i_<=b_ and z-E(f,i_-1)>.40:z=E(f,i_-1)+.26
        z=min([z]+[c for c in CORT if E(f,i_-1)-.06<=c<z]);(f,a_,b_) not in MUDA and LEG.append((a,z,c_,COR[QUEM[f]],int(tam),1530))
    assert i_==b_+1,(f,i_)
LEG=[(a,min(z,LEG[k+1][0]) if k+1<len(LEG) else z,*r) for k,(a,z,*r) in enumerate(LEG)];LI=[legenda(x[2],x[3],x[4]) for x in LEG]
for f,F in enumerate(FALAS):assert sorted(w for (g,a,b) in LE if g==f for w in range(a,b+1))==list(range(len(F))),('legenda',f)
from entrega import arroba
_ar=np.array(arroba(o)).astype('float32')[:260];AR=(_ar[...,:3]*_ar[...,3:]/255,1-_ar[...,3:]/255)
exec(open(o+'/cenas_c.py',encoding='utf8').read())
