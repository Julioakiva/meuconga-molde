# capa do ponto do Tranca Rua: python3 capa_tr.py saida.jpg   (o que importa fica entre y=375 e y=1570)
import sys
from tranca import *
from entrega import arroba
def titulo(txt,tam,cor,borda=16,largura=None):
    f=FT('Bangers',tam);w=f.getlength(txt)
    if largura:tam=int(tam*largura/w);f=FT('Bangers',tam);w=f.getlength(txt)
    im=Image.new('RGBA',(int(w)+4*borda+30,int(tam*1.6)),(0,0,0,0));d=ImageDraw.Draw(im);p=(2*borda,tam*.80)
    d.text((p[0]+9,p[1]+12),txt,font=f,fill=(12,6,8,255),anchor='lm',stroke_width=borda,stroke_fill=(12,6,8,255));d.text(p,txt,font=f,fill=cor,anchor='lm',stroke_width=borda,stroke_fill=(24,12,10,255));z=np.array(im).astype('float32');z[...,:3]*=z[...,3:]/255;return z
t=16.86;tl=np.zeros((ALT,LARG,3),'float32');SALA.fundo(tl,t,2.6,(378,640),(540,900),False,.80,(1.08,.78,.58),1.2);cy=720
feixes(tl,t,540,cy,(255,140,52),.62);clareia(tl,540,cy,620,(255,150,70),.26)
x=exu_capa(1.74,(540,800),t,1,0,1,foco=(378,340));tl+=brilho_volta(x,70)[...,None]*np.array(OURO,'float32')*.60;borda(x,-8,3,(255,206,130),.9);borda(x,8,3,(255,130,80),.8);poe(tl,x)
tl[1080:]*=(1-.42*np.clip((np.arange(1080,ALT)-1080)/420,0,1))[:,None,None];tl*=VIN**.8
cola(tl,titulo('DEU MEIA-NOITE…',140,(255,250,238),14,700),540,1220,1,-2);cola(tl,titulo('TRANCA RUA',230,(255,214,64),19,900),540,1416,1,-2)
tl*=np.array([1.015,.99,.95],'float32');im=Image.fromarray(np.clip(tl,0,255).round().astype('uint8')).convert('RGBA');A_=arroba(AQ);A_=A_.crop(A_.getbbox());im.alpha_composite(A_,(852-A_.width//2,452-A_.height//2));im=im.convert('RGB');im.save(sys.argv[1],quality=93)
F=Image.new('RGB',(3*430+20,760),(40,40,40)) # os três cortes: TikTok ao publicar, TikTok ao escolher a capa, grade do Instagram
for k,(a,b) in enumerate(((305,1612),(349,1821),(240,1680))):c=im.crop((0,a,1080,b));c=c.resize((430,int(430*c.height/1080)));F.paste(c,(k*440,0))
F.save('z-cortes.jpg',quality=88);print('capa ok')
