# capa de "Que cor eu uso na virada?" (versão séria): a moça na frente dos panos das sete cores (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from cor import *
tl=np.zeros((ALT,LARG,3),'float32');fitas(tl,.9,1.04);clareia(tl,560,1000,560,(255,240,206),.34)
q=rv(None,'animada','branco',.90,(620,950),.6,0,b=1,so=True,cab=0);halo(tl,q,(255,240,200),1.2,52);poe(tl,q)
v=np.clip((760-yy)/520,0,1)[...,None]*.46;tl*=1-v # escurece atrás do título
poeira(tl,.4,4,26,(40,700,1040,1560),(0,-60),(4,10),ORO,.9)
g=lambda s,t_,c,f,l:grito(s,t_,c,f,l).astype('float32')
cola(tl,g('QUE COR USAR',280,(255,250,240),(54,28,110),1050),540,436,.88,-2);cola(tl,g('NA VIRADA?',280,(255,214,66),(120,20,40),1050),540,606,.88,-2)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1500));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
