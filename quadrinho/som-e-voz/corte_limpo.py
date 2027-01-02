# cortes sempre no silêncio (nunca no meio da palavra): PED=corte_limpo.pedacos(FALAS,PEDA,FIXO,K,INI,AUD)
import wave,json,numpy as np
def pedacos(FALAS,PEDA,FIXO,K,INI,AUD,log=None):
    w=wave.open(AUD+'conversa.wav');s=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,w.getnchannels())[:,0].astype('float32')/32768;h=s//200;r=np.array([np.sqrt((x[max(0,i*h-h):i*h+h]**2).mean()) for i in range(len(x)//h)]);r=20*np.log10(r/np.percentile(r,97)+1e-6);FAL=json.load(open(AUD+'tempos.json'))
    def vale(A,B): # A e B = [palavra, começo, fim]
        e,c=A[2],B[1];i=max(0,int(max(e-.16,(A[1]+e)/2)*200));j=min(len(r),int(min(c+.22,(c+B[2])/2+.03)*200));m=np.flatnonzero(r[i:j]<-44)
        if len(m):
            g=np.split(m,np.flatnonzero(np.diff(m)>1)+1);g=max(g,key=lambda v:len(v)-.10*abs((v[0]+v[-1])/2+i-(e+c)/2*200));k=i+int((g[0]+g[-1])//2);return k/200,float(r[k])
        i,j=int((e-.12)*200),max(int((e-.12)*200)+1,int((c+.10)*200));k=i+int(np.argmin(r[i:j]));return k/200,float(r[k])
    PED=[];fim=0
    for n,(f,a,b,g) in enumerate(PEDA):
        F=FALAS[f];p,q=F[a][1],F[b][2]
        if a==0:x0=max(FAL[f]['ini'],p-.12);v0=-99
        else:x0,v0=vale(F[a-1],F[a])
        if b==len(F)-1:x1=FAL[f]['fim'];q=max(q,x1-.04);v1=-99
        else:x1,v1=vale(F[b],F[b+1]);q=x1
        p=max(p,x0);t=INI if n==0 else fim+FIXO.get((f,a),g*K);PED.append((x0,x1,t-p));fim=t+q-p
        if log is not None:log.append((f,a,b,F[a][0],F[b][0],round(v0),round(v1)))
    return PED
