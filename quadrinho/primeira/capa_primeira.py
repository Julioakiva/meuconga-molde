# capa de "A primeira palavra de 2027": Seu Tranca Rua na frente do portão do ano (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from primeira import *
tl=np.zeros((ALT,LARG,3),'float32');portao_(tl,C['portao']+.6,0,1.06,540,930,1.06,.62,0,cad=0);clareia(tl,540,1000,560,(255,206,112),.34);exupe(tl,.4,540,1668,.93)
g=lambda s,t_,c,f,l:grito(s,t_,c,f,l).astype('float32')
cola(tl,g('A PRIMEIRA PALAVRA',236,(255,250,240),(54,28,110),1050),540,462,.87,-2.2);cola(tl,g("NÃO É 'FELIZ'!",300,(255,214,66),(176,20,26),1050),540,1410,.82,-2)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1520));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
