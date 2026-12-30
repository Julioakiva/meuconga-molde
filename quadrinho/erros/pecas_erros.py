# desenhos de "5 erros na virada": copo trincado, frango da ceia, galinha que cisca, lentilha, telas do celular e os números
# uso: python3 pecas_erros.py <pasta>
import sys,os,math,numpy as np,cv2
o=os.path.abspath(sys.argv[1]);S='/tmp/claude-0/s/549310663634/scratchpad/';sys.path.insert(0,S+'banho')
from PIL import Image,ImageDraw,ImageFont
from nanquim import Folha,curva,reta,caixa,bola,TINTA
F_=lambda n,s:ImageFont.truetype(f'{S}banho/fontes/{n}.ttf',s)
Z={};im8=lambda x:np.clip(x,0,255).round().astype('uint8')
def copo(): # copo vazio recortado e o mesmo copo trincado
    a=np.load(S+'copo/copo.npz')['copo_vazio'];a=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);h,w=a.shape[:2];rgb=a[...,:3].astype('float32');esc=255-rgb.min(2)
    m=np.zeros((h+2,w+2),'uint8');f=(np.where(esc>70,0,255)).astype('uint8');cv2.floodFill(f,m,(2,2),128);cv2.floodFill(f,m,(w-3,2),128);cv2.floodFill(f,m,(2,h-3),128);cv2.floodFill(f,m,(w-3,h-3),128);fora=(f==128).astype('uint8');fora=cv2.dilate(fora,np.ones((3,3),'uint8'));al=cv2.GaussianBlur(((1-fora)*255).astype('uint8'),(0,0),1.).astype('float32')
    corpo=rgb*np.array((.93,.985,1.0),'float32');A=np.where(esc>40,al,al*.80);inte=np.dstack([corpo*A[...,None]/255,A]);Z['copo']=im8(inte)
    q=inte.copy();r=np.random.default_rng(4);B=np.zeros((h,w),'uint8');P0=np.array((w*.66,h*.30));L=[]
    for ang,cp in((-2.5,250),(-1.75,190),(-.6,150),(.25,190),(1.05,330),(1.75,470),(2.5,300)):
        p=P0.copy();T=[p.copy()];n=int(cp/34)
        for k in range(n):ang+=r.normal()*.30;p=p+np.array((math.cos(ang),math.sin(ang)))*34;T.append(p.copy());(k in(2,5,8)) and L.append((np.array([p,p+np.array((math.cos(ang+.9),math.sin(ang+.9)))*46,p+np.array((math.cos(ang+1.2),math.sin(ang+1.2)))*86]),4))
        L.append((np.array(T),8))
    for T,g in L:cv2.polylines(B,[np.round(T*16).astype('int32')],False,255,g+6,cv2.LINE_AA,4)
    d=(al>200).astype('float32');b=(B/255.*d)[...,None];q[...,:3]=q[...,:3]*(1-b*.75)+np.array((255,255,255),'float32')*b*.75;q[...,3:]=np.maximum(q[...,3:],b*255);B2=np.zeros((h,w),'uint8')
    for T,g in L:cv2.polylines(B2,[np.round((T+np.array((2,2)))*16).astype('int32')],False,255,g,cv2.LINE_AA,4)
    b=(B2/255.*d)[...,None];q[...,:3]=q[...,:3]*(1-b)+np.array((30,34,44),'float32')*b;q[...,3:]=np.maximum(q[...,3:],b*255);Z['trincado']=im8(q)
    for k in range(5): # cacos
        f_=Folha(170,170,40+k,2);r=np.random.default_rng(70+k);t=np.sort(r.random(3+k%2)*2*math.pi);f_.forma(reta([(85+66*math.cos(v)*(.7+.3*r.random()),85+66*math.sin(v)*(.7+.3*r.random())) for v in t]),(214,236,246),7,mancha=.03,beira=.05);x=f_.pronta();Z[f'caco{k}']=im8(x)
def frango(): # frango assado na travessa
    f=Folha(980,700,52,2);f.forma(bola(490,560,440,96),(236,238,244),12,mancha=.03,beira=.10);f.forma(bola(490,545,352,66),(206,212,224),6,mancha=.03,beira=.05)
    for x,y,r in((170,540,46),(240,574,40),(812,540,46),(744,576,40),(330,592,34),(650,594,34)):f.forma(bola(x,y,r,r*.62),(86,158,70),7,mancha=.08,beira=.2)
    C=(206,122,48)
    f.forma(curva([(236,470),(228,352),(300,240),(430,176),(576,176),(700,250),(756,370),(744,478),(640,540),(490,556),(330,540)],True),C,12,mancha=.12,beira=.30) # corpo
    f.forma(curva([(640,430),(716,330),(826,300),(884,350),(856,440),(760,508),(668,508)],True),(216,132,52),11,mancha=.12,beira=.28) # coxa
    f.forma(curva([(872,330),(930,286),(958,300),(950,326),(966,352),(940,374),(884,372)],True),(248,240,222),9,mancha=.03,beira=.10) # osso
    f.forma(curva([(300,420),(250,330),(300,262),(388,268),(420,340),(376,420)],True),(214,130,52),10,mancha=.12,beira=.26) # asa
    for P,g in(([(420,226),(500,204),(590,216)],13),([(318,300),(350,290),(378,306)],9),([(742,354),(800,330),(840,346)],11)):f.pena(curva(P),g,cor=(250,196,120))
    for P in([(470,300),(520,330),(560,320)],[(560,420),(610,440),(650,424)],[(450,470),(500,486),(548,474)]):f.pena(curva(P),6,cor=(140,72,26))
    Z['frango']=im8(f.pronta())
def galinha(k): # galinha ciscando: k = pé no chão (0) ou jogado para trás (1)
    f=Folha(820,820,60,2);BR=(250,246,236);V=(214,48,40);A=(244,176,54)
    perna=[(420,560),(430,640),(436,720)] if k==0 else [(420,560),(360,620),(238,640)];f.pena(curva(perna),30);f.pena(curva(perna),16,cor=A,afina=False)
    x,y=perna[-1]
    for dx,dy in(((44,12),(6,30),(-40,14)) if k==0 else ((-44,-26),(-50,16),(-14,42))):f.pena(reta([(x,y),(x+dx,y+dy)],False),26,afina=False);f.pena(reta([(x,y),(x+dx,y+dy)],False),13,cor=A,afina=False)
    p2=[(500,560),(512,640),(518,722)];f.pena(curva(p2),30);f.pena(curva(p2),16,cor=A,afina=False);[(f.pena(reta([(518,722),(518+dx,722+dy)],False),26,afina=False),f.pena(reta([(518,722),(518+dx,722+dy)],False),13,cor=A,afina=False)) for dx,dy in((46,12),(6,30),(-40,14))]
    f.forma(curva([(250,420),(150,360),(96,250),(140,214),(196,250),(190,180),(246,170),(290,250),(330,320)],True),(236,228,210),11,mancha=.05,beira=.15) # rabo
    f.forma(curva([(230,430),(290,330),(420,300),(520,270),(560,190),(620,150),(690,176),(704,250),(676,330),(660,440),(600,540),(470,590),(330,566)],True),BR,12,mancha=.04,beira=.12) # corpo
    f.forma(curva([(330,420),(420,380),(510,410),(530,470),(460,520),(370,500)],True),(236,228,210),9,mancha=.05,beira=.14)
    for P in([(380,446),(430,456),(476,446)],[(396,480),(436,488),(470,478)]):f.pena(curva(P),6)
    f.forma(curva([(570,168),(566,110),(604,120),(626,80),(656,118),(694,96),(694,160),(660,176),(610,166)],True),V,9,mancha=.06,beira=.2) # crista
    f.forma(reta([(698,214),(768,238),(700,266)]),A,8,mancha=.05,beira=.15);f.forma(curva([(690,270),(716,300),(704,344),(676,328),(672,286)],True),V,7,mancha=.05,beira=.2);f.forma(bola(650,218,24),(255,255,255),7);f.forma(bola(656,221,10),(20,14,12),0)
    f.pena(reta([(624,184),(672,196)],False),11)
    Z[f'galinha{k}']=im8(f.pronta())
def lentilha(): # tigela de lentilha
    f=Folha(820,560,64,2);f.forma(bola(410,214,330,96),(238,240,246),12,mancha=.03,beira=.08);f.forma(bola(410,220,286,72),(150,96,44),8,mancha=.14,beira=.2);r=np.random.default_rng(5)
    for _ in range(120):
        a,b=r.random()*2*math.pi,math.sqrt(r.random());x,y=410+262*b*math.cos(a),218+58*b*math.sin(a);f.forma(bola(x,y,17,11,r.random()*60-30),(196+int(24*r.random()),146,72),3,mancha=.05,beira=.2)
    f.forma(curva([(82,222),(110,360),(220,476),(410,508),(600,476),(710,360),(738,222),(640,292),(410,318),(180,292)],True),(44,116,176),12,mancha=.06,beira=.2);f.pena(curva([(140,322),(180,400),(250,450)]),12,cor=(150,204,238))
    for x,y in((330,196),(470,232),(400,214)):f.forma(curva([(x,y),(x+26,y-26),(x+52,y-6),(x+28,y+14)],True),(92,170,76),5,mancha=.06,beira=.2)
    Z['lentilha']=im8(f.pronta())
def fone(nome,pinta): # celular com a tela desenhada
    f=Folha(620,1120,66,2);f.forma(caixa(24,20,596,1100,70),(34,32,42),13,mancha=.03,beira=.15);f.forma(caixa(56,66,564,1054,36),(250,246,236),5,mancha=.015,beira=.03);x=np.clip(f.pronta(),0,255);im=Image.fromarray(x.round().astype('uint8'),'RGBA');d=ImageDraw.Draw(im);pinta(im,d);Z[nome]=np.array(im)
def planos(im,d):
    d.rounded_rectangle((60,70,560,150),30,fill=(206,52,46,255));d.text((310,112),'MEUS PLANOS',font=F_('Bangers',62),fill=(255,250,238,255),anchor='mm');d.text((310,232),'2027',font=F_('Bangers',150),fill=(255,206,60,255),anchor='mm',stroke_width=8,stroke_fill=(20,12,10,255));y=350
    for t in('Casar','Emprego novo','Ficar rica','Viajar','Ter um bebê'):
        d.rounded_rectangle((92,y-24,140,y+24),8,fill=(255,255,255,255),outline=(20,12,10,255),width=6);d.line((102,y-2,114,y+12),fill=(40,140,80,255),width=9);d.line((114,y+12,132,y-16),fill=(40,140,80,255),width=9);d.text((164,y),t,font=F_('Kalam-Bold',56),fill=(40,28,24,255),anchor='lm');y+=92
    d.rounded_rectangle((92,836,528,936),40,fill=(44,116,196,255),outline=(20,12,10,255),width=7);d.text((310,888),'POSTADO!',font=F_('Bangers',64),fill=(255,255,255,255),anchor='mm');d.text((310,990),'847 pessoas viram',font=F_('Kalam-Bold',40),fill=(120,100,92,255),anchor='mm')
def ex(im,d,env=1):
    d.rounded_rectangle((60,70,560,168),30,fill=(24,110,92,255));d.ellipse((84,82,156,154),fill=(228,206,176,255),outline=(20,12,10,255),width=5);d.text((178,120),'MEU EX',font=F_('Bangers',64),fill=(255,250,238,255),anchor='lm');d.text((310,236),'última conversa: há 2 anos',font=F_('Kalam-Bold',34),fill=(130,112,104,255),anchor='mm')
    if env:
        d.rounded_rectangle((286,700,536,836),36,fill=(196,240,190,255),outline=(20,12,10,255),width=7);d.text((400,766),'oi :)',font=F_('Kalam-Bold',84),fill=(30,24,22,255),anchor='mm')
    d.rounded_rectangle((84,936,440,1024),42,fill=(255,255,255,255),outline=(20,12,10,255),width=6);d.ellipse((458,930,548,1020),fill=(24,150,110,255),outline=(20,12,10,255),width=6);d.polygon([(486,956),(530,975),(486,994)],fill=(255,255,255,255))
def num(n): # número grande do erro
    f=Folha(300,300,930+n,2);f.forma(bola(150,150,126),(206,46,42),15,mancha=.05,beira=.22);f.pena(curva([(74,124),(98,82),(146,60)]),12,cor=(250,140,126));im=Image.fromarray(im8(f.pronta()),'RGBA');d=ImageDraw.Draw(im);d.text((150,158),str(n),font=F_('Bangers',196),fill=(255,250,238,255),anchor='mm',stroke_width=9,stroke_fill=(20,12,10,255));Z[f'e{n}']=np.array(im)
copo();frango();galinha(0);galinha(1);lentilha();fone('planos',planos);fone('ex',ex);fone('ex0',lambda im,d:ex(im,d,0));[num(n) for n in range(1,6)]
np.savez(o+'/erros.npz',**Z);L=[k for k in Z if not k.startswith(('caco','e2','e3','e4'))]+['caco0','caco1'];T=[]
for k in L:
    a=Z[k].astype('float32');h,w=a.shape[:2];e=min(330/w,330/h);b=cv2.resize(a,(int(w*e),int(h*e)),interpolation=cv2.INTER_AREA);c=np.zeros((340,340,3),'float32');c[:]=(120,170,190);y,x=(340-b.shape[0])//2,(340-b.shape[1])//2;c[y:y+b.shape[0],x:x+b.shape[1]]=c[y:y+b.shape[0],x:x+b.shape[1]]*(1-b[...,3:]/255)+b[...,:3];T.append(c)
while len(T)%5:T.append(np.zeros_like(T[0]))
cv2.imwrite(o+'/ver/pecas.jpg',np.vstack([np.hstack(T[i:i+5]) for i in range(0,len(T),5)]).clip(0,255).astype('uint8')[...,::-1],[1,88]);print('ok',len(Z))
