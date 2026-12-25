# efeitos do molde, tocados sozinhos: mede cada som uma vez, acerta o volume contra a voz e monta em pedaços ao mesmo tempo
import json,os,re,subprocess,wave,numpy as np
SR=48000
db=lambda s:20*np.log10(np.sqrt((s**2).mean())+1e-6)
class Efeitos:
    def __init__(s,o):s.o=o;s.t=o+'/som/trab';os.makedirs(s.t,exist_ok=True);s.html=open(o+'/som/efeitos.html').read();s.arq=o+'/som/medidas.json';s.med=json.load(open(s.arq)) if os.path.exists(s.arq) else {}
    def gera(s,nome,L,dur):
        h=re.sub(r'("dur": )[\d.]+',lambda m:m[1]+f'{dur+.2:.2f}',s.html,count=1);p=f'{s.t}/{nome}';open(p+'.html','w').write(h);json.dump(L,open(p+'.json','w'));return subprocess.Popen(['node',s.o+'/som/efeitos.cjs',p+'.html',p+'.json',p+'.wav'],stdout=subprocess.DEVNULL)
    def le(s,nome):w=wave.open(f'{s.t}/{nome}.wav');r=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float32').reshape(-1,w.getnchannels())/32768;assert r==SR,r;return x if x.shape[1]==2 else np.repeat(x,2,1)
    ch=staticmethod(lambda q:json.dumps([q[1],q[3] if len(q)>3 else {}],sort_keys=True))
    def mede(s,Q):
        F=[];[F.append(q) for q in Q if s.ch(q) not in s.med and s.ch(q) not in [s.ch(z) for z in F]]
        if not F:return
        G=[g for g in (F[i::4] for i in range(4)) if g];P=[s.gera(f'mede{i}',[[.3+2.6*k,q[1],.5]+list(q[3:]) for k,q in enumerate(g)],.3+2.6*len(g)+.5) for i,g in enumerate(G)];[p.wait() for p in P]
        for i,g in enumerate(G):
            x=s.le(f'mede{i}')
            for k,q in enumerate(g):a=int((.3+2.6*k)*SR);s.med[s.ch(q)]=float(max(db(x[max(0,a+int(h*SR)):a+int((h+.12)*SR)]) for h in np.arange(0,1.6,.04)))
        json.dump(s.med,open(s.arq,'w'))
    def monta(s,Q,D,rv,peda=12.):
        """Q = [segundo, som, dB em relação à voz, opções]; devolve a faixa estéreo"""
        s.mede(Q);E=[[q[0],q[1],.5*10**((q[2]+rv-s.med[s.ch(q)])/20)]+list(q[3:]) for q in Q];n=int(np.ceil(D/peda));out=np.zeros((int((D+6)*SR),2),'float32');J=[]
        for k in range(n):
            a=k*peda;L=[[round(float(e[0]-a+.02),3),e[1],float(e[2])]+e[3:] for e in E if a<=e[0]<a+peda]
            if L:J.append((k,a,L))
        for i in range(0,len(J),4):
            P=[s.gera(f'peda{k}',L,peda+4) for k,a,L in J[i:i+4]];[p.wait() for p in P]
            for k,a,L in J[i:i+4]:x=s.le(f'peda{k}');i0=int((a-.02)*SR);x=x[max(0,-i0):];i0=max(0,i0);m=min(len(x),len(out)-i0);out[i0:i0+m]+=x[:m]
        return out[:int(D*SR)]
def grava(n,x):
    w=wave.open(n,'wb');w.setnchannels(x.shape[1]);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
