# guia preta no resto dos desenhos e ampliação 4x dos pedaços que aparecem de perto
import sys,time,numpy as np
from PIL import Image
o=sys.argv[1];Q=sys.argv[2];parte=sys.argv[3];sys.path.insert(0,Q)
from amplia import Ampliador
if parte=='a':
    from guia import troca
    for n in('exu-perto','exu-ri'):troca(f'{o}/{n}.png',f'{o}/{n}.png',[(534,1092),(560,1092),(560,1120),(534,1120)],1.4,17)
L={'a':[('exu-perto',(0,60,756,1344)),('exu-pe',(60,50,700,770))],'b':[('exu-ri',(0,60,756,1344)),('exu-capa',(10,55,746,770))],'c':[('orig/corrente-canta',(424,104,1496,980))],'d':[('orig/corrente-abre',(297,73,1048,686))]}[parte]
if parte=='b':
    import os
    while not os.path.exists(o+'/amp/exu-perto_0_60.png'):time.sleep(.5) # espera a guia do parte a
A=Ampliador('realesr-animevideov3-x4',2)
for n,(x0,y0,x1,y1) in L:
    t=time.time();a=np.array(Image.open(f'{o}/{n}.png').convert('RGBA'))[y0:y1,x0:x1];Image.fromarray(A.rgba(a)).save(f"{o}/amp/{n.split('/')[-1]}_{x0}_{y0}.png",compress_level=2);print(n,a.shape,round(time.time()-t,1),'s',flush=True)
