# tom de cada fala, por pessoa: python3 mede_vozes.py <nome>…
import sys,json,wave,numpy as np,parselmouth
from parselmouth.praat import call
A='/home/user/meuconga-molde/audios/'
def le(f):
    w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,w.getnchannels())[:,0]/32768.;return w.getframerate(),x
for n in sys.argv[1:]:
    s,x=le(A+n+'/conversa.wav');T=json.load(open(A+n+'/tempos.json'));print('==',n)
    for k,t in enumerate(T):
        y=x[int(t['ini']*s):int(t['fim']*s)];p=parselmouth.Sound(y,s).to_pitch(0.01,60,600).selected_array['frequency'];p=p[p>0]
        q=np.percentile(p,[10,50,90]).round() if len(p) else [0,0,0];print(k,t['quem'],f"{t['fim']-t['ini']:.2f}s",'Hz',*[int(v) for v in q],'|',t['texto'][:46])
