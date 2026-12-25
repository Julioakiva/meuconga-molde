# capa do vídeo de Natal: python3 capa_natal.py <pasta> saida.jpg
import sys,math,numpy as np,cv2
o,sai_=sys.argv[1],sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from parte2 import *
from pecas_natal import NA
from nanquim import _nuvem
from entrega import arroba
def titulo(txt,tam,cor,borda=16,largura=None):
    f=FT('Bangers',tam);w=f.getlength(txt)
    if largura:tam=int(tam*largura/w);f=FT('Bangers',tam);w=f.getlength(txt)
    im=Image.new('RGBA',(int(w)+4*borda+30,int(tam*1.5)),(0,0,0,0));d=ImageDraw.Draw(im);p=(2*borda,tam*.75)
    d.text((p[0]+9,p[1]+12),txt,font=f,fill=(12,6,8,255),anchor='lm',stroke_width=borda,stroke_fill=(12,6,8,255));d.text(p,txt,font=f,fill=cor,anchor='lm',stroke_width=borda,stroke_fill=(24,12,10,255));z=np.array(im).astype('float32');z[...,:3]*=z[...,3:]/255;return z
y,x=np.mgrid[0:ALT,0:LARG].astype('float32');cx,cy=540,900;a=np.arctan2(y-cy,x-cx);v=np.sin(a*17+.25*np.sin(a*3));m=np.clip(v*60+.5,0,1)[...,None]
tl=np.array([20,66,48],'float32')*(1-m)+np.array([30,92,64],'float32')*m;d=np.hypot((x-cx)/900,(y-cy)/1250);tl*=(1.22-.66*np.clip(d-.12,0,1))[...,None];n=cv2.resize(_nuvem(77,980,1080),(LARG,ALT));tl*=1+.05*n[...,None]
clareia(tl,540,900,560,(255,206,110),.42)
FIO=lambda q:186+62*(1-((q-540)/570)**2);P=np.array([(q,FIO(q)) for q in range(-30,1120,12)]);B=[(-30+1140*(k+.5)/11,k%4,(-1)**k*7) for k in range(11)]
for q,c,_ in B:clareia(tl,q,FIO(q)+44,88,[(255,80,60),(255,190,80),(110,220,100),(90,170,255)][c],.42)
cv2.polylines(tl,[np.round(P*16).astype('int32')],False,(14,22,18),9,cv2.LINE_AA,4)
for q,c,g in B:cola(tl,NA[f'l{c}1'],q,FIO(q)-4,.86,g,ancora=(45,14))
X.ze(tl,0,0,1.20,(430,610),(290,1186),-3,0,1,'desc')
moca(tl,1,.665,(560,1000),(792,1300),giro=3,brow=16,t=.4,cabelo=4)
tl[1480:]*=(1-.45*np.clip((np.arange(1480,ALT)-1480)/300,0,1))[:,None,None]
clareia(tl,530,1690,300,(255,206,110),.30)
cola(tl,NA['rabanada'],530,1756,.52);cola(tl,NA['cupula'],530,1640,.57);cola(tl,NA['corrente'],530,1696,.54)
cola(tl,titulo('MACUMBEIRO',200,(255,214,64),18,900),540,440,1,-2);cola(tl,titulo('NÃO TEM NATAL?',150,(255,250,238),16,930),540,628,1,-2)
tl*=np.array([1.015,.99,.95],'float32');im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');im.alpha_composite(arroba(o));im.convert('RGB').save(sai_,quality=93);print('capa ok')
