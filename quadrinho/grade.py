import sys
from PIL import Image,ImageDraw
def g(n,z=1,passo=50,caixa=None):
    a=Image.open(n).convert('RGBA');x0,y0,x1,y1=caixa or (0,0,a.width,a.height);b=Image.new('RGBA',a.size,(118,150,92,255));b.alpha_composite(a);c=b.crop((x0,y0,x1,y1)).resize((int((x1-x0)*z),int((y1-y0)*z)),Image.LANCZOS).convert('RGB');d=ImageDraw.Draw(c)
    for x in range((x0+passo-1)//passo*passo,x1,passo):d.line(((x-x0)*z,0,(x-x0)*z,c.height),fill=(0,220,255) if x%100==0 else (0,120,150));x%100==0 and d.text(((x-x0)*z+2,2),str(x),fill=(255,255,0))
    for y in range((y0+passo-1)//passo*passo,y1,passo):d.line((0,(y-y0)*z,c.width,(y-y0)*z),fill=(0,220,255) if y%100==0 else (0,120,150));y%100==0 and d.text((2,(y-y0)*z+2),str(y),fill=(255,255,0))
    return c
def junta(L,sai):
    S=Image.new('RGB',(sum(i.width for i in L)+6*(len(L)-1),max(i.height for i in L)));x=0
    for i in L:S.paste(i,(x,0));x+=i.width+6
    S.save(sai,quality=88)
if __name__=='__main__':
    junta([g('exu-pe.png',.95),g('exu-capa.png',.95)],'z-g1.jpg');junta([g('exu-perto.png',.95),g('exu-ri.png',.95)],'z-g2.jpg');junta([g(f'medium-{k}.png',.66) for k in('original','agacha1','agacha2')],'z-g3.jpg')
