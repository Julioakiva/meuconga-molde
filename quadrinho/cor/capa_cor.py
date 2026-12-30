# capa de "Que cor eu uso na virada?": a moça com o vestido de todas as cores (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from cor import *
tl=np.zeros((ALT,LARG,3),'float32');chao(tl,'vinho',.4,3,1.08,540,900,(1.08,1.0,1.02));clareia(tl,600,860,620,(255,170,120),.20);riscos(tl,.4,(560,900),(560,720),84,.018,cor=(60,6,16),forca=.34)
z,pos=.88,(626,930);L=[rv(None,'animada',c,z,pos,.6,0,b=1,so=True,cab=0) for c in('ouro','rosa','azul','verde','vermelho','preto')]
# o vestido em faixas: cada faixa de uma cor, com um fio de tinta no meio
y0=pos[1]+(1160-840)*z;q=L[0].copy();n=len(L);u=(xx+.16*(yy-y0)-(pos[0]+(150-640)*z))/((660-150)*z/n);k=np.clip(np.floor(u),0,n-1).astype(int)
for j in range(n):m=(k==j)[...,None];q=np.where(m,L[j],q)
d=np.abs(u-np.round(u))*((660-150)*z/n);b=np.clip(4.2-d,0,1)*((np.round(u)>=1)&(np.round(u)<=n-1));vm=rv(None,'animada','mask',z,pos,.6,0,b=0,so=True,cab=0)[...,3]/255;q[...,:3]*=(1-.86*b*vm)[...,None];poe(tl,q)
for x,y,r in((150,900,80),(960,1330,70),(960,800,60),(110,1500,54)):estrela(tl,x,y,r,x)
g=lambda s,t_,c,f,l:grito(s,t_,c,f,l).astype('float32')
cola(tl,g('QUE COR USAR',280,(255,250,240),(54,28,110),1050),540,424,.86,-2);cola(tl,g('NA VIRADA 2027?',280,(255,214,66),(20,60,120),1050),540,588,.84,-2)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1520));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
