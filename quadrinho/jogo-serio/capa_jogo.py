# capa de "Nível impossível" (versão séria): o Ogã aponta e quatro vultos esperam a resposta (o que importa fica entre y=375 e y=1570)
import sys,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from jogo import *
tl=np.zeros((ALT,LARG,3),'float32');chao(tl,'oga',0,8,1.12,540,1080);riscos(tl,0,(540,1080),(560,760),84,.020,cor=(30,8,60),forca=.45);clareia(tl,540,1080,620,(230,190,255),.34)
def vulto(n,cx,cy,r,corte): # o vulto inteiro cabe na janelinha: mede a figura e põe no tamanho certo; corte = quanto do corpo aparece
    B=np.full((ALT,LARG,3),255.,'float32');quem(B,n,True if n!='boia' else 2,.60,(540,1500),.4,.5,sombra=False);m=np.where(B.mean(2)<120);y0,y1,x0,x1=m[0].min(),m[0].max(),m[1].min(),m[1].max();h=(y1-y0)*corte;e=1.72*r/h;q=np.where(B[y0:int(y0+h)].mean(2)<120);xm=(q[1].min()+q[1].max())/2;e=min(e,1.80*r/(q[1].max()-q[1].min()));M=np.float32([[e,0,cx-xm*e],[0,e,cy+.94*r-(y0+h)*e]])
    S_=np.zeros_like(tl);chao(S_,'h_'+n,0,3,1.0,cx,cy);clareia(S_,cx,cy,260,(255,244,220),.42);F=cv2.warpAffine((B.mean(2)<120).astype('float32'),M,(LARG,ALT),flags=cv2.INTER_AREA)[...,None];S_=S_*(1-F)+np.array((14,8,20),'float32')*F;janela(tl,S_,cx,cy,r)
for n,cx,corte in(('cigana',150,.62),('ere',410,1.),('oba',670,.60),('boia',930,.60)):vulto(n,cx,884,114,corte)
OGO=dict(z=.92,pos=(540,1196));sb=np.zeros_like(tl);ogo(sb,'desafia',1,OGO['z'],(585,430),OGO['pos'],0,2,0,-2)
m=(sb.sum(2)>6).astype('uint8');k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25));b_=cv2.GaussianBlur((cv2.dilate(m,k)*255).astype('float32'),(0,0),1.6)[...,None]/255;tl*=1-b_;tl+=np.array((255,250,240),'float32')*b_
ogo(tl,'desafia',1,OGO['z'],(585,430),OGO['pos'],0,2,0,-2)
g=lambda s,t_,c,f,l:grito(s,t_,c,f,l).astype('float32')
cola(tl,g('NÍVEL',190,(255,250,240),(24,14,11),1040),360,478,.80,-3);cola(tl,g('IMPOSSÍVEL',300,(255,214,66),(120,16,90),1050),540,630,.90,-3)
cola(tl,placa('ACERTA AS 4?',134,(206,46,42),(255,246,226)),540,1428,1,-2)
im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA')
A_=arroba(o);b_=A_.getbbox();im.alpha_composite(A_.crop(b_),(540-(b_[2]-b_[0])//2,1518));im=im.convert('RGB');im.save(sai_,quality=93);print('capa ok',im.size)
