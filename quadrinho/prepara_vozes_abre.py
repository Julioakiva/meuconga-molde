# vozes da abertura: junta o gemido do médium (grave, subindo, e o "aaah" na hora da cabeça para trás) e o chamado do Seu Zé
import sys,os,json,re,subprocess,wave,numpy as np
o=sys.argv[1];A_=os.path.dirname(os.path.abspath(__file__));M_=os.environ.get('MOLDE',os.path.dirname(A_));SR=48000
ARQ=M_+'/audios/consulta-1/gemido-chamado-original.mp3';import som_abre as SA;T=SA.tempos()
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',ARQ,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True,check=True).stdout,'<i2').astype('float64')/32768
def corta(a,z,e=.012,s=.03):q=x[int(a*SR):int(z*SR)].copy();n,m=int(e*SR),int(s*SR);q[:n]*=np.linspace(0,1,n);q[-m:]*=np.linspace(1,0,m);return q
def lento(q,r):n=int(len(q)/r);return np.interp(np.arange(n)*r,np.arange(len(q)),q) # mais grave e mais comprido, como disco em rotação menor
def sala(q,rt=.34,nivel=.10,seed=2): # eco curto de sala
    n=int(rt*SR);r=np.random.default_rng(seed).normal(size=n)*np.exp(-np.arange(n)/SR*6.9/rt);r[:int(.006*SR)]=0;r=np.convolve(r,np.ones(9)/9,'same');r/=np.sqrt((r**2).sum());N=len(q)+n;y=np.fft.irfft(np.fft.rfft(q,N)*np.fft.rfft(r,N),N)*nivel*3;y[:len(q)]+=q;return y
def grava(n,y):
    y=y*.8/np.abs(y).max();w=wave.open(n,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
# onde o "aaah" abre: salto de energia entre 700 e 2500 Hz
W=1024;f=np.fft.rfftfreq(W,1/SR);E=[(i/SR,np.log(1e-6+(np.abs(np.fft.rfft(x[i:i+W]*np.hanning(W)))[(f>700)&(f<2500)]**2).sum())) for i in range(int(9.8*SR),int(10.5*SR),240)]
D=[(E[k+4][1]-E[k][1],E[k+2][0]+W/2/SR) for k in range(len(E)-4)];AB=max(D)[1];R=.90;hum=corta(8.80,11.22,.05,.12);g=lento(hum,R);t_ab=(AB-8.80)/R
INI=1.28;G0=lento(corta(.02,.92,.04,.14),.96);y=np.zeros(int((T['K2']-INI+1.3)*SR));y[:len(G0)]+=G0*.95 # primeiro, o gemido grave, de boca fechada
a=int((T['K2']+.01-t_ab-INI)*SR);m=min(len(g),len(y)-a);y[a:a+m]+=g[:m];k=int((T['T3']-INI)*SR);y[k:k+int(.22*SR)]*=np.linspace(1,0,int(.22*SR));y[k+int(.22*SR):]=0;grava(o+'/som/gemido.wav',sala(y))
# chamado: aperta a pausa do meio
C=((6.56,7.52),(7.66,8.60));p=[corta(*c) for c in C];grava(o+'/som/chamado.wav',sala(np.concatenate(p),.25,.05,3))
import sherpa_onnx
def ouve(q):
    D=os.path.expanduser('~/.cache/meuconga/')+'sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/';r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',joiner=D+'joiner.int8.onnx',tokens=D+'tokens.txt',model_type='nemo_transducer',num_threads=4);s=r.create_stream();s.accept_waveform(16000,np.interp(np.arange(0,len(q),3),np.arange(len(q)),q).astype('float32'));r.decode_stream(s);return list(zip(s.result.tokens,s.result.timestamps))
print('o "aaah" abre em',round(AB,3),'| gemido começa em',INI,'e a segunda parte em',round(INI+a/SR,2),'| chamado',round(sum(len(q) for q in p)/SR,2),'s');print(ouve(np.concatenate(p)))
c=np.concatenate(p);print('energia do chamado a cada 0,05 s',[round(20*np.log10(np.sqrt((c[int(k*.05*SR):int((k+1)*.05*SR)]**2).mean())+1e-6)) for k in range(int(len(c)/SR/.05))])
