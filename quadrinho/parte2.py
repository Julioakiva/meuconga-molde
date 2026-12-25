# Consulta com Seu Zé: a conversa inteira, de "O emprego novo?" até "Próximo!"
import sys,json,math,subprocess,os,wave,numpy as np,cv2
from multiprocessing import Pool
from PIL import Image
o=sys.argv[1];modo=sys.argv[2] if len(sys.argv)>2 else 'nada';sys.argv=[sys.argv[0],o];sys.path.insert(0,o)
from base import *
import expressoes as X
from meio import GRACA,ANIMA,LADO,SERIO,NORMAL,moca_meio,ze_meio
from objetos import OB,LP,AP
from cenarios import CE
from nanquim import cola,curva,Folha,bola,reta,TINTA,_nuvem
from terreiro import Terreiro
from figura import Figura,brilho_volta,nuvem
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
for e in('lado','desc','serio','moleL','mole','terno'):X.faz(e)
import base as B_
def _braco():
    c=B_.CORPO;K=B_.K;h,w=c.shape[:2];y=np.arange(h)/K;x=np.interp(y,[1150,1200,1236,1262,1300,1344],[735,738,746,751,752.5,751])*K;X=np.arange(w)[None].repeat(h,0);m=np.clip(x[:,None]-X+.5,0,1);m[y<1236]=1;d=np.abs(X-(x[:,None]-2.6*K));t=np.clip(2.3*K-d+.5,0,1)*np.clip((y-1232)/14,0,1)[:,None];r=c.astype('float32')*m[...,None];a=r[...,3:]/255;t=t[...,None]*a;r[...,:3]=r[...,:3]*(1-t)+np.array([24,16,12],'float32')*t;B_.CORPO=r.clip(0,255).round().astype(c.dtype)
_braco()
# ---------- tempo ----------
A0,INI=8.78,.07;PA=[(15.0,.20),(17.35,.35),(39.6,.20),(46.7,.25),(48.3,.40),(52.9,.15),(58.45,.30),(64.3,.20),(67.6,.30),(72.65,.20),(74.6,1.10)] # silêncios a mais
def T(a):return a-A0+INI+sum(p for c,p in PA if a>c)
def au(t):
    for c,p in reversed(PA):
        if t>T(c)+p:return t-(T(c+1e-6)-c)
        if t>T(c):return None
    return t-INI+A0
FALAS=json.load(open(o+'/tempo/palavras-final.json'))['falas'];QUEM='MZMZMZMZMZMZMZZZZMZZZ'
def _w(f,k,q):
    if isinstance(k,int):return FALAS[f][k][q]
    return next(p for p in FALAS[f] if p[0].lower().startswith(k.lower()))[q]
W=lambda f,k:T(_w(f,k,1)+1e-6);E=lambda f,k=-1:T(_w(f,k,2)-1e-6)
FIM=E(20)+.80;N=round(FIM*FPS);D=N/FPS
_wv=wave.open(R+'audios/consulta-1/conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 or a>75.7 else float(_rm[min(len(_rm)-1,int(a*100))])
fala=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-6),d=b-a) for f in range(2,21) if QUEM[f]==q for p,a,b in FALAS[f]],lambda t:fala(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(2,21)) else 0,N)
BM,BZ=_bocas('M'),_bocas('Z');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N)],np.hanning(9)/np.hanning(9).sum(),'same')
# ---------- legendas ----------
OURO=(255,211,77,255);BRANCO=(255,250,240,255)
LE={2:'O emprego novo?|Perdi.*150|A viagem?|Melou.*150|O namorado?|Sumiu!*156',3:'E quem|ficou sabendo?*122',4:'Ninguém,|Seu Zé!|Eu sou super|reservada.*124',5:'Sei…*140|E a foto|do crachá,|antes de assinar?*118',6:'Era só|uma fotinha…',7:'E o “faltam|trinta dias”|da viagem?',8:'Só postei|uma vez!|Por dia.*160',9:'E o textão|de “amor|da minha vida”?',10:'Mas era sério!*120|Já tinha|quatro dias!*156',11:'Esse aí|nem foi olho gordo…|foi livramento.*134',12:'Ué, Seu Zé…|o senhor|me segue?*126',13:'Seguir,|qualquer um segue…|Eu te acompanho.*128',14:'Olho gordo existe,|moça…|mas esse aí,|você convidou.*138',15:'Sonho é que nem|semente.*124|Quem desenterra|pra mostrar,|não vê crescer.*124',16:'Conta quando|der certo.*124|Antes,|só pra Deus.*126|E pra mim,|que sei guardar|segredo.*124',17:'Aprendi, Seu Zé!|Posso postar|essa consulta?',18:'Ô, moça…*128',19:'E você?*150|Já contou|antes da hora|e deu ruim?*124|Essa pode|contar aqui.*128',20:'Próximo!*160'}
LEG=[]
for f,tx in LE.items():
    i=0;C=tx.split('|')
    for k,c in enumerate(C):
        c,tam=(c.split('*')+['108'])[:2];n=len(c.split());a=W(f,i)-.03;i+=n;z=W(f,i)-.03 if i<len(FALAS[f]) else E(f)+.22
        if i<len(FALAS[f]) and z-E(f,i-1)>.40:z=E(f,i-1)+.26 # não deixa a palavra na tela durante o silêncio
        LEG.append((a,z,c,OURO if QUEM[f]=='Z' else BRANCO,int(tam),f))
    assert i==len(FALAS[f]),(f,i)
_tq=[W(2,'viagem')-.22,W(2,'namorado')-.24];LEG=[(a,min([z]+[q for q in _tq if a<q-.05 and f==2 and z>q]),c,cor,tam,f) for a,z,c,cor,tam,f in LEG]
LI=[legenda(x[2],x[3],x[4]) for x in LEG];PERG=placa('JÁ CONTOU ANTES DA HORA\nE DEU RUIM?',92);AQUI=placa('CONTA AQUI!',118)
# ---------- pecinhas ----------
TE=Terreiro(o);TC=Terreiro(o,'terreiro-chao.png');fundo=TE.fundo
ZL=lambda tl,t,k=0,luz=.72,**a:fundo(tl,t,3.35+.1*k,(160,612),luz=luz,**a) # lado do Seu Zé
ML=lambda tl,t,k=0,luz=.76,**a:fundo(tl,t,3.40+.1*k,(597,612),luz=luz,**a) # lado da moça
amola=lambda q,w=17,d=.16:math.exp(-q/d)*math.sin(q*w) if q>0 else 0
pula=lambda q,dur=.22,f=.28:0 if q<=0 else (1+f*math.exp(-q/.09)*math.cos(q*26)*(1-math.exp(-q/.02)) if q>dur else sai(q/dur)*(1+f*math.sin(math.pi*min(1,q/dur)))) # aparece com um pulinho
def pisca(t,L,meio=.034):
    for a in L:
        if a-meio<=t<a or a+.10<t<=a+.15:return .5
        if a<=t<=a+.10:return 1
    return 0
def onoma(t,cor=(255,205,64),tam=120):
    f=Folha(int(tam*len(t)*.62+tam*1.5),int(tam*2.4),3,2);w,h=f.w,f.h;P=[]
    for k in range(26):a=2*math.pi*k/26;r=1 if k%2 else .74;P.append((w/2+w*.49*r*math.cos(a),h/2+h*.49*r*math.sin(a)))
    f.forma(reta(P),cor,8);f.letra(t,w/2,h/2,tam,(206,46,38),borda=8,cb=(255,250,240),giro=5);return f.pronta()
RASG,PLOFT,PUF=onoma('RASG!'),onoma('PLOFT!'),onoma('PUF!')
def nuvenzona(seed):
    f=Folha(620,560,seed,2);r=np.random.default_rng(seed);B=[(310+r.normal()*120,280+r.normal()*96,70+r.random()*58) for _ in range(16)];m=np.zeros_like(f.a);n=m.copy()
    for x,y,a in B:m=np.maximum(m,f._m(bola(x,y,a+9)));n=np.maximum(n,f._m(bola(x,y,a)))
    f._poe(TINTA,m);f.tinta(n,(238,226,206),.05,.25)
    for x,y,a in B[:9]:f.pena(np.array([(x+a*.6*math.cos(u),y+a*.6*math.sin(u)) for u in np.linspace(3.4,5.4,10)]),5,cor=(150,126,104))
    return f.pronta()
FUM=[nuvenzona(5),nuvenzona(6)]
def painel(c1,c2,seed,n=22): # fundo do quadro com raios
    h,w=980,1080;y,x=np.mgrid[0:h,0:w].astype('float32');a=np.arctan2(y-520,x-540);r=np.random.default_rng(seed);v=np.sin(a*n/2+.25*np.sin(a*3+seed));m=np.clip(v*26+.5,0,1)[...,None];z=np.array(c1,'float32')*(1-m)+np.array(c2,'float32')*m
    d=np.hypot((x-540)/760,(y-480)/640);return np.clip(z*(1+.045*_nuvem(seed,h,w)[...,None])*(1.08-.42*np.clip(d-.35,0,1))[...,None],0,255)
PAI=[painel((236,196,112),(246,214,142),1),painel((112,176,200),(146,200,214),2),painel((226,140,128),(238,168,150),3)];MAU=painel((96,40,36),(128,52,42),4,30)
_y,_x=np.mgrid[0:980,0:1080].astype('float32');_b=905-62*_x/1080;PM=np.clip(_b-_y+.5,0,1)[...,None];_d=_y-_b;CAL=np.clip(np.minimum(_d+1,40-_d),0,1)[...,None];CALB=(np.clip(np.minimum(_d-10,30-_d),0,1))[...,None] # canaleta branca entre os quadros
CZ=np.clip((np.mgrid[0:900,0:560][0]-(566+np.interp(np.arange(560),np.arange(0,600,24),[(-1)**k*(20+16*((k*37)%10)/10) for k in range(25)])[None]))+.5,0,1)[...,None].astype('float32') # rasgo em zigue-zague no crachá
_mn=_nuvem(91,980,1080)
def mel(p,q): # calda que desce por cima da passagem ("melou")
    if q<=0:return
    x=np.arange(0,1081,6);u=x/1080;v=np.clip((x-20)/70,0,1)*np.clip((1060-x)/70,0,1);g=sai(q/.40);y=-60+g*(330+90*np.sin(u*9+1)+60*np.sin(u*17));
    for cx,l,la,a in((190,300,60,.04),(420,440,68,0),(640,250,52,.10),(850,380,64,.05)):y=y+l*sai((q-a)/.8)*np.exp(-np.abs((x-cx)/la)**3)
    y=y+16*q;P=np.vstack([np.stack([x,y],1),[(1100,-90),(-20,-90)]]);I=lambda P:[np.round(np.array(P)*16).astype('int32')];cv2.fillPoly(p,I(P),(24,14,11),cv2.LINE_AA,4);Q=np.vstack([np.stack([x,y-13],1),[(1100,-90),(-20,-90)]]);m=np.zeros(p.shape[:2],'uint8');cv2.fillPoly(m,I(Q),255,cv2.LINE_AA,4);m=(m/255.).astype('float32');b=np.zeros_like(m);cv2.polylines(b,I(np.stack([x,y-26],1)),False,1.,26,cv2.LINE_AA,4);b=cv2.GaussianBlur(b,(0,0),7);c=np.array([232,156,34],'float32')*(1+.034*_mn+.03*np.sin(_y/52+_mn*.8))[...,None];c=c*(1-.42*b[...,None])+np.array([150,74,12],'float32')*.42*b[...,None];p[:]=p*(1-m[...,None])+c.clip(0,255)*m[...,None]
    for cx,L in((166,250),(392,400),(826,330)):yy=float(np.interp(cx,x,y));g>.5 and cv2.ellipse(p,(int(cx),int(yy-96)),(9,int(min(60,L*.2))),4,0,360,(255,226,140),-1,cv2.LINE_AA)
def quadro_obj(k,t): # o que aparece no quadro de cima
    a,b=[(0,1),(3,4),(6,7)][k] if False else [('emprego','Perdi'),('viagem','Melou'),('namorado','Sumiu')][k];tb=W(2,b);q=t-tb;ruim=ss(0,.12,q);p=PAI[k]*(1-ruim)+MAU*ruim;sx,sy=tranco(t,tb,18);te=W(2,a)-.25;e=t-te
    if k==0:
        im=OB['cracha'];g=9*math.exp(-max(0,e)/.7)*math.cos(e*6.5)+1.6*math.sin(t*2.2);y=-30-360*(1-sai(e/.24));anc=(280,0)
        if q<=0:cola(p,im,540,y,.84,g,ancora=anc)
        else:cola(p,im*(1-CZ),540+sx,y+sy-10*sai(q/.1),.84,g+8*amola(q,14,.3),ancora=anc);h=im*CZ;cola(p,h,540+sx-150*q,y+sy+.84*620+60*q+1500*q*q,.84,g+70*q,ancora=(280,620));q<.62 and cola(p,RASG,800,250,pula(q),-8+3*math.sin(t*40),1-ss(.45,.6,q))
    elif k==1:
        cola(p,OB['passagem'],540+sx+900*(1-sai(e/.26)),425+sy+12*math.sin(t*3),.98,-5+2.5*math.sin(t*2.4)+4*amola(q,16,.25));mel(p,q);0<q<.7 and cola(p,PLOFT,800,610,pula(q),6+3*math.sin(t*40),1-ss(.5,.66,q))
    else:
        cola(p,OB['casal' if q<.05 else 'casal2'],540+sx+900*(1-sai(e/.26)),395+sy,.90,3-2*math.sin(t*2)+3*amola(q,16,.25))
        if q>-.02:
            u=q/.75
            if u<1:cola(p,FUM[int(t*10)%2],405-60*u,340-110*u,(.35+.95*sai(u*1.6)),20*u,1-ss(.35,1,u));cola(p,PUF,410,225,pula(q),-7+3*math.sin(t*40),1-ss(.6,.95,u))
    return p
TQ=[W(2,'emprego')-.30,W(2,'viagem')-.22,W(2,'namorado')-.24]
def celular(tela,circ=None): # aparelho com a tela preenchida; circ = (cx,cy,rx,ry,quanto) risco vermelho à mão
    c=OB['celular'].copy();s=tela.copy()
    if circ and circ[4]>0:
        cx,cy,rx,ry,q=circ;a=np.linspace(-2.2,-2.2+6.9*min(1,q),60);k=1+.03*np.sin(a*3);P=np.stack([cx+rx*k*np.cos(a),cy+ry*k*np.sin(a)+4*np.sin(a*2)],1);cv2.polylines(s,[np.round(P*16).astype('int32')],False,(214,36,34,255),11,cv2.LINE_AA,4)
    m=MT;y,x=62,30;c[y:y+AP,x:x+LP]=c[y:y+AP,x:x+LP]*(1-m)+s*m;return c
MT=np.zeros((AP,LP),'uint8');cv2.rectangle(MT,(0,18),(LP,AP-18),255,-1);cv2.rectangle(MT,(18,0),(LP-18,AP),255,-1);[cv2.circle(MT,c,18,255,-1,cv2.LINE_AA) for c in((18,18),(LP-19,18),(18,AP-19),(LP-19,AP-19))];MT=(MT/255.)[...,None].astype('float32')
def coracoes(tl,t,t0,n,x0,y0,dx,seed=1,h=620,dur=1.1,passo=.10,esc=.62,z=1): # curtidas que sobem
    r=np.random.default_rng(seed)
    for k in range(n):
        a,b,c,s=r.random(4);q=(t-t0-k*passo)/dur
        if 0<q<1:cola(tl,OB['coracao' if k%3 else 'joinha'],x0+dx*(a-.5)+26*math.sin(q*7+k),y0-h*q*(.7+.5*b),esc*(.6+.6*s)*pula(q*dur,.14)*z,12*math.sin(q*6+k),1-ss(.7,1,q))
def visor(tl,t,x0=70,y0=250,x1=1010,y1=1400,cor=(255,250,240)): # cantos da câmera do celular
    for x,y,sx,sy in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        for e,c in((22,(24,14,11)),(11,cor)):cv2.polylines(tl,[np.array([(x+sx*110,y),(x,y),(x,y+sy*110)],'int32')],False,c,e,cv2.LINE_AA)
def rec(tl,t,x=120,y=320):
    if int(t*2.4)%2==0:cv2.circle(tl,(x,y),22,(24,14,11),-1,cv2.LINE_AA);cv2.circle(tl,(x,y),16,(226,44,38),-1,cv2.LINE_AA)
    poe(tl,np.clip(cv2.warpAffine(RECT,np.float32([[1,0,x+36],[0,1,y-40]]),(LARG,ALT)),0,255))
def _txt(s,tam,fonte='Bangers'):
    f=FT(fonte,tam);im=Image.new('RGBA',(int(f.getlength(s))+40,int(tam*1.7)),(0,0,0,0));ImageDraw.Draw(im).text((16,tam*.75),s,font=f,fill=(255,250,240,255),anchor='lm',stroke_width=5,stroke_fill=(24,14,11,255));z=np.array(im).astype('float32');z[...,:3]*=z[...,3:]/255;return z
RECT=_txt('REC',54)
yy8,xx8=np.mgrid[0:ALT//8,0:LARG//8].astype('float32')*8
def clareia(tl,x,y,r,cor,f): # luz que soma
    q=f*np.exp(-(((xx8-x)**2+(yy8-y)**2)/(r*r)));tl+=cv2.resize(q,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*np.array(cor,'float32')
def flash(tl,q,d=.22,f=1):
    if 0<=q<d:k=f*(1-q/d)**1.5;tl*=1-k;tl+=np.array([255,250,236],'float32')*k
AR_FUM=[cv2.resize(nuvem(k),(1080,1080),interpolation=cv2.INTER_CUBIC) for k in(21,22)]
def nevoa(tl,t,y0,forca,cor=(255,214,140),vel=60): # névoa dourada
    a=np.roll(AR_FUM[0],int(t*vel),1);b=np.roll(AR_FUM[1],-int(t*vel*.7),1);h=min(1080,ALT-y0);n=np.clip(.5+.32*a[:h]+.26*b[:h],0,1);y=np.arange(h)/h;m=(n*np.clip(y*2.2,0,1)[:,None]*forca)[...,None];q=tl[y0:y0+h];q+=(255-q).clip(0,255)*m*np.array(cor,'float32')/255
# ---------- planos ----------
PL=[]
def plano(a):
    def d(f):PL.append((a,f));return f
    return d
ez=lambda i,k=-2.4:k*EN[i]
@plano(0)
def queixas(tl,t,q,u,i):
    bad=max(pulso(t,W(2,b)-.03,W(2,b)+.05,W(2,b)+.35,W(2,b)+.6) for b in('Perdi','Melou','Sumiu'));sx,sy=(lambda L:(sum(v[0] for v in L),sum(v[1] for v in L)))([tranco(t,W(2,b),14) for b in('Perdi','Melou','Sumiu')])
    fundo(tl,t,2.0,(478,640),(540,1160),luz=.74,tinta=(1+.22*bad,1-.38*bad,1-.42*bad));z=.80+.02*math.sin(t*.8)+.07*bad;moca(tl,BM[i],z,(560,1000),(540+sx,1296+sy),giro=2.2*math.sin(t*2.6)*(1-bad)-2.5*bad,brow=6+12*bad,dy=-8*EN[i],cabelo=5,t=t)
    tl[:]*=VIN**.5;k=sum(t>=a for a in TQ[1:]);s=(t-TQ[k])/.18
    p=quadro_obj(k,t)
    if k and s<1:d=int(1080*(1-sai(s)));v=quadro_obj(k-1,t);p2=np.empty_like(p);p2[:,d:]=p[:,:1080-d];p2[:,:d]=v[:,1080-d:];d>8 and p2[:,max(0,d-8):d+8].__setitem__(slice(None),(24,14,11));p=p2
    de=int(960*(1-sai((t+.06)/.24))) # o quadro cai de cima
    h=980-de
    if h>0:a=tl[:h];m=PM[de:];c=CAL[de:];b=CALB[de:];a*=1-m;a+=p[de:]*m;a*=1-c;a+=np.array([24,14,11],'float32')*(c-b).clip(0,1)+np.array([250,242,226],'float32')*b
@plano(E(2)+.30)
def pergunta(tl,t,q,u,i): # silêncio, sobrancelha sobe, pergunta
    tb=W(3,0)-.52;ZL(tl,t,u,luz=.60-.10*u,tinta=(1,.88,.80));tl*=VIN;d=t>tb+.02;sx,sy=0,0;z=1.52+.10*u+.34*ss(tb-.02,tb+.16,t);X.ze(tl,BZ[i],max(pisca(t,[tb]),0),z,(430,600),(540,850),-1.2+2.2*ss(tb,tb+.2,t)+.4*math.sin(t*2),ez(i),1,'desc' if d else 'lado')
@plano(E(3)+.28)
def ninguem(tl,t,q,u,i): # engole em seco e nega
    ML(tl,t,u);tl*=VIN;g=pulso(q,.10,.20,.24,.38);n=W(4,0);neg=5*math.sin((t-n)*13)*pulso(t,n,n+.08,n+.5,n+.75);poe(tl,moca_meio(GRACA,BM[i],2.9+.10*u,(335,290),(560,850),g=-2+neg*.5,dx=neg*.8,dy=9*g-3*EN[i],cab=2.4,t=t));e=q/.75
    if 0<e<1:gota(tl,742+16*e,560+190*e*e,.55,.12,1-ss(.8,1,e))
@plano(W(4,'Eu')-.07)
def reservada(tl,t,q,u,i): # nariz em pé, e as curtidas entregando
    ML(tl,t,1+u,luz=.84);tl*=VIN;coracoes(tl,t,W(4,'super')-.05,16,540,1500,1050,3,h=1150,dur=1.2,passo=.055,esc=.9);poe(tl,moca_meio(ANIMA,BM[i],3.15+.12*u,(335,285),(545,850),g=4*ss(0,.25,q)+1.5*math.sin(t*4),dy=-7*ss(0,.2,q)-3*EN[i],cab=3,t=t));coracoes(tl,t,W(4,'reservada')-.10,9,540,1560,1000,8,h=900,dur=1.0,passo=.07,esc=1.25)
@plano(W(5,0)-.30)
def sei(tl,t,q,u,i):
    ZL(tl,t,u);tl*=VIN;X.ze(tl,BZ[i],.5,1.86+.05*u,(430,610),(540,850),.8*math.sin(t*1.6)+2.2*pulso(t,W(5,0),W(5,0)+.2,E(5,0),E(5,0)+.3),5*pulso(t,W(5,0)+.05,W(5,0)+.25,E(5,0)-.05,E(5,0)+.2),1,'moleL')
def com_celular(tl,t,q,i,tela,t0,circ=None,exp='desc',lid=0,troca=True,treme=0):
    ZL(tl,t,0,luz=.64);tl*=VIN;X.ze(tl,BZ[i],lid,1.40+.02*q,(440,610),(300,880),1.0+.7*math.sin(t*2.2),ez(i),1,exp);e=t-t0;s=sai(e/.24);g=5+1.2*math.sin(t*2.1)+5*amola(e-.05,16,.18);cola(tl,celular(tela,circ),782+780*(1-s)*troca,890+8*math.sin(t*2.6)+treme,.89,g)
@plano(W(5,'E')-.10)
def cracha(tl,t,q,u,i):
    com_celular(tl,t,q,i,OB['post0'],W(5,'foto')-.16,(196,906,214,44,(t-W(5,'antes'))/.42),lid=pisca(t,[W(5,'crachá')+.45]));coracoes(tl,t,W(5,'foto')+.12,14,955,1290,190,5,h=720,passo=.12,esc=.7)
@plano(W(6,0)-.08)
def fotinha(tl,t,q,u,i): # vai encolhendo de vergonha
    ML(tl,t,.5-u);tl*=VIN;z=3.0-.62*ss(W(6,'uma')-.05,E(6)+.1,t);poe(tl,moca_meio(GRACA,BM[i],z,(335,290),(560,860+110*ss(W(6,'uma'),E(6),t)),g=-4-3*ss(W(6,'uma'),E(6),t),dy=8*ss(W(6,'uma'),E(6),t)-3*EN[i],cab=2,t=t));e=(t-W(6,'fotinha')-.1)/.7;0<e<1 and gota(tl,735,600+170*e*e,.5,.12,1-ss(.8,1,e))
def rola(a,b,s): # passa de uma postagem para outra
    k=int(AP*sai(s));return a if k<=0 else b if k>=AP else np.vstack([a[k:],b[:k]])
@plano(W(7,0)-.10)
def viagem(tl,t,q,u,i):
    com_celular(tl,t,q,i,rola(OB['post0'],OB['post1'],(t-W(7,'faltam')+.12)/.26),-9,(186,906,204,46,(t-W(7,'viagem'))/.38),troca=False,lid=pisca(t,[W(7,'trinta')]));coracoes(tl,t,W(7,'faltam')+.10,16,955,1290,190,6,h=740,passo=.11,esc=.72)
CT=[(30,190,470,-9),(29,900,430,8),(28,170,1010,7),(27,925,980,-7),(26,330,250,5),(25,770,240,-6),(24,185,1300,-6),(23,905,1290,6)]
@plano(W(8,0)-.08)
def umavez(tl,t,q,u,i): # "uma vez!"… "por dia": chove postagem
    n=W(8,'Por');ML(tl,t,u*.6);tl*=VIN;h=ss(n-.05,n+.12,t);poe(tl,moca_meio(GRACA,BM[i],2.95-.35*h,(335,290),(555,850+30*h),g=-2+4*pulso(t,E(8,'vez'),E(8,'vez')+.25,n-.1,n)-3*h,dx=-3*pulso(t,E(8,'vez'),E(8,'vez')+.2,n-.1,n),dy=-3*EN[i]+4*h,cab=2.2,t=t))
    for k,(num,x,y,g) in enumerate(CT):
        e=t-n+.04-.075*k
        if e>0:s=1+.9*(1-sai(e/.13));cola(tl,OB[f'c{num}'],x,y,.98*s,g+6*amola(e-.1,22,.1),min(1,e/.05))
CORPO_T=np.vstack([OB['textao'],OB['textao']])
@plano(W(9,0)-.10)
def textao(tl,t,q,u,i): # rola o textão inteiro e para na foto do amor
    a,b=W(9,'textão')-.05,W(9,'amor')-.12;P2=OB['post2'];TX=np.vstack([P2[:118],CORPO_T])
    if t<a:s=rola(OB['post1'],np.vstack([P2[:118],TX[118:118+AP-118]]),(q+.02)/.22)
    elif t<b:v=int((TX.shape[0]-AP)*((t-a)/(b-a))**1.3);s=np.vstack([P2[:118],TX[118+v:AP+v]])
    else:s=rola(np.vstack([P2[:118],TX[-(AP-118):]]),P2,(t-b)/.16)
    com_celular(tl,t,q,i,s,-9,None,troca=False,treme=3*math.sin(t*70)*(a<t<b),lid=pisca(t,[b]));coracoes(tl,t,b+.05,18,950,1290,210,9,h=760,passo=.09,esc=.8)
@plano(W(10,0)-.10)
def serio(tl,t,q,u,i):
    fundo(tl,t,2.02+.06*u,(478,640),luz=.74);tl*=VIN**.7;moca(tl,BM[i],1.16+.06*u,(520,1040),(540,950),giro=-2+3*math.sin(t*6),brow=12,dy=-9*EN[i],cabelo=6,t=t)
@plano(W(10,'Já')-.05)
def quatro(tl,t,q,u,i):
    tq=W(10,'quatro');sx,sy=tranco(t,tq,20);k=ss(tq-.05,tq+.07,t);z=1.22+.20*k+.06*u;fundo(tl,t,2.1+.1*u,(478,645),(540+sx,860+sy),luz=.72,tinta=(1.24,.62,.50));riscos(tl,t,(540,900),(430,620),104,.024,forca=.25+.65*k,seed=3);moca(tl,BM[i],z,(490,1040),(540+sx,968+sy),giro=1.6-3.2*k,brow=8+10*k,dy=-10*EN[i],cabelo=7,t=t);tl*=VIN**.6
@plano(W(11,0)-.22)
def nemfoi(tl,t,q,u,i):
    fundo(tl,t,2.02+.05*u,(178,698),luz=.72);tl*=VIN;X.ze(tl,BZ[i],pisca(t,[W(11,'nem')-.02]),1.62+.10*u,(400,590),(540,830),.8*math.sin(t*1.9)-1.6*pulso(t,W(11,'nem'),W(11,'nem')+.2,W(11,'gordo'),W(11,'gordo')+.3)+2.6*math.sin((t-W(11,'nem'))*9)*pulso(t,W(11,'nem'),W(11,'nem')+.1,W(11,'foi'),W(11,'foi')+.25),ez(i),1,'serio')
PISL=E(11)-.02
@plano(W(11,'livramento')-.18)
def livramento(tl,t,q,u,i):
    fundo(tl,t,2.14+.08*u,(84,700),luz=.80);tl*=VIN;clareia(tl,540,700,760,(255,176,70),.20*ss(0,.4,q));e=t-PISL;l=0 if e<-.034 else 1.5 if e<0 or .30<e<=.35 else 2 if e<=.30 else 0;X.ze(tl,BZ[i],l,1.98+.10*u,(424,625),(540,820),1.5*ss(0,.3,q)+.5*math.sin(t*2),ez(i)+4*pulso(e,0,.14,.3,.5));k=(e-.03)/.46
    if 0<k<1:estrela(tl,372,612,128*math.sin(math.pi*k)**.7,-.22+.44*k)
def sombra(tl,*L):
    q=np.ones_like(xx8)
    for cx,cy,rx,ry in L:q*=1-.42*np.exp(-(((xx8-cx)/rx)**2+((yy8-cy)/ry)**2)**1.6)
    tl*=cv2.resize(q,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]
@plano(W(12,0)-.16)
def mesegue(tl,t,q,u,i): # os dois na mesa, um de frente para o outro
    zs=1.50+.03*u;fundo(tl,t,zs,(378,620),(540,866),nitido=True,luz=.80);tl*=VIN;s=W(12,'o');k=ss(s-.1,s+.35,t);sombra(tl,(270,1180,330,430),(820,1200,330,430));poe(tl,ze_meio(LADO,1.50+.02*u,(372,200),(258,850),g=1.2*math.sin(t*1.7)+3*pulso(t,E(12,'segue')-.1,E(12,'segue')+.1,E(12,'segue')+.6,E(12,'segue')+.9)));poe(tl,moca_meio(GRACA,BM[i],1.40+.03*u,(345,260),(810-26*k,1000),g=-3-4*k,dx=-10*k,dy=-3*EN[i],cab=1.6,t=t));TE.mesa_(tl,poe,1.50+.04*u,(378,930),(540,1400),((258,250,.20),(800,240,.20)))
@plano(W(13,0)-.18)
def seguir(tl,t,q,u,i): # botão de seguir, e o olhar dele por cima
    a,b=W(13,0),W(13,'segue');ZL(tl,t,u);tl*=VIN;X.ze(tl,BZ[i],pisca(t,[a+.62]),1.60+.05*u,(430,600),(540,960),1.2*math.sin(t*1.8),ez(i),1,'lado' if t<b+.3 else 'terno')
    e=t-a;c=t-b+.05;ap=1-.16*pulso(c,-.10,-.03,0,.06);cola(tl,CE['seguir' if c<0 else 'seguindo'],540,262,1.15*pula(e)*ap*(1+.12*math.exp(-max(0,c)/.08)*(c>0)),-3+1.2*math.sin(t*3))
# ---------- "Eu te acompanho": a rua, a moça e a luz dele atrás ----------
from abertura import PM as PTM,PZ as PTZ
MF=Figura(o+'/moca-anima-f.png',PTM);_zi=np.array(Image.open(o+'/ze-inteiro.png'))[:,::-1];Image.fromarray(_zi).save(o+'/ze-inteiro-espelho.png') if not os.path.exists(o+'/ze-inteiro-espelho.png') else None
ZE=Figura(o+'/ze-inteiro-espelho.png',{k:(756-x,y) for k,(x,y) in PTZ.items()})
def anda(t,vel=2.1):
    an=math.pi*vel*t;ab=abs(math.cos(an));k=1-ab;return dict(peE=(k*165,-k*30),torE=(k*130,-k*20),joeE=(k*52,0),peD=(-k*190,-k*46),torD=(-k*165,-k*34),joeD=(-k*52,0),maoE=(k*150,k*26),cotE=(k*50,0),maoD=(-k*110,-k*20),cotD=(-k*30,0),cabD=(8*math.sin(an*2),4*math.sin(an*2)),cabB=(12*math.sin(an*2),5*math.sin(an*2)),cabE=(5*math.sin(an*2),0)),k
@plano(W(13,'Eu')-.10)
def acompanho(tl,t,q,u,i):
    x0=-560+150*q;z=1.04+.03*u;im=CE['rua'];tl[:]=cv2.warpAffine(im,np.float32([[z,0,x0],[0,z,-60]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);g=ss(.10,.75,q);cola(tl,CE['lua'],236+26*q,372,.95);clareia(tl,236+26*q,372,210,(120,112,92),.5);tl*=.90-.10*g
    for px in(330+92,1250+92):clareia(tl,x0+z*px,-60+z*790,230,(255,196,110),.55)
    m,k=anda(t);zx=792;clareia(tl,zx,980,620,(255,178,70),.62*g);y=ZE.desenha(1.26,(378,1262),(zx,1640+6*math.sin(t*2)),dict(copa=(0,3*math.sin(t*2)),maoC=(0,3*math.sin(t*2))));al=y[...,3:]/255;c=y[...,:3].mean(2,keepdims=True)/255;pe=1-.72*np.clip((np.arange(ALT)[:,None,None]-1130)/520,0,1).astype('float32');bv=brilho_volta(y,90)[...,None]*g*(.85+.15*math.sin(t*5));tl+=(255-tl).clip(0,255)*bv*np.array([1,.74,.34],'float32')*.80;ou=.50*y[...,:3]*np.array([1.06,.98,.80],'float32')+.50*np.array([255,204,108],'float32')*(.26*al+.90*c);A=al*.86*g*pe;tl*=1-A;tl+=ou*.86*g*pe*1.05
    nevoa(tl,t,1180,.42*g,(255,204,120));pes_=.5;cv2.ellipse(tl,(350,1650),(190,26),0,0,360,(38,26,30),-1,cv2.LINE_AA) if False else None;v=tl[1600:1700,120:600];yy_,xx_=np.mgrid[0:100,0:480].astype('float32');v*=(1-.5*np.exp(-(((xx_-240)/190)**2+((yy_-52)/24)**2)))[...,None];w=MF.desenha(.90,(400,1262),(352,1654-22*k),m,giro=-1.5);bw=brilho_volta(w,34)[...,None]*g;tl+=(255-tl).clip(0,255)*bw*np.array([1,.76,.38],'float32')*.35;poe(tl,w);tl*=VIN**.6
# ---------- olho gordo ----------
@plano(W(14,0)-.22)
def existe(tl,t,q,u,i): # ele sério, o olho se abre no escuro
    ZL(tl,t,u,luz=.34,tinta=(.92,.86,.96));tl*=VIN;a=W(14,'gordo');ab=max(.08,ss(a-.1,a+.22,t)*(1-.96*pulso(t,a+.80,a+.86,a+.90,a+.98)));al=.80*ss(a-.16,a+.02,t);clareia(tl,812,424,330,(150,150,40),.16*al);cola(tl,CE['olho'],812+5*math.sin(t*1.3),424,.56,-4,al,ey=ab);X.ze(tl,BZ[i],pisca(t,[W(14,'moça')+.42]),1.62+.08*u,(430,610),(372,950),.7*math.sin(t*1.5),ez(i),1,'serio');tl*=np.array([.97,.96,1.0],'float32')
_g=np.linspace(0,1,AP)[:,None,None];NOITE=np.dstack([np.repeat(np.array([[[34,20,40]]],'float32')*(1-_g)+np.array([[[14,8,16]]],'float32')*_g,LP,1),np.full((AP,LP),255,'float32')]).astype('float32')
@plano(W(14,'mas')-.06)
def convidou(tl,t,q,u,i): # o olho dentro do celular dela
    c=W(14,'convidou');ZL(tl,t,0,luz=.26,tinta=(.9,.8,1));tl*=VIN;s=NOITE.copy();ab=max(.03,ss(.10,.38,q)*(1-.96*pulso(t,c-.10,c-.05,c-.03,c+.05)));sx,sy=tranco(t,c,14);k=ss(c-.05,c+.10,t);rgb=s[...,:3].copy();clareia_=np.exp(-(((np.mgrid[0:AP,0:LP][1]-LP/2)**2+(np.mgrid[0:AP,0:LP][0]-AP*.46)**2)/(300**2)))[...,None];rgb+=clareia_*np.array([120,116,30],'float32')*(.5+.5*k);cola(rgb,CE['olho'],LP/2+(10*math.sin(t*2.3)),AP*.46,.60*(1+.05*k),0,1,ey=ab);s[...,:3]=rgb.clip(0,255);clareia(tl,540+sx,860,720,(150,150,50),.24+.16*k)
    cola(tl,OB['post0'],140,560,.44,-14,.5);cola(tl,OB['post1'],950,500,.44,12,.5);cola(tl,OB['post2'],120,1180,.44,10,.5);cola(tl,OB['c30'],960,1130,.9,-9,.5);cola(tl,celular(s),540+sx,880+sy,1.02+.05*u+.07*k,-2+1.5*math.sin(t*1.7))
# ---------- a semente ----------
TS,TQm,TM,TN=W(15,'semente'),W(15,'Quem'),W(15,'mostrar'),W(15,'não');TD=W(15,'desenterra')
_py,_px=np.mgrid[0:1000,0:620].astype('float32');RAIO=np.hypot(_px-310,_py-560)
def torrao(k):
    f=Folha(80,80,120+k,2);r=np.random.default_rng(40+k);f.forma(curva([(40+(22+r.random()*11)*math.cos(a),40+(20+r.random()*11)*math.sin(a)) for a in np.linspace(0,6.28,8)[:-1]],True),[(122,76,50),(104,62,42),(142,92,62)][k],5,mancha=.12);[f.pena([(30+r.random()*20,30+r.random()*20),(36+r.random()*20,34+r.random()*20)],2.4,cor=(60,34,24)) for _ in range(3)];return f.pronta()
TOR=[torrao(k) for k in range(3)]
r_=np.random.default_rng(8);TORR=[(r_.normal()*95,r_.random()*50-20,r_.normal()*300,-380-r_.random()*620,9+r_.random()*20,r_.random()*6) for _ in range(40)]
@plano(W(15,0)-.20)
def semente(tl,t,q,u,i):
    z=1.16+.05*ss(0,TS+.5-W(15,0),q)-.04*ss(TD,TD+.6,t);m=ss(TN-.05,TN+.35,t);mp=ss(TN+.02,TN+.16,t);sx,sy=tranco(t,TD+.02,16);cy=1010+240*ss(TD-.05,TD+.55,t);cx=540;M=np.float32([[z,0,cx+sx-z*600],[0,z,cy+sy-z*1180]]);tl[:]=cv2.warpAffine(CE['terra'],M,(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    sobe=sai((t-TD-.02)/.50)*(t>TD);treme=5*math.sin(t*62)*pulso(t,TQm-.05,TQm+.1,TD-.02,TD+.05);viva=1-m;br=(.45+.10*math.sin(t*4))*(1+.9*pulso(t,TS-.05,TS+.15,TS+.5,TS+1.1))*viva*(1-.65*sobe);X_=cx+sx+treme;Y_=cy+sy-545*sobe+10*math.sin(t*3)*sobe
    if sobe>0: # buraco que fica
        cola(tl,CE['buraco'],cx+sx,cy+sy,z*(.92+.08*min(1,sobe*3)),0,min(1,sobe*8),ancora=(320,640))
    clareia(tl,X_,Y_,330,(255,186,80),br);r=88+ss(TS-.05,TS+.95,t)*600;k=np.clip((r-RAIO)/14,0,1)[...,None];gi=3*math.sin(t*3.2)*sobe-14*m*sobe;E_=z*.90
    if mp<1:cola(tl,CE['planta']*k,X_,Y_,E_,gi,1-mp,ey=1-.16*m,ancora=(310,560));r<130 and cola(tl,CE['semente'],X_,Y_,E_,gi,1,ancora=(310,560))
    if mp>0:cola(tl,CE['murcha'],X_,Y_+16*m,E_,gi*.4,mp,ey=1.10-.10*ss(TN+.05,TN+.5,t),ancora=(310,560))
    e=t-TD-.02
    if 0<e<1.3:
        for n_,(a,b,vx,vy,s,g) in enumerate(TORR):x,y=cx+a+vx*e,cy-430+b+vy*e+1500*e*e;y<ALT+40 and cola(tl,TOR[n_%3],x,y,s/27,g*57+e*(300 if n_%2 else -260))
    if t>=TM-.22: # a câmera do celular
        if m<1:visor(tl,t,110,176,970,1090);rec(tl,t,160,250)
        flash(tl,t-TM-.10,.30);m<1 and coracoes(tl,t,TM+.16,12,800,960,420,4,h=620,passo=.05,esc=.75)
    if m>0:c=tl.mean(2,keepdims=True);tl[:]=(tl*(1-.72*m)+c*.72*m*np.array([1.02,.98,.94],'float32'))*(1-.30*m)
    f=(t-TN-.30)/.9
    if f>0:cv2.ellipse(tl,(int(X_+170+50*math.sin(f*7)),int(Y_-190+430*f)),(30,13),int(60*math.sin(f*6)),0,360,(24,14,11),-1,cv2.LINE_AA);cv2.ellipse(tl,(int(X_+170+50*math.sin(f*7)),int(Y_-190+430*f)),(25,9),int(60*math.sin(f*6)),0,360,(104,78,48),-1,cv2.LINE_AA)
    tl*=VIN**.7
# ---------- conselho ----------
@plano(W(16,0)-.22)
def conta(tl,t,q,u,i):
    fundo(tl,t,2.02+.05*u,(178,698),luz=.80);tl*=VIN;clareia(tl,540,800,800,(255,176,80),.10);X.ze(tl,BZ[i],pisca(t,[W(16,'der')-.05]),1.70+.10*u,(400,592),(540,830),1.2*math.sin(t*1.8),ez(i),1,'terno')
import terreiro as T_;_c=T_.CHAMAS;T_.CHAMAS=[(x,y) if (x,y)!=(377,577) else (-900,-900) for x,y in _c];TO=Terreiro(o,'terreiro-orixas.png');T_.CHAMAS=_c # o congá com os Orixás na mesa (desenho do dono do canal); no lugar da vela do meio agora tem uma imagem
_al=np.array(Image.open(o+'/amp/orixas_100_300.png')).astype('float32');_al=cv2.resize(_al,(560*3,570*3),interpolation=cv2.INTER_AREA);_f=np.ones((570,560),'float32');_f[:14]=_f[-14:]=0;_f[:,:14]=_f[:,-14:]=0;_f=cv2.resize(cv2.GaussianBlur(_f,(0,0),7),(1680,1710),interpolation=cv2.INTER_LINEAR)[...,None];ALTAR=np.dstack([_al*_f,_f*255]).clip(0,255).round().astype('uint8')
def altar(tl,t,z,foco,pos,luz=1):
    M=lambda k,a=0,b=0:np.float32([[z/k,0,pos[0]-z*(foco[0]-a)],[0,z/k,pos[1]-z*(foco[1]-b)]]);tl[:]=cv2.warpAffine(TO.sala,M(2),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);poe(tl,cv2.warpAffine(ALTAR,M(3,100,300),(LARG,ALT),flags=cv2.INTER_LINEAR));tl*=luz;g=cv2.warpAffine(TO.halo,M(1),(LARG,ALT),flags=cv2.INTER_LINEAR).astype('float32')@np.array(TE.treme(t),'float32');tl+=g[...,None]*(1/255)*np.array([255,176,84],'float32')*.46
@plano(W(16,'Antes')-.14)
def deus(tl,t,q,u,i): # começa nos Orixás da mesa e sobe até Oxalá
    k=ss(.12,1.55,q);z=lerp(3.0,2.6,k)+.05*u;y=lerp(900,800,k);altar(tl,t,z,(378,lerp(650,480,k)),(540,y),.94+.08*k);clareia(tl,540,y+z*(470-lerp(650,480,k)),470,(255,214,140),.05+.17*k);tl*=VIN**.7
PISG=E(16)-.10
@plano(W(16,'E')-.12)
def segredo(tl,t,q,u,i):
    fundo(tl,t,2.12+.07*u,(84,700),luz=.78);tl*=VIN;a=W(16,'que');e=t-PISG;l=0 if e<-.034 else 1.5 if e<0 or .30<e<=.35 else 2 if e<=.30 else pisca(t,[a-.08]);k=ss(a-.08,a+.12,t);X.ze(tl,BZ[i],l,1.74+.05*u+.36*k,(424,615+10*k),(540,830),1.0+.6*math.sin(t*2)-2.2*k,ez(i)+4*pulso(e,0,.14,.3,.5));c=(e-.03)/.46
    if 0<c<1:estrela(tl,380,590,128*math.sin(math.pi*c)**.7,-.22+.44*c)
@plano(W(17,0)-.12)
def aprendi(tl,t,q,u,i):
    ML(tl,t,u,luz=.86);tl*=VIN;poe(tl,moca_meio(ANIMA,BM[i],2.95+.08*u,(335,288),(552,850),g=3*math.sin(t*6),dy=-5*abs(math.sin(t*6))-3*EN[i],cab=3.4,t=t))
@plano(W(17,'Posso')-.16)
def selfie(tl,t,q,u,i): # já com a câmera ligada, e ele sério atrás
    fundo(tl,t,2.55,(104,640),(540,900),luz=.84);X.ze(tl,0,.5 if t<E(17)+.12 else pisca(t,[E(17)+.30]) or .5,1.48,(420,620),(318,862),1.0*math.sin(t*1.3),0,1,'mole');s=1-sai(q/.22);poe(tl,moca_meio(ANIMA,BM[i],2.62,(335,290),(752,1150+500*s),g=7+2*math.sin(t*5),dy=-3*EN[i],cab=2.6,t=t));visor(tl,t,86,300,994,1380);rec(tl,t,140,372);b=30;tl[:,:b]=tl[:,-b:]=(22,16,18);f=(q-.02);flash(tl,f,.14,.7)
    cv2.circle(tl,(540,1700),74,(255,250,240),9,cv2.LINE_AA);cv2.circle(tl,(540,1700),54,(226,44,38),-1,cv2.LINE_AA)
@plano(W(18,0)-.30)
def omoca(tl,t,q,u,i): # fecha os olhos e balança a cabeça
    n=W(18,'moça');l=.5 if t<n-.02 else 1;ZL(tl,t,u);tl*=VIN;X.ze(tl,BZ[i],l,1.88+.05*u,(430,612),(540,850),4.2*math.sin((t-n)*7.5)*pulso(t,n,n+.15,E(18)+.1,E(18)+.5),5*ss(n,n+.3,t),1,'moleL')
@plano(W(19,0)-.24)
def evoce(tl,t,q,u,i): # olha para quem está vendo
    a=W(19,'Já');k=ss(a-.08,a+.12,t);fundo(tl,t,2.30+.05*u,(104,690),luz=.72);tl*=VIN;X.ze(tl,BZ[i],pisca(t,[W(19,0)-.20,a-.06,W(19,'hora')+.1]),2.06+.05*u-.30*k,(440,632-10*k),(548,830+60*k),-1.4*ss(0,.25,q)+.8*math.sin(t*2),ez(i))
@plano(W(19,'Essa')-.10)
def contaaqui(tl,t,q,u,i):
    fundo(tl,t,2.12+.05*u,(84,700),luz=.80);tl*=VIN;p=E(19)+.20;e=t-p;l=0 if e<-.034 else 1.5 if e<0 or .30<e<=.35 else 2 if e<=.30 else 0;X.ze(tl,BZ[i],l,1.80+.06*u,(424,615),(540,880),1.2*math.sin(t*2.4),ez(i));c=(e-.03)/.46
    if 0<c<1:estrela(tl,390,650,120*math.sin(math.pi*c)**.7,-.22+.44*c)
@plano(W(20,0)-.42)
def proximo(tl,t,q,u,i): # a sala vazia, a próxima senha
    a=W(20,0);zs=1.50+.02*u;fundo(tl,t,zs,(378,620),(540,866),nitido=True,luz=.82);tl*=VIN;sombra(tl,(292,1190,330,420));e=t-a+.12;cola(tl,CE['senha1' if e<.05 else 'senha2'],872,300,1.05,6*amola(max(0,e),13,.35),1,ex=1 if abs(e)>.10 else max(.05,abs(e)/.10),ancora=(165,14));X.ze(tl,BZ[i],pisca(t,[a-.30]),.82+.05*ss(a-.05,a+.08,t),(400,640),(300,962),-2.0*pulso(t,a-.05,a+.08,a+.3,a+.6)+.5*math.sin(t*2),-5*pulso(t,a-.05,a+.06,a+.25,a+.5));TE.mesa_(tl,poe,1.50+.02*u,(378,930),(540,1400),((292,250,.20),))
CORT=[p[0] for p in PL]+[D]
Y_LEG=dict(umavez=1560,queixas=806,semente=1590,selfie=1530,convidou=1560,cracha=1540,viagem=1540,textao=1540,acompanho=1500,proximo=1540)
def quadro(i):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];f(tl,t,t-a,(t-a)/(b-a),i);y=Y_LEG.get(f.__name__,1510)
    for (x,z,tx,cor,tam,fl),im in zip(LEG,LI):
        if x<=t<z and not(f.__name__=='deus' and x<a-.01):g=(2.2*math.sin(t*38) if tam>=150 else 0);carimba(tl,im,t,x,540,y,g*.5-(3 if tam>=150 else 0)*.6,.16)
    if f.__name__=='evoce' and t>=W(19,'Já')-.05:carimba(tl,PERG,t,W(19,'Já')-.05,540,402,-1.4,.5)
    if f.__name__=='contaaqui':
        carimba(tl,PERG,t,-1,540,402,-1.4,0) if t<W(19,'contar')-.03 else carimba(tl,AQUI,t,W(19,'contar')-.03,540,360,-2,.5);e=t-W(19,'contar');e>0 and cola(tl,CE['balao'],866,560+10*math.sin(t*8),pula(e)*1.1,6*math.sin(t*5))
    tl*=np.array([1.015,.99,.95],'float32');return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':
    print('duração',round(D,2),'cortes',[(p[1].__name__,round(p[0],2)) for p in PL]);print('boca aberta por fala',[(f,round(float(np.mean([(BZ if QUEM[f]=='Z' else BM)[min(N-1,int(x*FPS))]>0 for x in np.arange(W(f,0),E(f),1/FPS)])),2)) for f in range(2,21)]);print('maior intervalo entre cortes',round(max(b-a for a,b in zip(CORT,CORT[1:])),2))
    if modo.startswith('q:'): # q:arquivo:t1,t2…
        _,arq,ts=modo.split(':');ts=[float(x) for x in ts.split(',')]
        with Pool(4) as p:fr=p.map(quadro,[min(N-1,round(t*FPS)) for t in ts],chunksize=1)
        c=6;P=Image.new('RGB',(312*c,556*math.ceil(len(fr)/c)));[P.paste(Image.fromarray(f).resize((310,551),Image.LANCZOS),(312*(j%c),556*(j//c))) for j,f in enumerate(fr)];P.save(f'{o}/{arq}.jpg',quality=88)
