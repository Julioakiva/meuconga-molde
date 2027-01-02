# amplia 3x o desenho dele (moça com a tigela), só o pedaço que interessa; traço firme da ampliação + papel do original
import sys,time,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';sys.path.insert(0,S+'trancarua')
from amplia import Ampliador
n,x0,y0,x1,y1,E=sys.argv[1],*map(int,sys.argv[2:7]);t=time.time()
a=cv2.imread(f'/home/user/meuconga-molde/trabalho/elenco-quadrinho/jogo-pipoca/{n}.jpg')[y0:y1,x0:x1,::-1].copy();H,W=a.shape[:2];r=Ampliador(fios=3).rgb(a);print('bruto',r.shape,round(time.time()-t),'s',flush=True)
r=cv2.resize(r.astype('float32'),(W*E,H*E),interpolation=cv2.INTER_AREA);b=cv2.resize(a.astype('float32'),(W*E,H*E),interpolation=cv2.INTER_CUBIC);cv2.imwrite(S+f'pipoca/desenhos/{n}-{E}x.png',(r*.66+b*.34).clip(0,255).round().astype('uint8')[...,::-1]);print('ok',W*E,H*E,round(time.time()-t),'s',flush=True)
