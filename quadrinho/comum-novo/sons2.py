# som da conversa: voz com os silêncios, efeitos do molde e alguns sons próprios do gibi (ploft, curtida, câmera, senha…)
import sys,math,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
o=sys.argv[1];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from som_base import *
import parte2 as P
W,E,T=P.W,P.E,P.T;rg=np.random.default_rng(21)
n_=lambda s:int(s*SR);tt=lambda s:np.arange(n_(s))/SR
def filtro(x,a=None,b=None):
    return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos') if a and b else butter(2,a or b,'high' if a else 'low',fs=SR,output='sos'),x)
def glis(F,d,q=0): # som que escorrega de uma nota para outra
    t=tt(d);f=np.interp(t/d,np.linspace(0,1,len(F)),F)*(1+q*np.sin(2*math.pi*6.5*t));return np.sin(2*math.pi*np.cumsum(f)/SR)
ruido=lambda d:rg.normal(size=n_(d))
def env(x,a=.003,d=.1):t=np.arange(len(x))/SR;return x*np.minimum(1,t/a)*np.exp(-t/d)
def soma(*L):
    n=max(n_(t)+len(x) for t,x in L);y=np.zeros(n)
    for t,x in L:y[n_(t):n_(t)+len(x)]+=x
    return y
def kal(f,d=.5):t=tt(d*3);return sum(a*np.sin(2*math.pi*f*m*t)*np.exp(-t/(d/k)) for m,a,k in((1,1,1),(2.0,.28,1.8),(5.4,.12,5)))*np.minimum(1,t/.002)
_t=tt(.5);IR=rg.normal(size=len(_t))*np.exp(-_t/.10)*np.minimum(1,_t/.004);IR/=np.sqrt((IR**2).sum())
sala=lambda x,q=.22:np.concatenate([x,np.zeros(n_(.4))])+q*fftconvolve(np.concatenate([x,np.zeros(n_(.4))]),IR)[:len(x)+n_(.4)]
PR={}
def som(f):PR[f.__name__]=f;return f
@som
def ploft():return soma((0,env(glis([540,300,130],.2),.002,.09)),(0,env(filtro(ruido(.09),b=900),.001,.03)*.6),(.12,env(glis([260,420,300],.16),.004,.06)*.6),(.24,env(glis([200,330],.12),.004,.05)*.35))
@som
def pop(k=0):return env(glis([420*(1+.06*k),980*(1+.06*k)],.07),.002,.03)
@som
def plim(k=0):f=[1319,1568,1760,2093,2349,1175][k%6];return sala(env(np.sin(2*math.pi*f*tt(.3))+.35*np.sin(2*math.pi*2*f*tt(.3)),.002,.06),.3)
@som
def camera():
    c=lambda f:env(filtro(ruido(.05),f*.7,f*1.4),.0005,.009);return sala(soma((0,c(2600)),(.012,c(1500)*.6),(.085,c(3000)*.9),(.10,c(1300)*.7)),.15)
@som
def bip():x=np.sin(2*math.pi*1046*tt(.09));return soma((0,x*np.hanning(len(x))**.3),(.15,np.sin(2*math.pi*1397*tt(.12))*np.hanning(n_(.12))**.3))
@som
def senha():
    s=lambda f:sum(a*np.sin(2*math.pi*f*m*tt(1.1))*np.exp(-tt(1.1)/(.5/k)) for m,a,k in((1,1,1),(2,.45,1.5),(3.01,.22,2.4),(4.2,.12,4)));return sala(soma((0,s(880)*np.minimum(1,tt(1.1)/.002)),(.34,s(698.5)*np.minimum(1,tt(1.1)/.002))),.35)
@som
def gole():return soma((0,env(filtro(ruido(.03),b=1200),.001,.01)*.5),(.03,env(glis([210,95,250],.17),.01,.09)))
@som
def encolhe(d=.7):x=glis([720,300],d,.012);t=tt(d);return sala((x+.18*np.sin(2*np.arcsin(np.clip(x,-1,1))))*np.minimum(1,t/.03)*(1-t/d)**.7,.2)
@som
def cresce():return sala(soma(*[(.11*k,kal(f,.28)) for k,f in enumerate((220,261.6,293.7,329.6,392,440,523.3))]),.45)
@som
def murcha():return sala(soma(*[(.24*k,kal(f,.42)) for k,f in enumerate((329.6,261.6,220))]),.6)
@som
def terra():
    y=filtro(ruido(.42),b=1000)*np.exp(-tt(.42)/.13)*np.minimum(1,tt(.42)/.004)
    for _ in range(26):a=n_(rg.random()**1.4*.36);c=env(filtro(ruido(.02),500,2600),.0005,.006)*rg.random()*1.6;y[a:a+len(c)]+=c[:len(y)-a]
    return y+env(glis([120,55],.42),.002,.10)*1.6
@som
def risca(d=.40):t=tt(d);return filtro(ruido(d),1800,5200)*(.35+.65*np.abs(np.sin(2*math.pi*5.2*t)))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)
@som
def rola(d=.9):return soma(*[(a,env(filtro(ruido(.02),1200,4200),.0005,.004)*(.6+.4*rg.random())) for a in np.cumsum(np.linspace(.085,.035,int(d/.055)))-.06 if a<d])
@som
def abreolho():d=.26;t=tt(d);x=filtro(ruido(d),260,1100)*(.4+.6*np.abs(np.sin(2*math.pi*19*t)));return x*np.minimum(1,t/.02)*np.exp(-t/.10)
@som
def mau(d=2.0):t=tt(d);x=np.sin(2*math.pi*55*t)+np.sin(2*math.pi*58.3*t)+.5*np.sin(2*math.pi*110.8*t)+.35*filtro(ruido(d),b=180)*3;return x*np.minimum(1,t/.35)*np.minimum(1,(d-t)/.35)
@som
def grilos(d=2.):
    t=tt(d);x=np.zeros(len(t))
    for f,p,a in((4300,.62,0),(4750,.81,.3)):q=(t+a)%p;x+=np.sin(2*math.pi*f*t)*(q<.24)*np.abs(np.sin(2*math.pi*22*q))
    return x*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.2)
@som
def carta(k=0):return soma((0,env(filtro(ruido(.05),700*(1+.05*k),3600),.0005,.014)),(0,env(glis([240*(1+.05*k),110],.09),.001,.03)*.8))
@som
def plin2():return sala(soma((0,kal(1046.5,.10)),(.09,kal(1568,.16))),.35)
def nivel(x):q=np.convolve(x**2,np.ones(n_(.12))/n_(.12),'same');return 10*np.log10(q.max()+1e-12)
# ---------- lista: [segundo, som, dB em relação à voz, opções] ----------
def lista():
    c=dict((f.__name__,a) for a,f in P.PL);M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(t),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(t),s,v,k))
    m(0,'zunido',-12,d=.22);x(.16,'carta',-9)
    a=W(2,'Perdi');m(a-.02,'rasga',-10);x(a,'terra',-20)
    m(P.TQ[1]-.02,'zunido',-14,d=.22);a=W(2,'Melou');x(a-.01,'ploft',-9);m(a,'peso',-16)
    m(P.TQ[2]-.02,'zunido',-14,d=.22);a=W(2,'Sumiu');m(a-.02,'some',-9)
    x(c['pergunta']+.10,'mau',-19,d=2.3);m(W(3,0)-.52,'tambor',-9,cr=.4);m(E(3)+.02,'tambor',-11,cr=.5)
    x(c['ninguem']+.13,'gole',-13)
    [x(W(4,'super')-.02+.085*k,'plim',-17+(k%3),k=(k*2)%6) for k in range(13)]
    m(c['sei']+.02,'bengala',-10)
    a=W(5,'foto')-.16;m(a-.06,'zunido',-13,d=.24);x(a+.20,'plin2',-13);[x(a+.42+.13*k,'plim',-20,k=k%6) for k in range(6)];x(W(5,'antes'),'risca',-15,d=.42)
    x(W(6,'uma')+.02,'encolhe',-15,d=.85)
    a=W(7,'faltam')-.12;m(a-.03,'zunido',-15,d=.2);x(a+.18,'plin2',-14);[x(a+.35+.12*k,'plim',-21,k=(k+3)%6) for k in range(7)];x(W(7,'viagem'),'risca',-15,d=.38)
    a=W(8,'Por')-.04;[x(a+.075*k,'carta',-15+.3*k,k=k) for k in range(8)];m(a+.075*7+.02,'peso',-17)
    a=c['textao'];m(a-.03,'zunido',-15,d=.2);b=W(9,'amor')-.12;x(W(9,'textão'),'rola',-12,d=b-W(9,'textão'));x(b+.10,'plin2',-12);[x(b+.25+.10*k,'plim',-20,k=k%6) for k in range(9)]
    m(c['serio']-.22,'puxaAr',-15,d=.24)
    a=W(10,'quatro');m(a-.02,'trovao',-13,d=.9);m(a,'crava',-10)
    m(c['nemfoi']+.04,'soltaAr',-19,d=.4)
    m(c['livramento']+.05,'luz',-17,d=2.0);m(P.PISL+.02,'brilho',-9)
    m(c['mesegue']-.02,'pano',-15,d=.3)
    x(W(13,0),'pop',-10);x(W(13,'segue')-.05,'plin2',-8);m(W(13,'segue')-.06,'tique',-10)
    a=c['acompanho'];m(a+.02,'luz',-9,d=2.3);x(a,'grilos',-25,d=1.95);m(a+.35,'brilho',-12);[m(a+.12+k/4.2,'passo',-17) for k in range(8)]
    a=W(14,'gordo');x(c['existe'],'mau',-12,d=2.2);x(a-.10,'abreolho',-12);[m(a+.02+.62*k,'coracao',-10) for k in range(3)];x(a+.80,'abreolho',-17)
    a=W(14,'convidou');x(c['convidou'],'mau',-15,d=2.4);m(a-.52,'sobe',-13,d=.5);x(c['convidou']+.10,'abreolho',-12);m(a-.05,'tambor',-9,cr=.9);m(a-.04,'trovao',-17,d=1.1)
    m(c['semente']+.02,'luz',-16,d=2.2);x(P.TS-.02,'cresce',-17);x(P.TD,'terra',-9);m(P.TD-.02,'rasga',-16)
    x(P.TM+.08,'camera',-11);[x(P.TM+.26+.07*k,'plim',-19,k=(k*3)%6) for k in range(9)];x(P.TN+.04,'murcha',-9);m(P.TN+.05,'rajada',-17,d=1.2)
    a=c['deus'];m(a+.05,'luz',-10,d=2.4);m(a+.55,'brilho',-14)
    m(P.PISG+.02,'brilho',-9)
    x(c['aprendi']+.02,'plin2',-16)
    a=c['selfie'];x(a,'camera',-12);x(a+.16,'bip',-17);x(E(17)+.05,'grilos',-17,d=max(.5,W(18,0)-E(17)-.02))
    m(W(18,'moça')+.05,'soltaAr',-14,d=.5)
    m(W(19,0)-.02,'tambor',-7,cr=.45);m(W(19,'Já')-.06,'carimbo',-8)
    m(W(19,'contar')-.05,'carimbo',-9);x(W(19,'contar')+.04,'pop',-12);m(E(19)+.22,'brilho',-10)
    a=c['proximo'];x(a-.02,'senha',-10);m(W(20,0)-.13,'tique',-9);m(W(20,0)+.02,'peso',-16);m(E(20)+.06,'bengala',-10)
    m(.02,'crepita',-25,d=min(30,P.D));m(30,'crepita',-25,d=30);m(60,'crepita',-25,d=max(4,P.D-60));return M,X
def voz(): # a fala com os silêncios a mais (emendas suaves)
    v=P.VOZ;y=np.zeros(n_(P.D)+SR,'float32');C=[P.A0-.02]+[c for c,_ in P.PA]+[75.75]
    for a,b in zip(C,C[1:]):
        s=v[n_(a):n_(b)].copy();r=n_(.008);s[:r]*=np.linspace(0,1,r);s[-r:]*=np.linspace(1,0,r);i=n_(T(a+1e-4));y[i:i+len(s)]+=s[:len(y)-i]
    return y[:n_(P.D)]
def monta():
    y=voz();rv=db(P.VOZ[np.abs(P.VOZ)>.01]);M,X=lista();e=Efeitos(o).monta(M,P.D,rv);z=np.zeros((n_(P.D)+4*SR,2),'float32')
    for k,(t,s,d,a) in enumerate(X):
        w=PR[s](**a);w=w*10**((d+rv-nivel(w))/20);p=0 if s in('mau','grilos','gole','ploft','terra','camera','senha') else .35*(-1)**k;i=n_(max(0,t));z[i:i+len(w)]+=np.stack([w*(1-max(0,p)),w*(1+min(0,p))],1)[:len(z)-i]
    return y,e+z[:len(e)],rv
if __name__=='__main__':
    y,e,rv=monta();n=min(len(y),len(e));x=y[:n,None]+e[:n];np.save(o+'/som/parte2.npy',x);np.save(o+'/som/parte2-efeitos.npy',e[:n]);grava(o+'/som/parte2-efeitos.wav',e[:n]*.98/max(.98,np.abs(e).max()));grava(o+'/som/parte2-previa.wav',x*.9/np.abs(x).max())
    f=db(e[:n]);print('duração',round(n/SR,2),'voz',round(float(rv),1),'efeitos rms',round(float(f),1),'pico',round(float(np.abs(x).max()),2))
    env_=lambda q:np.array([db(q[int(k*SR*.25):int((k+1)*SR*.25)]) for k in range(int(n/SR/.25))]);a,b=env_(y[:n]),env_(e[:n]);L=[(round(k*.25,2),round(float(b[k]-a[k]),0)) for k in range(len(a)) if a[k]>-26 and b[k]-a[k]>-7];print('efeito perto da voz (segundo, dB):',L)
