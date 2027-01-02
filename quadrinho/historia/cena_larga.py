# cenário do aplicativo inteiro (1200x800 -> 2880x1920), para a câmera passear na festa: python3 cena_larga.py <nomes>
import sys,time,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';sys.path.insert(0,S+'trancarua')
from PIL import Image
A='/home/user/meuconga/www/jogos/fiodecontas/img/'
def f(par):
    n,k=par
    from amplia import Ampliador
    cv2.setNumThreads(1);t=time.time();B=np.array(Image.open(A+n+'.webp').convert('RGB'));x0=max(0,k*400-16);x1=min(1200,(k+1)*400+16);P=B[:,x0:x1];R=Ampliador(fios=1).rgb(P).astype('float32');w=int(round((x1-x0)*2.4));R=cv2.resize(R,(w,1920),interpolation=cv2.INTER_AREA);L=cv2.resize(P.astype('float32'),(w,1920),interpolation=cv2.INTER_CUBIC);np.save(S+f'historia/desenhos/{n}-p{k}.npy',(R*.75+L*.25).round().clip(0,255).astype('uint8'));print(n,k,x0,x1,w,round(time.time()-t),'s',flush=True);return n,k,x0,x1
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as p:R=p.map(f,[(n,k) for n in sys.argv[1:] for k in range(3)],chunksize=1)
    for n in sys.argv[1:]:
        C=np.zeros((1920,2880,3),'float32');W=np.zeros((1,2880,1),'float32')
        for m,k,x0,x1 in R:
            if m!=n:continue
            a=np.load(S+f'historia/desenhos/{n}-p{k}.npy').astype('float32');w=np.ones(a.shape[1],'float32');r=76
            if k>0:w[:r]=np.linspace(0,1,r)
            if k<2:w[-r:]=np.linspace(1,0,r)
            i=int(round(x0*2.4));i=min(i,2880-a.shape[1]);C[:,i:i+a.shape[1]]+=a*w[None,:,None];W[:,i:i+a.shape[1]]+=w[None,:,None]
        np.save(S+f'historia/desenhos/{n}-larga.npy',(C/np.maximum(W,1e-3)).round().clip(0,255).astype('uint8'))
    print('fim',flush=True)
