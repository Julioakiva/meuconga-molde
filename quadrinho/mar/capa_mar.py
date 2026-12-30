# capa de "Moro longe do mar! E agora, Iemanjá?": o moço espantado e o copo com a onda dentro (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from mar import *
tl=np.zeros((ALT,LARG,3),'float32');chao(tl,'azul',.4,3,1.08,700,1050,(1.0,1.02,1.10));clareia(tl,740,1000,620,(170,226,255),.34);riscos(tl,.4,(700,1050),(560,720),84,.018,cor=(6,34,60),forca=.34)
moco(tl,'lad',.98,(338,1010),.6,0,b=1,cab=4,palma=0);mesa(tl,1560)
t=.42;copo_(tl,VG,770,1594,.735,t,.56,1,1.0,(1.0,1.0,1.03));X_,Y_=no_copo(VG,770,1594,.735,668,300)
for x,y,r in((1000,860,70),(90,1440,60),(96,800,56)):estrela(tl,x,y,r,x)
g=lambda s,t_,c,f,l:grito(s,t_,c,f,l).astype('float32')
cola(tl,g('LONGE DO MAR?',280,(255,250,240),(20,60,120),1050),540,424,.88,-2);cola(tl,g('IEMANJÁ TE ESCUTA!',280,(255,214,66),(54,28,110),1050),540,590,.84,-2)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(300-(b_[2]-b_[0])//2,1500));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
