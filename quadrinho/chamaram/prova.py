# quadros soltos para conferir: prova.py <pasta> saida.jpg t1,t2,... escala colunas
import sys;o,sa,ts,es,co=sys.argv[1:6];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
import chamaram as P,numpy as np,cv2
from multiprocessing import Pool
def q(t):return cv2.resize(P.quadro(int(round(float(t)*30)))[...,::-1],None,fx=float(es),fy=float(es),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    with Pool(4) as p:Q=p.map(q,ts.split(','))
    n=int(co);Q+= [Q[0]*0]*((-len(Q))%n);cv2.imwrite(sa,np.vstack([np.hstack(Q[i:i+n]) for i in range(0,len(Q),n)]),[1,90]);print('ok',len(Q))
