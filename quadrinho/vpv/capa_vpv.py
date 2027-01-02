# capa de "Você é um Preto-Velho": ele de frente, com a luz atrás, olhando para quem vai assistir (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from vpv import *
tl=np.zeros((ALT,LARG,3),'float32');t=.6
ter(tl,.86,756,1200,(.66,.60,.58),1,t);clareia(tl,540,980,700,(255,206,120),.34);feixes_(tl,t,540,980,16,.34,(255,220,150))
x=velho('calmo',0,1.10,(540,1000),t,0,0,luz=(1.06,1.0,.93));halo(tl,x,(255,226,150),.95,64);poe(tl,x);poeira(tl,t,5,40,(60,420,1020,1700),(0,-60),(3,9),ORO,.9)
g=lambda s,t_,c_,f,l:grito(s,t_,c_,f,l).astype('float32')
cola(tl,g('VOCÊ É UM',250,(255,250,240),(96,30,12),1050),540,466,.90,-2.2);cola(tl,placa('PRETO-VELHO',168,(255,208,56)),540,1436,.96,-1.8)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1528));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
