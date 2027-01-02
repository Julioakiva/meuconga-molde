# capa de "As feridas viraram pipoca": ele encolhido, as brasas acesas, e a festa acontecendo atrás (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from historia import *
tl=np.zeros((ALT,LARG,3),'float32');t=1.15;k=1.34;P=lugar(tl,'festa',k,540,1000,(1.10,.99,.86));roda(tl,P,k,t,cy=1205,ry=44,rx=400,h=430,v=.34,danca=1.2,fundo=.92,fase=.35);lumes(tl,'festa',P,k,t,1.4);borra(tl,1.7);tl*=.5+.5*FRIO;clareia(tl,540,900,520,(255,206,130),.16);sombras(tl,[(540,1560,480,64,.72)])
o_triste(tl,548,1580,.56,UM,t,(.95,.98,1.06),0,1,.75,(176,210,255),None,1.25)
g=lambda s,t_,c_,f,l:grito(s,t_,c_,f,l).astype('float32')
cola(tl,placa('NINGUÉM QUIS',150,AM),540,474,.96,-2);cola(tl,g('DANÇAR COM ELE',222,(255,250,240),(40,42,110),1000),540,632,.94,-1)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();A_=A_.crop(b_);A_=A_.resize((int(A_.width*.95),int(A_.height*.95)),Image.LANCZOS);im.alpha_composite(A_,(214-A_.width//2,790-A_.height//2));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
