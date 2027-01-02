# capa de "Cheiro de cigarro, e ninguém fuma!": a fumaça em forma de cartola atrás dela (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from cigarro import *
from pecas_dificil import grito
tl=np.zeros((ALT,LARG,3),'float32');fundo(tl,F3,(.78,.82,.96),.3);clareia(tl,800,1000,560,(206,216,240),.40)
ESC=((48,52,70),(104,114,142),(20,22,32));x=exu('some',.40,(826,1262),0.);y=fantasma(x,.4,ESC,0.);halo(tl,y,(236,242,255),1.5,46);halo(tl,y,(236,242,255),.9,90);poe(tl,y)
sb=np.zeros_like(tl);X_=MN.figura('desconfiada',0,1.02,(282,1200),-2,0,.4);poe(sb,X_);m=(X_[...,3]>120).astype('uint8');k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23));b_=cv2.GaussianBlur((cv2.dilate(m,k)*255).astype('float32'),(0,0),1.6)[...,None]/255;tl*=1-b_;tl+=np.array((255,250,240),'float32')*b_;poe(tl,X_)
g=lambda s,t_,c,f,l:grito(s,t_,c,f,l).astype('float32')
cola(tl,g('CHEIRO DE',190,(255,250,240),(40,46,60),900),540,462,.94,-2.2);cola(tl,g('CIGARRO?',290,(255,214,66),(92,44,18),1050),540,660,.94,-2.2)
cola(tl,placa('E NINGUÉM FUMA EM CASA',108,(206,46,42),(255,246,226)),540,1436,.96,-1.6)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1518));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
