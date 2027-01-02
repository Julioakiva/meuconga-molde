# capa de "Não guarda a árvore ainda!": os três Reis grandes, a estrela e o nome do dia (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from reis import *
tl=np.zeros((ALT,LARG,3),'float32');t=.6;noite(tl,t,540,268,.92);z=1.30;P=tres(tl,t,z,565,7,540,480,(1.08,1.04,1.02),1.1,(255,218,140));poeira(tl,t,6,30,(40,300,1040,1300),(0,-50),(3,8),ORO,.9)
if P(0,1139)[1]<ALT:tl[int(P(0,1139)[1])-2:]*=0
q=np.clip((np.arange(ALT,dtype='float32')-1120)/420,0,1)[:,None,None];tl*=1-.80*q;tl+=np.array((20,12,44),'float32')*.80*q
x,y=P(*BOCA_[1]);FU.fumaca(tl,FU.sobe(3.,lambda u:(x,y-10),8,1.8,(330,-360),40,120,30,desde=0.),3.,FU.CLARA,.55);x0,y0=P(*BOCA_[0]);clareia(tl,x0,y0+30,190,(255,220,110),.22)
g=lambda s,t_,c_,f,l:grito(s,t_,c_,f,l).astype('float32')
cola(tl,g('DIA DE REIS',260,AM,(30,36,84),1040),540,1262,1,-2);cola(tl,placa('NÃO GUARDA A ÁRVORE AINDA!',90,VM,CR),540,1484,1,-1.5)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();A_=A_.crop(b_);im.alpha_composite(A_,(870-A_.width//2,420-A_.height//2));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
