# cenários do aplicativo (1200x800) -> 1824x1920 para o vídeo em pé: guarda o miolo de 760 px e aumenta 2,4x. Ficam só na oficina (não vão para o git)
import sys,time,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';sys.path.insert(0,S+'trancarua')
from PIL import Image
A='/home/user/meuconga/www/jogos/fiodecontas/img/'
def f(n):
    from amplia import Ampliador
    cv2.setNumThreads(1);t=time.time();a=np.array(Image.open(A+n+'.webp').convert('RGB'));c=a.shape[1]//2;B=a[:,c-380:c+380]
    R=Ampliador(fios=1).rgb(B).astype('float32');R=cv2.resize(R,(1824,1920),interpolation=cv2.INTER_AREA);L=cv2.resize(B.astype('float32'),(1824,1920),interpolation=cv2.INTER_CUBIC)
    np.save(S+f'pipoca/desenhos/{n}.npy',(R*.75+L*.25).round().clip(0,255).astype('uint8'));print(n,round(time.time()-t),'s',flush=True)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as p:p.map(f,sys.argv[1:],chunksize=1)
    print('fim',flush=True)
