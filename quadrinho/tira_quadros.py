# tira de quadros seguidos: python3 tira_quadros.py saida.jpg colunas largura inicio fim passo [x0 y0 x1 y1]
import sys
from multiprocessing import Pool
import tranca as P,cv2,numpy as np
from PIL import Image,ImageDraw
sai=sys.argv[1];col,lar=map(int,sys.argv[2:4]);a,b=map(float,sys.argv[4:6]);ps=int(sys.argv[6]);C=list(map(int,sys.argv[7:11])) or [0,0,1080,1920];I=list(range(round(a*30),round(b*30)+1,ps));h=lar*(C[3]-C[1])//(C[2]-C[0])
def q(i):f=P.quadro(min(P.N-1,i))[C[1]:C[3],C[0]:C[2]];return cv2.resize(f,(lar,h),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    with Pool(2) as p:F=p.map(q,I,chunksize=1)
    S=Image.new('RGB',(col*(lar+4),((len(F)-1)//col+1)*(h+4)));d=ImageDraw.Draw(S)
    for k,f in enumerate(F):x,y=k%col*(lar+4),k//col*(h+4);S.paste(Image.fromarray(f),(x,y));d.text((x+4,y+4),f'{I[k]/30:.2f}',fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
    S.save(sai,quality=88);print(len(F),'quadros')
