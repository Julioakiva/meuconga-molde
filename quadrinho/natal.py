# "Macumbeiro não tem Natal?": conversa curta de Natal com o Seu Zé e a moça, com os mesmos desenhos da consulta
import sys,json,math,os,wave,numpy as np,cv2
from multiprocessing import Pool
o=sys.argv[1];modo_=sys.argv[2] if len(sys.argv)>2 else 'nada';sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from parte2 import * # personagens, fundos, celular, placas e truques já prontos
from pecas_natal import NA
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA,_nuvem
import tempo_natal as TN
from tempo_natal import FALAS,QUEM,PED,T,au,W,E,FIM,N,D,CORT,MSG,PISZ,R # as falas, os silêncios e o começo de cada cena
_wv=wave.open(R+'audios/natal-ceia/conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 else float(_rm[min(len(_rm)-1,int(a*100))])
fala=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-6),d=b-a) for f,F in enumerate(FALAS) if QUEM[f]==q for p,a,b in F],lambda t:fala(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(len(FALAS))) else 0,N)
BM,BZ=_bocas('M'),_bocas('Z');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N)],np.hanning(9)/np.hanning(9).sum(),'same');ez=lambda i,k=-2.4:k*EN[i]
# ---------- legendas ----------
OURO=(255,211,77,255);BRANCO=(255,250,240,255)
LE={0:'Seu Zé!*150|Minha tia|me botou|pra fora*150|da ceia!*140',1:'Ô, minha filha…|o que foi|que ela falou?',2:'Que macumbeiro|não tem Natal!*128|Que a gente|não acredita|em Jesus!*136|E ainda escondeu|a rabanada!*150',3:'A rabanada…*124|foi maldade.*128',4:'E quem é|aquele ali…|no alto|do congá?*124',5:'É…*128|é Jesus,*128|Seu Zé.',6:'Aqui,*124|ele também|atende por|Oxalá.*156',7:'Na casa|da sua tia,|ele é visita|de Natal.*128|Aqui…*128|ele mora.*156',8:'Agora vai lá…|e dá um abraço|nela.*124|O aniversariante|ia gostar.*120',9:'E traz*124|a rabanada.*136',10:'E você?*130|Já ouviu isso|na ceia?*120|Conta aqui.*136|E feliz Natal!*136'}
LEG=[]
for f,tx in LE.items():
    i=0;C=tx.split('|')
    for k,c in enumerate(C):
        c,tam=(c.split('*')+['108'])[:2];n=len(c.split());a=W(f,i)-.03;i+=n;z=W(f,i)-.03 if i<len(FALAS[f]) else E(f)+.22
        if i<len(FALAS[f]) and z-E(f,i-1)>.40:z=E(f,i-1)+.26
        LEG.append((a,z,c,OURO if QUEM[f]=='Z' else BRANCO,int(tam),f))
    assert i==len(FALAS[f]),(f,i)
for k,x in enumerate(LEG): # a legenda some quando a próxima chega ou quando a cena muda depois da palavra
    z=min(x[1],LEG[k+1][0]) if k+1<len(LEG) else x[1];e=max(E(x[5],i) for i in range(len(FALAS[x[5]])) if E(x[5],i)<=x[1]+.01 and W(x[5],i)<x[1]-.01) if x[1]<E(x[5]) else E(x[5]);z=min([z]+[c for c in CORT if e-.06<=c<z]);LEG[k]=(x[0],z)+x[2:]
LI=[legenda(x[2],x[3],x[4]) for x in LEG];TIT=placa('MACUMBEIRO\nNÃO TEM NATAL?',104);PERG=placa('JÁ OUVIU ISSO\nNA CEIA?',88);AQUI=placa('CONTA AQUI!',118);FELIZ=placa('FELIZ NATAL!',130,(206,46,42),(255,246,226))
# ---------- pisca-pisca no alto da tela ----------
FIO=lambda x:172+74*(1-((x-540)/570)**2)
def cola4(a,im,x,y,esc,giro,ancora): # igual ao cola, mas em cima de uma folha transparente
    h,w=a.shape[:2];g=math.radians(giro);c,n=math.cos(g)*esc,math.sin(g)*esc;ax,ay=ancora;r=np.clip(cv2.warpAffine(im,np.float32([[c,-n,x-c*ax+n*ay],[n,c,y-n*ax-c*ay]]),(w,h),flags=cv2.INTER_AREA),0,255);a*=1-r[...,3:]/255;a+=r
def _fio():
    f=Folha(1080,340,5,2);f.pena([(x,FIO(x)) for x in range(-30,1120,12)],8,cor=(24,34,22),afina=False);f.pena([(x,FIO(x)-1) for x in range(-30,1120,12)],3,cor=(70,104,66),afina=False);R_=[]
    for par in(0,1):
        a=f.pronta();g=np.zeros((340,1080,3),'float32');yy_,xx_=np.mgrid[0:340,0:1080].astype('float32')
        for k in range(11):
            x=-30+1140*(k+.5)/11;y=FIO(x);c=k%4;ac=(k%2)==par;cola4(a,NA[f'l{c}{int(ac)}'],x,y-4,.82,(-1)**k*7,(45,14))
            if ac:g+=np.exp(-(((xx_-x)**2+(yy_-y-48)**2)/62**2))[...,None]*np.array([(255,80,60),(255,190,80),(110,220,100),(90,170,255)][c],'float32')*.55
        R_.append((a,g*np.clip((336-yy_)/110,0,1)[...,None]**.8)) # o brilho morre antes da borda de baixo
    return R_
LUZ=_fio()
from entrega import arroba
_a=np.array(arroba(o)).astype('float32')[:260];AR=(_a[...,:3]*_a[...,3:]/255,1-_a[...,3:]/255) # @ do canal, já dentro da gravação
def luzinhas(tl,t,vel=2.1,forca=1):
    a,g=LUZ[int(t*vel)%2];q=tl[:340];q+=g*forca*(.88+.12*math.sin(t*9));q*=1-a[...,3:]/255;q+=a[...,:3]
_L=[1,2.1] # força e velocidade do pisca-pisca
def _com(f):
    def g(tl,t,*a,**k):f(tl,t,*a,**k);_L[0] and luzinhas(tl,t,_L[1],_L[0])
    return g
fundo,ZL,ML,altar=map(_com,(fundo,ZL,ML,altar))
# ---------- luz e pétalas em volta de Oxalá (nunca na frente da imagem) ----------
_ang=np.arctan2(yy8-1,xx8-1)
def raios(tl,t,cx,cy,f,r0=300):
    d=np.hypot(xx8-cx,yy8-cy);a=np.arctan2(yy8-cy,xx8-cx);q=(.5+.5*np.sin(a*9+t*.35))**2*(.6+.4*np.sin(a*5-t*.22+1));q=q*np.clip((d-r0)/220,0,1)*np.exp(-np.clip(d-r0,0,None)/620)*f;tl+=cv2.resize(q.astype('float32'),(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*np.array([255,206,120],'float32')
_rp=np.random.default_rng(6);PETS=[(_rp.random(),_rp.random(),.7+.5*_rp.random(),_rp.random()*6.28,k%3,.75+.5*_rp.random()) for k in range(34)]
def petalas(tl,t,al=1,livre=230,n=34,y1=1420,altar_=True):
    for a,b,v,f,k,s in PETS[:n]:
        lado=1 if a>.5 else -1;u=(a*2)%1;x=540+lado*(livre+u*(560-livre))+22*math.sin(t*1.6*v+f);y=(b*1700+t*210*v)%1700+230
        if abs(x-540)<livre-30 and y<y1:continue
        if altar_ and abs(x-540)<470:al_=al*(1-ss(780,940,y)) # some antes de chegar perto dos Orixás
        else:al_=al
        if al_<=0:continue
        cola(tl,NA[f'pet{k}'],x,y,s,40*math.sin(t*2.1*v+f)+t*30*v,al_*min(1,(y-230)/120))
def nota(t,a,d=.24):return pula(t-a,d)
# ---------- planos ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],f.__name__;PL.append((CORT[len(PL)],f));return f
@plano
def grito(tl,t,q,u,i):
    tz=W(0,'Zé');sx,sy=tranco(t,tz,20);z=1.30+.05*u+.13*ss(tz-.05,tz+.07,t);fundo(tl,t,2.05+.10*u,(478,640),(540+sx,860+sy),luz=.72,tinta=(1.18,.84,.66));riscos(tl,t,(540,980),(430,600),96,.024,forca=.35+.6*ss(tz-.06,tz+.03,t));moca(tl,BM[i] if t>.10 else max(BM[:24]),z,(485,1040),(540+sx,1035+sy),giro=-1.5+2.5*pulso(t,tz-.05,tz+.05,tz+.2,tz+.5),brow=16*ss(tz-.1,tz+.05,t),dy=-10*EN[i],cabelo=7,t=t);tl*=VIN**.6
from flash_natal import fora_,casa_ # a tia bota a moça pra fora
@plano
def fora(tl,t,q,u,i):fora_(tl,t,q,u,i,W,E,EN)
@plano
def minhafilha(tl,t,q,u,i): # os dois na mesa, com o congá no meio
    fundo(tl,t,1.50+.03*u,(378,620),(540,866),nitido=True,luz=.82);tl*=VIN;sombra(tl,(292,1190,330,420),(800,1200,330,430));X.ze(tl,BZ[i],pisca(t,[W(1,'filha')+.30]),.80+.02*u,(400,640),(292,962),-1.0+.5*math.sin(t*2),ez(i,-2),1,'lado');moca(tl,0,.545+.012*u,(560,1000),(800+3*math.sin(t*19),1010+5*abs(math.sin(t*9))),giro=2.0*math.sin(t*9),cabelo=6,t=t,brow=8);TE.mesa_(tl,poe,1.50+.03*u,(378,930),(540,1400),((292,250,.20),(800,240,.20)))
@plano
def oquefoi(tl,t,q,u,i):
    fundo(tl,t,2.00+.06*u,(178,698),luz=.78);tl*=VIN;X.ze(tl,BZ[i],0,1.66+.10*u,(400,590),(540,850),-1.5+1.6*math.sin(t*2.4),ez(i),1,'lado')
def tela(t,T3): # mensagens que chegam no grupo
    n=sum(t>=a for a in T3);a=T3[n-1] if n else t;v=NA[f'g{n}'];return v
@plano
def semnatal(tl,t,q,u,i): # ela mostra o celular
    fundo(tl,t,2.0,(478,640),(540,900),luz=.72,tinta=(1.10,.86,.72));tl*=VIN**.6;moca(tl,BM[i],.96+.03*u,(500,1040),(318,1080),giro=-2+3.2*math.sin(t*8),brow=14,dy=-9*EN[i],cabelo=6,t=t);e=t-MSG[0];s=sai((q+.03)/.20);cola(tl,celular(tela(t,MSG)),784+640*(1-s),930+7*math.sin(t*2.6),.86*(1+.05*math.exp(-max(0,e)/.08)*(e>0)),6+1.4*math.sin(t*2.3)+4*amola(e,22,.10))
@plano
def grupo(tl,t,q,u,i): # a tela cheia, com a tia tirando ela do grupo
    ML(tl,t,0,luz=.34,tinta=(1.1,.72,.62));tl*=VIN;clareia(tl,540,880,640,(255,150,90),.20);e=min((t-a for a in MSG if t>=a),default=9);r=t-MSG[2];sx,sy=tranco(t,MSG[2]+.02,13);cola(tl,celular(tela(t,MSG)),540+sx,900+sy,1.12+.05*u+.04*math.exp(-e/.07),-3+1.2*math.sin(t*2)+3*amola(e,22,.10));r>0 and gota(tl,890,430+240*r*r,.62,.12,1-ss(.8,1,r))
_pn=[painel((206,64,52),(224,92,70),11,26),painel((96,34,34),(126,46,40),12,30)]
@plano
def trancada(tl,t,q,u,i): # rabanada no cofre da tia
    a=W(2,'escondeu')+.12;b=W(2,'rabanada')-.03;k=t-a;sx,sy=tranco(t,a,16);bx,by=tranco(t,b,16);sx+=bx;sy+=by;fundo(tl,t,2.0,(478,640),(540,1160),luz=.74,tinta=(1.25,.60,.52));z=.80+.05*ss(b-.04,b+.08,t);moca(tl,BM[i],z,(560,1000),(540+sx*.6,1296+sy*.6),giro=2.6*math.sin(t*7),brow=16,dy=-9*EN[i],cabelo=6,t=t);tl*=VIN**.5
    r=ss(0,.10,k);p=_pn[0]*(1-r)+_pn[1]*r;cola(p,NA['rabanada'],540+sx,655+sy,.74*pula(q+.05,.16,.16));y=330-720*(1-sai((k+.16)/.16))
    if k>-.16:cola(p,NA['cupula'],540+sx,492+(y-330)+sy,.81)
    if k>.10:cola(p,NA['corrente'],540+sx,570+sy,.755*pula(k-.10,.14,.34),2.5*amola(k-.14,30,.12))
    de=int(960*(1-sai((q+.08)/.20)));h=980-de
    if h>0:v=tl[:h];m=PM[de:];c=CAL[de:];w=CALB[de:];v*=1-m;v+=p[de:]*m;v*=1-c;v+=np.array([24,14,11],'float32')*(c-w).clip(0,1)+np.array([250,242,226],'float32')*w
@plano
def arabanada(tl,t,q,u,i): # silêncio; ele abaixa o olhar
    ZL(tl,t,u,luz=.62-.10*u,tinta=(1,.88,.80));tl*=VIN;a=W(3,0);X.ze(tl,BZ[i],.5 if t<a+.10 or t>E(3,1)+.10 else 0,1.56+.12*u,(430,600),(540,870),-1.0+3.2*ss(.05,.45,q)-2*pulso(t,a-.05,a+.15,E(3,1),E(3,1)+.3),ez(i)+7*ss(.05,.4,q),1,'serio')
@plano
def maldade(tl,t,q,u,i): # balança a cabeça
    m=W(3,'maldade');fundo(tl,t,2.30+.06*u,(104,690),luz=.58,tinta=(1,.86,.80));tl*=VIN;X.ze(tl,BZ[i],1 if m-.02<t<m+.30 else .5 if m-.06<t<m+.35 else 0,2.02+.10*u,(424,622),(540,850),3.6*math.sin((t-m)*9)*pulso(t,m-.05,m+.1,E(3)+.05,E(3)+.40),ez(i),1,'serio')
@plano
def quem(tl,t,q,u,i): # aponta com o olhar para o alto
    a=W(4,'aquele');k=ss(a-.10,a+.25,t);ZL(tl,t,u,luz=.74);tl*=VIN;clareia(tl,1010,250,620,(255,190,96),.34*k);X.ze(tl,BZ[i],pisca(t,[a-.14]),1.72+.08*u,(430,605),(540,880),1.0-4.6*k,ez(i)-8*k,1,'normal' if t<a-.05 else 'terno')
@plano
def noalto(tl,t,q,u,i): # a luz sobe dos Orixás da mesa até Oxalá, e fica em silêncio
    f=E(4)+.05;c=W(4,'congá');k=ss(0,f-W(4,'no')+1.4,q);z=2.26+.50*k;y=lerp(792,718,k);altar(tl,t,z,(378,478),(540,y),1.02);cy=y+z*(470-478);l=ss(c-.10,f+.45,t);yf=lerp(1330,-260,ss(.10,c+.12-W(4,'no')+.12,q));tl*=(.24+.76*np.clip((np.arange(ALT)-yf)/430,0,1))[:,None,None]
    clareia(tl,540,cy,470,(255,214,140),.22*l);raios(tl,t,540,cy,.36*l,330);tl*=VIN**.7;l>0 and petalas(tl,t,l,300)
@plano
def ejesus(tl,t,q,u,i): # a ficha cai
    ML(tl,t,u,luz=.86);tl*=VIN;clareia(tl,60,300,760,(255,196,104),.30);j=W(5,'Jesus');poe(tl,moca_meio(GRACA,BM[i],2.72+.22*u,(335,290),(555,890),g=-4+3*ss(j-.1,j+.3,t),dy=-4*ss(0,.5,q)-3*EN[i],cab=1.6,t=t))
@plano
def aqui1(tl,t,q,u,i):
    fundo(tl,t,2.02+.05*u,(178,698),luz=.84);tl*=VIN;clareia(tl,900,420,760,(255,184,88),.22);X.ze(tl,BZ[i],pisca(t,[E(6,0)+.05]),1.70+.10*u,(400,592),(540,870),.8*math.sin(t*1.9)+1.5*ss(0,.3,q),ez(i),1,'terno')
@plano
def oxala(tl,t,q,u,i): # a imagem inteira, com a luz crescendo
    z=2.80+.14*u;y=665;altar(tl,t,z,(378,478),(540,y),1.02);cy=y+z*(470-478);l=ss(W(6,'Oxalá')-.15,W(6,'Oxalá')+.35,t);clareia(tl,540,cy,480,(255,220,150),.18+.14*l);raios(tl,t,540,cy,.22+.24*l,360);tl*=VIN**.7;petalas(tl,t,1,320)
@plano
def casatia(tl,t,q,u,i):casa_(tl,t,q,u,i)
@plano
def visita(tl,t,q,u,i): # as folhas passam em branco e param no dia 25
    c=W(7,'Natal');n=int(min(5,max(0,(q-.10)/.105)));e=q-.10-.105*n if n<5 else q-.10-.525;fundo_=painel_cal();tl[:]=fundo_;tl*=VIN;z=1.14+.03*u+.05*ss(c-.05,c+.10,t);y=930
    if n<5 and e>0:cola(tl,NA[f'mes{n+1}'],540,y,z,-2);cola(tl,NA[f'mes{n}'],540-70*(e/.105),y-260*(e/.105),z,-2-14*(e/.105),1-ss(.6,1,e/.105))
    else:cola(tl,NA[f'mes{n}'],540,y,z,-2+3*amola(e,20,.12))
    if t>c-.06: # risco vermelho no 25
        k=(t-c+.06)/.30;g=math.radians(-2);u_,v_=(86+98*5-380)*z,(326+92*3-430)*z;x,yy=540+u_*math.cos(g)-v_*math.sin(g),y+u_*math.sin(g)+v_*math.cos(g);a=np.linspace(-2.3,-2.3+6.9*min(1,k),60);r=1+.04*np.sin(a*3);P=np.stack([x+72*z*.86*r*np.cos(a),yy+56*z*.86*r*np.sin(a)],1);cv2.polylines(tl,[np.round(P*16).astype('int32')],False,(214,36,34),14,cv2.LINE_AA,4)
_pc=[]
def painel_cal():
    if not _pc:n=cv2.resize(_nuvem(41,480,270),(LARG,ALT));y=np.arange(ALT)/ALT;f=np.array([186,128,82],'float32')*(1.10-.34*y)[:,None,None]*(1+.05*n)[...,None];x=np.arange(LARG);f=f*(1-.055*(np.abs((x%180)-90)>84))[None,:,None];_pc.append(f.astype('float32'))
    return _pc[0]
@plano
def aqui2(tl,t,q,u,i):
    fundo(tl,t,2.14+.06*u,(84,700),luz=.76);tl*=VIN;clareia(tl,900,380,700,(255,184,88),.18+.12*u);X.ze(tl,BZ[i],pisca(t,[E(7,'Aqui')+.10]),1.96+.10*u,(424,622),(540,870),-1.8*ss(0,.4,q)+.4*math.sin(t*2),ez(i)-3*u,1,'terno')
@plano
def mora(tl,t,q,u,i): # o congá inteiro aceso
    z=2.02+.20*ss(0,2.2,q);foy=lerp(560,520,ss(0,2,q));y=880;altar(tl,t,z,(378,foy),(540,y),1.0);cy=y+z*(470-foy);l=ss(.1,.8,q);clareia(tl,540,cy,520,(255,220,150),.12+.18*l);raios(tl,t,540,cy,.46*l,300);tl*=VIN**.6;petalas(tl,t,1,250)
@plano
def abraco(tl,t,q,u,i):
    fundo(tl,t,2.02+.05*u,(178,698),luz=.84);tl*=VIN;clareia(tl,540,800,800,(255,176,80),.12);X.ze(tl,BZ[i],pisca(t,[E(8,'lá')+.03]),1.68+.12*u,(400,592),(540,870),1.4*math.sin(t*2.1),ez(i),1,'terno')
@plano
def aniver(tl,t,q,u,i): # ela sorri
    ML(tl,t,u,luz=.92);tl*=VIN;clareia(tl,80,320,760,(255,196,104),.26);poe(tl,moca_meio(ANIMA,0,2.80+.16*u,(335,288),(552,890),g=-2+3*math.sin(t*4.2),dy=-5*abs(math.sin(t*4.2)),cab=2.6,t=t))
@plano
def traz(tl,t,q,u,i): # pausa… e a cobrança
    a=W(9,'rabanada')-.05;e=t-PISZ;l=0 if e<-.034 else 1.5 if e<0 or .30<e<=.35 else 2 if e<=.30 else 0;ZL(tl,t,u,luz=.80);tl*=VIN;l=l or pisca(t,[W(9,0)-.24]);X.ze(tl,BZ[i],l,1.56+.05*u,(430,606),(540,760),1.2-3.0*pulso(t,W(9,0)-.2,W(9,0),a,a+.2)+.5*math.sin(t*2),ez(i),1,'desc' if t<PISZ-.05 else 'normal');k=t-a
    if k>0:clareia(tl,540,1210,420,(255,200,110),.38*ss(0,.2,k));cola(tl,NA['rabanada'],540,1236+260*(1-sai(k/.16)),.80*pula(k,.20,.20),2.5*amola(k-.1,18,.2),1);[estrela(tl,x,y,62*math.sin(math.pi*min(1,max(0,(k-.10-d)/.42)))**.7+1,.3*k) for x,y,d in((236,1130,.05),(850,1110,.16),(770,1040,.30)) if 0<(k-.10-d)/.42<1]
    c=(e-.03)/.46
    if 0<c<1:estrela(tl,388,545,118*math.sin(math.pi*c)**.7,-.22+.44*c)
@plano
def evoce(tl,t,q,u,i): # olha para quem está vendo
    a=W(10,'Já');k=ss(a-.10,a+.14,t);fundo(tl,t,2.30-.34*k+.05*u,(104,690),luz=.78);tl*=VIN;X.ze(tl,BZ[i],pisca(t,[a-.07]),2.00+.05*u-.57*k,(440,632-10*k),(548,890+300*k),-1.4*ss(0,.25,q)+.8*math.sin(t*2),ez(i))
@plano
def contaaqui(tl,t,q,u,i):
    fundo(tl,t,1.96+.05*u,(84,700),luz=.84);tl*=VIN;X.ze(tl,BZ[i],0,1.46+.05*u,(424,615),(540,1190),1.4*math.sin(t*2.6),ez(i))
@plano
def feliz(tl,t,q,u,i): # os dois juntos, tudo aceso
    fundo(tl,t,2.40,(104,640),(540,900),luz=.94);tl*=VIN**.6;clareia(tl,540,700,900,(255,170,80),.16);petalas(tl,t,1,60,34,1420,False);p=E(10)+.16;e=t-p;l=0 if e<-.034 else 1.5 if e<0 or .30<e<=.35 else 2 if e<=.30 else 0;X.ze(tl,BZ[i],l,1.16+.03*u,(420,620),(326,1150),1.6*math.sin(t*2.6),ez(i));s=1-sai(q/.24);poe(tl,moca_meio(ANIMA,0,2.16,(335,290),(790,1140+420*s),g=5+3*math.sin(t*5),dy=-6*abs(math.sin(t*5)),cab=3,t=t));c=(e-.03)/.46
    if 0<c<1:estrela(tl,214,1000,100*math.sin(math.pi*c)**.7,-.22+.44*c)
Y_LEG=dict(trancada=1560,semnatal=1560,grupo=1600,visita=1560)
SEMLUZ=('fora','casatia','visita','trancada') # fora do terreiro o pisca-pisca não aparece
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;_L[:]=[0,2.1] if n in SEMLUZ else [1.25,5] if n=='feliz' else [1,2.1];f(tl,t,t-a,(t-a)/(b-a),i);y=Y_LEG.get(n,1530)
    if n in('grito','fora'):s=1-ss(CORT[2]-.14,CORT[2]-.02,t);carimba(tl,TIT,t,-1,540,410-(1-s)*620,-1.6,0)
    for (x,z,tx,cor,tam,fl),im in zip(LEG,LI):
        if x<=t<z and not(x<a-.06 and n in('noalto','oxala','mora','visita')):g=(2.2*math.sin(t*38) if tam>=150 and fl in(0,2) else 0);carimba(tl,im,t,x,540,y,g*.5-(3 if tam>=150 and fl in(0,2) else 0)*.6,.16 if x>0 else 0)
    if n=='evoce' and t>=W(10,'Já')-.05:carimba(tl,PERG,t,W(10,'Já')-.05,540,450,-1.4,.5)
    if n=='contaaqui':carimba(tl,PERG,t,-1,540,450,-1.4,0);e=t-W(10,'Conta');e>0 and cola(tl,CE['balao'],900,700+10*math.sin(t*8),pula(e)*1.15,6*math.sin(t*5))
    if n=='feliz':carimba(tl,PERG,t,-1,540,450,-1.4,0)
    tl*=np.array([1.015,.99,.95],'float32')
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':
    print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL]);print('maior plano',round(max(b-a for a,b in zip(CORT,CORT[1:])),2))
