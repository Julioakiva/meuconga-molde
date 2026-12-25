# som do Natal: a voz com os silêncios, os efeitos e duas canções antigas de domínio público tocadas por código
# ("Bate o sino", 1857, em pizzicato apressado até o cadeado; "Noite Feliz", 1818, em caixinha de música a partir do congá)
import sys,math,json,re,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
o=sys.argv[1];sai=sys.argv[2] if len(sys.argv)>2 else None;sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from som_base import *
import wave,tempo_natal as P # só os tempos: não carrega os desenhos
_w=wave.open(P.R+'audios/natal-ceia/conversa.wav');VOZ=np.frombuffer(_w.readframes(_w.getnframes()),'<i2').astype('float32')/32768
import os;fonte=open(os.path.dirname(os.path.abspath(__file__))+'/sons2.py').read();a=fonte.index("n_=lambda s:");b=fonte.index("def nivel(");rg=np.random.default_rng(21);exec(fonte[a:b]) # sons do gibi já aprovados
def media(x,s): # média móvel rápida
    k=n_(s);c=np.cumsum(np.concatenate([np.zeros(k//2+1),np.asarray(x,'float64'),np.zeros(k)]));return ((c[k:]-c[:-k])/k)[:len(x)]
nivel=lambda x:10*np.log10(media(x**2,.12).max()+1e-12)
W,E,T,C=P.W,P.E,P.T,P.C
@som
def porta(): # batida de porta: madeira pesada, trinco e a guirlanda balançando
    y=soma((0,env(glis([150,46],.5),.001,.09)*1.6),(0,env(filtro(ruido(.35),b=700),.0008,.05)*1.5),(.004,env(filtro(ruido(.08),900,3200),.0005,.012)*.7),(.055,env(filtro(ruido(.05),1800,5200),.0005,.008)*.35),(.13,env(glis([210,160],.2),.001,.03)*.35),(.21,env(glis([190,150],.2),.001,.025)*.2));return sala(y,.38)
@som
def cadeado(): # corrente que arrasta e o clique do cadeado
    y=soma(*[(.012*k+.02*rg.random(),env(np.sin(2*math.pi*(2100+1900*rg.random())*tt(.09))+.6*np.sin(2*math.pi*(4200+2300*rg.random())*tt(.09)),.0005,.012)*(.25+.35*rg.random())) for k in range(13)],(.20,env(filtro(ruido(.05),1500,4800),.0004,.007)*2.4),(.20,env(glis([380,190],.16),.0008,.03)*1.3),(.238,env(filtro(ruido(.05),2200,6500),.0004,.006)*1.6));return sala(y,.16)
@som
def redoma():f=1480;return sala(soma((0,env(glis([240,120],.15),.001,.03)*.8),(0,sum(a*np.sin(2*math.pi*f*m*tt(.9))*np.exp(-tt(.9)/d) for m,a,d in((1,.7,.16),(2.32,.4,.10),(4.1,.2,.05)))*np.minimum(1,tt(.9)/.001))),.2)
@som
def folha(k=0):return env(filtro(ruido(.10),1300+180*k,6200),.004,.022)
@som
def sino(f=587.3,d=2.6):t=tt(d);return sala(sum(a*np.sin(2*math.pi*f*m*t+p)*np.exp(-t/(d*q)) for m,a,q,p in((.5,.35,.45,0),(1,1,.34,.3),(1.19,.35,.22,1),(2,.55,.20,.5),(2.74,.25,.10,2),(4.07,.14,.05,1)))*np.minimum(1,t/.004),.5)
# ---------- canções ----------
HZ=dict(D3=146.8,E3=164.8,Fs3=185.0,G3=196.0,A3=220.0,B3=246.9,Cs4=277.2,D4=293.7,E4=329.6,Fs4=370.0,G4=392.0,A4=440.0,B4=493.9,Cs5=554.4,D5=587.3,E5=659.3,Fs5=740.0,G5=784.0,A5=880.0,B5=987.8,Cs6=1108.7,D6=1174.7,E6=1318.5,Fs6=1480.0,G6=1568.0,A6=1760.0,D2=73.4,G2=98.0,A2=110.0,E2=82.4,B2=123.5)
def pizz(f,d=.22):t=tt(.5);return sum(a*np.sin(2*math.pi*f*m*t)*np.exp(-t/(d/k)) for m,a,k in((1,1,1),(2,.55,1.7),(3,.30,2.6),(4,.12,4)))*np.minimum(1,t/.003)
def guizo():return env(filtro(ruido(.09),6500,12500),.002,.022)+.5*env(sum(np.sin(2*math.pi*q*tt(.09)) for q in(6900,8300,9700)),.001,.02)/3
def colchao(fs,d): # notas longas e macias por baixo da caixinha
    t=tt(d);x=sum(np.sin(2*math.pi*f*q*t+p)*a for f in fs for q,a,p in((1,1,0),(1.004,.6,1),(2,.18,2)));x=filtro(x,b=900);e=np.minimum(1,t/.7)*np.minimum(1,(d-t)/.8);return x*np.clip(e,0,1)
def poe_(y,t,x,g=1,p=0):
    i=n_(max(0,t));m=min(len(x),len(y)-i)
    if m>0:y[i:i+m]+=np.stack([x[:m]*(1-max(0,p)),x[:m]*(1+min(0,p))],1)*g
def batesino(y,t0,t1,bpm=196): # refrão de "Jingle Bells", nota curta; para seco no cadeado
    q=60/bpm;M=[('Fs5',1),('Fs5',1),('Fs5',2),('Fs5',1),('Fs5',1),('Fs5',2),('Fs5',1),('A5',1),('D5',1.5),('E5',.5),('Fs5',4),('G5',1),('G5',1),('G5',1.5),('G5',.5),('G5',1),('Fs5',1),('Fs5',1),('Fs5',.5),('Fs5',.5),('Fs5',1),('E5',1),('E5',1),('Fs5',1),('E5',2),('A5',2)]
    B=[('D3','A3')]*8+[('D3','A3')]*8+[('G2','B3')]*4+[('D3','A3')]*4+[('E3','B3')]*4+[('A2','A3')]*4;t=t0;R_=[]
    while t<t1:
        s=t
        for n,d in M:
            if s<t1:poe_(y,s,pizz(HZ[n]),1,.15)
            s+=d*q
        for k,(lo,hi) in enumerate(B):
            u=t+k*q
            if u<t1:poe_(y,u,pizz(HZ[lo if k%2==0 else hi],.16),.62,-.2);poe_(y,u,guizo(),.34 if k%2 else .20,.3)
        t+=32*q
def noitefeliz(y,t0,t1,u=.44): # u = um tempo (colcheia); caixinha de música com colchão
    M=[('A5',1.5),('B5',.5),('A5',1),('Fs5',3)]*2+[('E6',2),('E6',1),('Cs6',3),('D6',2),('D6',1),('A5',3),('B5',2),('B5',1),('D6',1.5),('Cs6',.5),('B5',1),('A5',1.5),('B5',.5),('A5',1),('Fs5',3),('B5',2),('B5',1),('D6',1.5),('Cs6',.5),('B5',1),('A5',1.5),('B5',.5),('A5',1),('Fs5',3),('E6',2),('E6',1),('G6',1.5),('E6',.5),('Cs6',1),('D6',3),('Fs6',3),('D6',1.5),('A5',.5),('Fs5',1),('A5',1.5),('G5',.5),('E5',1),('D5',6)]
    A=[('D3','A3','Fs4')]*4+[('A2','E3','Cs4')]*2+[('D3','A3','Fs4')]*2+[('G2','D3','B3')]*2+[('D3','A3','Fs4')]*2+[('G2','D3','B3')]*2+[('D3','A3','Fs4')]*2+[('A2','E3','G4')]*2+[('D3','A3','Fs4')]*2+[('D3','A3','Fs4'),('A2','E3','G4')]+[('D3','A3','Fs4')]*2
    s=t0
    for n,d in M:
        if s<t1:poe_(y,s,sala(kal(HZ[n],.5),.5),1,.12)
        s+=d*u
    for k,ac in enumerate(A):
        a=t0+k*3*u
        if a>=t1:break
        d=min(3*u+.8,t1+1.2-a)
        if d>1:poe_(y,a-.05,colchao([HZ[n] for n in ac],d),.13)
        for j,n in enumerate((ac[0],ac[1],ac[2])):
            if a+j*u<t1:poe_(y,a+j*u,sala(kal(HZ[n]*2,.35),.4),.30,-.25)
    return s
def musicas():
    n=n_(P.D)+4*SR;j=np.zeros((n,2),'float32');f=j.copy();tc=W(2,'rabanada')-.03
    batesino(j,.62,tc);k=np.ones(n);i=n_(tc+.02);k[i:i+n_(.05)]=np.linspace(1,0,n_(.05));k[i+n_(.05):]=0;k[:n_(1.1)]*=np.linspace(.0,1,n_(1.1))**1.5;j*=k[:,None]
    noitefeliz(f,W(4,'no')+.18,P.D-.2);k=np.ones(n);k[n_(P.D-.9):n_(P.D)]=np.linspace(1,.0,n_(P.D)-n_(P.D-.9))**1.2;k[n_(P.D):]=0;f*=k[:,None];return j,f
# ---------- lista: [segundo, som, dB em relação à voz, opções] ----------
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(t),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(t),s,v,k))
    m(0,'zunido',-12,d=.22);m(W(0,'Zé')-.05,'peso',-15)
    a=W(0,'botou');m(a-.04,'zunido',-10,d=.45);x(W(0,'fora')+.05,'terra',-11);m(W(0,'ceia')-.18,'zunido',-13,d=.22);x(W(0,'ceia')+.05,'porta',-4);m(W(0,'ceia')+.06,'tambor',-12,cr=.7)
    m(C['minhafilha']-.03,'pano',-16,d=.3)
    a=P.MSG;m(a[0]-.16,'zunido',-15,d=.2);x(a[0],'plin2',-9);x(a[1],'plin2',-9);x(a[2],'murcha',-9);m(a[2],'peso',-14)
    a=W(2,'escondeu')+.12;m(C['trancada']-.02,'zunido',-14,d=.2);x(C['trancada']+.08,'plim',-15,k=2);m(a-.20,'zunido',-14,d=.2);x(a-.01,'redoma',-7);b=W(2,'rabanada')-.03;x(b-.20,'cadeado',-4)
    x(C['arabanada']+.10,'grilos',-19,d=W(3,'foi')-C['arabanada']-.10);m(W(2,'rabanada')+.30,'crepita',-25,d=C['noalto']-W(2,'rabanada'));m(W(3,'maldade')+.30,'tambor',-13,cr=.5)
    m(C['quem']+.30,'soltaAr',-21,d=.5)
    a=C['noalto'];m(a+.05,'luz',-13,d=2.6);x(W(4,'congá')+.12,'sino',-15);m(a+.02,'crepita',-17,d=2.2)
    m(C['oxala']+.02,'luz',-19,d=1.6);x(W(6,'Oxalá')-.02,'sino',-20,f=880.0)
    c=C['visita'];[x(c+.10+.105*k,'folha',-12,k=k) for k in range(5)];m(c+.63,'peso',-17);x(W(7,'Natal')-.06,'risca',-13,d=.30)
    m(C['mora']+.04,'luz',-12,d=2.2);x(W(7,'mora')+.10,'sino',-14,f=587.3);m(C['mora'],'crepita',-18,d=1.5)
    a=W(9,'rabanada')-.05;x(a,'pop',-10);x(a+.05,'plin2',-12);m(P.PISZ+.02,'brilho',-9)
    m(W(10,'Já')-.06,'carimbo',-10);x(W(10,'Conta')+.02,'pop',-10)
    a=C['feliz'];m(a,'pano',-15,d=.3);[x(a+.10+.12*k,'plim',-21,k=(k*2)%6) for k in range(9)];m(E(10)+.18,'brilho',-10)
    return M,X
def voz(): # a fala com os silêncios a mais, com emendas suaves
    y=np.zeros(n_(P.D)+SR,'float32')
    for a,b,d in P.PED:
        s=VOZ[n_(max(0,a)):n_(b)].copy();r=n_(.012);s[:r]*=np.linspace(0,1,r);s[-r:]*=np.linspace(1,0,r);i=n_(max(0,a)+d);s=s[max(0,-i):];i=max(0,i);y[i:i+len(s)]+=s[:len(y)-i]
    return y[:n_(P.D)]
if __name__=='__main__':
    import time;t0=time.time();passo=lambda s:print(s,round(time.time()-t0,1),'s',flush=True)
    y=voz();rv=db(VOZ[np.abs(VOZ)>.01]);M,X=lista();e=Efeitos(o).monta(M,P.D,rv);passo('efeitos');n=len(e);z=np.zeros((n+4*SR,2),'float32')
    for k,(t,s,d,a) in enumerate(X):
        w=PR[s](**a);w=w*10**((d+rv-nivel(w))/20);p=0 if s in('grilos','porta','sino','cadeado','redoma') else .3*(-1)**k;poe_(z,t,w,1,p)
    passo('sons do gibi');j,f=musicas();passo('músicas');act=lambda q:db(q[np.abs(q).max(1)>1e-4]);j*=10**((-19+rv-act(j))/20);f*=10**((-20+rv-act(f))/20)
    ev=media(np.abs(y),.12);ev=np.clip(ev/(.35*10**(rv/20)),0,1);du=1-.30*media(ev,.25)[:n] # a música abaixa um pouco quando alguém fala
    mus=(j+f)[:n]*du[:,None];y=y[:n];x=y[:,None]+e+z[:n]+mus;x[-n_(.05):]*=np.linspace(1,0,n_(.05))[:,None];pk=np.abs(x).max();grava(o+'/som/tudo.wav',x*.9/pk);grava(o+'/som/sem-voz.wav',(e+z[:n]+mus)*.9/pk)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',o+'/som/tudo.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;m=json.loads(r[r.rindex('{'):r.rindex('}')+1]);g=-14-float(m['input_i'])
    for _ in range(4): # ganho e limitador até cravar -14
        subprocess.run(['ffmpeg','-y','-v','error','-i',o+'/som/tudo.wav','-af',f'aresample=192000,volume={g:.2f}dB,alimiter=limit=0.785:attack=4:release=70:level=disabled,aresample=48000',o+'/som/tudo-final.wav'],check=True)
        r=subprocess.run(['ffmpeg','-hide_banner','-i',o+'/som/tudo-final.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
        if abs(I+14)<.2:break
        g+=-14-I
    q=lambda s,a,b:round(float(db(s[n_(a):n_(b)])),1);print('duração',round(n/SR,2),'| volume',I,'LUFS, pico',pk,'| voz',q(y,0,P.D),'música',q(mus,.8,10),q(mus,16,38),'efeitos',q(e+z[:n],0,P.D))
    print('voz menos música, por trecho:',[(P.NOMES[k],round(q(y,a,b)-q(mus,a,b))) for k,(a,b) in enumerate(zip(P.CORT,P.CORT[1:]))])
