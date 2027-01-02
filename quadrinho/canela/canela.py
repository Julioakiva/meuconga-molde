# "Soprar canela na porta": a ruiva pergunta, o Ogã ensina os três passos; a canela não faz milagre, lembra do pedido; e a porta do fim se abre para quem a gente quer ver chegar
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image,ImageDraw
o=sys.argv[1];sys.path.insert(0,o);SC='/tmp/claude-0/s/549310663634/scratchpad/'
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_canela as TN
from tempo_canela import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,APERTA,SOPRA,ABRE
import flow,gente_m as G,ruiva as RV
from pecas_dificil import grito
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
_f=open(o+'/dificil.py',encoding='utf8').read().split('\n');_est=estrela;exec('\n'.join(l for l in _f if l.startswith(('amola=','pula=','yy8,'))))
_src='\n'.join(_f)
for _n in('estrela','clareia','flash','bate_em','quadrinho','solta','aneis','estoura'):exec(_pega(_f,_n))
exec(_src[_src.index('_c=dict(omE=(240,650)'):_src.index('# ---------- mãos no couro')])
_ri=np.load(o+'/oga_ri.npz');_m2=dict(_c,topo=(520,215),testa=(560,300),orelha=(420,390),queixo=(575,550),face=(640,420),gola=(520,610),dedo=(830,700),mao=(830,790),cotD=(875,960));OGA['terno']=flow.Boneco([_ri['me0'],_ri['me1']],1.7,_m2,_CB,(515,590));OGA['ri']=flow.Boneco([_ri['ri0'],_ri['ri1']],1.7,_m2,_CB,(515,590))
_ES=estrela;estrela=lambda tl,x,y,r,*a,**k:_ES(tl,x,y,r,*a,**k) if r>15 else None
_B=np.load(o+'/banho.npz');_M=np.load(o+'/macumba.npz');PE={k[2:]:_B[k] for k in _B.files if k.startswith('f_')};PE.update({k[2:]:_M[k] for k in _M.files if k.startswith('f_')});_P=np.load(o+'/porta.npz');PE['porta']=_P['pf'][...,:3]
def _de(arq,ks):z=np.load(f'{o}/{arq}.npz');return {k:z[k].astype('float32') for k in ks}
X=_de('mais',np.load(o+'/mais.npz').files);X.update(_de('erros',('e1','e2','e3')));X.update(_de('banho',('sol',)));X.update(_de('coluna',('puf',)));CS=_de('casa',np.load(o+'/casa.npz').files);MA=_de('maos',('cheia','vazia'));RF=np.load(o+'/ruiva_folha.npz');X['mao']=G.MAO
def chao(tl,n,t,giro=0,z=1.0,cx=540,cy=900,luz=1):
    g=math.radians(giro);z*=1.10;c,s=math.cos(g)*z,math.sin(g)*z;tl[:]=cv2.warpAffine(PE[n],np.float32([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if not isinstance(luz,(int,float)) or luz!=1:tl*=np.array(luz,'float32')
_il=open(SC+'iemanja/iemanja.py',encoding='utf8').read().split('\n');exec(_pega(_il,'halo'))
# ---------- cenários ----------
VIN=np.clip(1.08-.62*np.clip(np.hypot((xx-540)/760,(yy-930)/1240)-.35,0,1)**1.3,0,1)[...,None]
_cl=open(SC+'copo/copo.py',encoding='utf8').read().split('\n');ORO=np.array([255,222,140],'float32');exec(_pega(_cl,'poeira'));exec('\n'.join(l for l in _cl if l.startswith(('def _gran(','_GR='))));exec(_pega(_cl,'fofo'))
# ---------- pessoas ----------
P_F=dict(RV.P_A);[P_F.pop(k) for k in('gan','cabi','v1','v2','vE','vD')];P_F.update(fA=(196,996),fB=(748,1056),fC=(440,1300),fD=(420,1700),fE=(120,2040),fF=(690,2040));RU={}
for _n,_l in(('dia',('dia0','dia1')),('pedido',('pedido0','pedido1')),('perg',('perg0','perg1')),('olhos',('olhos',))):RU[_n]=flow.Boneco([RF[k] for k in _l],1.0,P_F,RV.CAB,(645,1050))
PAPEL=RF['papel'].astype('float32')
def ru(tl,q,z,pos,t,i,b=None,giro=0,cab=None,sobe=0.,dy=0,luz=None,so=False): # a ruiva com a folha: folha e mãos se mexem juntas
    en=EN[min(i,N)] if b is None else 0;s=math.sin;g=(1.2*s(t*2.1+.6) if cab is None else cab)-1.5*en;L=-34*sobe+4*s(t*2.6);m={k:(0,L) for k in('maoE','maoD','fA','fB','fC','fD','fE','fF')};m.update(cotE=(0,L*.5),cotD=(0,L*.4),cabE=(4*s(t*2.9),0),cabD=(4*s(t*2.9+.7),0));x=RU[q].desenha(BM[i] if b is None else b,z,(640,840),pos,giro,(g,0,dy-6*en),m,.0035*s(t*2.4))
    if luz is not None:x=np.clip(x*np.append(np.array(luz,'float32'),1),0,255)
    if so:return x
    poe(tl,x)
def ogo(tl,q,b,z,foco,pos,t,i,giro=0,cab=0,**k):k.setdefault('luz',(1.0,.97,.96));ogao(tl,q,b,z,foco,pos,t,i,giro,cab,**k)
# ---------- a porta ----------
PX0,PY0,PX1,PY1=190,300,890,1660;FOL=np.dstack([CS['folha'],np.full(CS['folha'].shape[:2],255,'float32')]);FOLE=FOL[:,::-1].copy();FH,FW=FOL.shape[:2]
def mat(z,cx,cy,x=540,y=960,g=0):g=math.radians(g);c,n=math.cos(g)*z,math.sin(g)*z;return np.array([[c,-n,x-c*cx+n*cy],[n,c,y-n*cx-c*cy],[0,0,1]],'float64')
def pt(M,x,y):v=M@np.array([x,y,1.]);return float(v[0]),float(v[1])
def pinta(tl,im,M,luz=1.):
    tl[:]=np.clip(cv2.warpAffine(im,M[:2].astype('float32'),(LARG,ALT),flags=cv2.INTER_LINEAR if M[0,0]<=1.2 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101),0,255)
    if not isinstance(luz,(int,float)) or luz!=1:tl*=np.array(luz,'float32')
def folha(tl,ab,M,dentro=0,luz=1.): # a folha da porta gira na dobradiça, em perspectiva: de fora abre para longe; vista de dentro, abre para perto
    if ab<=.002:return
    a=ab*math.radians(97 if dentro else 80);w=FW*math.cos(a);z_=FW*math.sin(a);k=2600/(2600+(-z_ if dentro else z_));X_=PX1-w if dentro else PX0+w;fx=540+(X_-540)*k;f0,f1=960+(PY0-960)*k,960+(PY1-960)*k;d=[[fx,f0],[PX1,PY0],[PX1,PY1],[fx,f1]] if dentro else [[PX0,PY0],[fx,f0],[fx,f1],[PX0,PY1]];inv=dentro and fx>PX1
    if inv:d=[d[1],d[0],d[3],d[2]]
    d=np.float32(d);src=np.float32([[0,0],[FW,0],[FW,FH],[0,FH]]);im_=(FOL if inv else FOLE) if dentro else FOL
    if abs(fx-(PX1 if dentro else PX0))<4:return
    H=cv2.getPerspectiveTransform(src,d);im=cv2.warpPerspective(im_,M@H,(LARG,ALT),flags=cv2.INTER_AREA);im[...,:3]*=(1-.42*math.sin(a)*(.6 if dentro else 1))*luz;L=(M@np.vstack([d.T,np.ones(4)]))[:2].T;poe(tl,np.clip(im,0,255));cv2.polylines(tl,[np.round(L*16).astype('int32')],True,(18,13,14),max(3,int(8*M[0,0])),cv2.LINE_AA,4)
def fora(tl,M,ab=1.,luz=1.):
    pinta(tl,CS['pf' if ab<=.002 else 'fora'],M,luz)
    if ab>.002 and M[0,0]>1.25: # de perto, o cômodo em tamanho maior
        x0,y0=pt(M,PX0,PY0);x1,y1=pt(M,PX1,PY1);a,b,c,d=max(0,math.ceil(x0)),max(0,math.ceil(y0)),min(LARG,int(x1)),min(ALT,int(y1));H=M@np.array([[.5,0,PX0],[0,.5,PY0],[0,0,1.]]);v=cv2.warpAffine(CS['dentro'],H[:2].astype('float32'),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);tl[b:d,a:c]=v[b:d,a:c]*np.array(luz,'float32')
    folha(tl,ab,M,0,luz if isinstance(luz,(int,float)) else 1.)
CEU=np.zeros((ALT,LARG,3),'float32');_v=np.linspace(0,1,ALT)[:,None,None];CEU[:]=np.array((255,206,116),'float32')*(1-_v)+np.array((255,244,206),'float32')*_v
def dentro(tl,M,ab=1.,luz=1.,sol=1.,t=0.,quem=None): # vista de dentro de casa: a claridade entra pela porta
    pinta(tl,CS['int_f' if ab<=.002 else 'int_a'],M,luz)
    if ab>.002:
        x0,y0=pt(M,PX0,PY0);x1,y1=pt(M,PX1,PY1+6);a,b,c,d=max(0,int(x0)),max(0,int(y0)),min(LARG,int(x1)),min(ALT,int(y1))
        if c>a and d>b:
            v=np.zeros_like(tl);v[b:d,a:c]=CEU[b:d,a:c]*(.55+.45*sol);cx,cy=pt(M,540,820)
            for k in range(12):w=2*math.pi*k/12+t*.10;P=np.array([(cx,cy),(cx+1800*math.cos(w),cy+1800*math.sin(w)),(cx+1800*math.cos(w+.22),cy+1800*math.sin(w+.22))]);m=np.zeros((ALT,LARG),'uint8');cv2.fillPoly(m,[np.round(P*16).astype('int32')],255,cv2.LINE_AA,4);v+=(cv2.GaussianBlur(m,(0,0),7).astype('float32')/255*26*sol)[...,None]*np.array((1.,.94,.7),'float32')
            if quem:quem(v)
            tl[b:d,a:c]=np.clip(v[b:d,a:c],0,255)
        folha(tl,ab,M,1,luz if isinstance(luz,(int,float)) else 1.)
_SI={}
def sombra(v,n,x,y,h,al=1.,t=0.): # a sombra de quem chega: n = 0 a avó, 1 rapaz, 2 moça, 3 senhor, 4 criança; (x,y) = pés
    if al<=.01:return
    if n not in _SI:a=(np.load(o+'/ere.npz')['luz_pula'] if n==4 else np.load(SC+'trancarua/cache/corrente.npz')[f'{n}00'])[...,3].astype('float32');a=np.where(a>150,255,0).astype('float32') if n==4 else a;ys,xs=np.where(a>60);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];_SI[n]=cv2.resize(a,(int(a.shape[1]*1500/a.shape[0]),1500),interpolation=cv2.INTER_AREA)
    a=_SI[n];hh,w=a.shape;q=np.zeros((hh+80,w+80,4),'float32');q[40:-40,40:-40,3]=a;b=cv2.GaussianBlur(q[...,3],(0,0),9);q[...,:3]=np.array((46,22,18),'float32')*(q[...,3:]/255);s=h/1500;g=np.dstack([np.full(b.shape+(3,),(255,236,170),'float32')*(b/255)[...,None],b]);cola(v,g,x,y,s*1.035,.5*math.sin(t*1.4),.75*al,ancora=(w/2+40,hh+40));cola(v,q,x,y,s,.5*math.sin(t*1.4),al,ancora=(w/2+40,hh+40))
# ---------- a canela no ar ----------
CLARO,SOMBRA,TRACO=(np.array(c,'float32') for c in((240,176,110),(178,100,48),(92,44,18)))
def bafo(tl,B,al=.97): # nuvem de gibi, na cor da canela
    B=[b for b in B if b[2]>1.5]
    if not B or al<=.02:return
    x0=max(0,int(min(x-r for x,y,r in B))-64);x1=min(LARG,int(max(x+r for x,y,r in B))+64);y0=max(0,int(min(y-r for x,y,r in B))-64);y1=min(ALT,int(max(y+r for x,y,r in B))+64)
    if x1-x0<8 or y1-y0<8:return
    W_,H_=x1-x0,y1-y0;m,c,l=(np.zeros((H_,W_),'uint8') for _ in range(3))
    for x,y,k in B:x-=x0;y-=y0;p=(int(x*8),int(y*8));cv2.circle(m,p,int((k+min(7,k*.4))*8),255,-1,cv2.LINE_AA,3);cv2.circle(c,p,int(k*8),255,-1,cv2.LINE_AA,3);cv2.circle(l,(int((x-k*.16)*8),int((y-k*.22)*8)),int(k*.74*8),255,-1,cv2.LINE_AA,3)
    f=lambda q,s=0:((cv2.GaussianBlur(q,(0,0),s) if s else q).astype('float32')/255)[...,None];M,C_,L_=f(m),f(c),f(l,5);q=tl[y0:y1,x0:x1];q*=1-M*al;q+=M*al*TRACO;k=C_*al;q*=1-k;q+=k*(SOMBRA*(1-L_)+CLARO*L_)
def po(tl,B,al=.95,t=0): # nuvem de pó: escura por baixo, luz por cima
    fofo(tl,B,al,(176,98,46),(44,32,22),t);fofo(tl,[(x-r*.10,y-r*.20,r*.72) for x,y,r in B],al*.80,(232,160,96),(40,36,30),t+2)
def corrente_(tl,P,t,t0,dur=1.1,n=20,passo=.035,r0=16,r1=70,al=.95,seed=2,amp=30): # nuvenzinhas que correm por um caminho
    Q=curva(P,False,16);r=np.random.default_rng(seed);B=[]
    for k in range(n):
        f,g=r.random(2);u=(t-t0-passo*k)/dur
        if 0<u<1:j=(1-(1-u)**1.7)*(len(Q)-1);a=int(j);x,y=Q[min(a,len(Q)-1)];B.append((x+amp*(f-.5)*2*u,y+amp*(g-.5)*2*u,lerp(r0,r1,u)*(.7+.5*f)*min(1,u/.10)*min(1,(1-u)/.22)))
    po(tl,B,al,t)
def graos(tl,t,t0,P,n=90,dur=1.3,v=1.,seed=5,cor=((186,108,52),(240,176,110),(122,62,28)),esp=120,r=(2,6)): # grãozinhos soltos pelo mesmo caminho
    Q=curva(P,False,16);g=np.random.default_rng(seed)
    for k in range(n):
        a,b,c_,d=g.random(4);u=(t-t0-.55*a)/(dur*(.7+.6*b))
        if 0<u<1:j=(1-(1-u)**1.6)*(len(Q)-1);x,y=Q[min(int(j),len(Q)-1)];x+=(c_-.5)*2*esp*u;y+=(d-.5)*2*esp*u+60*u*u;cv2.circle(tl,(int(x*8),int(y*8)),int((r[0]+(r[1]-r[0])*b)*8),cor[k%3],-1,cv2.LINE_AA,3)
def selo(tl,t,n,t0,x=176,y=420,s=.86):
    e=t-t0
    if e>-.02:solta(tl,X[f'e{n}'],t,t0,x,y,s,-6+2*math.sin(t*3),.9,10)
def papel_(tl,im,x,y,s,g,al=1.):
    h,w=im.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),-g,s);M[0,2]+=x+16-w/2;M[1,2]+=y+22-h/2;m=cv2.warpAffine(im[...,3],M,(LARG,ALT),flags=cv2.INTER_LINEAR);m=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(LARG//4,ALT//4)),(0,0),4),(LARG,ALT))[...,None]/255*.42*al;tl*=1-m;cola(tl,im,x,y,s,g,al)
_mac=open(SC+'macumba/macumba.py',encoding='utf8').read();exec(_mac[_mac.index('def _cartao(foi)'):_mac.index('@plano\ndef segue(')])
def cartao(tl,t,a,x=540,y=452,k=1.,h=(0,0)): # o cartão do canal: aperta em a e vira SEGUINDO
    e=t-a;foi=e>=0;ap=math.exp(-max(0,e)/.07) if foi else 0;z=(1-.035*ap)*k;foi and clareia(tl,x,y+18,560,(200,255,190),.34*math.exp(-e/.30));z>.02 and cola(tl,CART[int(foi)],x+h[0],y+h[1]*.5,z,-1.5+1.2*math.sin(t*3)+2.2*ap)
    if foi and e<.7:
        for j in range(3):aneis(tl,e-.05*j,x+266,y+128,(255,250,236),60,1500,.34)
        for j in range(10):w=2*math.pi*j/10+.3;r=370+300*sai(e/.55);s=1-ss(.35,.62,e);s>0 and estrela(tl,x+r*1.05*math.cos(w),y+10+r*.66*math.sin(w),50*s,20*j)
def dedo(tl,t,a,x=806,y=578): # o dedo vem da direita, encosta no botão e volta um pouco
    e=t-a;ap=math.exp(-max(0,e)/.07) if e>=0 else 0;G_=-50;S_=1.72;tx=lerp(1400,x,sai((e+.42)/.22));ty=y+40*(1-ss(-.13,-.01,e))-6*ap;tx+=30*(1-ss(-.13,-.01,e))+(46*ss(.16,.40,e) if e>=0 else 0);ty+=46*ss(.16,.40,e) if e>=0 else 0;c,s=math.cos(math.radians(G_)),math.sin(math.radians(G_));vx,vy=18.7*S_,-170*S_
    e>-.44 and cola(tl,X['mao'],tx-(vx*c-vy*s),ty-(vx*s+vy*c),S_,G_,ancora=G.MAOC)
# ---------- letreiros ----------
VM,CR,VD=(206,46,42),(255,248,232),(38,128,74)
TIT=placa('DIA PRIMEIRO:\nSOPRAR CANELA!',136,(255,214,66));LONGE=placa('LONGE DO ROSTO',96,VM,CR);PERG=placa('QUEM VOCÊ QUER VER\nENTRAR POR ELA?',112,(255,214,66));SALVA=placa('SALVA PRO PRÓXIMO MÊS',90,VM,CR);MANDA=placa('MANDA PRA QUEM VAI SOPRAR',80,VD,CR)
OURO=(255,211,77,255);BRANCO=(255,250,240,255);COR=dict(M=BRANCO,O=OURO)
# texto*tamanho, na ordem das palavras da fala
LE={(0,0,3):'Hoje é dia de*156@4',(0,4,5):'soprar canela?*150',(1,0,0):'É.*250',(1,1,3):'Todo dia*216|primeiro.*220',(1,4,5):'Faz assim.*204',(2,0,0):'Um:*250',(2,1,5):'canela em pó*168|na mão.*226',(3,0,0):'Dois:*250',(3,1,2):'na porta,*214',(3,3,7):'virada pra*200|dentro de casa.*146',(4,0,0):'Três:*250',(4,1,6):'pensa*236|no que quer*196|que entre.*204',(4,7,8):'E sopra.*216',(5,0,3):'Segue o Meu Congá,*112',(5,4,9):'que o ano só*180|está começando.*142',(6,0,3):'E o dinheiro vem?*128',(7,0,3):'Canela não*200|faz milagre.*182',(7,4,10):'Ela te lembra*164|do que*226|você pediu.*194',(8,0,6):'O pó fica*216|no chão*226|até amanhã.*190',(8,7,9):'Passou por ele,*146',(8,10,10):'lembrou.*216',(9,0,4):'E isso é*216|da Umbanda?*184',(10,0,2):'É do povo.*206',(10,3,6):'Quem tem fé,*178|faz.*250',(11,0,6):'Mas porta*216|não é só*216|pra dinheiro.*170',(12,0,4):'Quem você*204|quer ver*216|entrar*230',(12,5,8):'por ela*226|este ano?*204'}
LEG=[]
for (f,a_,b_),tx in LE.items():
    i_=a_
    for c_ in tx.split('|'):
        c_,_,q_=c_.partition('@');c_,tam=c_.split('*');n_=int(q_) if q_ else len(c_.split());a=W(f,i_)-.03;i_+=n_;z=W(f,i_)-.03 if i_<=b_ else E(f,b_)+.24
        if i_<=b_ and z-E(f,i_-1)>.40:z=E(f,i_-1)+.26
        z=min([z]+[c for c in CORT if E(f,i_-1)-.06<=c<z]);LEG.append((a,z,c_,COR[QUEM[f]],int(tam),1530))
    assert i_==b_+1,(f,i_)
LEG=[(a,min(z,LEG[k+1][0]) if k+1<len(LEG) else z,*r) for k,(a,z,*r) in enumerate(LEG)];LEG[0]=(0.,*LEG[0][1:]);LI=[legenda(x[2],x[3],x[4]) for x in LEG]
for f,F in enumerate(FALAS):assert sorted(w for (g,a,b) in LE if g==f for w in range(a,b+1))==list(range(len(F))),('legenda',f)
from entrega import arroba
_ar=np.array(arroba(o)).astype('float32')[:260];AR_=(_ar[...,:3]*_ar[...,3:]/255,1-_ar[...,3:]/255)
exec(open(o+'/cenas_c.py',encoding='utf8').read())
