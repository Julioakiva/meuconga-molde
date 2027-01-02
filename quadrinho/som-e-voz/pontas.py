# nível de 5 em 5 ms no começo e no fim de cada fala da conversa: o começo e o fim têm de sair do silêncio
import json,wave,sys,numpy as np
A=sys.argv[1].rstrip('/')+'/';w=wave.open(A+'conversa.wav');s=w.getframerate();y=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float64')/32768;db=lambda t:20*np.log10(np.sqrt((y[max(0,int(t*s)):int((t+.005)*s)]**2).mean())+1e-5)
for k,t in enumerate(json.load(open(A+'tempos.json'))):
    a=[db(t['ini']+.005*i) for i in range(12)];b=[db(t['fim']-.06+.005*i) for i in range(12)];r='' if a[0]<-45 and b[-1]<-45 else '  <<< VER';print(k,t['quem'],f"{t['ini']:.2f}-{t['fim']:.2f}",'começo',' '.join(f'{v:.0f}' for v in a),'| fim',' '.join(f'{v:.0f}' for v in b),r)
