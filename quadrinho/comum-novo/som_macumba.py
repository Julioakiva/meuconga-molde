# som de "Fizeram macumba pra mim!": porta, raspada do instrumento, ônibus, panela, vaso, grilos, incorporação, gota na bacia e as palavras que grudam
import sys,math,json,re,os,subprocess,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
o=sys.argv[1];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from som_base import *
import tempo_macumba as P
def _le(a):w=wave.open(a);s=w.getframerate();v=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float32').reshape(-1,w.getnchannels()).mean(1)/32768;return np.interp(np.arange(int(len(v)*SR/s))*s/SR,np.arange(len(v)),v).astype('float32')
RISADA=P.AUD+'risada.wav' if os.path.exists(P.AUD+'risada.wav') else o+'/risos/r_a5.wav'
VOZ=_le(P.AUD+'conversa.wav');HUU=[_le(o+f'/risos/huu{k}.wav') for k in(1,2)];RIS=_le(RISADA)
QU='/tmp/claude-0/s/549310663634/scratchpad/porta/';fonte=open(QU+'sons2.py').read();a=fonte.index("n_=lambda s:");b=fonte.index("def nivel(");rg=np.random.default_rng(33);exec(fonte[a:b])
f2=open(QU+'som_natal.py').read();exec(f2[f2.index("def media(x,s)"):f2.index("W,E,T,C=")]);exec(f2[f2.index("@som\ndef porta()"):f2.index("@som\ndef redoma()")]);exec(f2[f2.index("@som\ndef sino("):f2.index("def batesino(")])
from toque import Toque
TQ=Toque(o);f3=open(os.path.realpath(o+'/pecas_dificil.py').replace('pecas_dificil.py','som_dificil.py')).read();exec(f3[f3.index("def muda(x,k)"):f3.index("def tambor_de(")])
W,E,T,C=P.W,P.E,P.T,P.C;PR['pizz']=pizz
@som
def vento(d=3.):t=tt(d);x=ruido(d);return (filtro(x,240,620)*(.5+.5*np.sin(2*math.pi*.41*t+.5))+.6*filtro(x,620,1050)*(.5+.5*np.sin(2*math.pi*.63*t+2))**2)*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.5)
@som
def assovio(d=.5):t=tt(d);x=glis([1750,1500,520],d,.012);return sala(x*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.03)*(.6+.4*t/d),.3) # a cartola descendo
@som
def rrec(d=.46,n=23,sobe=1): # vareta raspando as ranhuras do bambu: um estalo por ranhura, cada vez mais rápido
    L=[]
    for k in range(n):
        u=k/(n-1);v=u if sobe>0 else 1-u;q=d*(u**.86);oco=sum(a*np.sin(2*math.pi*f*(1+.10*v)*tt(.06))*np.exp(-tt(.06)/c) for f,a,c in((640,1,.012),(1180,.7,.008),(2350,.35,.004)));L.append((q,(soma((0,env(filtro(ruido(.03),1500,6500),.0003,.0045)*1.5),(0,oco*np.minimum(1,tt(.06)/.0005)*1.1)))*(.55+.45*math.sin(math.pi*min(1,.15+u)))*(1+.10*rg.normal())))
    return sala(soma(*L),.16)
@som
def splash(d=.7): # água que espirra
    t=tt(d);x=filtro(ruido(d),500,5200)*np.exp(-t/.14)*np.minimum(1,t/.006)+.7*filtro(ruido(d),180,900)*np.exp(-t/.09)*np.minimum(1,t/.004);y=[(0,x)]
    for _ in range(12):q=.10+.45*rg.random();f=700+1500*rg.random();y.append((q,env(glis([f,f*1.7],.05),.002,.014)*(.10+.16*rg.random())))
    return sala(soma(*y),.14)
@som
def tchibum():return soma((0,env(glis([300,90],.3),.002,.08)*1.5),(.012,PR['splash'](.7)*1.2),(.17,env(glis([190,420],.12),.004,.05)*.7),(.29,env(glis([240,560],.10),.004,.04)*.4))
@som
def frita(d=1.): # arroz queimando
    t=tt(d);x=filtro(ruido(d),3200,9000)*(.45+.55*np.abs(np.interp(t,np.linspace(0,d,int(d*38)+2),rg.random(int(d*38)+2))));y=[(0,x*.7)]
    for _ in range(int(d*26)):y.append((max(0,rg.random()*(d-.05)),env(filtro(ruido(.012),1800,7000),.0004,.003)*(.6+1.6*rg.random())))
    return soma(*y)[:len(t)]*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.12)
@som
def gota(): # uma gota só, com o eco da bacia
    x=soma((0,env(glis([880,2050],.045),.0015,.016)),(.055,env(glis([1250,2500],.03),.0015,.010)*.35));z=np.concatenate([x,np.zeros(n_(1.5))]);t=tt(1.4);r=rg.normal(size=len(t))*np.exp(-t/.34)*np.minimum(1,t/.004);r=filtro(r,500,5200);r/=np.sqrt((r**2).sum());return z+.60*fftconvolve(z,r)[:len(z)]
@som
def arranha(d=.30):t=tt(d);x=ruido(d);y=np.zeros(len(t));n=6;b_=np.linspace(0,len(t),n+1).astype(int);F=(1100,2100,3200,2300,1200,600);[y.__setitem__(slice(b_[k],b_[k+1]),filtro(x,F[k]*.7,F[k]*1.5)[b_[k]:b_[k+1]]) for k in range(n)];return sala((y*(.5+.5*np.abs(np.sin(2*math.pi*9*t)))+.25*glis([900,2300,500],d))*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.03),.08) # disco que para
@som
def tapa(k=0):return soma((0,env(filtro(ruido(.05),900+60*k,4200),.0004,.010)*1.3),(0,env(glis([250+9*k,120],.09),.0008,.028))) # papel que gruda
@som
def risca_(d=.20):t=tt(d);return sala(filtro(ruido(d),1500,5200)*(.45+.55*np.sin(2*math.pi*23*t)**2)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05),.08) # caneta riscando
@som
def chacoalha(d=.42): # porta fechada, alguém empurrando
    return sala(soma(*[(q,soma((0,env(glis([170,70],.10),.001,.03)*1.2),(0,env(filtro(ruido(.05),350,2400),.0006,.010)))*v) for q,v in((0,.6),(.09,.5),(.19,.8),(.27,.6),(.35,.9)) if q<d]),.2)
BASE=[('TUM',1.),('',0),('ti',.42),('TA',.72),('',0),('ti',.40),('DUM',.80),('ti',.35),('TUM',.95),('ti',.35),('',0),('TA',.78),('ti',.40),('PA',.70),('ti',.42),('TA',.55)]
def ritmo(y,a,z,v=1.,q=.118,ini=0,cresce=0): # atabaque de gira
    k=ini;t=a
    while t<z-.04:
        g,f=BASE[k%16]
        if g:x=TQ.golpe(g)*f*v*(1+.06*rg.normal())*(1-cresce+cresce*(t-a)/(z-a));i=n_(t+.004*rg.normal()) if t>.02 else n_(t);i=max(0,i);y[i:i+len(x)]+=x[:len(y)-i]
        t+=q;k+=1
def golpe(y,t,g,v):x=TQ.golpe(g)*v;i=max(0,n_(t));y[i:i+len(x)]+=x[:len(y)-i]
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');A=lambda t,s,g,p=0,**k:poe_(y,max(0,t),PR[s](**k),g,p);K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p)
    def pz(a,L,g=.7,d=.13):[A(a+dt,'pizz',g,.25*(-1)**j,f=f,d=d) for j,(dt,f) in enumerate(L)]
    def corre(a,z,F,g=.60,q=.115):[A(a+q*j,'pizz',g if j%4==0 else g*.68,.3*(-1)**j,f=F[j%len(F)],d=.08) for j in range(max(0,int((z-a)/q)))]
    corre(W(0)-.02,C['sorte']-.08,(329.6,349.2,392,349.2))
    a=W(1,2) # ta-rá!
    for j,(d,f) in enumerate(((0,523.3),(.10,659.3),(.20,784),(.30,1046.5))):K(a+d,f,.95,.35,.3*(-1)**j);A(a+d,'pizz',.8,-.3*(-1)**j,f=f/2,d=.16)
    [K(a+.30,f,.55,.6) for f in(784,659.3)]
    pz(W(3,4)-.02,((0,392),(.22,370),(.44,349.2),(.70,329.6)),.74,.22)
    pz(C['segue']+.06,((0,392),(.24,440),(.48,493.9)),.55,.12);[K(P.APERTA+.05+d,f,.60,.5,.3*(-1)**j) for j,(d,f) in enumerate(((0,523.3),(.10,659.3),(.20,784),(.34,1046.5)))]
    pz(C['essa']+.04,((0,440),(.12,466.2),(.24,440),(.36,466.2)),.55,.08)
    poe_(y,C['maldade']-.04,colchao([55,58.3,82.4],C['como']-C['maldade']),1.0)
    pz(C['como']+.10,((0,293.7),(.17,349.2),(.34,440),(.70,415.3)),.60)
    corre(C['onibus']+.04,P.T3FIM,(392,440,466.2,440),.62)
    pz(C['calmo']+.10,((0,196),(.34,164.8),(.68,196),(1.02,164.8),(1.36,146.8)),.52,.18)
    for j,(d,f) in enumerate(((0,392),(.14,523.3),(.28,659.3))):K(C['folha']+.12+d,f,.62,.35,.3*(-1)**j)
    pz(C['ufa']+.12,((0,523.3),(.17,659.3),(.34,784),(.62,659.3),(.79,784),(.96,1046.5)),.42)
    poe_(y,C['ufa']+.35,colchao([55,58.3,110],P.TR-C['ufa']-.30),.90)
    e=P.PUF
    for j,f in enumerate((220,277.2,329.6,440,554.4,659.3)):K(e+.10+.07*j,f,.72,.7,.3*(-1)**j)
    poe_(y,C['sim']-.10,colchao([55,82.4,110],C['seu']-C['sim']+.05),.85)
    corre(C['seu']+.04,E(11)+.02,(440,466.2,523.3,466.2),.62)
    L=((0,146.8),(.26,146.8),(.39,174.6),(.52,164.8),(.78,146.8),(1.04,138.6),(1.30,146.8),(1.43,174.6),(1.56,220),(1.82,207.7));k=0 # passo de detetive
    while True:
        t=C['retrato']+.10+2.08*(k//len(L))+L[k%len(L)][0]
        if t>E(12)+.02:break
        A(t,'pizz',.70,.25*(-1)**k,f=L[k%len(L)][1],d=.17);k+=1
    corre(C['cade']+.04,E(13)+.04,(466.2,440,415.3,440),.62)
    poe_(y,C['olha'],colchao([110,164.8,220],P.PLIC-C['olha']+.06),.60)
    for j,(d,f) in enumerate(((0,659.3),(.22,784),(.44,987.8),(.74,880))):K(P.VE+d,f,.44,.9,.4*(-1)**j)
    poe_(y,W(15)-.30,colchao([110,130.8,164.8],E(15)-W(15)+1.0),.55)
    poe_(y,C['quantas']+.10,colchao([73.4,110,146.8],C['doze']-C['quantas']-.10),.62)
    for j,t in enumerate(P.POPS):A(t,'pizz',.62,.35*(-1)**j,f=261.6*2**([0,2,4,5,7,9,11,12,14,16,17,19][j]/12),d=.10)
    poe_(y,C['feitico']-.05,colchao([55,82.4,110,164.8],C['gira']-C['feitico']+.1),1.0)
    poe_(y,C['gira'],colchao([55,58.3,87.3],C['desfaz']-C['gira']),1.0)
    poe_(y,C['desfaz']+.10,colchao([110,164.8],C['boa']-C['desfaz']-.05),.45)
    poe_(y,C['boa']-.05,colchao([130.8,196,261.6,329.6],C['muda']-C['boa']+.3),.95)
    for j,t in enumerate(np.arange(C['boa']+.12,E(20)+.05,.26)):K(t,(261.6,392,329.6,523.3,392,659.3,523.3,784)[j%8],.46*(1 if j%4==0 else .74),.5,.3*(-1)**j)
    for j,(d,f) in enumerate(((0,1046.5),(.11,1318.5),(.22,1568))):K(P.TOMBA+.12+d,f,.40,.5,.3*(-1)**j)
    return y
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32');a=W(1,2);[golpe(y,a+d,g,v) for d,g,v in((0,'TUM',.8),(.10,'TA',.6),(.20,'TA',.6),(.30,'TUM',1.0),(.31,'PA',.6))]
    ritmo(y,C['vinte']+.02,W(3,4)-.10,.46);golpe(y,W(3,4)-.04,'TUM',.8)
    ritmo(y,C['isto']+.02,C['essa']-.08,.34);golpe(y,P.APERTA,'TUM',.8);golpe(y,P.APERTA+.02,'PA',.5)
    for b,g,v in zip(P.BATE,('TUM','TUM','TUM'),(.80,.80,.95)):golpe(y,b,g,v)
    golpe(y,C['folha']+.06,'TUM',1.0)
    ritmo(y,C['ufa']+.70,P.TR,.42,q=.118,cresce=.6);ritmo(y,P.TR,P.BATEU-.10,1.0,q=.098,cresce=.45);golpe(y,P.BATEU,'PA',1.0);golpe(y,P.PUF,'TUM',1.35);golpe(y,P.PUF+.03,'PA',.9)
    golpe(y,W(10,1)-.03,'TUM',.75);[golpe(y,W(12,k)-.03,'TA',.75) for k in(2,3,6)];golpe(y,W(18,0)-.03,'TUM',.95);golpe(y,W(18,1)-.03,'TUM',1.15)
    golpe(y,W(21)-.05,'TUM',1.15);golpe(y,W(21)-.02,'PA',.7);golpe(y,P.D-.10,'TUM',1.0);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    x(0,'porta',-5);m(0,'peso',-9);m(.02,'rajada',-17)
    c=C['sorte'];m(c-.08,'zunido',-15,d=.18);a=W(1,2);x(a-.02,'prato',-15);[x(a+.02+.05*k,'pop',-19,k=k) for k in range(5)];m(a,'brilho',-16)
    c=C['que'];x(c-.04,'arranha',-9);x(c+.10,'pop',-13,k=2)
    c=C['vinte'];m(c-.08,'zunido',-16,d=.16)
    p0,p1=W(3,0)-.05,E(3,3)-.10
    for n in range(2,21):
        u=(n-1.5)/19;v=.5-math.sin(math.asin(max(-1,min(1,1-2*u)))/3);x(p0+(p1-p0)*v,'plin2' if n==20 else 'carta',-19 if n==20 else -24,**({} if n==20 else dict(k=n%4)))
    m(W(3,4)-.04,'carimbo',-12)
    c=C['raspa'];m(c-.06,'zunido',-15,d=.16);x(P.RASP[0][0],'rrec',-3,d=P.RASP[0][1]);x(P.RASP[1][0],'rrec',-1,d=P.RASP[1][1],n=26,sobe=-1)
    c=C['isto'];m(c-.05,'pano',-17);x(W(4)+.02,'pop',-13,k=1);m(W(4)+.02,'carimbo',-15);x(W(4)+.12,'risca_',-17,d=.18)
    for k,t in enumerate(np.arange(C['isto']+.30,C['segue']-.30,.472)):x(t,'rrec',-17,d=.16,n=10)
    c=C['antigo'];x(c-.02,'camera',-10)
    c=C['segue'];m(c-.08,'zunido',-16,d=.16);x(c+.02,'pop',-13,k=1);m(P.APERTA-.40,'zunido',-19,d=.22);x(P.APERTA-.01,'tapa',-9);m(P.APERTA,'peso',-14);x(P.APERTA+.05,'plin2',-11);[x(P.APERTA+.22+.09*k,'plim',-19,k=k) for k in range(3)];m(P.APERTA+.02,'brilho',-17)
    c=C['essa'];m(c-.08,'zunido',-14,d=.16)
    c=C['maldade'];m(c-.02,'trovao',-13);m(c+.10,'peso',-13);x(c,'mau',-20,d=1.2)
    c=C['como'];m(c-.08,'pano',-15);m(c+.05,'crepita',-28)
    c=C['onibus'];m(c-.05,'zunido',-15,d=.16);x(c+.46,'splash',-6);x(W(7)-.03,'carta',-15)
    c=C['arroz'];m(c-.08,'zunido',-14,d=.18);m(c+.10,'peso',-15);x(c+.05,'frita',-15,d=C['grilo']-c-.10);x(W(7,4)-.03,'carta',-15,k=1)
    c=C['vaso'];m(c-.08,'zunido',-14,d=.18);m(c+.10,'peso',-15);x(W(7,7)-.03,'carta',-15,k=2);x(P.TCHI-.34,'assovio',-15,d=.32);x(P.TCHI,'tchibum',-3)
    c=C['grilo'];x(c+.02,'grilos',-15,d=C['calmo']-c-.04)
    for k,d in enumerate(P.DOTS):x(d,'pop',-17,k=k)
    c=C['folha'];x(c-.02,'assovio',-19,d=.10);m(c+.06,'carimbo',-6);m(c+.07,'peso',-9);x(c+.30,'pop',-16,k=2)
    c=C['ufa'];m(c-.06,'pano',-17);m(c+.30,'pano',-20)
    c=C['treme'];m(c,'peso',-12);m(c+.02,'crepita',-22);x(c,'vento',-22,d=1.8)
    c=C['cai'];m(c-.05,'rajada',-17);x(c+.06,'assovio',-13,d=P.BATEU-c-.06);x(P.BATEU-.01,'pop',-10,k=0);x(P.PUF-.02,'ploft',-11);m(P.PUF,'some',-11);x(P.PUF,'prato',-13);m(P.PUF+.02,'peso',-9);m(C['chegou']+.14,'rajada',-12);m(C['chegou']+.16,'pano',-10);x(C['chegou']+.62,'plim',-15,k=3)
    c=C['sim'];m(c-.05,'pano',-17);m(W(10,1)-.12,'pano',-13);x(W(10,1)+.02,'sino',-19,f=440.);x(W(10,1)+.16,'plim',-16,k=2)
    c=C['seu'];m(c-.08,'zunido',-15,d=.18);x(W(11,3),'pop',-12,k=2);m(C['foi']-.06,'zunido',-16,d=.14)
    c=C['retrato'];m(c-.05,'zunido',-15,d=.18);m(c+.13,'carimbo',-10)
    for k in(2,3,6):m(W(12,k)-.03,'carimbo',-10);x(W(12,k),'camera',-18)
    x(W(12,3)+.05,'risca_',-14,d=.2);x(W(12,3)+.16,'risca_',-15,d=.2);x(E(12)+.10,'plin2',-15)
    c=C['cade'];m(c-.08,'zunido',-14,d=.16);x(c+.02,'duvida',-18);m(c+.20,'pano',-17);[x(c+.42+.20*k,'risca_',-12,d=.2) for k in range(3)]
    c=C['olha'];m(c-.05,'pano',-16);m(c+.10,'crepita',-28)
    x(P.PLIC-.01,'gota',-5);m(P.VE-.05,'brilho',-17);x(P.VE,'atravessa',-24,d=.9)
    c=C['quantas'];m(c-.05,'pano',-17);m(c+.05,'crepita',-28)
    c=C['presta'];m(c-.06,'zunido',-16,d=.16);x(W(16,6)-.03,'tapa',-4);m(W(16,6)-.02,'peso',-13)
    c=C['doze'];m(c-.06,'zunido',-16,d=.16);[x(p,'pop',-13,k=k*.8) for k,p in enumerate(P.POPS)]
    c=C['feitico'];x(c,'sino',-14,f=293.7);m(W(18,0)-.03,'carimbo',-12);m(W(18,1)-.03,'carimbo',-9);m(W(18,1)-.02,'peso',-11);m(W(18,1),'brilho',-18)
    c=C['gira'];x(c-.05,'vento',-14,d=C['desfaz']-c+.1);m(c-.06,'rajada',-16);[x(g+.17,'tapa',-8 if k<11 else -3,k=k) for k,g in enumerate(P.GRUDA)];m(P.GRUDA[-1]+.17,'peso',-10)
    for k in range(4):m(C['gira']+.10+.60*k,'coracao',-18)
    c=C['desfaz'];m(c-.03,'pano',-19)
    c=C['boa'];m(c+.02,'crepita',-28);m(W(20,2)-.03,'brilho',-19)
    c=C['muda'];m(c+.10,'carimbo',-11);x(c+.42,'pop',-14,k=0);m(c+.45,'zunido',-19,d=.18);x(c+.54,'pop',-16,k=1)
    for k in range(9):
        t=c+.80+k/2.2
        if t<C['proximo']-.10:m(t,'tique',-23)
    x(P.TOMBA,'rasga_',-12);x(P.TOMBA+.42,'carta',-16)
    m(C['proximo']-.06,'zunido',-14,d=.16);x(C['abre']-.02,'chacoalha',-9,d=.44);x(P.D-.10,'porta',-5);m(P.D-.10,'peso',-10);return M,X
@som
def rasga_(d=.16):t=tt(d);return filtro(ruido(d),1200,7000)*(.4+.6*np.abs(np.sin(2*math.pi*31*t)))*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.04)
@som
def atravessa(d=1.1):t=tt(d);x=ruido(d);y=sum(np.sin(2*math.pi*f*t*(1+.02*t/d)+k)*(.5+.5*np.sin(2*math.pi*(5+k)*t)) for k,f in enumerate((660,990,1320,1760)))/6;return sala((y+.6*filtro(x,1800,7500))*np.sin(math.pi*np.clip(t/d,0,1))**1.2,.5)
def onibus_(): # o ônibus vem da direita, buzina e some pela esquerda
    d=1.35;t=tt(d);c=.50;v=np.exp(-((t-c)/.26)**2)+.18*np.exp(-((t-c)/.55)**2);dp=1+.085*np.tanh((c-t)/.10);f=np.cumsum(62*dp)/SR;r=sum(a*np.sin(2*math.pi*k*f+k) for k,a in((1,1),(2,.8),(3,.55),(4,.4),(6,.25),(8,.14)));x=(1.2*r*(1+.25*np.sin(2*math.pi*17*t))+1.5*filtro(ruido(d),120,1400)+.5*filtro(ruido(d),1400,5000))*v
    h=np.zeros(len(t))
    for g in(370.,466.2):fh=np.cumsum(g*dp)/SR;h+=np.sin(2*math.pi*fh)+.4*np.sin(4*math.pi*fh)+.2*np.sin(6*math.pi*fh)
    x+=1.0*h*np.clip((t-.06)/.02,0,1)*np.clip((.56-t)/.04,0,1)*(.35+.65*v);p=np.clip((c-t)/.42,-1,1);return np.stack([x*np.sqrt((1-p)/2),x*np.sqrt((1+p)/2)],1)
def voz():
    y=np.zeros(n_(P.D)+SR,'float32')
    for a,b,d in P.PED:
        s=VOZ[n_(max(0,a)):n_(b)].copy();r=n_(.008);s[:r]*=np.linspace(0,1,r);s[-r:]*=np.linspace(1,0,r);i=n_(max(0,a)+d);s=s[max(0,-i):];i=max(0,i);y[i:i+len(s)]+=s[:len(y)-i]
    return y[:n_(P.D)]
GG=[(P.C['ufa']+.42,0,P.TR+.06,.34,.8),(P.TR+.04,1,P.CAI+.35,1.10,.25)] # (segundo, qual "huuuu", até quando, volume, eco)
RI=(P.C['chegou']+.24,P.W(10)-.16) # gargalhada enquanto abre a capa
def _um(x):return x*10**((-nivel(x))/20)
def gemidos():
    y=np.zeros((n_(P.D)+4*SR,2),'float32')
    for t,k,z,v,ec in GG:x=HUU[k].copy();x=x[:n_(z-t)];h=n_(.16);x[-h:]*=np.linspace(1,0,h);poe_(y,t,sala(_um(x),ec),v,-.35 if k==0 else 0)
    i=int(np.argmax(np.abs(RIS)>.04*np.abs(RIS).max()));x=RIS[max(0,i-n_(.01)):][:n_(RI[1]-RI[0])].copy();h=n_(.012);x[:h]*=np.linspace(0,1,h);h=n_(.12);x[-h:]*=np.linspace(1,0,h);x=_um(x);g=muda(x,.5);g=filtro(np.interp(np.linspace(0,len(g)-1,len(x)),np.arange(len(g)),g),60,260);poe_(y,RI[0],sala(x,.75),.85,0);poe_(y,RI[0],g*.45,.85,0)
    return y[:n_(P.D)]
if __name__=='__main__':
    import time;t0=time.time();passo=lambda s:print(s,round(time.time()-t0,1),'s',flush=True)
    y=voz();rv=db(VOZ[np.abs(VOZ)>.01]);M,X=lista();e=Efeitos(o).monta(M,P.D,rv);passo('efeitos');n=len(e);z=np.zeros((n+4*SR,2),'float32')
    for k,(t,s,d,a) in enumerate(X):w=PR[s](**a);w=w*10**((d+rv-nivel(w))/20);poe_(z,t,w,1,0 if s in('vento','prato','sino','atravessa','porta','gota','rrec','grilos') else .3*(-1)**k)
    b=onibus_();b=b*10**((-7+rv-nivel(b.sum(1)))/20);i=n_(C['onibus']+.02);z[i:i+len(b)]+=b
    at=atabaque()[:n];q=nivel(at[n_(P.PUF):n_(P.PUF+.5)].mean(1));at=at*10**((0.0+rv-q)/20);z=z[:n]+at;passo('sons e atabaque')
    mu=musica()[:n];act=lambda q:db(q[np.abs(q).max(1)>1e-4]);mu=mu*10**((-14.5+rv-act(mu))/20)
    c=np.ones(n)
    for a,b in((C['que']-.06,C['que']+.55),(C['grilo']-.02,C['calmo']-.02),(E(14)+.02,P.PLIC-.02),(E(15)+.30,C['quantas']+.05)): # silêncio antes das falas fortes
        r=n_(.08);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r);c[i+r:j]=0
    mu=mu*c[:,None];passo('música')
    ge=gemidos()[:n]*10**(rv/20);ev=media(np.abs(y)+np.abs(ge).max(1)*.6,.12);ev=np.clip(ev/(.35*10**(rv/20)),0,1);du=1-.34*media(ev,.25)[:n];mus=mu*du[:,None];fx=(e+z)*(1-.22*media(ev,.10)[:n])[:,None];x=y[:n,None]+ge+fx+mus;x[-n_(.010):]*=np.linspace(1,.2,n_(.010))[:,None];pk=np.abs(x).max();grava(o+'/som/tudo.wav',x*.9/pk)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;m=json.loads(r[r.rindex('{'):r.rindex('}')+1]);g=-14-float(m['input_i'])
    for _ in range(4):
        subprocess.run(['ffmpeg','-y','-v','error','-i',f'{o}/som/tudo.wav','-af',f'aresample=192000,volume={g:.2f}dB,alimiter=limit=0.785:attack=4:release=70:level=disabled,aresample=48000',f'{o}/som/tudo-final.wav'],check=True)
        r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo-final.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
        if abs(I+14)<.2:break
        g+=-14-I
    passo('final');print('volume',I,'LUFS, pico',pk);q=lambda s,a,b:round(float(db(s[n_(a):n_(b)])),1);print('duração',round(n/SR,2),'| voz',q(y,0,P.D),'música',q(mus,0,8),'efeitos',q(fx,0,P.D))
    print('raspadas (dB em relação à voz):',[round(q(fx,a,a+d)-float(rv),1) for a,d in P.RASP],'| gemido longe e forte acima do resto:',[round(float(db(ge[n_(t+.1):n_(z_)])-db((fx+mus)[n_(t+.1):n_(z_)])),1) for t,_,z_,_,_ in GG],'| risada acima do resto:',round(float(db(ge[n_(RI[0]):n_(RI[0]+.9)])-db((fx+mus)[n_(RI[0]):n_(RI[0]+.9)])),1))
    print('voz acima dos efeitos e da música, pedaço por pedaço (dB):',[(f'{f}:{a}',round(q(y,W(f,a),E(f,b))-q(fx,W(f,a),E(f,b))),round(q(y,W(f,a),E(f,b))-q(mus,W(f,a),E(f,b)))) for f,a,b,_ in P.PEDA])
