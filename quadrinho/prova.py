# folha de prova: python3 prova.py saida.jpg colunas largura t1 t2 t3...
import sys,time
from multiprocessing import Pool
sai,col,lar=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);T=[float(x) for x in sys.argv[4:]]
import tranca as P,cv2,numpy as np
from PIL import Image,ImageDraw
def q(t):return cv2.resize(P.quadro(min(P.N-1,round(t*30))),(lar,lar*16//9),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    t0=time.time();h=lar*16//9
    with Pool(4) as p:F=p.map(q,T,chunksize=1)
    S=Image.new('RGB',(col*(lar+6),((len(F)-1)//col+1)*(h+6)));d=ImageDraw.Draw(S)
    for k,f in enumerate(F):x,y=k%col*(lar+6),k//col*(h+6);S.paste(Image.fromarray(f),(x,y));d.text((x+4,y+4),f'{T[k]:.2f}',fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
    S.save(sai,quality=90);print(len(F),'quadros',round(time.time()-t0,1),'s')
