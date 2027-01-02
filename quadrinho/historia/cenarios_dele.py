# amplia os cenários que ele desenhou (1125x2000 -> 2250x4000): python3 cenarios_dele.py <fios> <nomes>
import sys,time,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';sys.path.insert(0,S+'trancarua');from amplia import Ampliador
D='/home/user/meuconga-molde/trabalho/elenco-quadrinho/historia-pipoca/';A=Ampliador(fios=int(sys.argv[1]))
for n in sys.argv[2:]:
    t=time.time();a=cv2.imread(D+n+'.jpg')[...,::-1].copy();r=A.rgb(a);r=cv2.resize(r,(2250,4000),interpolation=cv2.INTER_AREA);o=cv2.resize(a,(2250,4000),interpolation=cv2.INTER_CUBIC).astype('float32');x=(.72*r+.28*o).round().clip(0,255).astype('uint8');np.save(S+f'historia/desenhos/c-{n}.npy',x);print(n,x.shape,round(time.time()-t),'s',flush=True)
print('fim',flush=True)
