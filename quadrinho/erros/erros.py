# "5 erros na virada": a moça se acha pronta, o Ogã acha cinco erros, e o quinto todo mundo faz
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image,ImageDraw
o=sys.argv[1];sys.path.insert(0,o);SC='/tmp/claude-0/s/549310663634/scratchpad/'
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_erros as TN
from tempo_erros import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,APERTA,RI,TROCA,LIXO,PORTA
import flow,gente_m as G,moca_nova as MN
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
X=_de('erros',np.load(o+'/erros.npz').files);X.update(_de('mulambo',('lixo',)));X.update(_de('dificil',[f'cha{k}' for k in range(6)]+[f'vel{k}' for k in range(3)]));X.update(_de('natal',('mes0',)));X.update(_de('tia',('coracao',)));X.update(_de('risadas',('gr0','gr1','gr2')));X.update(_de('coluna',('crec','puf','clec')));X.update(_de('porta',('chave',)));X.update(_de('copo',('xis',)));X.update(_de('banho',('aviao',)));X['mao']=G.MAO
def chao(tl,n,t,giro=0,z=1.0,cx=540,cy=900,luz=1):
    g=math.radians(giro);z*=1.10;c,s=math.cos(g)*z,math.sin(g)*z;tl[:]=cv2.warpAffine(PE[n],np.float32([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if not isinstance(luz,(int,float)) or luz!=1:tl*=np.array(luz,'float32')
_il=open(SC+'iemanja/iemanja.py',encoding='utf8').read().split('\n');exec(_pega(_il,'halo'))
# ---------- cenários ----------
VIN=np.clip(1.08-.62*np.clip(np.hypot((xx-540)/760,(yy-930)/1240)-.35,0,1)**1.3,0,1)[...,None]
# ---------- pessoas ----------
def mo(tl,q,z,pos,t,i,b=None,giro=0,dy=0,luz=None,so=False,**k):
    en=EN[min(i,N)] if b is None else 0;x=MN.figura(q,BM[i] if b is None else b,z,pos,giro,dy-9*en*z,t,**k)
    if luz is not None:x=np.clip(x*np.append(np.array(luz,'float32'),1),0,255)
    if so:return x
    poe(tl,x)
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
_mac=open(SC+'macumba/macumba.py',encoding='utf8').read();exec(_mac[_mac.index('def _cartao(foi)'):_mac.index('@plano\ndef segue(')])
def cartao(tl,t,a,x=540,y=452,k=1.,h=(0,0)): # o cartão do canal: aperta em a e vira SEGUINDO
    e=t-a;foi=e>=0;ap=math.exp(-max(0,e)/.07) if foi else 0;z=(1-.035*ap)*k;foi and clareia(tl,x,y+18,560,(200,255,190),.34*math.exp(-e/.30));z>.02 and cola(tl,CART[int(foi)],x+h[0],y+h[1]*.5,z,-1.5+1.2*math.sin(t*3)+2.2*ap)
    if foi and e<.7:
        for j in range(3):aneis(tl,e-.05*j,x+266,y+128,(255,250,236),60,1500,.34)
        for j in range(10):w=2*math.pi*j/10+.3;r=370+300*sai(e/.55);s=1-ss(.35,.62,e);s>0 and estrela(tl,x+r*1.05*math.cos(w),y+10+r*.66*math.sin(w),50*s,20*j)
def dedo(tl,t,a,x=806,y=578): # o dedo vem da direita, encosta no botão e volta um pouco
    e=t-a;ap=math.exp(-max(0,e)/.07) if e>=0 else 0;G_=-50;S_=1.72;tx=lerp(1400,x,sai((e+.42)/.22));ty=y+40*(1-ss(-.13,-.01,e))-6*ap;tx+=30*(1-ss(-.13,-.01,e))+(46*ss(.16,.40,e) if e>=0 else 0);ty+=46*ss(.16,.40,e) if e>=0 else 0;c,s=math.cos(math.radians(G_)),math.sin(math.radians(G_));vx,vy=18.7*S_,-170*S_
    e>-.44 and cola(tl,X['mao'],tx-(vx*c-vy*s),ty-(vx*s+vy*c),S_,G_,ancora=G.MAOC)
def lista(): # a lista dos cinco, para a pessoa escolher o número
    w,h=900,860;f=Folha(w,h,951,2);P=[(26,40),(w-34,24),(w-20,h-46),(40,h-26)];f.forma(reta(P,True,9),(255,248,226),12,mancha=.03,beira=.10,treme=.7);im=Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA');d=ImageDraw.Draw(im);y=62
    for n,(t_,ic,s) in enumerate((('Copo trincado','trincado',.128),('Frango na ceia','frango',.128),('Promessa sem pagar','vel2',.32),('Contar os planos','planos',.112),('Um oi pro ex','ex',.112)),1):
        c=y+72;e=Image.fromarray(np.clip(X[f'e{n}'],0,255).round().astype('uint8'),'RGBA').resize((112,112),Image.LANCZOS);im.paste(Image.composite(e,im.crop((62,c-56,174,c+56)),e.getchannel('A')),(62,c-56));d.text((204,c+4),t_,font=FT('Kalam-Bold',59),fill=(44,28,20,255),anchor='lm')
        q=X[ic];q=cv2.resize(q,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);hh,ww=q.shape[:2];x0,y0=794-ww//2,c-hh//2;b_=np.array(im).astype('float32');r_=b_[y0:y0+hh,x0:x0+ww];r_[...,:3]=r_[...,:3]*(1-q[...,3:]/255)+q[...,:3];im=Image.fromarray(b_.clip(0,255).astype('uint8'),'RGBA');d=ImageDraw.Draw(im)
        n<5 and d.line((70,y+147,w-80,y+145),fill=(206,184,146,255),width=4);y+=150
    return np.array(im).astype('float32')
# ---------- letreiros ----------
TIT=placa('5 ERROS NA VIRADA.\nACHOU?',124,(255,214,66));CINCO=placa('5 ERROS!',176,(206,46,42),(255,248,232));PERG=placa('QUAL É O SEU?\n1, 2, 3, 4 OU 5?',116,(255,214,66));TRAS=placa('PRA TRÁS',116,(206,46,42),(255,248,232));NPG=placa('NÃO PAGOU!',116,(206,46,42),(255,248,232));APG=placa('APAGADO',150,(206,46,42),(255,248,232));NUMC=placa('COMENTA O NÚMERO!',104,(206,46,42),(255,248,232));LENT=placa('LENTILHA',104,(255,252,244),(24,86,52));SETE=placa('7 VELAS',110,(255,252,244));INT=grito('?',330,(255,214,66),(40,30,90)).astype('float32');LISTA=lista()
OURO=(255,211,77,255);BRANCO=(255,250,240,255);COR=dict(M=BRANCO,O=OURO)
# texto*tamanho, na ordem das palavras da fala
LE={(0,0,3):'Tô pronta*196|pra virada!*180',(1,0,1):'Tá nada.*214',(1,2,3):'Cinco erros.*176',(2,0,0):'Cinco?!*224',(3,0,1):'Copo trincado?*156',(3,2,2):'Lixo.*230',(4,0,4):'E o frango*190|da ceia?!*206',(5,0,2):'Cisca pra trás.*152',(5,3,3):'Troca.*224',(6,0,2):'Prometi*206|sete velas!*188',(7,0,3):'Pagou as*200|de janeiro?*180',(8,0,3):'Já postei*200|meus planos!*168',(9,0,0):'Apaga.*220',(9,1,4):'Conta quando*156|der certo.*186',(10,0,2):'E o quinto?*182',(11,0,3):'Segue o Meu Congá,*112',(11,4,6):'que eu conto.*166',(12,0,2):'Já tô seguindo!*142',(13,0,4):'O quinto*206|todo mundo faz.*142',(14,0,6):'É só um oi*190|pro meu ex!*184',(15,0,3):'Exu fechou*188|essa porta.*184',(15,4,7):'Vai abrir*204|de novo?*204',(16,0,0):'Apaguei!*208',(17,0,5):'Manda pra quem*146|faz o cinco!*172'}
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
exec(open(o+'/cenas_e.py',encoding='utf8').read())
