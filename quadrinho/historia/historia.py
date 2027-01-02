# "As feridas viraram pipoca": a história de Obaluaê, contada pelo Ogã para a moça ruiva
import sys,json,math,os,wave,numpy as np,cv2
import gente_m as GM
from PIL import Image
o=sys.argv[1];sys.path.insert(0,o)
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_h as TN
from tempo_h import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,APERTA
import flow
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
_e=np.load(o+'/ere.npz');PE['rosa']=_e['f_rosa'];_p=np.load(o+'/pomba.npz')
_Y=np.load(o+'/cheiro.npz');X={k:_Y[k].astype('float32') for k in _Y.files};X.update({k:_e[k].astype('float32') for k in('luz_ri','luz_pula','hi0','hi1','bala0','bala1','bala2','bala3','bala4')});X.update({k:_p[k].astype('float32') for k in('pet0','pet1','pet2','pet3','pet4')});X.update({k:_Z[k].astype('float32') for k in('fum','puf','fogo0','fogo1','fogo2')})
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
# ---------- cartão de seguir ----------
_mac=open(SC+'macumba/macumba.py',encoding='utf8').read();exec(_mac[_mac.index('def _cartao(foi)'):_mac.index('@plano\ndef segue(')])
def cartao(tl,t,a,x=540,y=452,k=1.,h=(0,0)): # o cartão do canal: aperta em a e vira SEGUINDO
    e=t-a;foi=e>=0;ap=math.exp(-max(0,e)/.07) if foi else 0;z=(1-.035*ap)*k;foi and clareia(tl,x,y+18,560,(200,255,190),.34*math.exp(-e/.30));z>.02 and cola(tl,CART[int(foi)],x+h[0],y+h[1]*.5,z,-1.5+1.2*math.sin(t*3)+2.2*ap)
    if foi and e<.7:
        for j in range(3):aneis(tl,e-.05*j,x+266,y+128,(255,250,236),60,1500,.34)
        for j in range(10):w=2*math.pi*j/10+.3;r=370+300*sai(e/.55);s=1-ss(.35,.62,e);s>0 and estrela(tl,x+r*1.05*math.cos(w),y+10+r*.66*math.sin(w),50*s,20*j)
def dedo(tl,t,a,x=806,y=578): # o dedo vem da direita, encosta no botão e volta um pouco
    e=t-a;ap=math.exp(-max(0,e)/.07) if e>=0 else 0;G_=-50;S_=1.72;tx=lerp(1400,x,sai((e+.42)/.22));ty=y+40*(1-ss(-.13,-.01,e))-6*ap;tx+=30*(1-ss(-.13,-.01,e))+(46*ss(.16,.40,e) if e>=0 else 0);ty+=46*ss(.16,.40,e) if e>=0 else 0;c,s=math.cos(math.radians(G_)),math.sin(math.radians(G_));vx,vy=18.7*S_,-170*S_
    e>-.44 and cola(tl,X['mao'],tx-(vx*c-vy*s),ty-(vx*s+vy*c),S_,G_,ancora=GM.MAOC)
# ---------- letreiros ----------
OURO=(255,211,77,255);BRANCO=(255,250,240,255);LARANJA=(255,190,110,255);COR=dict(M=BRANCO,O=LARANJA);MUDA={(0,0,4),(13,2,7)} # no começo e no fim a placa já diz a frase
LE={(0,0,4):'Ninguém quis dançar*120|com ele.*206',(1,0,1):'Com quem?*226',(2,0,0):'Obaluaê.*226',(2,1,3):'Conta a tradição*146',(2,4,8):'que era festa*180|dos Orixás,*200',(2,9,11):'e ele ficou*206',(2,12,14):'parado na porta.*150',
 (3,0,4):'Por que ele*206|não entrava?*192',(4,0,0):'Vergonha.*230',(4,1,3):'O corpo dele*190',(4,4,7):'era coberto*206|de feridas.*206',(5,0,1):'Ogum viu.*230',(5,2,6):'Fez uma roupa*176|de palha,*230',(5,7,8):'cobriu ele*216',(5,9,10):'e disse:*230',(5,11,11):'entra.*240',
 (6,0,1):'Ele entrou.*210',(6,2,4):'E mesmo assim,*160',(6,5,7):'ninguém*236|chegou perto.*176',(7,0,3):'Até que*236|Iansã foi.*220',(7,4,5):'E soprou.*230',(8,0,2):'A palha subiu.*166',(8,3,5):'As feridas*216|pularam*240',(8,6,8):'do corpo dele.*164',(8,9,11):'E viraram*226|pipoca.*240',
 (9,0,3):'E debaixo*226|da palha?*226',(10,0,1):'Só luz.*240',(10,2,7):'Era o mais bonito*136|da festa.*230',(11,0,5):'Por isso*230|a pipoca é dele.*146',(11,6,10):'É a ferida*210|que sarou.*216',(12,0,3):'Segue*236|o Meu Congá,*172',(12,4,8):'que aqui ninguém*140|dança sozinho.*164',(13,0,1):'E você?*236',(13,2,7):'Qual ferida sua*150|já virou pipoca?*140'}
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
exec(open(o+'/cenas_h.py',encoding='utf8').read())
