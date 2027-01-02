# capa de "Chamaram meu nome!": ela com a mão na orelha, a porta acesa e o nome no ar (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from chamaram import *
tl=np.zeros((ALT,LARG,3),'float32');t=.35;P=corredor(tl,1.42,372,842,t,(.66,.70,.95),1.2,1.0);px,py=P(*VAO);fx,fy,z=430,1168,1.60
R=lambda a,b_:(fx+z*(a-ROS[0]),fy+z*(b_-ROS[1]));ou=R(*OUV);V=[(770,1040),(716,1030),(660,1000),(fx+120,fy-190),(fx-60,fy-190),(fx-300,fy-150),(ou[0]-190,ou[1]-60),(ou[0]-110,ou[1]+64),(ou[0]-4,ou[1]+10)]
fio(tl,V,t,0,1,26,1.);escuta(tl,0,z,fx,fy,t,0,(1.02,.99,.96),.9,(255,206,130),0,1.,54);fio(tl,V[6:],t,0,1,20,1.);clareia(tl,ou[0],ou[1],120,(255,220,140),.6);no_ar(tl,'Ana…',[(688,1060),(866,1012),(1046,1040)],.5,420/LN,onda=7,t=t)
g=lambda s,t_,c_,f,l:grito(s,t_,c_,f,l).astype('float32')
cola(tl,g('CHAMARAM',236,AM,(30,36,84),1010),540,464,.90,-2);cola(tl,g('MEU NOME!',236,(255,250,240),(30,36,84),1010),540,650,.90,-2);cola(tl,placa('E NÃO TINHA NINGUÉM',104,AM),540,1492,1,-1.5)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();A_=A_.crop(b_);A_=A_.resize((int(A_.width*.95),int(A_.height*.95)),Image.LANCZOS);im.alpha_composite(A_,(880-A_.width//2,1356-A_.height//2));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
