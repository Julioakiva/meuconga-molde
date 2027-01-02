# capa de "É a guia ou é o guia?": a tia com a guia na mão e o guia de luz logo atrás (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from guia import *
tl=np.zeros((ALT,LARG,3),'float32');t=.6
chao(tl,'azul',t,3,1.08,540,1000,.98);clareia(tl,540,980,760,(230,244,255),.34)
x=tia(None,1,1.02,540,1075,t,0,0,luz=(1.04,1.0,.97),volta=True);halo(tl,x,(255,250,226),.95,54);poe(tl,x)
g=lambda s,t_,c_,f,l:grito(s,t_,c_,f,l).astype('float32')
cola(tl,g('A GUIA',246,(255,214,66),(150,20,24),1050),385,452,.86,-3);cola(tl,g('OU O GUIA?',246,(255,250,240),(20,50,110),1050),580,640,.86,-1.5)
cola(tl,placa('4 PALAVRAS QUE\nMUITA GENTE TROCA',104,(206,46,42),(255,246,226)),540,1420,.92,-1.6)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1540));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
