# capa de "Soprar canela na porta": as mãos com a canela, o pó saindo e a porta aberta atrás (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from canela import *
tl=np.zeros((ALT,LARG,3),'float32');dentro(tl,mat(1.24,540,900),1.,1.,1.,.4);tl*=np.array((.98,.96,.94),'float32');maos_(tl,1.24,540,1150,1.,0.)
r=np.random.default_rng(21);B=[]
for k in range(30):
    a,b,c_=r.random(3);w=-math.pi/2+(a-.5)*2.5;R_=60+330*b;B.append((540+R_*math.cos(w)*1.5,1000+R_*math.sin(w)*.72,44+92*(b*.7+.3*c_)))
po(tl,B,.95,.7)
g_=np.random.default_rng(8)
for k in range(190):
    a,b,c_=g_.random(3);w=-math.pi/2+(a-.5)*3.0;R_=80+560*b;cv2.circle(tl,(int((540+R_*math.cos(w)*1.15)*8),int((1010+R_*math.sin(w)*.80)*8)),int((2+9*c_)*8),((122,62,28),(255,222,150),(186,108,52))[k%3],-1,cv2.LINE_AA,3)
g=lambda s,t_,c,f,l:grito(s,t_,c,f,l).astype('float32')
cola(tl,g('SOPRAR CANELA',212,(255,214,66),(110,44,16),1050),540,474,.94,-2.2);cola(tl,g('NA PORTA',250,(255,250,240),(110,44,16),1050),540,680,.90,-2.2)
cola(tl,placa('DIA PRIMEIRO, EM 3 PASSOS',104,(206,46,42),(255,246,226)),540,1436,.96,-1.6)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1518));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
