# capa de "5 erros na virada" (versão séria): a vela acesa perto da cortina, a moça e a pergunta (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from e5 import *
tl=np.zeros((ALT,LARG,3),'float32');S_=np.zeros_like(tl);quarto(S_,.55,.80,1.);clareia(S_,VX,VY-380,620,(255,178,84),.30);cortina(S_,.6,404,474,330,880,.85,(206,84,92),(1.,.94,.90),1.0);cv2.rectangle(S_,(330,452),(800,480),(120,83,51),-1);cv2.rectangle(S_,(330,452),(800,480),TINTA,6,cv2.LINE_AA)
mesa_(S_,1410,(225,203,180));pires(S_,VX,VY+4,1.10);vela_(S_,VX,VY,1.14,.3,4);z=1.42;tl[:]=cv2.warpAffine(S_,np.float32([[z,0,300-z*330],[0,z,1010-z*1130]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
sb=np.zeros_like(tl);mo(sb,'desconfiada',.98,(790,1130),0,0,b=0);m=(sb.sum(2)>6).astype('uint8');k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25));b_=cv2.GaussianBlur((cv2.dilate(m,k)*255).astype('float32'),(0,0),1.6)[...,None]/255;tl*=1-b_;tl+=np.array((255,250,240),'float32')*b_
mo(tl,'desconfiada',.98,(790,1130),0,0,b=0)
g=lambda s,t_,c,f,l:grito(s,t_,c,f,l).astype('float32')
cola(tl,g('5 ERROS',300,(255,214,66),(170,20,30),1050),540,470,.92,-2.2);cola(tl,g('NA VIRADA',236,(255,250,240),(40,20,80),1050),540,672,.86,-2.2)
cola(tl,placa('QUAL DELES VOCÊ FAZ?',116,(206,46,42),(255,246,226)),540,1430,.96,-1.6)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1518));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
