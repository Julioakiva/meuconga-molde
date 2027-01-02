# capa de "Seu copo amanheceu turvo?": o copo grande, ele com as mãos na cabeça e a resposta curta (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from turvo import *
from pecas_dificil import grito
tl=np.zeros((ALT,LARG,3),'float32');chao(tl,'azul',.4,3,1.05,540,1000,.92);clareia(tl,420,1080,640,(255,244,214),.42)
rap(tl,'assustado',.82,(800,1284),.3,0,2,1);K_.mesa(tl,1570)
sb=np.zeros((ALT,LARG,4),'float32');Q=VG.monta(1,1,t=3.4,turvo=1.,tinta=(.96,.95,.94));tl2=np.zeros((ALT,LARG,3),'float32')
z=.80;x,y=300,1600;K_.poe_copo(tl,VG,Q,x,y,z,-1,None,.5)
g=lambda s,t_,c,f,l:grito(s,t_,c,f,l).astype('float32')
cola(tl,g('SEU COPO',210,(255,250,240),(40,46,60),900),540,462,.94,-2.2);cola(tl,g('TURVO?',330,(255,214,66),(92,44,18),1050),540,676,.94,-2.2)
cola(tl,placa('CALMA! NÃO É CASTIGO',116,(206,46,42),(255,246,226)),540,1436,.94,-1.6)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1514));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
