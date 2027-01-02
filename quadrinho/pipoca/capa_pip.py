# capa de "Levei pipoca pro Orixá errado!": a moça com a tigela (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from pipoca import *
tl=np.zeros((ALT,LARG,3),'float32');t=.6
chao(tl,'azul',t,3,1.08,540,1000,.98);clareia(tl,540,930,760,(230,244,255),.32)
v=folha(cv2.GaussianBlur(RU[1],(0,0),.5),540,922,.80,0,1,ROS,(1.03,1.0,.97));halo(tl,v,(255,250,226),.9,54);poe(tl,v)
g=lambda s,t_,c_,f,l:grito(s,t_,c_,f,l).astype('float32')
esteira(tl,1672,(1.,.97,.92));cola(tl,placa('LEVEI PIPOCA PRO',126,AM),540,432,.96,-2);cola(tl,g('ORIXÁ ERRADO!',246,(255,214,66),(150,20,24),1060),540,614,.94,-1.2)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();A_=A_.crop(b_);A_=A_.resize((int(A_.width*.92),int(A_.height*.92)),Image.LANCZOS).rotate(3,expand=True,resample=Image.BICUBIC);im.alpha_composite(A_,(176-A_.width//2,800-A_.height//2));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
