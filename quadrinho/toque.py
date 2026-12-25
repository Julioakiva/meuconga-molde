# toque do atabaque na levada do ponto: batidas de tambor de mão gravadas (banco FluidR3, licença MIT; ver tira_tambores.py), afinadas para baixo
import os,wave,numpy as np
SR=48000;B=.5167;F0=.038 # uma batida do ponto e onde cai a primeira
def _wav(f):w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float32')/32768;return x,w.getframerate()
class Toque:
    def __init__(s,o):
        P=o+'/som/tambores/';s.b={k:[_wav(P+f'{n}-{c}-.wav') for c in 'LR'] for k,n in dict(tumba='Low-Tumba',conga='High-Conga',bongo='Low-Bongo',aro='Bongo-Rim').items()};s.r=np.random.default_rng(7)
    def som(s,k,tom,corta=None): # tom < 1 = mais grave; corta = abafa a batida em segundos
        q=[]
        for x,sr in s.b[k]:
            p=tom*sr/SR*(1+s.r.uniform(-.006,.006));n=int(len(x)/p)-1;y=np.interp(np.arange(n)*p,np.arange(len(x)),x)
            if corta:y=y*np.exp(-np.arange(n)/SR/corta)
            q.append(y)
        n=min(map(len,q));return np.stack([c[:n] for c in q],1)
    def golpe(s,tipo):
        def soma(*L):n=max(len(x) for x,_ in L);y=np.zeros((n,2));[y.__setitem__(slice(0,len(x)),y[:len(x)]+x*g) for x,g in L];return y
        if tipo=='TUM':t=np.arange(int(.34*SR))/SR;g=np.sin(2*np.pi*(74*t+26*(1-np.exp(-t/.03))*.03*2))*np.exp(-t/.085);return soma((s.som('tumba',.60),1.),(np.stack([g,g],1),.75),(s.som('conga',.9,.018),.30))
        if tipo=='DUM':return soma((s.som('tumba',.80),1.),(s.som('conga',1.,.012),.22))
        if tipo=='TA':return soma((s.som('conga',.86),.95),(s.som('bongo',.8,.02),.18))
        if tipo=='PA':return soma((s.som('conga',1.18,.045),.8),(s.som('bongo',.82,.035),.65),(s.som('aro',.9,.02),.38))
        return s.som('conga',.95,.03)*.8 # ti: toque leve
    def monta(s,L,dur): # L = [(segundo, tipo, força)]
        y=np.zeros((int((dur+1.2)*SR),2))
        for i,(t,k,v) in enumerate(L):
            g=s.golpe(k)*v*s.r.uniform(.94,1.05);a=max(0,int((t+s.r.uniform(-.003,.004)*(v<.9))*SR));pan=.10*(1 if i%2 else -1);m=min(len(g),len(y)-a)
            if m>0:y[a:a+m]+=g[:m]*np.array([1-pan,1+pan])
        n=int(.55*SR);q=np.random.default_rng(3).normal(size=(n,2))*np.exp(-np.arange(n)/SR*6.9/.55)[:,None];q[:int(.007*SR)]=0;q/=np.sqrt((q**2).sum(0));N=len(y)+n # eco do terreiro
        w=np.fft.irfft(np.fft.rfft(y,N,axis=0)*np.fft.rfft(q,N,axis=0),N,axis=0)[:len(y)];return (y+w*.34)[:int(dur*SR)]
RODA=[('TUM',1.,'ti',.60,'TUM',1.),('DUM',.88,'TA',.66,'DUM',.62),('DUM',.82,'TA',.76,'TUM',.98),('TUM',.95,'ti',.60,'DUM',.88),('TUM',1.,'TA',.68,'PA',.92),('TA',.90,'ti',.66,'TA',.80),('TA',.90,'ti',.66,'DUM',.86),('DUM',.95,'ti',.60,'TA',.76)] # cada batida: tempo, contratempo e a puxada (x . x x). Graves e abertos nos lugares medidos na gravação (mede_toque.py), começando na metade cheia do compasso
def lista(DO,T1,T2):
    """do começo do vídeo até o clarão: levada, rufo que aperta até T1 e virada até T2"""
    L=[];k=0;fim=DO+T1-3*B
    while F0+k*B<fim-.02:
        b,q=F0+k*B,RODA[k%8];v=1. if b<DO else .80
        for j,(d,tp,f) in enumerate(((0,q[0],q[1]),(B/2,q[2],q[3]),(3*B/4,q[4],q[5]))):
            if b+d<fim-.02:L.append((b+d,tp.upper() if tp!='ti' else tp,f*v))
        k+=1
    t=fim;i=0
    while t<DO+T1-.02:u=(t-fim)/(3*B);L.append((t,('TUM','TA','DUM','PA')[i%4] if u<.8 else ('TA','PA')[i%2],.42+.55*u));i+=1;t+=B/2 if u<.32 else B/4 if u<.80 else B/8
    a=DO+T1;L+=[(a,'TUM',1.25),(a,'PA',.9)]
    for d,tp,f in ((.5,'TA',.6),(.75,'DUM',.7),(1,'TUM',1.1),(1.25,'PA',.7),(1.5,'TA',.8),(1.75,'PA',.95)):
        if a+d*B<DO+T2-.03:L.append((a+d*B,tp,f))
    return L+[(DO+T2,'TUM',1.35),(DO+T2+.012,'PA',1.),(DO+T2+.02,'DUM',.9)]
if __name__=='__main__':
    import sys
    o=sys.argv[1];y=Toque(o).monta(lista(3.10,3.10,4.14),8.2);w=wave.open(o+'/som/toque.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y*.9/np.abs(y).max(),-1,1)*32767).astype('<i2').tobytes());w.close();print(len(y)/SR,'s; pico',round(float(np.abs(y).max()),2))
