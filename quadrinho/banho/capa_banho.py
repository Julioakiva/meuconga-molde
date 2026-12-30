# capa de "Banho da virada": Preto-Velho avisa, a arruda riscada e o sol (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from banho import *
tl=np.zeros((ALT,LARG,3),'float32');chao(tl,'sol',0,6,1.1,640,980);raios_sol(tl,.4,880,640,.45);cola(tl,X['sol'],884,690,.50,8);clareia(tl,884,690,420,(255,216,120),.34)
x=VV.figura('dedo',1,1.06,(330,1010),0,2,1,0,0,0);poe(tl,x)
cola(tl,X['arruda'],800,1110,.98,9);cola(tl,X['xis'],806,1070,.84,-4)
g=lambda s,t_,c,f,l:grito(s,t_,c,f,l).astype('float32')
cola(tl,g('BANHO DA VIRADA',236,(255,250,240),(16,76,50),1040),540,486,.96,-2.2);cola(tl,g('ARRUDA, NÃO!',250,(255,214,66),(176,20,26),1040),540,1424,.96,-2)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1520));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
