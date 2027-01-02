# peças de "Olha bem pra essa vela": a vela grande, o pires, a folha da janela, os carimbos, os balões da cabeça longe, o fósforo e a ruiva com o papel do pedido
import sys,math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
o=sys.argv[1] if len(sys.argv)>1 else '.';sys.path.insert(0,o)
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA,_nuvem
FT=lambda n,t:ImageFont.truetype(f'{o}/fontes/{n}.ttf',int(t))
def vela(acesa=1): # corpo da vela, 520x1240; topo do pavio em (260,~96); a base encosta em y=1196
    w,h=520,1240;f=Folha(w,h,31,2);cx=260;rx=186;Y0,Y1=150,1176
    P=[(cx-rx,Y0)]+[(cx-rx+2*math.sin(k*.9),Y0+k*(Y1-Y0)/12) for k in range(1,12)]+[(cx+rx*math.cos(a),Y1+34*math.sin(a)) for a in np.linspace(math.pi,0,16)]+[(cx+rx-2*math.sin(k*1.1),Y1-k*(Y1-Y0)/12) for k in range(1,12)]+[(cx+rx,Y0)]+[(cx+rx*math.cos(a),Y0-40*math.sin(a)) for a in np.linspace(0,math.pi,16)][1:-1]
    P=np.array(P);yy,xx=np.mgrid[0:h*2,0:w*2].astype('float32')/2;u=(xx-cx)/rx;luz=1.0-.20*np.clip(u-.05,0,1)**1.5-.10*np.clip(-u-.55,0,1)
    m=f.forma(P,(250,238,214) if acesa else (232,226,214),12,mancha=.02,beira=.10,luz=luz,treme=.5)
    if acesa: # a cera perto da chama fica cheia de luz
        g=np.exp(-((yy-Y0+20)/210.)**2)*np.clip((yy-60)/60,0,1)*m;f._poe((255,206,112),np.clip(g*.72,0,1))
    s=f._m([(cx+rx*.52,Y0+40),(cx+rx+6,Y0+20),(cx+rx+6,Y1+30),(cx+rx*.40,Y1+30)])*m;f.hachura(s,62,17,2.6,.34,(120,84,60))
    # boca da vela: cera derretida com a beira torta
    b=f._m(bola(cx,Y0,rx-10,33));f.tinta(b,(255,226,150) if acesa else (222,214,198),.02,.10);f.pena(bola(cx,Y0,rx-10,33),7,True,cor=(150,104,60) if acesa else (120,104,92));i=f._m(bola(cx,Y0+3,rx-46,20));f.tinta(i,(255,244,204) if acesa else (206,198,184),.01,.05)
    f.pena(curva([(cx-120,Y0+6),(cx-60,Y0+17),(cx+10,Y0+19)]),5,cor=(255,255,240))
    # pingos antigos, curtos
    for x,l,r in((cx-150,150,20),(cx+112,96,17),(cx-70,64,15)):
        q=curva([(x-r,Y0+22),(x-r*.8,Y0+l*.5),(x-r*1.15,Y0+l),(x,Y0+l+r*1.2),(x+r*1.15,Y0+l),(x+r*.8,Y0+l*.5),(x+r,Y0+22)],False,8);f.tinta(f._m(q),(255,240,206) if acesa else (238,232,220),.02,.10);f.pena(q,7,afina=False);f.pena(curva([(x-r*.45,Y0+l*.55),(x-r*.55,Y0+l*.9)]),4,cor=(255,255,246))
    # pavio
    f.pena(curva([(cx,Y0+4),(cx-3,Y0-26),(cx+3,Y0-54)]),15,cor=(46,30,26),afina=False);f.pena(curva([(cx+1,Y0-34),(cx+3,Y0-54)]),11,cor=(255,120,40) if acesa else (30,20,20),afina=False)
    return f.pronta()
def pires():
    w,h=760,230;f=Folha(w,h,37,2);f.forma(bola(380,118,350,86),(236,232,226),12,mancha=.02,beira=.16);f.pena(bola(380,112,318,72),7,True,cor=(70,118,176));m=f._m(bola(380,108,236,48));f.tinta(m,(214,206,200),.03,.16);f.pena(bola(380,108,236,48),5,True,cor=(150,138,130));f.pena(curva([(90,120),(130,160),(220,182)]),6,cor=(255,255,255));return f.pronta()
def folha(): # folha de madeira da janela, vista de frente (fechada): 420x1100
    w,h=420,1100;f=Folha(w,h,41,2);m=f.forma(caixa(12,12,w-12,h-12),(112,66,40),14,mancha=.12,beira=.18)
    for x in(82,150,218,286,352):f.pena([(x,16),(x+2,h*.5),(x,h-16)],7,treme=1.4,afina=False)
    for k in range(34):r=f.r;x,y=30+r.random()*(w-80),40+r.random()*(h-180);f.pena(curva([(x,y),(x+4*r.normal(),y+50),(x+3*r.normal(),y+90+50*r.random())]),2.6,cor=(70,38,24))
    for y in(150,h-240):f.forma(caixa(6,y,w-6,y+86),(96,54,34),12,mancha=.10,beira=.18);[f.forma(bola(x,y+43,9),(60,40,32),4) for x in(48,w-48)]
    f.hachura(f._m(caixa(w-110,14,w-14,h-14)),64,16,2.4,.35);return f.pronta()
def carimbo(txt,cor,tam=190): # carimbo de borracha: moldura dupla, tinta falhada
    ft=FT('Bangers',tam*2);d=ImageDraw.Draw(Image.new('L',(9,9)));tw=d.textlength(txt,font=ft);w,h=int(tw/2)+130,int(tam*1.55)+20;im=Image.new('L',(w*2,h*2),0);d=ImageDraw.Draw(im);d.rounded_rectangle([12,12,w*2-12,h*2-12],56,outline=255,width=26);d.rounded_rectangle([54,54,w*2-54,h*2-54],36,outline=255,width=8);d.text((w,h+8),txt,font=ft,fill=255,anchor='mm')
    a=np.asarray(im).astype('float32')/255;n=_nuvem(5,h*2,w*2,(26,9,4,2));a*=np.clip(1.25-.55*np.clip(n-.9,0,2),.25,1);q=np.dstack([np.array(cor,'float32')*a[...,None],a*255]).astype('float32');return cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA)
def balao(n): # nuvem de pensamento com o que distrai
    w,h=440,400;f=Folha(w,h,50+n,2);a=np.linspace(0,2*math.pi,160,endpoint=False);r=1+.085*np.abs(np.sin(a*4.5));f.forma(np.stack([220+178*r*np.cos(a),196+150*r*np.sin(a)],1),(250,250,252),12,mancha=.02,beira=.12)
    if n==0: # celular com aviso
        f.forma(caixa(158,88,282,308,22),(38,42,58),9);f.forma(caixa(172,112,268,280,6),(96,176,226),5,mancha=.05)
        for y,l in((140,70),(168,54),(196,64)):f.pena([(186,y),(186+l,y)],10,cor=(255,255,255),afina=False)
        f.forma(bola(284,96,34),(214,48,44),8);f.letra('9',284,99,50,(255,255,255))
    if n==1: # relógio
        f.forma(bola(220,196,104),(255,246,220),12);[f.pena([(220+88*math.cos(b),196+88*math.sin(b)),(220+72*math.cos(b),196+72*math.sin(b))],8,afina=False) for b in np.linspace(0,2*math.pi,12,endpoint=False)];f.pena([(220,196),(220,128)],12,afina=False);f.pena([(220,196),(268,224)],12,cor=(206,46,42),afina=False);f.forma(bola(220,196,10),TINTA,0)
    if n==2: # conta para pagar
        f.forma(reta([(142,92),(300,84),(306,306),(146,312)],True,12),(255,252,240),9,mancha=.02);f.letra('CONTA',224,128,56,(206,46,42));f.letra('R$',224,206,86,(38,60,110));[f.pena([(168,y),(282,y-3)],6,cor=(150,160,180),afina=False) for y in(256,282)]
    return f.pronta()
def fosforo(): # palito comprido; a cabeça em (60,60)
    w,h=1100,140;f=Folha(w,h,61,2);f.forma(reta([(66,52),(1090,48),(1090,88),(66,84)],True,24),(232,196,140),9,mancha=.06,beira=.2);f.pena([(120,76),(1060,74)],4,cor=(176,130,84),afina=False);f.forma(bola(60,68,44,30),(176,44,34),9,mancha=.08,beira=.25);f.pena(curva([(36,60),(52,50),(72,50)]),5,cor=(240,130,110));return f.pronta()
if __name__=='__main__':
    G=dict(corpo=vela(1),apagada=vela(0),pires=pires(),folha=folha(),aceito=carimbo('ACEITO',(24,128,66)),dificil=carimbo('DIFÍCIL',(200,52,36)),bal0=balao(0),bal1=balao(1),bal2=balao(2),fosforo=fosforo())
    import pecas_canela as PC
    a=PC.ruiva(PC.pedido(2));G['limpo0'],G['limpo1']=a[0],a[1]
    G={k:np.clip(v,0,255).round().astype('uint8') for k,v in G.items()};np.savez_compressed(o+'/vela.npz',**G)
    tl=np.zeros((1300,2700,3),'float32');tl[:]=(96,110,130)
    for k,x,y,s in(('corpo',260,650,1),('apagada',760,650,1),('pires',1300,160,.8),('folha',1200,800,.8),('aceito',1800,160,.8),('dificil',2350,160,.8),('bal0',1650,480,.8),('bal1',2020,480,.8),('bal2',2400,480,.8),('fosforo',2050,760,1),('limpo0',1700,1060,.42),('limpo1',2250,1060,.42)):cola(tl,G[k].astype('float32'),x,y,s)
    cv2.imwrite(o+'/ver/pecas.jpg',cv2.resize(tl[...,::-1],None,fx=.68,fy=.68,interpolation=cv2.INTER_AREA).clip(0,255).astype('uint8'),[1,90]);print({k:v.shape for k,v in G.items()})
