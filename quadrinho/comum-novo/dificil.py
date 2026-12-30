# "Nível difícil": o Ogã desafia, a moça responde e quem está vendo joga junto
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image
o=sys.argv[1];sys.path.insert(0,o)
from comum import * # tempos, bocas, riscos, legendas e placas
from comum import Meio,KM
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA,_nuvem
import pecas_dificil as PD;from pecas_dificil import PE,grito
import tempo_dificil as TN
from tempo_dificil import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,BATE,BEAT,TUM,GOLPES
import flow,moca_nova as MN
_wv=wave.open(TN.AUD+'conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 else float(_rm[min(len(_rm)-1,int(a*100))])
fala=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-4),d=b-a) for f,F in enumerate(FALAS) if QUEM[f]==q for p,a,b in F],lambda t:fala(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(len(FALAS))) else 0,N+2)
BM,BO=_bocas('M'),_bocas('O');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N+2)],np.hanning(9)/np.hanning(9).sum(),'same')
_est=estrela
def estrela(tl,x,y,r,rot=0,al=1): # só quando cabe inteira na tela
    n=int(r*2.6)+4
    if r>1 and x-n/2>=1 and y-n/2>=1 and x+n/2<LARG-1 and y+n/2<ALT-1:_est(tl,x,y,r,rot,al)
amola=lambda q,w=17,d=.16:math.exp(-q/d)*math.sin(q*w) if q>0 else 0
pula=lambda q,dur=.16,f=.30:0 if q<=0 else (1+f*math.exp(-q/.09)*math.cos(q*26)*(1-math.exp(-q/.02)) if q>dur else sai(q/dur)*(1+f*math.sin(math.pi*min(1,q/dur))))
yy8,xx8=np.mgrid[0:ALT//8,0:LARG//8].astype('float32')*8
def clareia(tl,x,y,r,cor,f):
    if f>.004:tl+=cv2.resize(f*np.exp(-(((xx8-x)**2+(yy8-y)**2)/(r*r))),(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*np.array(cor,'float32')
def flash(tl,q,d=.13,f=.80,cor=(255,250,236)):
    if 0<=q<d:k=f*(1-q/d)**1.5;tl*=1-k;tl+=np.array(cor,'float32')*k
def bate_em(t): # (número do golpe, há quanto tempo, força, quanto falta)
    k=max((i for i,g in enumerate(GOLPES) if g[0]<=t+.017),default=0);return k,max(0,t-GOLPES[k][0]),GOLPES[k][1],(GOLPES[k+1][0]-t if k+1<len(GOLPES) else 9)
def chao(tl,n,t,giro=0,z=1.0,cx=540,cy=900,luz=1): # fundo de raios que gira devagar
    g=math.radians(giro);z*=1.10;c,s=math.cos(g)*z,math.sin(g)*z;tl[:]=cv2.warpAffine(PE[n],np.float32([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if luz!=1:tl*=luz
def quadrinho(tl,S_,P,esp=1): # quadro dentro da página: recorte torto com canaleta clara
    I=[np.round(np.array(P)*16).astype('int32')];m=np.zeros((ALT,LARG),'uint8');cv2.fillPoly(m,I,255,cv2.LINE_AA,4);m=(m/255.)[...,None].astype('float32');tl*=1-m;tl+=S_*m
    for c,g in((TINTA,30),((250,242,226),15)):cv2.polylines(tl,I,True,c,int(g*esp),cv2.LINE_AA,4)
# ---------- Ogã novo ----------
_c=dict(omE=(240,650),omD=(730,620),cotE=(170,980),maoE=(590,985),ponta=(705,1010),peito=(560,760),colar=(570,820),coE=(500,1080),coD=(920,1080),couro=(740,1050),cint=(400,1350),laco=(800,1430),funE=(580,1870),funD=(850,1870),barE=(250,1980),barD=(660,1980))
_OG=np.load(o+'/desenhos/oga.npz');_CB=('topo','testa','orelha','queixo','face')
OGA=dict(desafia=flow.Boneco([_OG['desafia0'],_OG['desafia1']],1.7,dict(_c,topo=(545,215),testa=(590,320),orelha=(440,400),queixo=(585,565),face=(650,440),gola=(530,620),dedo=(875,800),mao=(870,880),cotD=(860,985)),_CB,(530,600)),
 grita=flow.Boneco([_OG['grita0'],_OG['grita1']],1.7,dict(_c,topo=(520,215),testa=(560,300),orelha=(420,390),queixo=(575,550),face=(640,420),gola=(520,610),dedo=(830,700),mao=(830,790),cotD=(875,960)),_CB,(515,590)),
 psiu=flow.Boneco([_OG['psiu0']],1.7,dict(_c,topo=(545,215),testa=(590,320),orelha=(435,400),queixo=(545,565),face=(650,420),gola=(520,620),dedo=(590,470),mao=(590,620),pul=(680,720),cotD=(845,960)),_CB+('dedo','mao'),(530,600)))
def ogao(tl,qual,b,z,foco,pos,t,i,giro=0,cab=0,dx=0,dy=0,jab=0,toca=False,luz=None,esp=False): # jab = o dedo avança; toca = a mão do couro acompanha o atabaque
    e=EN[min(i,N)];k,q,f,falta=bate_em(t);h=(-34*(1-ss(0,.10,falta))*(1 if falta<.3 else 0)+8*math.exp(-q/.05)*f) if toca else 0;m=dict(peito=(0,-3*math.sin(t*2.6)),maoE=(0,h),ponta=(0,h*1.15),cotE=(0,h*.25),couro=(0,3*math.exp(-q/.06)*f if toca else 0),laco=(3*math.sin(t*2.1),0))
    if qual!='psiu':m.update(dedo=(-10*jab+3*math.sin(t*5.1),-16*jab+4*math.sin(t*6.3)),mao=(-7*jab+2*math.sin(t*5.1),-11*jab+3*math.sin(t*6.3)),cotD=(-3*jab,-4*jab))
    if qual=='psiu':m.update(queixo=(0,7*b))
    x=OGA[qual].desenha(b if qual!='psiu' else 0,z,foco,pos,giro,(cab+1.3*math.sin(t*2.1)-1.8*e,dx,dy-4*e),m,.003*math.sin(t*2.6))
    if esp:x=x[:,::-1].copy()
    if luz:x[...,:3]*=np.array(luz,'float32')
    poe(tl,np.clip(x,0,255))
# ---------- mãos no couro (o Ogã de antes, de perto) ----------
_g=open(o+'/ogan.py',encoding='utf8').read().split('\n');exec('\n'.join(l for l in _g if l.startswith(('PTO=','PTB=','CABO='))))
_K='/tmp/claude-0/s/549310663634/scratchpad/trancarua/cache/oga-';_a=lambda n:np.load(_K+n+'.npy',mmap_mode='r')
class Bo(Meio):
    def __init__(s,ims,orig,pts):s.im=ims;s.o=orig;s.n=list(pts);s.p=np.array([complex(*pts[k]) for k in s.n])
OC=(40,100);COT=(100,640);_oA=Bo([np.array(_a('Af')),np.array(_a('Aa'))],OC,PTO);_oB=Bo([np.array(_a('Bf')),np.array(_a('Ba'))],OC,PTB);BRA=np.array(_a('braco'))
def _pega(n):
    j=next(j for j,l in enumerate(_g) if l.startswith(f'def {n}('));k=j+1
    while k<len(_g) and _g[k].startswith(' '):k+=1
    return '\n'.join(_g[j:k]).replace('OGA.desenha','_oA.desenha').replace('OGB.desenha','_oB.desenha')
for _n in('gira','pose','impacto'):exec(_pega(_n))
def maos(tl,t,z,foco,pos,bo=0,luz=(1.03,.955,.85)):
    k,q,f,falta=bate_em(t);b=math.exp(-q/.10)*f;corpo=dict(couro=(0,8*b),aroE=(0,4*b),aroD=(0,4*b),peito=(0,3*b),ombE=(0,6*b),ombD=(0,6*b),gola=(0,4*b));cab=(-2+3*b,0,5*b);x=pose(k%2,bo,t,q,falta,z,foco,pos,corpo,cab)
    if falta<.034:x=.5*x+.5*pose((k+1)%2,bo,t,0,.3,z,foco,pos,corpo,cab)
    x[...,:3]*=np.array(luz,'float32');poe(tl,np.clip(x,0,255));h=(430,672) if k%2==0 else (516,668)
    if t-GOLPES[k][0]<.2:impacto(tl,pos[0]+(h[0]-foco[0])*z,pos[1]+(h[1]-foco[1])*z,q,.62*z*(.6+.5*f),k+3)
    return b
# ---------- Orixás ----------
_p=dict(nana=dict(topo=(560,215),rosto=(560,400),queixo=(560,500),omE=(370,600),omD=(760,600),mao1=(690,770),gan=(900,380),pta=(900,580),mao2=(520,930),cabo=(430,1130),cint=(560,1000),sE=(250,1600),sD=(890,1600),s2=(560,1720),peE=(470,1850),peD=(690,1850)),
 oxumare=dict(topo=(560,260),rosto=(560,420),queixo=(560,520),omE=(420,610),omD=(760,610),co1=(330,520),maoE=(290,640),ca1=(300,1060),maoD=(640,920),co2=(640,790),ca2=(700,1200),cint=(560,1100),sE=(400,1560),sD=(780,1560),man=(850,1000),peE=(440,1850),peD=(700,1850)),
 omolu=dict(topo=(560,260),rosto=(560,420),queixo=(560,560),palha=(560,760),omE=(370,640),omD=(760,640),mao=(720,860),vas=(850,360),cabo=(520,1440),maoE=(310,1200),cint=(560,1000),sE=(300,1680),sD=(820,1680),s2=(560,1740),fE=(230,1250),fD=(900,1250),peE=(430,1850),peD=(690,1850)),
 ossaim=dict(topo=(560,240),rosto=(560,420),queixo=(560,520),omE=(380,620),omD=(740,620),pas=(890,320),maoD=(865,740),ptD=(835,1180),maoE=(480,1020),fol=(620,900),cint=(560,1200),sE=(340,1470),sD=(780,1470),peE=(430,1850),peD=(690,1850)))
ORI={n:flow.Boneco([np.load(f'{o}/desenhos/{n}.npz')['a'],PE['v_'+n]],1.2,p,('topo','rosto','queixo'),(560,560)) for n,p in _p.items()}
def orixa(tl,n,escuro,z,pe,t,vida=1,luz=None): # pe = onde os pés pisam
    s=lambda k,a,w=2.4:a*vida*math.sin(t*w+k);m=dict(sE=(s(0,9),0),sD=(s(.7,9),0),s2=(s(.3,7),0),omE=(0,s(0,3)),omD=(0,s(0,3)))
    m.update(dict(nana=dict(gan=(s(1,10),s(0,8)),pta=(s(1.5,14),s(.4,8)),mao1=(s(1,3),s(0,5)),mao2=(s(1,3),s(0,4)),cabo=(s(2,5),0)),oxumare=dict(co1=(s(1,16,4),s(0,9,4)),ca1=(s(2,20,4),0),maoE=(0,s(0,6)),co2=(s(2.6,12,4),s(1,7,4)),ca2=(s(.5,16,4),0),man=(s(1,8),0)),omolu=dict(vas=(s(1,14,3.2),s(0,7,3.2)),palha=(s(.6,8),0),fE=(s(0,12),0),fD=(s(.9,12),0),mao=(0,s(0,5)),cabo=(s(2,6),0)),ossaim=dict(pas=(s(1,9),s(0,8)),maoD=(0,s(0,6)),ptD=(s(2,5),0),fol=(s(.4,7),s(1,8)),maoE=(0,s(1,5))))[n])
    if not escuro:cv2.ellipse(tl,(int(pe[0]),int(pe[1]-4)),(int(330*z),int(46*z)),0,0,360,tuple(float(v) for v in (tl[min(ALT-1,int(pe[1])),int(pe[0])]*.55)),-1,cv2.LINE_AA)
    x=ORI[n].desenha(1 if escuro else 0,z,(560,1860),pe,0,(s(.5,1.6),s(1,3),0),{k:v for k,v in m.items() if k in _p[n]},.003*math.sin(t*2.6))
    if luz:x[...,:3]*=np.array(luz,'float32')
    poe(tl,x)
def moca(tl,qual,b,z,pos,t,i,giro=0):MN.desenha(tl,qual,b,z,pos,giro,-9*EN[min(i,N)]*z,t)
# ---------- letreiros ----------
OURO=(255,211,77,255);BRANCO=(255,250,240,255);AM=(255,214,66);V_=(176,20,26)
G=dict(saluba=grito('SALUBA!',250,AM,V_),nana=grito('NANÃ!',290,(226,196,250),(92,36,140)),arro=grito('ARROBOBOI!',230,AM,V_),oxu=grito('OXUMARÊ!',250,(255,226,84),(24,110,70)),atoto=grito('ATOTÔ!',240,(246,226,180),(110,56,24)),omolu=grito('OMOLU!',280,(250,214,140),(120,48,20)),ewe=grito('EWÊ Ô!',270,AM,(24,104,44)),ossaim=grito('OSSAIM!',270,(196,242,140),(20,96,46)),ad1=grito('ADOREI',220,(255,214,110),(150,40,24)),ad2=grito('AS ALMAS!',230,(255,214,110),(150,40,24)),tum=grito('TUM!',400,(255,250,240),V_),psiu=grito('PSIU!',300,(236,226,255),(70,36,120)),i1=grito('?',330,AM,V_),i2=grito('?!',300,(255,250,240),(20,96,110)),**{str(k):grito(str(k),330,(255,250,240),V_) for k in(1,2,3)})
def solta(tl,im,t,a,x,y,esc=1,giro=0,forca=.55,treme=0,al=1): # entra estourando e assenta
    e=t-a
    if e<0:return
    k=1+forca*math.exp(-e/.055)*math.cos(e*30) if e<.45 else 1;k*=min(1,.55+e/.05);cola(tl,im,x+treme*math.sin(t*71)*math.exp(-e/.25),y+treme*math.sin(t*83)*math.exp(-e/.25),k*esc,giro+2.4*math.exp(-e/.12)*math.sin(e*34),al*min(1,e/.034+.3))
NIVEL=placa('NÍVEL DIFÍCIL',158);QUEM_=placa('É DE QUEM?',150,(206,46,42),(255,246,226))
def _faixa(txt,tam,cor,tinta):
    f=FT('Bangers',tam*2);w=int(f.getlength(txt)/2+tam*1.5);h=int(tam*1.5);im=Image.new('RGBA',((w+40)*2,(h+40)*2),(0,0,0,0));d=ImageDraw.Draw(im);d.polygon([(34,24),(2*w+60,10),(2*w+40,2*h+34),(14,2*h+48)],fill=(*tinta,255));d.text((w+40,h+30),txt,font=f,fill=(*cor,255),anchor='mm');z=np.array(im.resize((w+40,h+40),Image.LANCZOS)).astype('float32');z[...,:3]*=z[...,3:]/255;return z
ESCREVE=_faixa('ESCREVE NOS COMENTÁRIOS',84,(255,250,240),(24,14,11))
LE={(0,0,4):'Duvido*140|você acertar*118|essas cinco!*136',(3,0,2):'Arro…*156|o quê?*166',(8,0,5):'A última*132|nem é*126|de Orixá.*140',(9,0,4):'Essa eu sei!*140|É dos…*160',(10,1,3):'Deixa eles*132|responderem.*128'}
LEG=[]
for (f,a_,b_),tx in LE.items():
    i_=a_;Q_=tx.split('|')
    for c_ in Q_:
        c_,tam=c_.split('*');n_=len(c_.split());a=W(f,i_)-.03;i_+=n_;z=W(f,i_)-.03 if i_<=b_ else E(f,b_)+.20
        if i_<=b_ and z-E(f,i_-1)>.40:z=E(f,i_-1)+.26
        z=min([z]+[c for c in CORT if E(f,i_-1)-.06<=c<z]) # some quando a cena muda
        LEG.append((a,z,c_,OURO if QUEM[f]=='O' else BRANCO,int(tam)))
    assert i_==b_+1,(f,i_)
LI=[legenda(x[2],x[3],x[4]) for x in LEG]
from entrega import arroba
_ar=np.array(arroba(o)).astype('float32')[:260];AR=(_ar[...,:3]*_ar[...,3:]/255,1-_ar[...,3:]/255) # @ do canal em todos os quadros
# ---------- moedas: em qual das cinco a gente está ----------
MT=[('nana',W(1)),('oxumare',W(4)),('omolu',W(5)),('ossaim',W(7)),('q5',1e9)];M_={k[2:]:PE[k].astype('float32') for k in PE if k.startswith('m_')}
def moedas(tl,t):
    at=sum(t>=x[1]+.75 for x in MT)
    for k,(n,r) in enumerate(MT):
        x,y=540+(k-2)*158,246;e=t-r;s=.47;im=M_['q'];ex=1
        if k==4 and t>=C['ultima']:q=t-C['ultima'];im=M_['q5'];s*=1+.55*pulso(q,.02,.14,.62,.90)+.06*math.sin(t*9);x+=-22*pulso(q,.02,.14,.62,.90);y+=46*pulso(q,.02,.14,.62,.90)
        elif e>=0:im=M_[n];s*=1+.60*math.exp(-e/.10)*math.cos(e*22);ex=max(.08,abs(math.cos(min(1,e/.22)*math.pi)))
        elif t<C['saluba']:g=t-W(0,'cinco')-.075*k;s*=1+.75*math.exp(-max(0,g)/.11)*math.cos(max(0,g)*20)*(g>0);y+=26*math.exp(-max(0,g)/.10)*(g>0) # as cinco pulam em fila
        elif k==at:s*=1+.055*math.sin(t*2*math.pi/BEAT)
        cola(tl,im,x,y,s,4*math.sin(t*2.2+k),1,ex)
        if 0<=e<.42 and k<4:u=e/.42;[estrela(tl,x+math.cos(a)*(54+62*sai(u)),y+math.sin(a)*(54+62*sai(u)),26*math.sin(math.pi*min(1,u*1.05))**.7,a) for a in(.3,1.7,3.0,4.4,5.6) if u>.02]
# ---------- bichinhos de cena ----------
def chuva(tl,t,f=1,n=46,seed=3):
    r=np.random.default_rng(seed);B=tl.copy()
    for k in range(n):
        a,b,c=r.random(3);v=1500+700*c;y=(b*2300+t*v)%2300-200;x=a*1300-60-.16*y;L=70+60*c;cv2.line(B,(int(x*8),int(y*8)),(int((x-.16*L)*8),int((y+L)*8)),(236,232,255),3+int(3*c),cv2.LINE_AA,3)
    tl*=1-.55*f;tl+=B*.55*f
def ondas(tl,t,cx,cy,f=1): # anéis na água, em volta dos pés
    for k in range(3):
        u=(t*.9+k/3)%1;a=f*(1-u)*.8
        if a>.03:B=tl[max(0,cy-150):cy+150].copy();cv2.ellipse(B,(int(cx),min(150,cy)),(int(120+430*u),int(20+74*u)),0,0,360,(244,236,255),7,cv2.LINE_AA);tl[max(0,cy-150):cy+150]=tl[max(0,cy-150):cy+150]*(1-a)+B*a
PIP=[PE[f'pip{k}'].astype('float32') for k in range(3)];FOL=[PE[f'fol{k}'].astype('float32') for k in range(4)];CHA=[PE[f'cha{k}'].astype('float32') for k in range(6)];VEL=[PE[f'vel{k}'].astype('float32') for k in range(3)]
def cai_pipoca(tl,t,n,vel,seed,frente=0,al=1): # chuva mansa de pipoca
    r=np.random.default_rng(seed)
    for k in range(n):
        a,b,c,d=r.random(4);s=(.34+.40*c)*(1+.9*frente);y=(b*2200+t*vel*(.7+.6*c))%2200-140;cola(tl,PIP[k%3],a*1080+26*math.sin(t*1.7+k),y,s,d*360+t*(80 if k%2 else -70),al)
def estoura(tl,q,L,cx,cy,n,seed,v=1500,g=2300,esc=(.5,1.0),abre=math.pi): # jorro para os lados e para cima
    r=np.random.default_rng(seed)
    for k in range(n):
        a=-math.pi/2+(r.random()-.5)*2*abre*.62;vv=v*(.45+.75*r.random());e=q-.02*r.random()
        if e>0:cola(tl,L[k%len(L)],cx+math.cos(a)*vv*e,cy+math.sin(a)*vv*e+.5*g*e*e,lerp(*esc,r.random()),r.random()*360+e*(500 if k%2 else -430))
def lados(tl,q,L,n,seed): # jorro da frente só pelas beiradas: o Orixá fica inteiro à vista
    for x,k in((40,0),(1050,1)):estoura(tl,q-.03,L,x,1840,n,seed+k,2300,2700,(.8,1.2),.16)
def vento_folhas(tl,t,n,seed,f=1,esc=.8): # folhas atravessando a tela
    r=np.random.default_rng(seed)
    for k in range(n):
        a,b,c,d=r.random(4);v=1300+900*c;x=(a*1500+t*v)%1500-200;y=b*1700+180+90*math.sin(x/190+k)-.12*x;cola(tl,FOL[k%4],x,y,esc*(.45+.75*c),30*math.sin(x/150+k)+40*d,f)
def velas(tl,t,q,L,luz=1): # (x, base, qual, escala, quando acende)
    for j,(x,y,k,s,a) in enumerate(L):
        e=q-a;h=VEL[k].shape[0]
        if e>0:tr=1+.10*math.sin(t*9+j*2)+.06*math.sin(t*15+j);clareia(tl,x,y-(h-10)*s,250*s*tr,(255,170,80),.34*luz*min(1,e/.12))
        cola(tl,VEL[k],x,y,s,0,1,ancora=(65,h-14))
        if e>0:cola(tl,CHA[(int(t*11)+j*2)%6],x,y-(h-34)*s,s*1.05*pula(e+.02,.12,.4),5*math.sin(t*6.3+j*1.9),ancora=(42,122))
def aneis(tl,q,cx,cy,cor=(255,250,240),r0=80,v=1500,d=.42): # onda da batida
    for k in range(2):
        e=q-.07*k
        if 0<e<d:u=e/d;R_=int(r0+v*e*(1-.35*u));w=max(2,int(34*(1-u)));B=tl.copy();cv2.ellipse(B,(int(cx),int(cy)),(R_,int(R_*.62)),0,0,360,cor,w,cv2.LINE_AA);a=.75*(1-u);tl*=1-a;tl+=B*a
def numero(tl,t,f,x,y,esc=1): # 3, 2, 1 no compasso
    for j,b in enumerate(BATE[f]):
        e=t-b
        if 0<=e<BEAT:
            cv2.ellipse(tl,(int(x),int(y)),(int(150*esc),)*2,0,0,360,(24,14,11),-1,cv2.LINE_AA);cv2.ellipse(tl,(int(x),int(y)),(int(136*esc),)*2,0,0,360,(120,20,28),-1,cv2.LINE_AA);cv2.ellipse(tl,(int(x),int(y)),(int(124*esc),)*2,-90,0,360*(1-(t-BATE[f][0])/(3*BEAT)),(255,206,74),int(18*esc),cv2.LINE_AA);solta(tl,G[str(3-j)],t,b,x,y+4,.62*esc,-4,.7)
# ---------- cenas ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],f.__name__;PL.append((CORT[len(PL)],f));return f
INICIO=lambda u:(1.06+.07*u,(560,420),(520,816)) # enquadramento do começo (o fim termina nele)
@plano
def duvido(tl,t,q,u,i):
    c=W(0,'cinco');sx,sy=(v+w for v,w in zip(tranco(t,0,22),tranco(t,c,14)));a=W(0,'você');j=ss(a-.08,a+.04,t)*(1-.4*ss(a+.2,a+.6,t));k5=ss(c-.05,c+.07,t);z,fo,po=INICIO(0);z*=1+.05*u+.10*j+.09*k5;po=(po[0]-16*j,po[1]+22*j+26*k5);chao(tl,'oga',t,2+5*u+3*k5,1+.03*j+.03*k5);riscos(tl,t,(540,1000),(560,800),84,.018,cor=(90,14,16),forca=.42);k,g,f,_=bate_em(t);ogao(tl,'grita',1 if t<.12 else BO[i],z,fo,(po[0]+sx,po[1]+sy+10*math.exp(-q/.08)),t,i,1.2*j-1.6*k5,-3+5*j-4*k5,jab=1.6*j,toca=True)
@plano
def saluba(tl,t,q,u,i):
    sx,sy=tranco(t,W(0,5),20);chao(tl,'ogab',t,-3-4*u,1.05);riscos(tl,t,(540,1060),(470,620),96,.022,cor=(140,40,10),forca=.55);ogao(tl,'grita',BO[i],2.02+.12*u,(585,430),(540+sx,1080+sy),t,i,0,-3+5*ss(0,.15,q))
FAI=[(-30,1330),(1110,1250),(1110,1960),(-30,1960)];FAJ=[(-30,1240),(1110,1330),(1110,1960),(-30,1960)]
def conta(tl,t,u,i,n,f,P=FAI,extra=None):
    b=BATE[f];k=max([j for j,x in enumerate(b) if x<=t+.017],default=0);e=max(0,t-b[k]);p=math.exp(-e/.09);chao(tl,'h_'+n,t,1.5*math.sin(t),1.02+.03*u+.022*p,540,880,1+.22*p);extra and extra(0);orixa(tl,n,True,.66*(1+.05*u+.018*p),(540,1690+24*u),t,.6);extra and extra(1)
    if P:
        d=0 if u>.12 else int(700*(1-sai(u/.12)));S_=np.zeros_like(tl);chao(S_,'ogac',t,4*math.sin(t*1.3),1.05,560,1500,1.25);maos(S_,t,2.02,(470,690),(640,1530+d));quadrinho(tl,S_,[(x,y+d) for x,y in P]);numero(tl,t,f,176,1500+d,.95)
@plano
def conta1(tl,t,q,u,i):conta(tl,t,u,i,'nana',1,FAI,lambda k:chuva(tl,t,.35 if k else .5,26,5+k))
CX=[(-24,1190),(372,1140),(404,1590),(-24,1640)]
def cantinho(tl,t,q,i,quem,P=CX): # quadrinho de quem fala, no canto
    d=-460*(1-sai(q/.13));S_=np.zeros_like(tl)
    if quem=='O':chao(S_,'ogab',t,3*math.sin(t*2),1.1,200,1400);ogao(S_,'desafia',BO[i],.98,(585,430),(196+d,1392),t,i,0,-2+3*math.sin(t*4))
    else:chao(S_,'sei' if quem!='impressionada' else 'moca',t,3*math.sin(t*2),1.1,200,1400);moca(S_,quem,BM[i],.66 if quem=='animada' else .74,(196+d,1396),t,i,-3+3*math.sin(t*5))
    quadrinho(tl,S_,[(x+d,y) for x,y in P],.85)
def revela(tl,t,q,u,i,n,quem,atras=None,frente=None):
    p=1+.13*math.exp(-q/.07)*math.cos(q*26);sx,sy=tranco(t,t-q,18);chao(tl,n,t,-4+7*u,1.02+.02*p,620,960);atras and atras();riscos(tl,t,(640,1080),(520,860),70,.016,cor=(255,252,240),forca=.35*(1-ss(.2,.7,q)));orixa(tl,n,False,.70*p*(1+.03*u),(650+sx,1764+sy),t);frente and frente();cantinho(tl,t,q-.02,i,quem);flash(tl,q)
@plano
def nana(tl,t,q,u,i):revela(tl,t,q,u,i,'nana','animada',lambda:(chuva(tl,t,.8,40,7),ondas(tl,t,650,1764)),lambda:chuva(tl,t,.35,12,17))
@plano
def arroboboi(tl,t,q,u,i):
    sx,sy=tranco(t,W(2)+.08,18);chao(tl,'oga',t,6-6*u,1.05);riscos(tl,t,(540,1060),(480,640),96,.022,cor=(90,14,16),forca=.5);ogao(tl,'desafia',BO[i],1.80+.16*u,(590,450),(560+sx,1090+sy),t,i,-3,-4+7*ss(0,.2,q))
@plano
def conta2(tl,t,q,u,i):conta(tl,t,u,i,'oxumare',3,FAJ)
@plano
def oque(tl,t,q,u,i):
    a=W(3,1);k=ss(a-.05,a+.05,t);chao(tl,'moca',t,-3+5*u,1.04);riscos(tl,t,(540,1000),(470,640),90,.020,cor=(6,60,72),forca=.30+.3*k);moca(tl,'desconfiada',BM[i],1.50+.05*u+.14*k,(540,1030),t,i,-5+9*k);e=t-W(3)-.06;e>0 and cola(tl,G['i1'],196,560,.72*pula(e),-14+6*math.sin(t*7));e=t-a+.02;e>0 and cola(tl,G['i2'],850,500,.80*pula(e),12+6*math.sin(t*8+1))
IRIS=PE['iris'].astype('float32');_an=np.degrees(np.arctan2(np.maximum(1290-yy,0),xx-540))
@plano
def oxumare(tl,t,q,u,i):
    def ceu():
        w=180-196*ss(0,.42,q);m=np.clip((_an-w)/3,0,1)[...,None];x=IRIS*m;tl[:]=tl*(1-x[...,3:]/255)+x[...,:3];a=math.radians(max(0,w));q<.44 and estrela(tl,540+640*math.cos(a),1290-640*math.sin(a),120,q*5)
    revela(tl,t,q,u,i,'oxumare','O',ceu)
@plano
def atoto(tl,t,q,u,i): # silêncio: tudo escurece
    chao(tl,'h_omolu',t,2*u,1.05,540,880,.85);cai_pipoca(tl,t,8,150,4,0,.8);ogao(tl,'desafia',BO[i],2.02+.10*u,(590,440),(540,1080),t,i,0,-1,luz=(.92,.80,.70));tl*=VIN**.9
@plano
def conta3(tl,t,q,u,i):
    b=BATE[5];e=t-max([x for x in b if x<=t+.017],default=b[0]);p=math.exp(-max(0,e)/.12);chao(tl,'h_omolu',t,1.5*math.sin(t),1.03+.05*u+.016*p,540,900,.92+.16*p);cai_pipoca(tl,t,14,150,4,0,.75);aneis(tl,e,540,980,(236,190,126),330,900,.44);orixa(tl,'omolu',True,.80*(1+.05*u+.012*p),(540,1960+30*u),t,.7);cai_pipoca(tl,t,5,230,9,.55,.95);tl*=VIN**.5;numero(tl,t,5,176,1500,.80)
@plano
def omolu(tl,t,q,u,i):revela(tl,t,q,u,i,'omolu','impressionada',lambda:estoura(tl,q,PIP,640,1300,26,8,2300,2600,(.5,1.0)),lambda:lados(tl,q,PIP,5,18))
@plano
def ewe(tl,t,q,u,i):
    sx,sy=tranco(t,W(6),16);chao(tl,'ogav',t,-4+6*u,1.05);vento_folhas(tl,t,10,3,1,.7);riscos(tl,t,(540,1060),(500,680),90,.020,cor=(6,50,26),forca=.45);ogao(tl,'grita',BO[i],1.62+.12*u,(585,440),(530+sx,1080+sy),t,i,3,2-4*ss(0,.2,q));vento_folhas(tl,t+.3,7,13,1,1.5)
@plano
def conta4(tl,t,q,u,i):conta(tl,t,u,i,'ossaim',7,FAI,lambda k:vento_folhas(tl,t,6 if k else 9,21+k,.95 if k else .6,1.0 if k else .6))
@plano
def ossaim(tl,t,q,u,i):revela(tl,t,q,u,i,'ossaim','animada',lambda:estoura(tl,q,FOL,640,1200,26,28,2300,2300,(.5,1.0)),lambda:lados(tl,q,FOL,4,38))
@plano
def ultima(tl,t,q,u,i): # ele chega perto: agora é outra coisa
    a=W(8,'nem');k=ss(a-.15,a+.20,t);chao(tl,'ogac',t,2-5*u,1.05,540,960,1.0-.25*k);riscos(tl,t,(540,1020),(500,720),84,.020,cor=(16,4,8),forca=.35+.35*k);ogao(tl,'desafia',BO[i],1.22+.10*u+.62*k,(590,430),(540,880+110*k),t,i,0,-2-3*k,toca=False,luz=(1.0,.93,.86));tl*=VIN**(.4+.7*k)
VL=[(150,1830,2,1.05,.02),(930,1850,0,1.05,.12),(320,1890,1,1.15,.20),(770,1900,1,1.10,.28),(545,1920,0,1.0,.36)]
@plano
def almas(tl,t,q,u,i):
    chao(tl,'h_velho',t,2*u,1.03,540,960,.80+.35*ss(0,.4,q));ogao(tl,'grita',BO[i],1.34+.08*u,(575,430),(540,1050),t,i,0,-2+4*ss(0,.2,q),luz=(.98,.84,.70));clareia(tl,540,1940,640,(255,140,50),.12*ss(.05,.5,q));velas(tl,t,q,VL,.5)
VV=PE['v_velho'].astype('float32');VC=[(118,1640,2,.95,-1),(958,1650,0,.95,-1),(236,1800,1,1.1,-1),(850,1810,1,1.1,-1)]
@plano
def conta5(tl,t,q,u,i):
    b=BATE[9];e=max(0,t-max([x for x in b if x<=t+.017],default=b[0]));p=math.exp(-e/.10);chao(tl,'h_velho',t,1.5*math.sin(t),1.03+.05*u+.02*p,540,960,1+.18*p);cv2.ellipse(tl,(540,1650),(420,54),0,0,360,(10,6,12),-1,cv2.LINE_AA);cola(tl,VV,540,1650,.73*(1+.05*u+.014*p),.5*math.sin(t*1.6),1,ancora=(530,1424));velas(tl,t,1,VC);tl*=VIN**.5;numero(tl,t,9,176,1080,.80)
@plano
def sei(tl,t,q,u,i): # a moça entra no pulo
    a=W(9,'É');k=ss(a-.08,a+.06,t);d=700*(1-sai(q/.14));chao(tl,'sei',t,-4+8*u,1.05);riscos(tl,t,(540,1000),(500,700),90,.020,cor=(140,20,70),forca=.45);moca(tl,'animada',BM[i],1.14+.06*ss(0,.25,q)+.15*k,(664+d,970+30*k),t,i,8*(1-ss(0,.2,q))-3+4*k)
@plano
def tum(tl,t,q,u,i): # a mão corta a resposta
    sx,sy=tranco(t,TUM,52,13,.16);chao(tl,'ogab',t,5*u,1.10,540,1200);riscos(tl,t,(540+sx,1210+sy),(470,560),110,.030,cor=(110,24,10),forca=.9);maos(tl,t,3.55,(476,722),(540+sx,1300+sy));aneis(tl,t-TUM,540,1250,(255,246,220),160,1900,.40);solta(tl,G['tum'],t,TUM-.01,540+sx,640+sy,1.0,-6,.7,14);flash(tl,t-TUM,.10,.8)
@plano
def psiu(tl,t,q,u,i):
    a=W(10);chao(tl,'h_nana',t,2*u,1.05,540,960,1.05);ogao(tl,'psiu',BO[i],1.72+.10*u+.10*ss(a-.05,a+.05,t),(590,440),(560,1010),t,i,0,-2+4*ss(a-.08,a+.05,t));tl*=VIN**.6;e=q-.10;e>0 and cantinho(tl,t,e,i,'impressionada')
FT_=E(10)
@plano
def deixa(tl,t,q,u,i): # aponta para quem está vendo e espera
    z,fo,po=INICIO(0);f=ss(D-.42,D-.10,t);h=ss(E(10)+.02,E(10)+.30,t)*(1-f);k,g,fo_,_=bate_em(t);p=math.exp(-g/.10)*fo_;ult=t>D-.16;chao(tl,'oga',t,2+(3-1.2*(D-t))*0-6*(1-f)*ss(0,1,1-u),1+.02*math.sin(t*3)*0+.012*p*(1-f));riscos(tl,t,(540,1000),(560,800),84,.018,cor=(90,14,16),forca=.42)
    ogao(tl,'grita' if ult else 'desafia',0 if t>E(10)+.1 else BO[i],lerp(z*(1.12-.12*ss(0,.5,q)),z*.98,h)*(1+.008*p),(560,420) if ult else (585,430),(po[0]+20*(1-f),po[1]+150*h+6*p),t,i,0,-2+2*math.sin(t*1.3)*h,jab=(.8*ss(0,.12,q)*(1-ss(.4,.8,q))+.5*max(0,math.sin((t-E(10))*2*math.pi/(BEAT*4)))*h),toca=True)
TX=[(W(0,5)-.02,C['nana'],'saluba',540,470,.98,-2),(C['nana'],C['arroboboi'],'nana',560,462,.96,-2),(W(2)-.02,C['oque'],'arro',540,470,1,2),(C['oxumare'],C['atoto'],'oxu',540,466,.98,-2),(W(4,2)-.02,C['omolu'],'atoto',540,474,.93,0),(C['omolu'],C['ewe'],'omolu',555,462,.98,-2),(W(6)-.02,C['ossaim'],'ewe',540,472,.90,2),(C['ossaim'],C['ultima'],'ossaim',555,462,.98,-2),(W(8,6)-.02,C['sei'],'ad1',540,430,.86,-2),(W(8,7)-.02,C['sei'],'ad2',540,606,.92,1),(W(10)-.02,C['deixa'],'psiu',560,466,.94,-3)]
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i)
    for a_,z_,g,x,y,s,gi in TX:
        if a_<=t<z_:solta(tl,G[g],t,a_,x,y,s*(1+.012*math.sin(t*5)),gi,.55,10 if n in('saluba','arroboboi','ewe') else 0)
    if n=='duvido':s=ss(b-.14,b-.02,t);cola(tl,NIVEL,540,446-520*s,1+.05*math.exp(-t/.09)*math.cos(t*30),-1.6)
    if n=='deixa':
        e=t-E(10)-.06;s=ss(D-.36,D-.16,t);y=-760*s
        if e>0:solta(tl,G['ad1'],t,E(10)+.06,312,388+y,.48,-2,.4);solta(tl,G['ad2'],t,E(10)+.06,694,390+y,.50,-1,.4);solta(tl,QUEM_,t,E(10)+.06+BEAT,540,598+y,.92+.018*math.sin(t*2*math.pi/BEAT),-1.6,.6,8);k_=t-E(10)-.06-2*BEAT;k_>0 and cola(tl,ESCREVE,540+1200*(1-sai(k_/.16))+1300*s,1500+6*math.sin(t*2*math.pi/BEAT),1,-1.2)
        if t>D-.20:cola(tl,NIVEL,540,446-560*(1-sai((t-D+.20)/.17)),1,-1.6)
    for (x,z,tx,cor,tam),im in zip(LEG,LI):
        if x<=t<z:carimba(tl,im,t,x,540,1530,0,.18 if x>.02 else 0)
    moedas(tl,t);tl*=np.array([1.015,.995,.965],'float32')
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL]);print('maior plano',round(max(b-a for a,b in zip(CORT,CORT[1:])),2))
