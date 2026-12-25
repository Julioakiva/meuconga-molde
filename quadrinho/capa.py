# capa do "Consulta com Seu Zé": python3 capa.py <pasta> saida.jpg
import sys
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
import parte2 as P,numpy as np,cv2,math
from parte2 import *
from nanquim import _nuvem
def titulo(txt,tam,cor,borda=16,largura=None):
    f=FT('Bangers',tam);w=f.getlength(txt)
    if largura:tam=int(tam*largura/w);f=FT('Bangers',tam);w=f.getlength(txt)
    im=Image.new('RGBA',(int(w)+4*borda+30,int(tam*1.5)),(0,0,0,0));d=ImageDraw.Draw(im);p=(2*borda,tam*.75)
    d.text((p[0]+9,p[1]+12),txt,font=f,fill=(12,6,8,255),anchor='lm',stroke_width=borda,stroke_fill=(12,6,8,255));d.text(p,txt,font=f,fill=cor,anchor='lm',stroke_width=borda,stroke_fill=(24,12,10,255));z=np.array(im).astype('float32');z[...,:3]*=z[...,3:]/255;return z
y,x=np.mgrid[0:ALT,0:LARG].astype('float32');cx,cy=540,800;a=np.arctan2(y-cy,x-cx);v=np.sin(a*17+.25*np.sin(a*3));m=np.clip(v*60+.5,0,1)[...,None]
tl=np.array([70,26,30],'float32')*(1-m)+np.array([104,38,36],'float32')*m;d=np.hypot((x-cx)/900,(y-cy)/1250);tl*=(1.18-.62*np.clip(d-.12,0,1))[...,None];n=cv2.resize(_nuvem(77,980,1080),(LARG,ALT));tl*=1+.05*n[...,None]
# o que importa fica entre y=375 e y=1670: a grade do TikTok e a do Instagram cortam o resto
clareia(tl,540,862,430,(150,150,48),.75);cola(tl,CE['olho'],566,850,1.0,-3)
X.ze(tl,0,0,1.07,(430,610),(290,1216),-3,0,1,'desc')
moca(tl,1,.63,(560,1000),(800,1300),giro=3,brow=16,t=.4,cabelo=4)
tl[1500:]*=(1-.5*np.clip((np.arange(1500,ALT)-1500)/300,0,1))[:,None,None]
A=titulo('OLHO GORDO',200,(238,226,74),16,800);B=titulo('OU LÍNGUA SOLTA?',150,(255,250,238),14,800);cola(tl,A,540,496,1,-2);cola(tl,B,540,658,1,-2)
pl=placa('CONSULTA COM SEU ZÉ',104);h=pl.shape
cola(tl,pl,520,1546,.80,-2)
tl*=np.array([1.015,.99,.95],'float32');from entrega import arroba;im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);c_=A_.crop(A_.getbbox());im.alpha_composite(c_,(540-c_.width//2,380-c_.height//2));im.convert('RGB').save(sai_,quality=93);print('capa',h,CE['olho'].shape)
