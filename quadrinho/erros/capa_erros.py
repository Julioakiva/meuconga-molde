# capa de "5 erros na virada": a moça sem graça, o celular com o oi pro ex e o número 5 (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from erros import *
tl=np.zeros((ALT,LARG,3),'float32');chao(tl,'azul',0,6,1.1,640,980);clareia(tl,640,980,620,(255,236,180),.24)
mo(tl,'arranca',1.12,(780,960),0,0,b=0);fone(tl,'ex',282,1010,.80,-7);cola(tl,X['e5'],150,1190,.70,-8)
g=lambda s,t_,c,f,l:grito(s,t_,c,f,l).astype('float32')
cola(tl,g('5 ERROS NA VIRADA',236,(255,250,240),(16,54,110),1050),540,470,.87,-2.2);cola(tl,g('O 5 TODO MUNDO FAZ!',236,(255,214,66),(176,20,26),1050),540,1424,.87,-2)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1520));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
