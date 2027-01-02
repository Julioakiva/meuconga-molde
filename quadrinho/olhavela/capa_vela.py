# capa de "Olha bem pra essa vela": a vela na frente da janela, com as interrogações em volta (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from vela import *
tl=np.zeros((ALT,LARG,3),'float32');c=Cam(540,944,1.0)
cena_(tl,c,540,.35,dict(h=318,w=62,inc=8,trem=.8),(.62,.56,.70),f=.74,R=900.,ev=.76,L=((112,-9,300,19,1.7),(330,-9,250,16,1.5),(226,-9,420,21,1.2),(412,-9,200,15,1.6)))
for x,y,s,g_ in((206,884,.66,-14),(878,868,.78,12),(238,1190,.54,10),(850,1176,.60,-12)):cola(tl,INT,x,y,s,g_)
g=lambda s,t_,c_,f,l:grito(s,t_,c_,f,l).astype('float32')
cola(tl,g('OLHA BEM',262,(255,214,66),(96,30,12),1050),540,452,.86,-2.2);cola(tl,g('PRA ESSA VELA',196,(255,250,240),(96,30,12),1050),540,622,.86,-2.2)
cola(tl,placa('QUANTAS VEZES ELA MUDA?',112,(206,46,42),(255,246,226)),540,1446,.88,-1.6)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1524));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
