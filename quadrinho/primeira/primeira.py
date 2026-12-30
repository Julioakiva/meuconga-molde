# "A primeira palavra de 2027": o rapaz grita feliz, o Ogã manda esperar, e quem abre o portão do ano é Exu
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image,ImageDraw
o=sys.argv[1];sys.path.insert(0,o);SC='/tmp/claude-0/s/549310663634/scratchpad/'
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_primeira as TN
from tempo_primeira import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,CLEC,ABRE
import flow,gente_m as G,rapaz as RP,olhos_rapaz;olhos_rapaz.poe_nos(RP.B)
from pecas_dificil import grito
# ---------- voz e boca ----------
_wv=wave.open(TN.AUD+'conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 else float(_rm[min(len(_rm)-1,int(a*100))])
fala_=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-4),d=b-a) for f,F in enumerate(FALAS) if QUEM[f]==q for p,a,b in F],lambda t:fala_(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(len(FALAS))) else 0,N+2)
BR,BO=_bocas('R'),_bocas('O');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N+2)],np.hanning(9)/np.hanning(9).sum(),'same')
BR=[1 if i<5 else b for i,b in enumerate(BR)] # o primeiro quadro já fala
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
X=_de('erros',np.load(o+'/erros.npz').files);X.update(_de('mulambo',('lixo',)));X.update(_de('dificil',[f'cha{k}' for k in range(6)]+[f'vel{k}' for k in range(3)]));X.update(_de('natal',('mes0',)));X.update(_de('tia',('coracao',)));X.update(_de('risadas',('gr0','gr1','gr2')));X.update(_de('coluna',('crec','puf','clec')));X.update(_de('porta',('chave',)));X.update(_de('copo',('xis',)));X.update(_de('banho',('aviao',)));X['mao']=G.MAO
def chao(tl,n,t,giro=0,z=1.0,cx=540,cy=900,luz=1):
    g=math.radians(giro);z*=1.10;c,s=math.cos(g)*z,math.sin(g)*z;tl[:]=cv2.warpAffine(PE[n],np.float32([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if not isinstance(luz,(int,float)) or luz!=1:tl*=np.array(luz,'float32')
_il=open(SC+'iemanja/iemanja.py',encoding='utf8').read().split('\n');exec(_pega(_il,'halo'))
# ---------- cenários ----------
VIN=np.clip(1.08-.62*np.clip(np.hypot((xx-540)/760,(yy-930)/1240)-.35,0,1)**1.3,0,1)[...,None]
# ---------- pessoas ----------
NOI=(1.0,.985,.985)
def rap(tl,pose,z,pos,t,i,giro=0,b=None,cab=0,luz=NOI,so=False):
    x=RP.figura(pose,BR[i] if b is None else b,z,pos,giro,t,cab,EN[min(i,N)]);x[...,:3]*=np.array(luz,'float32');x=np.clip(x,0,255)
    if so:return x
    poe(tl,x)
_co=np.load(SC+'trancarua/cache/corrente.npz');POVO={k:{e:cv2.resize(_co[k],None,fx=e,fy=e,interpolation=cv2.INTER_AREA) if e<1 else _co[k] for e in(.25,.5,1.)} for k in _co.files if k[0]=='0'}
def mamae_(tl,x,y,h,t,b=None,mao=None,giro=0,luz=None,esp=False,al=1.): # a mãe, de branco, batendo palma; y = pés
    m=int((t*2.9)%1>.42) if b is None else b;c=int((t*3.4)%1>.5) if mao is None else mao;D_=POVO[f'0{c}{m}'];z=h/D_[1.].shape[0];n=next(q for q in(.25,.5,1.) if q>=z*.98 or q==1.);im=D_[n].astype('float32')
    if luz is not None:im=np.clip(im*np.append(np.array(luz,'float32'),1),0,255)
    hh,w=im.shape[:2];cola(tl,im,x,y,z/n,giro,al,-1 if esp else 1,1,ancora=(w/2,hh))
def ogo(tl,q,b,z,foco,pos,t,i,giro=0,cab=0,**k):k.setdefault('luz',(1.0,.97,.96));ogao(tl,q,b,z,foco,pos,t,i,giro,cab,**k)
def exu(tl,b,z,pos,h=0,g=0,dy=0,giro=0,luz=None,brilho=1.): # Seu Tranca Rua de perto, com um fio de luz em volta
    x=G.exu_perto(b,z,(430,640),pos,h,g,dy,giro);halo(tl,x,(255,196,110),.95*brilho,40);poe(tl,G.tinge(x,luz))
def ampla(p):q=np.zeros((ALT,LARG,3),'float32');return q
# ---------- coisas ----------
exec(_pega(open(SC+'banho/banho.py',encoding='utf8').read().split('\n'),'vapor'))
def vela(tl,x,y,s,t,k=0,acesa=1.,giro=0,al=1.): # x,y = pé da vela
    im=X[f'vel{k%3}'];h=im.shape[0];cola(tl,im,x,y,s,giro,al,ancora=(65,h-6));g=math.radians(giro)
    if acesa>.02:X_,Y_=x+math.sin(g)*(h-16)*s,y-math.cos(g)*(h-16)*s;cola(tl,X[f'cha{(int(t*11)+k)%6}'],X_,Y_,s*(.95+.10*math.sin(t*17+k*2))*acesa,giro,al,ancora=(42,124));clareia(tl,X_,Y_-50*s,150*s,(255,190,90),.30*acesa*al)
def mesa(tl,y,cor=(250,246,238)): # toalha branca da ceia
    y=int(y);P=[(-30,y+16),(300,y),(780,y+4),(1110,y+18),(1110,ALT+40),(-30,ALT+40)];q=[np.round(np.array(P)*16).astype('int32')];cv2.fillPoly(tl,q,cor,cv2.LINE_AA,4);cv2.polylines(tl,q,True,TINTA,11,cv2.LINE_AA,4)
    for x in(90,250,430,610,800,980):cv2.line(tl,(x,y+120),(x-16,ALT),(222,214,204),7,cv2.LINE_AA)
    cv2.line(tl,(-10,y+92),(1090,y+92),(206,46,42),12,cv2.LINE_AA)
def piso(tl,y,cor):y=int(y);tl[y:]=np.array(cor,'float32');cv2.line(tl,(0,y),(LARG,y+4),TINTA,11,cv2.LINE_AA)
def _oi(): # balãozinho verde: a dica do quinto erro
    f=Folha(300,210,71,2);f.forma(curva([(40,30),(150,18),(262,32),(276,100),(258,150),(214,158),(226,192),(168,160),(60,156),(26,100)],True),(196,240,190),10,mancha=.03,beira=.10);im=Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA');ImageDraw.Draw(im).text((150,88),'oi :)',font=FT('Kalam-Bold',92),fill=(30,24,22,255),anchor='mm');return np.array(im).astype('float32')
OI=_oi()
def selo(tl,t,n,t0,x=176,y=420,s=.86): # o número do erro, carimbado
    e=t-t0
    if e>-.02:solta(tl,X[f'e{n}'],t,t0,x,y,s,-6+2*math.sin(t*3),.9,10)
def cacos(tl,e,x,y,n,seed,v=900,s=.42):
    r=np.random.default_rng(seed)
    for k in range(n):
        a=math.pi*(1.05+.9*r.random());q=(.5+.8*r.random())*v;X_=x+math.cos(a)*q*e;Y_=y+math.sin(a)*q*e+1700*e*e
        if e>0 and Y_<ALT+60:cola(tl,X[f'caco{k%5}'],X_,Y_,s*(.6+.7*r.random()),k*70+900*e*(1 if k%2 else -1),1-ss(.55,.8,e))
def terra(tl,y,cor=(150,96,56)): # chão de terra
    y=int(y);P=[(-30,y+14),(160,y),(420,y+16),(700,y+2),(930,y+16),(1110,y+4),(1110,ALT+40),(-30,ALT+40)];q=[np.round(curva(P[:6]).tolist()+P[6:] if False else np.array(P))*16];q=[np.array(q[0]).astype('int32')];cv2.fillPoly(tl,q,cor,cv2.LINE_AA,4);cv2.polylines(tl,q,True,TINTA,12,cv2.LINE_AA,4);r=np.random.default_rng(3)
    for _ in range(70):x_,y_=r.random()*1080,y+40+r.random()*(ALT-y);cv2.ellipse(tl,(int(x_),int(y_)),(int(5+9*r.random()),int(3+5*r.random())),0,0,360,(112,68,38) if r.random()<.5 else (190,134,86),-1,cv2.LINE_AA)
def fone(tl,qual,x,y,s,giro=0,al=1.):cola(tl,X[qual],x,y,s,giro,al)
_pr=np.load(o+'/primeira.npz');X.update({k:_pr[k].astype('float32') for k in _pr.files})
# ---------- a noite e os fogos (que param no ar até o portão abrir) ----------
if os.path.exists(o+'/noite.npy'):F1=np.load(o+'/noite.npy') # a praia desfocada já pronta
else:
    import gente_i;_G=G;G=gente_i;_ie=open(SC+'iemanja/iemanja.py',encoding='utf8').read();exec(_ie[_ie.index('# ---------- a praia ----------'):_ie.index('# ---------- pessoas ----------')]);G=_G;np.save(o+'/noite.npy',F1.astype('float32'))
_tl_=open(SC+'tia/tia.py',encoding='utf8').read();exec(_tl_[_tl_.index('CORF=(('):_tl_.index('FL=((150,430')]);FL=((150,430,250,.90,1.55),(930,380,280,.35,1.75),(330,300,200,1.45,1.95));F1B=cv2.GaussianBlur(F1,(0,0),6)
_g=F1.mean(2,keepdims=True);F1F=np.clip((F1*.30+_g*.70)*np.array((.66,.72,1.02),'float32'),0,255).astype('float32') # a mesma noite, sem cor, com o tempo parado
def ceu(tl,t,luz=1.,al=.85,mais=0,vivo=0): # mais = mais fogos no céu; vivo = o lado de lá, onde o tempo não parou
    if C['para']<=t<C['luz']+.10 and not vivo:
        tl[:]=F1F*luz
        for j,(x,y,R_) in enumerate(((160,420,250),(930,360,280),(560,250,190))):fogo(tl,x,y,.46,(196,206,236),R_,30,j*31+5,.62*al)
    else:tl[:]=F1*luz;fogos(tl,t,FL+(((540,560,300,.2,1.35),(200,820,230,.7,1.65),(900,760,240,1.1,1.45)) if mais else ()),al)
_yy,_xx=np.mgrid[0:ALT//4,0:LARG//4].astype('float32')
def raios(tl,x,y,t,f,cor=(255,222,140),n=15,R=1900): # a luz que sai do portão
    if f<=.01:return
    B=np.zeros((ALT//4,LARG//4),'uint8')
    for k in range(n):a=2*math.pi*k/n+.10*t+.12*math.sin(t*.9+k*1.7);w=.085*(1+.45*math.sin(t*1.3+k*2.1));P=[(x,y),(x+R*math.cos(a-w),y+R*math.sin(a-w)),(x+R*math.cos(a+w),y+R*math.sin(a+w))];cv2.fillPoly(B,[np.round(np.array(P)/4*16).astype('int32')],255,cv2.LINE_AA,4)
    m=cv2.GaussianBlur(B,(0,0),4).astype('float32')/255/(1+(np.hypot(_xx-x/4,_yy-y/4)/170)**2);tl+=cv2.resize(m,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*np.array(cor,'float32')*f
_FB=dict((k,X['folha'] if k==0 else X['folha'][:,::-1]) for k in(0,1))
def portao_(tl,t,ab=0.,z=1.,cx=540,cy=900,luz=1.,bri=.42,ano=.55,cad=1,atras=None,chac=0,x0=540,y0=900): # ab: 0 fechado, 1 aberto; (cx,cy) da cena cai em (x0,y0) da tela
    px=lambda x:x0+(x-cx)*z;py=lambda y:y0+(y-cy)*z;ceu(tl,t,luz);Y=int(np.clip(py(1478),0,ALT));cc=np.array((1.,1.,1.) if ab>.3 else (.80,.84,1.),'float32')*luz
    if Y<ALT: # chão de pedra, em perspectiva
        tl[Y:]=np.array((92,84,112),'float32')*cc
        for v in np.linspace(-1.6,1.6,11):cv2.line(tl,(int(px(540+v*230)),Y),(int(px(540+v*760)),int(py(1478)+700*z)),(66,58,84),5,cv2.LINE_AA)
        for u in(0,.10,.26,.50,.82):y_=int(py(1478+620*u));y_<ALT and cv2.line(tl,(0,y_),(LARG,y_),(66,58,84),5,cv2.LINE_AA)
    clareia(tl,px(540),py(930),620*z,(255,204,104),bri);ab>.02 and raios(tl,px(540),py(980),t,.62*ab,(255,206,112))
    if ab>.02 and Y<ALT:clareia(tl,px(540),py(1560),560*z,(255,220,140),.40*ab)
    atras and atras(px,py,z)
    th=ab*1.22;f_=math.cos(th);dy=150*math.sin(th);tr=chac*7*math.sin(t*46)
    for k in(0,1):
        im=_FB[k];h,w=im.shape[:2];xh=146-6 if k==0 else 934+6;xf=xh+(1 if k==0 else -1)*412*f_+tr;yt,yb=338,1486;P=[(xh,yt),(xf,yt+dy),(xf,yb-dy*.30),(xh,yb)] if k==0 else [(xf,yt+dy),(xh,yt),(xh,yb),(xf,yb-dy*.30)]
        M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([(px(a),py(b_)) for a,b_ in P]));q=cv2.warpPerspective(im,M,(LARG,ALT),flags=cv2.INTER_AREA if z<.8 else cv2.INTER_LINEAR);q[...,:3]*=cc*(1-.35*ab);poe(tl,np.clip(q,0,255))
    q=X['pilares'].copy();q[...,:3]*=cc;cola(tl,np.clip(q,0,255),px(540),py(740),z)
    for x_ in(76,1004):clareia(tl,px(x_),py(98),190*z,(255,206,110),.55)
    if ano>0:a=X['a27'].copy();a[...,:3]=np.clip(a[...,:3]*ano,0,a[...,3:]);cola(tl,a,px(540),py(284),.50*z,-2);ano>.9 and clareia(tl,px(540),py(284),360*z,(255,226,130),.34)
    if cad:cola(tl,X['cadeado'],px(540)+tr*z,py(930),.36*z,4*chac*math.sin(t*40))
def _pensa(): # balão de pensamento com a mãe dentro
    w,h=760,700;f=Folha(w,h,83,2);P=[];n=9
    for k in range(n*6):a=2*math.pi*k/(n*6);r=1+.085*abs(math.sin(a*n/2));P.append((w/2+315*r*math.cos(a),h/2-6+272*r*math.sin(a)))
    f.forma(P,(255,246,222),13,mancha=.02,beira=.08);b=f.pronta().astype('float32');m=np.zeros((h,w),'uint8');cv2.ellipse(m,(w//2,h//2-6),(292,250),0,0,360,255,-1,cv2.LINE_AA);m=(cv2.GaussianBlur(m,(0,0),2).astype('float32')/255)[...,None];g=np.zeros((h,w,3),'float32');yy,xx=np.mgrid[0:h,0:w].astype('float32');d_=np.clip(1-np.hypot(xx-w/2,yy-h/2)/330,0,1)[...,None];g[:]=np.array((255,206,120),'float32')*(1-.0*d_)+(np.array((255,246,214),'float32')-np.array((255,206,120),'float32'))*d_
    im=POVO['000'][1.].astype('float32');im=cv2.resize(im[:1180],None,fx=.52,fy=.52,interpolation=cv2.INTER_AREA);hh,ww=im.shape[:2];x0,y0=(w-ww)//2,96;hh=min(hh,h-y0);g[y0:y0+hh,x0:x0+ww]=g[y0:y0+hh,x0:x0+ww]*(1-im[:hh,:,3:]/255)+im[:hh,:,:3];b[...,:3]=b[...,:3]*(1-m)+g*m;b[...,3:]=np.maximum(b[...,3:],m*255);return b
PENSA=_pensa()
_FT={}
def escrito(txt,tam,cor,nome='Kalam-Bold',borda=0,corb=(20,12,10)): # texto solto, guardado para não refazer
    k=(txt,tam,cor,nome,borda)
    if k not in _FT:f=FT(nome,tam);w=int(f.getlength(txt or ' '))+60+2*borda;im=Image.new('RGBA',(w,int(tam*1.7)),(0,0,0,0));d=ImageDraw.Draw(im);d.text((30+borda,tam*.85),txt,font=f,fill=(*cor,255),anchor='lm',stroke_width=borda,stroke_fill=(*corb,255));a=np.array(im).astype('float32');a[...,:3]*=a[...,3:]/255;_FT[k]=a
    return _FT[k]
def _campo(): # o campo de comentário
    f=Folha(960,210,77,2);f.forma(caixa(24,24,936,186,70),(255,252,244),13,mancha=.02,beira=.06);return f.pronta().astype('float32')
CAMPO=_campo()
# ---------- letreiros ----------
TIT=placa("A PRIMEIRA PALAVRA\nDE 2027 NÃO É 'FELIZ'!",106,(255,214,66));PERG=placa('QUAL VAI SER A SUA\nPRIMEIRA PALAVRA?',116,(255,214,66));COM=placa('COMENTA UMA PALAVRA!',98,(206,46,42),(255,248,232));INT=grito('?',330,(255,214,66),(40,30,90)).astype('float32');NUM={n:grito(str(n),520,(255,214,66) if n>1 else (255,120,70),(120,20,40)).astype('float32') for n in(3,2,1)};CASA=escrito('cada casa tem o seu jeito',58,(255,250,236),'Kalam-Bold',7);PAL=('Axé!','Saúde!','Gratidão!','Laroiê!')
OURO=(255,211,77,255);BRANCO=(255,250,240,255);COR=dict(R=BRANCO,O=OURO)
# texto*tamanho, na ordem das palavras da fala
LE={(0,0,0):'Três,*240',(0,1,1):'dois,*240',(0,2,2):'um!*250',(0,3,3):'Feliz…*230',(1,0,0):'Espera!*226',(2,0,2):'Esperar*206|o quê?!*206',(2,3,4):'É meia-noite!*158',(3,0,7):'A primeira palavra*128|do ano não é essa.*132',(4,0,2):'E qual é?*204',(5,0,4):'A virada*210|é um portão.*172',(5,5,6):'Quem abre?*188',(6,0,0):'Exu!*256',(7,0,4):'Então fala*194|com ele primeiro.*136',(8,0,4):'Antes de abraçar*142|minha mãe?!*188',(9,0,3):'É uma palavra só.*138',(9,4,5):'Ela espera.*184',(10,0,0):'Laroiê,*226',(10,1,1):'Exu!*256',(11,0,1):'Agora, sim.*182',(11,2,3):'Pode passar.*168',(12,0,0):'Mãe!*256',(12,1,3):'Feliz*230|ano novo!*200',(13,0,4):'E a sua*214|primeira palavra,*142',(13,5,7):'qual vai ser?*170'}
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
exec(open(o+'/cenas_p.py',encoding='utf8').read())
