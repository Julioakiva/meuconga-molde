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
# o que importa fica entre y=375 e y=1670: a grade do TikTok e a do Instagram cortam o resto
def varal(y0,barriga,esc,brilho,par=0):
    F=lambda q:y0+barriga*(1-((q-540)/570)**2);P=np.array([(q,F(q)) for q in range(-30,1120,12)]);B=[(-30+1140*(k+.5)/11,(k+par)%4,(-1)**k*7) for k in range(11)]
    for q,c,_ in B:clareia(tl,q,F(q)+52*esc,96*esc,[(255,80,60),(255,190,80),(110,220,100),(90,170,255)][c],brilho)
    cv2.polylines(tl,[np.round(P*16).astype('int32')],False,(14,22,18),8,cv2.LINE_AA,4)
    for q,c,g in B:cola(tl,NA[f'l{c}1'],q,F(q)-4,esc,g,ancora=(45,14))
varal(120,58,.80,.34,2);varal(374,42,.72,.40)
X.ze(tl,0,0,1.02,(430,610),(286,1246),-3,0,1,'desc')
moca(tl,1,.585,(560,1000),(790,1362),giro=3,brow=16,t=.4,cabelo=4)
tl[1560:]*=(1-.45*np.clip((np.arange(1560,ALT)-1560)/300,0,1))[:,None,None]
clareia(tl,532,1560,230,(255,206,110),.30)
cola(tl,NA['rabanada'],532,1590,.325);cola(tl,NA['cupula'],532,1520,.355);cola(tl,NA['corrente'],532,1554,.335)
cola(tl,titulo('MACUMBEIRO',200,(255,214,64),17,850),540,584,1,-2);cola(tl,titulo('NÃO TEM NATAL?',150,(255,250,238),15,880),540,760,1,-2)
tl*=np.array([1.015,.99,.95],'float32');im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(o);im.alpha_composite(A_.crop(A_.getbbox()),(808-(A_.getbbox()[2]-A_.getbbox()[0])//2,915-(A_.getbbox()[3]-A_.getbbox()[1])//2));im.convert('RGB').save(sai_,quality=93);print('capa ok')
