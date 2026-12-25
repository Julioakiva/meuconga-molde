# som: a gravação do ponto inteira, como ela é, com toques leves por baixo (sopro antes de ele aparecer, grave no clarão, bengala no chão)
import subprocess,math,numpy as np
from scipy.signal import butter,sosfilt
import tempo_tr as T
SR=48000;A=T.PA+'original.mp3';n=int(T.D*SR);rg=np.random.default_rng(4)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(T.T0),'-i',A,'-t',str(T.D+.2),'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,2)[:n].copy();x=np.concatenate([x,np.zeros((n-len(x),2),'float32')]) if len(x)<n else x
f=int(.012*SR);x[:f]*=np.linspace(0,1,f)[:,None]**.5;f=int(.10*SR);x[-f:]*=np.linspace(1,0,f)[:,None]
tt=lambda d:np.arange(int(d*SR))/SR;rms=lambda s:20*np.log10(np.sqrt((s**2).mean())+1e-9)
def fil(s,a=None,b=None):return sosfilt(butter(2,[a,b] if a and b else (a or b),'bandpass' if a and b else 'highpass' if a else 'lowpass',fs=SR,output='sos'),s)
def glis(f0,f1,d,q=.12):t=tt(d);return np.sin(2*math.pi*np.cumsum(f1+(f0-f1)*np.exp(-t/q))/SR)
def grave():t=tt(1.5);return glis(118,41,1.5,.07)*np.exp(-t/.42)*np.minimum(1,t/.002)+.25*fil(rg.standard_normal(len(t)),b=380)*np.exp(-t/.10)
def sopro(d=.75):t=tt(d);s=fil(rg.standard_normal(len(t)),300,3800);return s*(t/d)**3*np.minimum(1,(d-t)/.012)
def pau():t=tt(.5);return glis(235,150,.5,.02)*np.exp(-t/.045)+.55*glis(92,64,.5,.03)*np.exp(-t/.11)+.5*fil(rg.standard_normal(len(t)),700,3400)*np.exp(-t/.009)
y=x.copy();ref=rms(x)
def poe(t,s,db):
    s=s/np.abs(s).max()*10**((ref+db)/20);i=int(t*SR);m=min(len(s),n-i);y[i:i+m]+=s[:m,None].astype('float32')
C=T.INI['chegou'];poe(C-.75,sopro(),4.5);poe(C,grave(),12.5) # ele aparece
poe(26.69,pau(),9);poe(26.69,grave(),6);poe(33.95,pau(),11) # bengala no chão
for t in(.263,1.17,20.27,21.20):poe(t,pau(),5.5) # os passos da dança que aparecem de perto
import wave
def grava(nm,z):w=wave.open(nm,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(z,-1,1)*32767).astype('<i2').tobytes());w.close()
y/=max(1,np.abs(y).max()/.98);grava('som-bruto.wav',y);print('nível médio',round(ref,1),'pico',round(20*math.log10(np.abs(y).max()),1))
r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','som-bruto.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;import json;m=json.loads(r[r.rindex('{'):r.rindex('}')+1]);g=-14-float(m['input_i']);print('antes',m['input_i'],'LUFS, pico',m['input_tp'],'ganho',round(g,2))
subprocess.run(['ffmpeg','-y','-v','error','-i','som-bruto.wav','-af',f'volume={g+.25}dB,aresample=192000,alimiter=limit=0.86:attack=2:release=60:level=false,aresample=48000','-c:a','pcm_s16le','som-final.wav'],check=True)
r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','som-final.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;print(*[l.strip() for l in r[r.rindex('Summary'):].splitlines() if 'I:' in l or 'Peak:' in l or 'LRA:' in l])
