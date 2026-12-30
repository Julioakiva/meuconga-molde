# "Banho da virada": Preto-Velho ensina o banho em cinco passos e avisa que arruda com sol queima a pele (vídeo de ensinar, sério)
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image,ImageDraw
o=sys.argv[1];sys.path.insert(0,o);SC='/tmp/claude-0/s/549310663634/scratchpad/'
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_banho as TN
from tempo_banho import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,XIS,APAGA,TAMPA
import flow,gente_i as G,moca_nova as MN,vovo as VV
from pecas_dificil import grito
# ---------- voz e boca ----------
_wv=wave.open(TN.AUD+'conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 else float(_rm[min(len(_rm)-1,int(a*100))])
fala_=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-4),d=b-a) for f,F in enumerate(FALAS) if QUEM[f]==q for p,a,b in F],lambda t:fala_(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(len(FALAS))) else 0,N+2)
BM,BV=_bocas('M'),_bocas('V');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N+2)],np.hanning(9)/np.hanning(9).sum(),'same')
BV=[1 if i<5 else b for i,b in enumerate(BV)] # o primeiro quadro já fala
# ---------- efeitos que já existem ----------
def _pega(L,n):
    j=next(j for j,l in enumerate(L) if l.startswith(f'def {n}('));k=j+1
    while k<len(L) and L[k].startswith(' '):k+=1
    return '\n'.join(L[j:k])
_f=open(o+'/dificil.py',encoding='utf8').read().split('\n');_est=estrela;exec('\n'.join(l for l in _f if l.startswith(('amola=','pula=','yy8,'))))
for _n in('estrela','clareia','flash','quadrinho','solta','aneis'):exec(_pega(_f,_n))
_ES=estrela;estrela=lambda tl,x,y,r,*a,**k:_ES(tl,x,y,r,*a,**k) if r>15 else None
_B=np.load(o+'/banho.npz');_M=np.load(o+'/macumba.npz');PE={k[2:]:_B[k] for k in _B.files if k.startswith('f_')};PE.update({n:_M['f_'+n] for n in('azul','mel','ceu','ouro')})
X={k:_B[k].astype('float32') for k in _B.files if not k.startswith('f_')};_R=np.load(o+'/receita.npz');X.update({k:_R[k].astype('float32') for k in _R.files})
X.update({k:_M[k].astype('float32') for k in('fogo0','fogo1','fogo2','bacia')});X['jarra']=np.load(o+'/sal.npz')['jarra'].astype('float32');_c=np.load(o+'/copo.npz');X['xis']=_c['xis'].astype('float32');X['bolha']=_c['bolha'].astype('float32');X['petala']=np.load(o+'/iemanja.npz')['petala'].astype('float32')
def chao(tl,n,t,giro=0,z=1.0,cx=540,cy=900,luz=1):
    g=math.radians(giro);z*=1.10;c,s=math.cos(g)*z,math.sin(g)*z;tl[:]=cv2.warpAffine(PE[n],np.float32([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if not isinstance(luz,(int,float)) or luz!=1:tl*=np.array(luz,'float32')
_ie=open(SC+'iemanja/iemanja.py',encoding='utf8').read();exec(_ie[_ie.index('# ---------- a praia ----------'):_ie.index('# ---------- pessoas ----------')]);_il=_ie.split('\n')
for _n in('halo','petalas_'):exec(_pega(_il,_n))
_tl=open(SC+'tia/tia.py',encoding='utf8').read();exec(_tl[_tl.index("CORF=(("):_tl.index('FL=((150,430')])
# ---------- cenários ----------
_te=cv2.resize(np.array(Image.open(o+'/terreiro-orixas.png').convert('RGB')),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC).astype('float32');TERB=cv2.GaussianBlur(_te,(0,0),9)
def terreiro(tl,z=1.,cx=756,cy=1344,x=540,y=960,luz=1.,des=0):
    k=z*1080/1512;tl[:]=cv2.warpAffine(TERB if des else _te,np.float32([[k,0,x-k*cx],[0,k,y-k*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if not isinstance(luz,(int,float)) or luz!=1:tl*=np.array(luz,'float32')
VIN=np.clip(1.08-.62*np.clip(np.hypot((xx-540)/760,(yy-930)/1240)-.35,0,1)**1.3,0,1)[...,None]
# ---------- pessoas ----------
_br=np.load(o+'/braco.npz');_p=MN.POSE['arranca'];BRACO=flow.Boneco([_br['limpo'],_br['verm'],_br['bolha']],MN.K,_p['pts'],_p['cab'],_p['piv'])
def mo(tl,q,z,pos,t,i,b=None,giro=0,dy=0,luz=None,so=False,**k):
    en=EN[min(i,N)] if b is None else 0;x=MN.figura(q,BM[i] if b is None else b,z,pos,giro,dy-9*en*z,t,**k)
    if luz is not None:x=np.clip(x*np.append(np.array(luz,'float32'),1),0,255)
    if so:return x
    poe(tl,x)
def braco(tl,z,pos,t,verm=0.,bolha=0.,treme=0.,luz=None): # a moça olhando o braço; verm e bolha de 0 a 1
    p=_p;k=z*p['e'];m=dict(rabo=(5*math.sin(t*3.1),0),mao=(3*math.sin(t*2.2),2*math.sin(t*2.7)),rab2=(9*math.sin(t*2+1),0));f=lambda j:BRACO.desenha(j,k,p['c'],(pos[0]+treme*math.sin(t*47),pos[1]),0,(1.0*math.sin(t*1.7),0,0),m,.004*math.sin(t*2.6));x=f(0 if verm<.01 else 1)
    if .01<=verm<.99:x=f(0)*(1-verm)+x*verm
    if bolha>.01:x=x*(1-bolha)+f(2)*bolha
    if luz is not None:x=np.clip(x*np.append(np.array(luz,'float32'),1),0,255)
    poe(tl,np.clip(x,0,255))
def pv(tl,q,z,pos,t,i,b=None,giro=0,cab=0,mao=0,dy=0,luz=None,so=False):
    x=VV.figura(q,BV[i] if b is None else b,z,pos,giro,cab,mao,t,EN[min(i,N)] if b is None else 0,dy)
    if luz is not None:x=np.clip(x*np.append(np.array(luz,'float32'),1),0,255)
    if so:return x
    poe(tl,x)
_co=np.load(SC+'trancarua/cache/corrente.npz');POVO={}
for _k in _co.files:
    _v=_co[_k];_h,_w=_v.shape[:2];POVO[_k]={n:(_v if n==1 else cv2.resize(_v,(max(1,int(_w*n)),max(1,int(_h*n))),interpolation=cv2.INTER_AREA)) for n in(1.,.5,.25,.125)}
def pessoa(tl,p,x,y,h,t,b=None,mao=None,anda=0.,esp=False,giro=0,luz=None,al=1.):
    m=int((t*2.9+p*.53)%1>.42) if b is None else b;c=int((t*3.4+p*.37)%1>.5) if mao is None else mao;D_=POVO[f'{int(p)%4}{c}{m}'];z=h/D_[1.].shape[0];n=next(q for q in(.125,.25,.5,1.) if q>=z*.98 or q==1.);im=D_[n].astype('float32')
    if luz is not None:im=np.clip(im*np.append(np.array(luz,'float32'),1),0,255)
    a=t*7.2+p*1.7;hh,w=im.shape[:2];cola(tl,im,x+anda*.009*h*math.sin(a),y-anda*abs(math.sin(a))*.014*h,z/n,giro+anda*1.5*math.sin(a),al,-1 if esp else 1,1,ancora=(w/2,hh))
# ---------- água, vapor e folhas ----------
_r=np.random.default_rng(31);_ng=cv2.GaussianBlur(np.tile(cv2.resize(_r.normal(size=(24,300)).astype('float32'),(LARG,ALT),interpolation=cv2.INTER_CUBIC),(1,1)),(0,0),1.);_fd=np.clip(np.arange(ALT)/200.,0,1)[:,None].astype('float32');FIOS=_ng*_fd+np.roll(_ng,900,0)*(1-_fd)
def fios(t,v=900,lim=.35):y=int(t*v)%ALT;return np.clip((np.roll(FIOS,y,0)-lim)*2.2,0,1) # fios de água escorrendo
def vapor(tl,x,y,t,n=4,alto=420,larg=200,f=.55,seed=0): # fumacinha da água quente
    B=np.zeros((ALT//2,LARG//2),'uint8')
    for k in range(n):
        u=(t*.55+k/n+seed*.13)%1;x0=x+(k-(n-1)/2)*larg/max(1,n-1)*1.0;P=[(x0+26*math.sin(s*5+t*3+k*2)*(.3+s),y-alto*(u*.55+s*.45)) for s in np.linspace(0,1,14)];cv2.polylines(B,[np.round(np.array(P)/2*16).astype('int32')],False,int(255*math.sin(math.pi*u)),int(9+7*u),cv2.LINE_AA,4)
    q=cv2.resize(cv2.GaussianBlur(B,(0,0),3.2),(LARG,ALT),interpolation=cv2.INTER_LINEAR).astype('float32')[...,None]/255*f;tl*=1-q;tl+=q*250
CHA=(160,196,98);AGU=(150,214,236)
def jato(tl,P,w0,w1,t,cor=CHA,borda=9): # água caindo: P = caminho; brilho correndo por dentro
    P=np.array(P,float);n=len(P);g=np.gradient(P,axis=0);nn=np.c_[-g[:,1],g[:,0]]/(np.hypot(*g.T)[:,None]+1e-6);w=np.linspace(w0,w1,n)*(1+.10*np.sin(np.arange(n)*.9-t*26));Q=np.r_[P+nn*w[:,None]/2,(P-nn*w[:,None]/2)[::-1]];q=[np.round(Q*16).astype('int32')];cv2.polylines(tl,q,True,TINTA,borda,cv2.LINE_AA,4);cv2.fillPoly(tl,q,cor,cv2.LINE_AA,4)
    for k in range(3):a=((t*3.2+k/3)%1)*(n-5);i0=int(a);R_=P[i0:i0+5]-nn[i0:i0+5]*w[i0:i0+5,None]*(.22-.2*k);cv2.polylines(tl,[np.round(R_*16).astype('int32')],False,tuple(min(255,v+58) for v in cor),max(3,int(w0*.14)),cv2.LINE_AA,4)
def respingo(tl,e,x,y,n,seed,cor=AGU,v=900,s=1.):
    r=np.random.default_rng(seed)
    for k in range(n):
        a=math.pi*(1.12+.76*r.random());q=(.5+.7*r.random())*v;X_=x+math.cos(a)*q*e;Y_=y+math.sin(a)*q*e+1500*e*e;R_=(7+10*r.random())*s
        if e>0 and Y_<ALT+20:cv2.circle(tl,(int(X_*8),int(Y_*8)),int((R_+4)*8),TINTA,-1,cv2.LINE_AA,3);cv2.circle(tl,(int(X_*8),int(Y_*8)),int(R_*8),cor,-1,cv2.LINE_AA,3)
def bolhas(tl,t,L,cor=(236,248,252)): # (x,y,raio) bolhas da fervura
    for x,y,r in L:
        if r>2:c=(int(x*8),int(y*8));cv2.circle(tl,c,int((r+3)*8),(40,70,90),-1,cv2.LINE_AA,3);cv2.circle(tl,c,int(r*8),cor,-1,cv2.LINE_AA,3);cv2.circle(tl,(int((x-r*.3)*8),int((y-r*.3)*8)),int(r*.3*8),(255,255,255),-1,cv2.LINE_AA,3)
FO=[X[k] for k in('sl0','sm0','sl1','sm1')];AR=[X['sa0'],X['sa1']]
def caem(tl,t,L,n,seed,vel=520,esc=(.6,1.1),y0=-140,al=1.,x0=0,x1=1080): # folhas caindo mansas
    r=np.random.default_rng(seed)
    for k in range(n):a,b,c,d=r.random(4);cola(tl,L[k%len(L)],x0+a*(x1-x0)+40*math.sin(t*1.9+k),(b*2200+t*vel*(.7+.6*c))%2200+y0,lerp(*esc,c),d*360+t*(70 if k%2 else -70),al)
def panela(tl,x,y,s,t,conteudo,ferve=0.,folhas=(),giro=0,sobe=0): # conteudo = 'agua' ou 'cha' (ou mistura 0..1)
    cola(tl,X['pan_tras'],x,y,s,giro);k=conteudo;cola(tl,X['pan_agua']*(1-k)+X['pan_cha']*k,x,y+sobe,s,giro)
    if ferve>.02:
        r=np.random.default_rng(3)
        for j in range(16):a,b,c,d=r.random(4);u=(t*(1.5+c)+d)%1;R_=(7+15*b)*math.sin(math.pi*u)*ferve;bolhas(tl,t,[(x+(a-.5)*470*s,y+(-134+(b-.5)*52)*s-6*u,R_*s)])
    for f in folhas:cola(tl,*f)
    cola(tl,X['pan_frente'],x,y,s,giro)
# ---------- letreiros ----------
TIT=placa('ARRUDA + SOL =\nQUEIMADURA!',124,(255,214,66));SALVA=placa('SALVA PRA FAZER\nNO DIA 31!',112,(206,46,42),(255,248,232));PERG=placa('QUAL ERVA VOCÊ\nVAI USAR? COMENTA!',104);DEZ=placa('10 MINUTOS',138,(255,252,244));MORNO=placa('MORNO, NUNCA QUENTE!',92,(255,252,244),(176,40,20));PESC=placa('DO PESCOÇO PRA BAIXO',98,(255,252,244),(24,96,60));SEMT=placa('SEM TOALHA',124,(255,252,244));NAL=placa('ALECRIM',92,(255,252,244),(24,86,52));NMA=placa('MANJERICÃO',92,(255,252,244),(24,86,52));INT=grito('?',330,(255,214,66),(40,90,60)).astype('float32')
OURO=(255,211,77,255);BRANCO=(255,250,240,255);COR=dict(M=BRANCO,V=OURO)
# texto*tamanho, na ordem das palavras da fala
LE={(0,0,5):'Vai pra praia*168|no dia primeiro?*140',(0,6,12):'Nada de banho*158|de arruda*206|na virada.*190',(1,0,5):'Arruda com sol*156|queima a pele.*158',(1,6,6):'Mancha,*214',(1,7,10):'e dá até bolha.*160',(2,0,6):'E que ervas*184|eu posso usar, vô?*122',(3,0,0):'Alecrim*214',(3,1,2):'e manjericão.*170',(3,3,4):'Faz assim.*200',(4,0,0):'Um:*220',(4,1,5):'toma o seu*184|banho normal.*166',(5,0,0):'Dois:*216',(5,1,3):'ferve a água,*170',(5,4,4):'desliga,*214',(5,5,9):'põe as ervas*172|e tampa.*210',(6,0,0):'Três:*216',(6,1,1):'coa,*224',(6,2,3):'espera amornar,*146',(6,4,9):'e joga do pescoço*130|pra baixo.*200',(7,0,2):'E na cabeça?*178',(8,0,2):'Cabeça é sagrada.*132',(8,3,7):'Só com o*200|seu terreiro.*180',(9,0,0):'Quatro:*212',(9,1,5):'deixa o corpo*166|secar sozinho.*158',(10,0,0):'Cinco:*214',(10,1,5):'devolve as folhas*134|pra terra,*204',(10,6,7):'e agradece.*192',(11,0,8):'Manda pra quem*152|vai passar a virada*122|na praia.*206'}
LEG=[]
for (f,a_,b_),tx in LE.items():
    i_=a_
    for c_ in tx.split('|'):
        c_,_,q_=c_.partition('@');c_,tam=c_.split('*');n_=int(q_) if q_ else len(c_.split());a=W(f,i_)-.03;i_+=n_;z=W(f,i_)-.03 if i_<=b_ else E(f,b_)+.24
        if i_<=b_ and z-E(f,i_-1)>.40:z=E(f,i_-1)+.26
        z=min([z]+[c for c in CORT if E(f,i_-1)-.06<=c<z]);LEG.append((a,z,c_,COR[QUEM[f]],int(tam),1530))
    assert i_==b_+1,(f,i_)
LEG=[(a,min(z,LEG[k+1][0]) if k+1<len(LEG) else z,*r) for k,(a,z,*r) in enumerate(LEG)];LI=[legenda(x[2],x[3],x[4]) for x in LEG]
for f,F in enumerate(FALAS):assert sorted(w for (g,a,b) in LE if g==f for w in range(a,b+1))==list(range(len(F))),('legenda',f)
from entrega import arroba
_ar=np.array(arroba(o)).astype('float32')[:260];AR_=(_ar[...,:3]*_ar[...,3:]/255,1-_ar[...,3:]/255)
exec(open(o+'/cenas_b.py',encoding='utf8').read())
