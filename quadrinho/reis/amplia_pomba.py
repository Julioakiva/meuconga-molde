# a pomba da carta do aplicativo, ampliada 4 vezes
import sys,time,numpy as np,cv2
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/trancarua')
from amplia import Ampliador
t=time.time();a=cv2.imread('/home/user/meuconga/www/cartas/pomba.webp')[70:430,20:390,::-1];b=Ampliador(fios=4).rgb(a);np.save('/tmp/claude-0/s/549310663634/scratchpad/reis/desenhos/g-pomba.npy',b);print(b.shape,b.dtype,round(time.time()-t),'s')
