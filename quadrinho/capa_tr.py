# capa do ponto do Tranca Rua: python3 capa_tr.py saida.jpg   (o que importa fica entre y=375 e y=1570)
import sys
from tranca import *
from entrega import arroba
def titulo(txt,tam,cor,borda=16,largura=None):
    f=FT('Bangers',tam);w=f.getlength(txt)
    if largura:tam=int(tam*largura/w);f=FT('Bangers',tam);w=f.getlength(txt)
    im=Image.new('RGBA',(int(w)+4*borda+30,int(tam*1.6)),(0,0,0,0));d=ImageDraw.Draw(im);p=(2*borda,tam*.80)
    d.text((p[0]+9,p[1]+12),txt,font=f,fill=(12,6,8,255),anchor='lm',stroke_width=borda,stroke_fill=(12,6,8,255));d.text(p,txt,font=f,fill=cor,anchor='lm',stroke_width=borda,stroke_fill=(24,12,10,255));z=np.array(im).astype('float32');z[...,:3]*=z[...,3:]/255;return z
t=16.86;tl=np.zeros((ALT,LARG,3),'float32');dy=-236;T=lambda x,y,k=1:np.float32([[k,0,540-620*k+x],[0,k,y]]) # noite de lua cheia na encruzilhada
tl[:]=cv2.warpAffine(JA['ceu'],T(0,-40,1.1),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);mx,my=540,590;clareia(tl,mx,my,760,(140,164,255),.72);clareia(tl,mx,my,480,(255,226,176),.42);cola(tl,JA['lua'].astype('float32'),mx,my,1.62)
for n,x,y,s_ in(('n1',70,800,.86),('n2',1010,840,.86)):cola(tl,JA[n].astype('float32'),x,y,s_)
poe(tl,cv2.warpAffine(CHAO,T(0,dy),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101).astype('float32')*np.array([.92,.90,1.0,1],'float32'))
VL=[(x-80,y+dy+(0 if y<1500 else -60),e*1.35,k) for x,y,e,k in LUGAR]
for x,y,e,k in VL:clareia(tl,x,y-30*e,170*e,(255,150,70),.55,110*e)
for j,(x,y,e,k) in enumerate(VL):cola(tl,VELA[k],x,y,e,ancora=(22,116));cola(tl,SALA.fl[j%7],x,y-108*e,.62*e,4*(-1)**j,ancora=(42,122))
np.clip(tl,0,255,out=tl);x=exu_capa(1.42,(540,775),t,1,0,1,foco=(378,340));x[...,:3]*=np.array([1.05,.99,.98],'float32');tl+=brilho_volta(x,60)[...,None]*np.array((255,214,150),'float32')*.34;borda(x,-8,3,(255,226,170),.95);borda(x,8,3,(170,196,255),.9);poe(tl,x)
tl[1080:]*=(1-.42*np.clip((np.arange(1080,ALT)-1080)/420,0,1))[:,None,None];tl*=VIN**.8
cola(tl,titulo('DEU MEIA-NOITE…',140,(255,250,238),14,700),540,1236,1,-2);cola(tl,titulo('TRANCA RUA',230,(255,214,64),19,900),540,1432,1,-2)
tl*=np.array([1.015,.99,.95],'float32');im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(AQ);A_=A_.crop(A_.getbbox());im.alpha_composite(A_,(866-A_.width//2,436-A_.height//2));im=im.convert('RGB');im.save(sys.argv[1],quality=93)
F=Image.new('RGB',(3*430+20,760),(40,40,40)) # os três cortes: TikTok ao publicar, TikTok ao escolher a capa, grade do Instagram
for k,(a,b) in enumerate(((305,1612),(349,1821),(240,1680))):c=im.crop((0,a,1080,b));c=c.resize((430,int(430*c.height/1080)));F.paste(c,(k*440,0))
F.save('z-cortes.jpg',quality=88);print('capa ok')
