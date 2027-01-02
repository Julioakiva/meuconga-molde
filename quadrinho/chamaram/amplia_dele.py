# amplia os desenhos dele do "Chamaram meu nome!": python3 amplia_dele.py <fios> <nome> ...
#   corredor-2 e nigeria-2: 1125x2000 -> 2250x4000 (c-corredor.npy, c-nigeria.npy)
#   moca0 e moca1: a moça da esquerda (boca fechada) e da direita (boca aberta), 3x
import sys,time,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';sys.path.insert(0,S+'trancarua');from amplia import Ampliador
D='/home/user/meuconga-molde/trabalho/elenco-quadrinho/chamaram-nome/';O=S+'chamaram/desenhos/';A=Ampliador(fios=int(sys.argv[1]))
CORTE=dict(moca0=(130,90,850,1125),moca1=(1118,90,1838,1125)) # x0,y0,x1,y1 no desenho dele
for n in sys.argv[2:]:
    t=time.time()
    if n in CORTE:
        x0,y0,x1,y1=CORTE[n];a=cv2.imread(D+'moca-escuta.jpg')[y0:y1,x0:x1,::-1].copy();E=3;s=O+f'{n}-3x.npy'
    else:a=cv2.imread(D+n+'.jpg')[...,::-1].copy();E=2;s=O+f'c-{n.split("-")[0]}.npy'
    H,W=a.shape[:2];r=A.rgb(a).astype('float32');r=cv2.resize(r,(W*E,H*E),interpolation=cv2.INTER_AREA);o=cv2.resize(a.astype('float32'),(W*E,H*E),interpolation=cv2.INTER_CUBIC)
    x=(.70*r+.30*o).round().clip(0,255).astype('uint8');np.save(s+'.tmp.npy',x);import os;os.replace(s+'.tmp.npy',s);print(n,x.shape,round(time.time()-t),'s',flush=True)
print('fim',flush=True)
