# peças do Dia de Reis: a folhinha do calendário (5 e 6), o cartão com o verso, o marcador de salvar e a coroa
import sys,os,math,numpy as np,cv2
o=os.path.dirname(os.path.abspath(__file__));sys.argv=[sys.argv[0],o]+sys.argv[2:];sys.path.insert(0,o)
from PIL import Image,ImageDraw,ImageFont
from nanquim import Folha,curva,reta,TINTA
from comum import FT
def _pm(im):a=np.array(im).astype('float32');a[...,:3]*=a[...,3:]/255;return a
VERM,CREME,OURO_=(206,46,42),(252,244,226),(226,166,46)
def coroa(f,cx,cy,w,cor=OURO_): # coroa de gibi com três pontas e bolinhas
    h=w*.62;P=[(cx-w/2,cy+h*.45),(cx-w*.56,cy-h*.28),(cx-w*.27,cy+h*.05),(cx,cy-h*.55),(cx+w*.27,cy+h*.05),(cx+w*.56,cy-h*.28),(cx+w/2,cy+h*.45)];f.forma(reta(P,True,6),cor,max(3,w*.045),mancha=.05,beira=.22,treme=.3);f.forma(reta([(cx-w/2,cy+h*.28),(cx+w/2,cy+h*.28),(cx+w/2,cy+h*.52),(cx-w/2,cy+h*.52)],True,6),(246,200,86),max(3,w*.04),mancha=.04,beira=.15,treme=.3)
    for x,y,c in((cx-w*.56,cy-h*.33,VERM),(cx,cy-h*.62,(46,120,190)),(cx+w*.56,cy-h*.33,VERM)):t=np.linspace(0,2*math.pi,24,endpoint=False);f.forma(np.c_[x+w*.075*np.cos(t),y+w*.075*np.sin(t)],c,max(2,w*.035),mancha=.04,beira=.2,treme=.1)
def folhinha(dia,reis=False): # uma folha de calendário de parede
    w,h=700,840;f=Folha(w,h,11+dia,2);f.forma(reta([(18,18),(w-18,16),(w-20,h-20),(20,h-18)],True,12),CREME,12,mancha=.02,beira=.10,treme=.5);f.forma(reta([(18,18),(w-18,16),(w-18,196),(18,198)],True,12),VERM,11,mancha=.03,beira=.10,treme=.4)
    if reis:coroa(f,w/2,278,158)
    im=Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA');d=ImageDraw.Draw(im);d.text((w/2,110),'JANEIRO',font=FT('Bangers',150),fill=(255,250,240,255),anchor='mm');d.text((w/2,598 if reis else 510),str(dia),font=FT('Kalam-Bold',450 if reis else 560),fill=(40,26,34,255) if not reis else (190,34,36,255),anchor='mm',stroke_width=8,stroke_fill=(40,26,34,255) if not reis else (190,34,36,255))
    for x in(150,350,550):d.ellipse([x-19,6,x+19,44],fill=(24,14,12,255));d.ellipse([x-11,13,x+11,35],fill=(120,110,104,255))
    return _pm(im)
VERSO=('Eu defumo a minha casa,','pro mal sair','e a felicidade entrar.')
def santinho(): # o cartão do verso: papel, coroa e borda dourada; as letras vêm separadas, para aparecerem na hora da fala
    w,h=1030,570;f=Folha(w,h,7,2);f.forma(reta([(20,20),(w-20,18),(w-22,h-22),(22,h-20)],True,14),CREME,13,mancha=.025,beira=.12,treme=.6);P=reta([(48,48),(w-48,46),(w-50,h-50),(50,h-48)],True,14);f.pena(P,5,True,cor=(196,132,36),treme=.5)
    coroa(f,w/2,70,128);im=_pm(Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA'));L=[]
    for k,(tx,y) in enumerate(zip(VERSO,(206,322,438))):
        q=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(q);ft=FT('Kalam-Bold',78);d.text((w/2,y),tx,font=ft,fill=(54,28,30,255),anchor='mm',stroke_width=2,stroke_fill=(54,28,30,255));bb=d.textbbox((w/2,y),tx,font=ft,anchor='mm');L.append((_pm(q),bb));assert bb[0]>56 and bb[2]<w-56,(tx,bb)
    return im,L
def marcador(cheio): # o botão de salvar
    w,h=300,300;f=Folha(w,h,3,2);t=np.linspace(0,2*math.pi,60,endpoint=False);f.forma(np.c_[150+128*np.cos(t),150+128*np.sin(t)],(38,30,52) if not cheio else (34,140,84),11,mancha=.03,beira=.12,treme=.3);P=reta([(100,76),(200,76),(200,228),(150,184),(100,228)],True,8);f.forma(P,(255,214,66) if cheio else (255,250,240),9,mancha=.02,beira=.10,treme=.3);return _pm(Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA'))
if __name__=='__main__':
    im,L=santinho();G=dict(f5=folhinha(5),f6=folhinha(6,True),santo=im,m0=marcador(0),m1=marcador(1),**{f'v{k}':a for k,(a,_) in enumerate(L)},vb=np.array([b for _,b in L]))
    np.savez_compressed(o+'/reis.npz',**{k:(np.clip(v,0,255).round().astype('uint8') if k!='vb' else v) for k,v in G.items()});ve=lambda a,s:cv2.resize((a[...,:3]+np.array((120,90,70),'float32')*(1-a[...,3:]/255)).clip(0,255).astype('uint8')[...,::-1],None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    c=im.copy()
    for a,_ in L:c=c*(1-a[...,3:]/255)+a
    J=[ve(G['f5'],.6),ve(G['f6'],.6),ve(c,.8),ve(G['m0'],1),ve(G['m1'],1)];H=max(x.shape[0] for x in J);cv2.imwrite(o+'/ver/pecas.jpg',np.hstack([cv2.copyMakeBorder(x,0,H-x.shape[0],0,12,cv2.BORDER_CONSTANT) for x in J]),[1,92]);print({k:v.shape for k,v in G.items()},G['vb'].tolist())
