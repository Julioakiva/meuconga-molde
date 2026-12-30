# capa de "Moro longe do mar" (versão séria): Iemanjá no mar de noite e o copo com a flor na frente (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from mar import *
tl=np.zeros((ALT,LARG,3),'float32');t=.4
ceu_ie(tl,t,1180);feixes(tl,t,540,800,18,.60,(78,96,116),seed=.2);clareia(tl,540,800,430,(224,238,255),.30);x=ie(t,1.12,(562,343),(620,800),bracos=.5);halo(tl,x,(206,230,255),.95,70);poe(tl,x)
mesa(tl,1500,(.55,.58,.84));copo_(tl,VG,262,1532,.52,t,.62,1,0,(1.0,1.03,1.10));clareia(tl,262,1200,330,(190,224,255),.24)
g=lambda s,t_,c,f,l:grito(s,t_,c,f,l).astype('float32')
cola(tl,g('LONGE DO MAR?',280,(255,250,240),(20,60,120),1050),540,424,.88,-2);cola(tl,g('IEMANJÁ TE ESCUTA!',280,(255,214,66),(54,28,110),1050),540,590,.84,-2)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(700-(b_[2]-b_[0])//2,1520));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
