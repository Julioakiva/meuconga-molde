# desenhos de "A primeira palavra de 2027": o portão da virada (batente, duas folhas de ferro), o cadeado, a placa do ano e o relógio do celular
# uso: python3 pecas_primeira.py <pasta>
import sys,os,math,numpy as np,cv2
o=os.path.abspath(sys.argv[1]);S='/tmp/claude-0/s/549310663634/scratchpad/';sys.path.insert(0,S+'banho')
from PIL import Image,ImageDraw,ImageFont
from nanquim import Folha,curva,reta,caixa,bola,TINTA
F_=lambda n,s:ImageFont.truetype(f'{S}banho/fontes/{n}.ttf',s)
Z={};im8=lambda x:np.clip(x,0,255).round().astype('uint8')
FE=(58,60,74);FC=(118,122,142);OU=(236,180,60)
def folha(): # uma folha do portão, de ferro, com ponta de lança (a outra é o espelho)
    w,h=460,1240;f=Folha(w,h,81,2);topo=lambda x:256-150*math.sin(math.pi/2*min(1,(x-20)/420))
    for k in range(7): # barras
        x=52+60*k;y=topo(x);f.forma(caixa(x-10,y,x+10,h-60,3),FE,6,mancha=.05,beira=.25);f.forma(reta([(x,y-74),(x+20,y-22),(x,y+4),(x-20,y-22)]),OU,6,mancha=.05,beira=.22)
    f.forma(caixa(14,196,40,h-24,5),FE,8,mancha=.05,beira=.25);f.forma(caixa(w-42,84,w-14,h-24,5),FE,8,mancha=.05,beira=.25)
    for y,g in((330,26),(700,30),(1130,34)):f.forma(caixa(14,y,w-14,y+g,5),FC,8,mancha=.05,beira=.22)
    for cx,cy,r in((140,500,58),(300,500,58),(140,920,64),(300,920,64)): # volutas
        P=[(cx+r*(1-.105*k)*math.cos(k*.62),cy+r*(1-.105*k)*math.sin(k*.62)) for k in range(9)];f.pena(curva(P),21,afina=False);f.pena(curva(P),11,cor=OU,afina=False)
    f.forma(bola(220,712,46),OU,9,mancha=.06,beira=.25);f.forma(bola(220,712,22),FE,6,mancha=.05,beira=.2);Z['folha']=im8(f.pronta())
def pilares(): # os dois pilares de pedra, com lampião
    w,h=1080,1500;f=Folha(w,h,83,1);r=np.random.default_rng(6)
    for x0 in(6,934):
        f.forma(caixa(x0,190,x0+140,h+30,6),(146,134,140),12,mancha=.10,beira=.28)
        for y in range(260,h,116):f.pena(reta([(x0+8,y+int(8*r.random())),(x0+132,y+int(8*r.random()))],False),6);f.pena(reta([(x0+(46 if (y//116)%2 else 92),y),(x0+(46 if (y//116)%2 else 92),y+112)],False),5)
        f.forma(caixa(x0-6 if x0>500 else x0,150,x0+146 if x0<500 else x0+140,206,6),(176,164,168),11,mancha=.08,beira=.22);c=x0+70
        f.forma(reta([(c-34,150),(c-44,66),(c+44,66),(c+34,150)]),(255,214,110),9,mancha=.05,beira=.18);f.forma(reta([(c-56,68),(c,20),(c+56,68)]),FE,9,mancha=.05,beira=.2)
    Z['pilares']=im8(f.pronta())
def cadeado(aberto):
    f=Folha(420,520,85+aberto,2);P=[(110,250),(110,150),(210,64),(310,150),(310,250)] if not aberto else [(110,250),(110,120),(200,30),(300,70),(318,150)]
    f.pena(curva(P),64,afina=False);f.pena(curva(P),42,cor=(170,174,190),afina=False);f.forma(caixa(56,236,364,490,34),OU,13,mancha=.07,beira=.26);f.forma(bola(210,342,32),(40,28,22),7);f.forma(reta([(196,350),(224,350),(236,430),(184,430)]),(40,28,22),6);f.pena(curva([(92,280),(88,340),(96,420)]),10,cor=(255,232,150));Z['aberto' if aberto else 'cadeado']=im8(f.pronta())
def ano(txt,cor,nome,luz=0):
    im=Image.new('RGBA',(1000,420),(0,0,0,0));d=ImageDraw.Draw(im);f=F_('Bangers',400);d.text((508,222),txt,font=f,fill=(20,12,10,255),anchor='mm',stroke_width=26,stroke_fill=(20,12,10,255));d.text((500,212),txt,font=f,fill=(*cor,255),anchor='mm',stroke_width=9,stroke_fill=(255,250,236,255) if luz else (60,60,70,255));a=np.array(im).astype('float32');a[...,:3]*=a[...,3:]/255;Z[nome]=im8(a)
def relogio(h,nome): # celular com a hora
    f=Folha(620,1120,66,2);f.forma(caixa(24,20,596,1100,70),(34,32,42),13,mancha=.03,beira=.15);f.forma(caixa(56,66,564,1054,36),(40,34,92),5,mancha=.05,beira=.2);im=Image.fromarray(im8(f.pronta()),'RGBA');d=ImageDraw.Draw(im);d.text((310,330),h,font=F_('Bangers',212),fill=(255,250,238,255),anchor='mm',stroke_width=8,stroke_fill=(20,12,10,255));d.text((310,500),'quinta, 31 de dezembro' if h[:2]=='23' else 'sexta, 1º de janeiro',font=F_('Kalam-Bold',44),fill=(236,226,255,255),anchor='mm')
    d.rounded_rectangle((92,620,528,760),34,fill=(255,250,238,255),outline=(20,12,10,255),width=6);d.text((310,690),'2026' if h[:2]=='23' else '2027',font=F_('Bangers',110),fill=(206,46,42,255),anchor='mm');Z[nome]=np.array(im)
def bloco(txt,nome,cor): # palavra em bloco, para cair no chão
    f_=F_('Bangers',250);w=int(f_.getlength(txt))+110;im=Image.new('RGBA',(w,330),(0,0,0,0));d=ImageDraw.Draw(im);d.text((w/2+9,176),txt,font=f_,fill=(20,12,10,255),anchor='mm',stroke_width=20,stroke_fill=(20,12,10,255));d.text((w/2,164),txt,font=f_,fill=(*cor,255),anchor='mm',stroke_width=5,stroke_fill=(255,250,236,255));a=np.array(im).astype('float32');a[...,:3]*=a[...,3:]/255;Z[nome]=im8(a)
folha();pilares();cadeado(0);cadeado(1);ano('2027',(255,214,66),'a27',1);ano('2026',(150,152,170),'a26');relogio('23:59','r2359');relogio('00:00','r0000');bloco('FELIZ','feliz',(255,140,60));bloco('LAROIÊ!','laroie',(255,214,66))
np.savez(o+'/primeira.npz',**Z);T=[]
for k in Z:
    a=Z[k].astype('float32');h,w=a.shape[:2];e=min(330/w,330/h);b=cv2.resize(a,(int(w*e),int(h*e)),interpolation=cv2.INTER_AREA);c=np.zeros((340,340,3),'float32');c[:]=(120,170,190);y,x=(340-b.shape[0])//2,(340-b.shape[1])//2;c[y:y+b.shape[0],x:x+b.shape[1]]=c[y:y+b.shape[0],x:x+b.shape[1]]*(1-b[...,3:]/255)+b[...,:3];T.append(c)
while len(T)%5:T.append(np.zeros_like(T[0]))
cv2.imwrite(o+'/ver/pecas.jpg',np.vstack([np.hstack(T[i:i+5]) for i in range(0,len(T),5)]).clip(0,255).astype('uint8')[...,::-1],[1,88]);print('ok',{k:Z[k].shape for k in Z})
