# amplia 4x os desenhos inteiros (corpo todo) que entram neste vídeo
import sys,time,numpy as np
from PIL import Image
from amplia import Ampliador
A=Ampliador('realesr-animevideov3-x4',2)
for n in sys.argv[1:]:
    t=time.time();a=np.array(Image.open(n+'.png').convert('RGBA'));Image.fromarray(A.rgba(a)).save(f"amp/{n.replace('-original','')}_0_0.png",compress_level=2);print(n,round(time.time()-t,1),'s',flush=True)
