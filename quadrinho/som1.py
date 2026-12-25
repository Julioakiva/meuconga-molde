# junta as vozes (com as duas pausas) e os efeitos da cena 1
import sys,json,subprocess,wave,numpy as np
o=sys.argv[1];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
import cena1 as c
SR=c.SR;D=c.D;tz=c.W(0,'Zé');tb=c.W(0,'brabos')
# [segundo, som, quanto abaixo da voz (dB), opções]
Q=[[.0,'zunido',-19,{'d':.25}],[tz-.01,'crava',-19],[c.K1,'pano',-22,{'d':.25}],[c.K2,'zunido',-19,{'d':.22}],[tb-.01,'trovao',-17,{'d':1.0}],[c.K3+.24,'piscada',-19],[c.tA,'arrasto',-18,{'d':.22}],[c.tA+.14,'peso',-15],[c.K6+.02,'puxaAr',-13,{'d':.55}],[c.K7,'soltaAr',-25,{'d':.4}],[c.PIS+.05,'brilho',-19]]
db=lambda s:20*np.log10(np.sqrt((s**2).mean())+1e-6)
def gera(nome,L):
    json.dump(L,open(o+f'/som/{nome}.json','w'));return subprocess.Popen(['node',o+'/som/efeitos.cjs',o+'/som/efeitos.html',o+f'/som/{nome}.json',o+f'/som/{nome}.wav'],stdout=subprocess.DEVNULL)
def le(nome):w=wave.open(o+f'/som/{nome}.wav');return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float32').reshape(-1,2)/32768
vz=c.VOZ;rv=db(vz[np.abs(vz)>.01]);G=[Q[i::3] for i in range(3)];P=[gera(f'mede{i}',[[.3+2.4*k,q[1],.5]+q[3:] for k,q in enumerate(g)]) for i,g in enumerate(G)];[p.wait() for p in P]
for i,g in enumerate(G): # mede cada som sozinho e acerta o volume contra a voz
    x=le(f'mede{i}')
    for k,q in enumerate(g):
        a=int((.3+2.4*k)*SR);r=max(db(x[a+int(h*SR):a+int((h+.12)*SR)]) for h in np.arange(0,1.0,.04));q[2]=.5*10**((q[2]+rv-r)/20)
E=[[round(float(q[0]),3),q[1],round(float(q[2]),3)]+q[3:] for q in Q]+[[.05,'crepita',.55,{'d':D-.4}]];print('voz',round(float(rv),1),'dB; volumes',[(e[1],e[2]) for e in E]);gera('cena1-efeitos',E).wait()
v=np.zeros(int(D*SR)+SR,'float32')
for a,b in ((0,c.C1),(c.C1,c.C2),(c.C2,8.78)):
    q=c.VOZ[int(a*SR):int(b*SR)].copy();n=int(.008*SR);q[:n]*=np.linspace(0,1,n);q[-n:]*=np.linspace(1,0,n);i=int(c.v(a+1e-6)*SR);v[i:i+len(q)]+=q
v=v[:int(D*SR)];w=wave.open(o+'/som/cena1-efeitos.wav');e=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float32').reshape(-1,2)/32768;e=np.vstack([e,np.zeros((max(0,len(v)-len(e)),2),'float32')])[:len(v)]
f=int(.25*SR);e[-f:]*=np.linspace(1,0,f)[:,None];x=v[:,None]+e
def grava(n,x):
    w=wave.open(n,'wb');w.setnchannels(x.shape[1]);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
grava(o+'/som/cena1-bruto.wav',x);print('efeitos contra a voz:',[(q[1],round(float(max(db(e[int((q[0]+h)*SR):int((q[0]+h+.12)*SR)]) for h in np.arange(0,.6,.04))-rv),1)) for q in Q])
subprocess.run(['ffmpeg','-y','-v','error','-i',o+'/som/cena1-bruto.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',o+'/som/cena1.wav'],check=True)
