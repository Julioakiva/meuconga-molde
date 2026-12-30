# "Que cor eu uso na virada?": a moça ruiva troca o vestido de cor, e o Ogã conta de quem é cada uma
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image,ImageDraw
o=sys.argv[1];sys.path.insert(0,o);SC='/tmp/claude-0/s/549310663634/scratchpad/'
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_cor as TN
from tempo_cor import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES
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
_B=np.load(o+'/banho.npz');_M=np.load(o+'/macumba.npz');PE={k[2:]:_B[k] for k in _B.files if k.startswith('f_')};PE.update({k[2:]:_M[k] for k in _M.files if k.startswith('f_')});PE['rosa']=np.load(o+'/ere.npz')['f_rosa']
def _de(arq,ks):z=np.load(f'{o}/{arq}.npz');return {k:z[k].astype('float32') for k in ks}
X=_de('cor',np.load(o+'/cor.npz').files);X.update(_de('copo',('xis','bolha')));X.update(_de('tia',('coracao',)));X.update(_de('ere',('luz_pula','luz_ri','luz_pir','luz_pir1','bala0','bala1','bala2','bala3','bala4')));X.update(_de('banho',('sol',)));X.update(_de('cheiro',('traca',)));X.update(_de('mulambo',('moeda',)));X.update(_de('branco',('camisa','calca')));X['mao']=G.MAO
def chao(tl,n,t,giro=0,z=1.0,cx=540,cy=900,luz=1):
    g=math.radians(giro);z*=1.10;c,s=math.cos(g)*z,math.sin(g)*z;tl[:]=cv2.warpAffine(PE[n],np.float32([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if not isinstance(luz,(int,float)) or luz!=1:tl*=np.array(luz,'float32')
_il=open(SC+'iemanja/iemanja.py',encoding='utf8').read().split('\n');exec(_pega(_il,'halo'))
# ---------- cenários ----------
VIN=np.clip(1.08-.62*np.clip(np.hypot((xx-540)/760,(yy-930)/1240)-.35,0,1)**1.3,0,1)[...,None]
# ---------- pessoas ----------
CORES=('ouro','rosa','preto','onca','azul','vermelho','verde','lilas')
def _veste(): # em cada pose, uma versão do desenho para cada cor do vestido (boca fechada e aberta)
    r=np.load(o+'/desenhos/ruiva.npz');c=np.load(o+'/cor_ruiva.npz');V={}
    f=lambda b_,k:(r[b_].astype('float32')*(1-c[k][...,3:].astype('float32')/255)+c[k]).clip(0,255).round().astype('uint8')
    for q,p_,ks in(('animada','A_',CORES),('susto','S_',('preto','velho','rosa'))):
        L=[]
        for n,k in enumerate(ks):V[q,k]=2*n;L+=[f(q+'0',p_+k),f(q+'1',p_+k)]
        if q=='animada':V[q,'mask']=len(L);L.append(RV.VEST)
        RV.B[q][0].im=L
    return V
VE=_veste()
def rv(tl,q,cor,z,pos,t,i,b=None,luz=None,so=False,**k): # moça ruiva com o vestido da cor pedida
    x=RV.figura(q,VE[q,cor]+((BM[i] if b is None else b) if cor!='mask' else 0),z,pos,t,en=EN[min(i,N)] if b is None else 0,**k)
    if luz is not None:x=np.clip(x*np.append(np.array(luz,'float32'),1),0,255)
    if so:return x
    poe(tl,x)
def ogo(tl,q,b,z,foco,pos,t,i,giro=0,cab=0,**k):k.setdefault('luz',(1.0,.97,.96));ogao(tl,q,b,z,foco,pos,t,i,giro,cab,**k)
def exu(tl,b,z,pos,h=0,g=0,dy=0,giro=0,luz=None,brilho=1.): # Seu Tranca Rua de perto, com um fio de luz em volta
    x=G.exu_perto(b,z,(430,640),pos,h,g,dy,giro);halo(tl,x,(255,196,110),.95*brilho,40);poe(tl,G.tinge(x,luz))
def ampla(p):q=np.zeros((ALT,LARG,3),'float32');return q
# ---------- coisas ----------
exec(_pega(open(SC+'banho/banho.py',encoding='utf8').read().split('\n'),'vapor'))
def piso(tl,y,cor):y=int(y);tl[y:]=np.array(cor,'float32');cv2.line(tl,(0,y),(LARG,y+4),TINTA,11,cv2.LINE_AA)
_FT={}
def escrito(txt,tam,cor,nome='Kalam-Bold',borda=0,corb=(20,12,10)): # texto solto, guardado para não refazer
    k=(txt,tam,cor,nome,borda)
    if k not in _FT:f=FT(nome,tam);w=int(f.getlength(txt or ' '))+60+2*borda;im=Image.new('RGBA',(w,int(tam*1.7)),(0,0,0,0));d=ImageDraw.Draw(im);d.text((30+borda,tam*.85),txt,font=f,fill=(*cor,255),anchor='lm',stroke_width=borda,stroke_fill=(*corb,255));a=np.array(im).astype('float32');a[...,:3]*=a[...,3:]/255;_FT[k]=a
    return _FT[k]
def _campo(): # o campo de comentário
    f=Folha(960,210,77,2);f.forma(caixa(24,24,936,186,70),(255,252,244),13,mancha=.02,beira=.06);return f.pronta().astype('float32')
CAMPO=_campo()
from pecas_cor import cola4
def _cabide(cor,etq=True): # vestido no cabide, com a etiqueta de "?"; o gancho fica em (235,20)
    c=np.zeros((800,470,4),'float32');cola4(c,X['cabide'],235,109,1,0);cola4(c,X['v_'+cor],235,412,1,0);etq and cola4(c,X['etq'],322,520,.44,10);return c
def _limpo(): # o mesmo vestido remendado, agora branquinho
    b=np.ascontiguousarray(X['v_branco'].copy());f=Folha(110,104,33,2);f.forma(caixa(14,14,96,92,10),(96,140,196),6,mancha=.05,beira=.1);[f.pena([(18,34+20*k),(92,34+20*k)],4,cor=(238,240,250),afina=False,treme=.3) for k in range(3)];cola4(b,f.pronta(),250,400,1.,-10);return b
X['v_limpo']=_limpo()
ARA={k:_cabide(k) for k in('ouro','rosa','preto','azul','vermelho','verde','lilas','branco')};ARO=('azul','vermelho','branco','verde','lilas','rosa','ouro','preto')
def arara(tl,t,y,s=.62,x0=0,passo=196,vel=0,n=8,bal=5): # a arara de roupa; vel = quanto a fila anda
    cv2.line(tl,(-20,int(y+10*s)),(1100,int(y+10*s)),TINTA,int(30*s)+4,cv2.LINE_AA);cv2.line(tl,(-20,int(y+8*s)),(1100,int(y+8*s)),(176,184,200),int(16*s)+2,cv2.LINE_AA);W_=passo*n
    for k in range(n):x=(x0+k*passo+vel*t+passo)%W_-passo*.9;-240<x<1320 and cola(tl,ARA[ARO[k%8]],x,y,s,bal*math.sin(t*3.1+k*1.3),ancora=(235,20))
def _agua(): # três tons de água em faixas compridas, com o fio de tinta onde o tom muda
    r=np.random.default_rng(17);n=r.normal(size=(1024,1080)).astype('float32');n=cv2.GaussianBlur(np.concatenate([n,n,n],0),(0,0),sigmaX=8,sigmaY=95)[1024:2048];n+=.55*cv2.GaussianBlur(np.concatenate([r.normal(size=(1024,1080)).astype('float32')]*3,0),(0,0),sigmaX=20,sigmaY=150)[1024:2048]*1.6;n=(n-n.mean())/n.std();s_=lambda c,w=.10:np.clip((n-c)/w+.5,0,1)[...,None];c=np.array((70,160,190),'float32')*(1-s_(-.45))+np.array((134,206,222),'float32')*s_(-.45);c=c*(1-s_(.60))+np.array((250,254,250),'float32')*s_(.60);k=np.exp(-((n+.45)/.10)**2)[...,None]*.42+np.exp(-((n-.60)/.09)**2)[...,None]*.16;return c*(1-k)+np.array((16,70,100),'float32')*k
AGUA=_agua();X['pedras'][...,:3]*=np.array((.66,.62,.72),'float32')
def cachoeira(tl,t,luz=1.,ped=1): # a água dourada de Oxum
    h=AGUA.shape[0];d=int(t*1250)%h;tl[:]=np.concatenate([AGUA,AGUA,AGUA],0)[h-d:h-d+ALT]*luz;clareia(tl,540,800,640,(255,196,70),.42)
    if ped:poe(tl,X['pedras'])
    r=np.random.default_rng(6);B=[(-20+1120*(k+.5)/11+18*math.sin(t*5+k),1850+46*math.sin(t*6.5+k*2.1)-34*(k%2),92+44*r.random()) for k in range(11)]
    for dx,cor in((9,TINTA),(0,(255,252,238))):
        for x,y,q in B:cv2.circle(tl,(int(x*8),int(y*8)),int((q+dx)*8),cor,-1,cv2.LINE_AA,3)
    tl[1872:]=(255,252,238)
    for j in range(16):a_,b_,c_=r.random(3);v=(t*1.5+c_)%1;x=40+1000*a_+60*(b_-.5)*v;y=1770-300*b_*math.sin(math.pi*v);cv2.circle(tl,(int(x*8),int(y*8)),int((9+12*b_)*8)+30,TINTA,-1,cv2.LINE_AA,3);cv2.circle(tl,(int(x*8),int(y*8)),int((9+12*b_)*8),(255,252,238),-1,cv2.LINE_AA,3)
_RUA=np.load(o+'/pomba.npz')['rua'][...,:3];_kr=max(1080/_RUA.shape[1],1920/_RUA.shape[0])
_cm=np.zeros((ALT//2,LARG//2),'uint8');cv2.fillPoly(_cm,[np.round(np.array([(230,1920),(850,1920),(706,1500),(668,1312),(748,1200),(866,1092),(884,1074),(846,1074),(700,1128),(520,1226),(424,1330),(350,1500)])/2*16).astype('int32')],255,cv2.LINE_AA,4);CAM_=cv2.resize(cv2.GaussianBlur(_cm,(0,0),9),(LARG,ALT)).astype('float32')/255
def rua(tl,t,v,z=1.,cx=560,cy=1100): # v: 0 escura, 1 com o caminho aceso
    k=z*_kr;M=np.float32([[k,0,540-z*cx],[0,k,960-z*cy]]);tl[:]=cv2.warpAffine(_RUA,M,(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);tl*=np.array([lerp(a,b_,v) for a,b_ in((.26,1.02),(.28,.98),(.46,1.0))],'float32')
    m=cv2.warpAffine(CAM_,np.float32([[z,0,540-z*cx],[0,z,960-z*cy]]),(LARG,ALT));P_=lambda x,y:(540+(x-cx)*z,960+(y-cy)*z);u=np.clip((yy[...,None]-P_(0,1920-900*v*1.1)[1])/120,0,1)
    if v>.01:tl+=m[...,None]*u*np.array((255,196,88),'float32')*.62*min(1,v*3)
    for n,(x,y,r) in enumerate(((835,812,330),(798,985,150),(436,1180,200))):f=.25+.75*ss(.10+.22*n,.34+.22*n,v);X_,Y_=P_(x,y);clareia(tl,X_,Y_,r*z,(255,200,110),.62*f)
_tec=np.load(o+'/cor_ruiva.npz')['A_preto'][1800:2040,190:600];_a=_tec[...,3:].astype('float32')/255;TEC_=cv2.resize((_tec[...,:3].astype('float32')*1+np.array((23,22,28),'float32')*(1-_a)),(LARG,ALT),interpolation=cv2.INTER_CUBIC).clip(0,255)
def chuva(tl,t,ims,n,seed,v=900,s=.6,al=1.,y1=ALT+160): # coisas caindo do alto
    r=np.random.default_rng(seed)
    for k in range(n):a,b_,c,d=r.random(4);y=-160+((t*v*(.75+.5*c)+(y1+160)*d)%(y1+160));cola(tl,ims[k%len(ims)],20+1040*a+16*math.sin(t*3+k),y,s*(.7+.6*b_),k*50+(160+200*c)*t*(1 if k%2 else -1),al)
# ---------- letreiros ----------
TIT=placa('A COR DA SUA ROUPA\nTEM DONO!',120,(255,214,66));COM=placa('COMENTA A SUA COR!',118,(206,46,42),(255,248,232));INT=grito('?',330,(255,214,66),(40,30,90)).astype('float32');PERG=placa('E A SUA COR, DE QUEM É?',92,(255,214,66));CASA=escrito('cada casa tem as suas cores',58,(255,250,236),'Kalam-Bold',7);PAL=('azul','verde','vermelho','branco')
OURO=(255,211,77,255);LILAS=(232,214,255,255);COR=dict(M=LILAS,O=OURO)
# texto*tamanho, na ordem das palavras da fala
LE={(0,0,5):'Que cor eu uso*156|na virada?!*200',(1,0,4):'Cada cor*204|tem dono, moça!*148',(2,0,0):'Dourado!*224',(2,1,2):'Quero dinheiro!*150',(3,0,2):'É de Oxum,*196',(3,3,6):'a dona*216|do ouro!*222',(4,0,0):'Rosa!*250',(4,1,3):'Quero um amor!*158',(5,0,2):'É dos Erês!*190',(5,3,6):'Vai ganhar*196|é bagunça!*196',(6,0,1):'Preto não!*200',(6,2,3):'Dá azar!*222',(7,0,0):'Azar?*244',(7,1,3):'É de Exu,*210',(7,4,6):'que abre caminho!*138',(8,0,1):'E oncinha?!*188',(9,0,3):'Oncinha é*196|da sua…*216',(9,4,4):'tia!*280',(10,0,5):'E a roupa do*172|ano passado?*170',(11,0,2):'Lava*244|e agradece.*184',(11,3,6):'Orixá não*200|olha etiqueta.*158',(12,0,6):'E a sua cor,*180|de quem é?*196',(12,7,11):'Comenta,*218|que eu te conto!*144'}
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
exec(open(o+'/cenas_c.py',encoding='utf8').read())
