# amplia os desenhos dele do Dia de Reis: python3 amplia_reis.py <fios> <nome> ...   (sala 2x; reis 2x; turibulo 2x; rapaz0 e rapaz1 3x)
import sys,time,os,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';sys.path.insert(0,S+'trancarua');from amplia import Ampliador
D='/home/user/meuconga-molde/trabalho/elenco-quadrinho/dia-de-reis/';O=S+'reis/desenhos/';A=Ampliador(fios=int(sys.argv[1]))
CORTE=dict(sala=('sala-2',0,0,1125,2000,2),reis=('reis-magos',0,860,1125,2000,2),turibulo=('turibulo',240,0,890,1820,2),rapaz0=('rapaz-caixa',110,70,890,1125,3),rapaz1=('rapaz-caixa',1096,70,1876,1125,3))
for n in sys.argv[2:]:
    t=time.time();f,x0,y0,x1,y1,E=CORTE[n];a=cv2.imread(D+f+'.jpg')[y0:y1,x0:x1,::-1].copy();H,W=a.shape[:2];r=A.rgb(a).astype('float32');r=cv2.resize(r,(W*E,H*E),interpolation=cv2.INTER_AREA);o=cv2.resize(a.astype('float32'),(W*E,H*E),interpolation=cv2.INTER_CUBIC)
    x=(.70*r+.30*o).round().clip(0,255).astype('uint8');s=O+f'g-{n}.npy';np.save(s+'.tmp.npy',x);os.replace(s+'.tmp.npy',s);print(n,x.shape,round(time.time()-t),'s',flush=True)
print('fim',flush=True)
