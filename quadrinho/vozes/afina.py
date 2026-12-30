# muda o tom de UMA pessoa dentro da conversa, sem mudar o tempo: python3 afina.py <pasta com conversa.wav e tempos.json> <quem> <semitons, ou =430 para levar cada fala a 430 Hz> <tamanho da garganta: 1 igual, 1.18 criança, .93 grave>
import sys,json,wave,os,shutil,numpy as np,parselmouth
from parselmouth.praat import call
A=sys.argv[1].rstrip('/')+'/';Q=sys.argv[2];AL=float(sys.argv[3][1:]) if sys.argv[3][0]=='=' else 0;st0=0 if AL else float(sys.argv[3]);fo=float(sys.argv[4])
if not os.path.exists(A+'conversa-original.wav'):shutil.copy(A+'conversa.wav',A+'conversa-original.wav')
le=lambda f:(lambda w:(w.getframerate(),np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,w.getnchannels())[:,0].astype('float64')/32768))(wave.open(f))
s,o=le(A+'conversa-original.wav');_,y=le(A+'conversa.wav');y=y.copy();T=json.load(open(A+'tempos.json'));L=[]
meio=lambda x,lo,hi:call(call(parselmouth.Sound(x,s),'To Pitch',0,lo,hi),'Get quantile',0,0,.5,'Hertz')
for t in T:
    if t['quem']!=Q:continue
    i,j=int(t['ini']*s),int(t['fim']*s);x=o[i:j].copy();m0=meio(x,60,600);lo,hi=max(50,m0/2.2),min(700,m0*2.6);m=meio(x,lo,hi);st=min(4,max(-1.5,12*np.log2(AL/m))) if AL else st0;z=call(parselmouth.Sound(x,s),'Change gender',lo,hi,fo,m*2**(st/12),1.,1.).values[0]
    z=np.pad(z,(0,max(0,len(x)-len(z))))[:len(x)];r=lambda v:np.sqrt((v[np.abs(v)>.01]**2).mean()+1e-9);z*=r(x)/r(z);h=int(.006*s);z[:h]*=np.linspace(0,1,h);z[-h:]*=np.linspace(1,0,h);y[i:j]=z;L.append((round(m),round(meio(z,max(50,lo*2**(st/12)),min(900,hi*2**(st/12))))))
p=np.abs(y).max();y=y*min(1,.97/p);w=wave.open(A+'conversa.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(s);w.writeframes((y*32767).round().astype('<i2').tobytes());w.close();print(Q,'tom antes → depois (Hz):',L)
