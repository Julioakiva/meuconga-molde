# traz as falas agitadas do Ogã para o tom calmo que ele aprovou (meio até ~178 Hz), sem mudar o tempo: python3 acalma.py <pasta> [alvo] [máximo de semitons]
import sys,json,wave,numpy as np,parselmouth
from parselmouth.praat import call
A=sys.argv[1].rstrip('/')+'/';AL=float(sys.argv[2]) if len(sys.argv)>2 else 178;MX=float(sys.argv[3]) if len(sys.argv)>3 else 3.
w=wave.open(A+'conversa.wav');s=w.getframerate();y=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,w.getnchannels())[:,0].astype('float64')/32768;T=json.load(open(A+'tempos.json'));L=[]
def meio(x):
    p=parselmouth.Sound(x,s).to_pitch(.01,60,600).selected_array['frequency'];p=p[p>0];return float(np.median(p)) if len(p) else 0
for t in T:
    if t['quem']!='Oga':continue
    i,j=int(t['ini']*s),int(t['fim']*s);x=y[i:j].copy();m=meio(x)
    if m<=AL*1.04:continue
    st=max(-MX,12*np.log2(AL/m));z=call(parselmouth.Sound(x,s),'Change gender',70,500,.97,m*2**(st/12),.85,1.).values[0];z=np.pad(z,(0,max(0,len(x)-len(z))))[:len(x)]
    r=lambda v:np.sqrt((v[np.abs(v)>.01]**2).mean()+1e-9);z*=r(x)/r(z);h=int(.006*s);z[:h]*=np.linspace(0,1,h);z[-h:]*=np.linspace(1,0,h);y[i:j]=z;L.append((t['texto'][:18],round(m),round(meio(z))))
p=np.abs(y).max();y*=min(1,.97/p);w=wave.open(A+'conversa.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(s);w.writeframes((y*32767).round().astype('<i2').tobytes());w.close();print('Ogã mais calmo (Hz antes → depois):',L)
