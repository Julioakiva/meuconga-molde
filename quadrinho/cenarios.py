# cenários e peças grandes: a semente debaixo da terra, a rua de noite, o olho gordo, botões e placa da senha
import sys,math,os,numpy as np,cv2
from PIL import Image
o=sys.argv[1] if len(sys.argv)>1 else '.'
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA,_nuvem
BR=(255,250,240);OURO=(255,205,64);CORAL=(232,104,82);AZUL=(74,132,150);VERDE=(112,158,84)
def grad(h,w,P): # degradê vertical: [(y,cor),…]
    y=np.arange(h);return np.stack([np.interp(y,[p[0] for p in P],[p[1][k] for p in P]) for k in range(3)],1).astype('float32')[:,None].repeat(w,1)
def terra():
    f=Folha(1200,2000,51,1);y=np.mgrid[0:2000,0:1200][0].astype('float32');full=np.ones_like(f.a);S=grad(2000,1200,[(0,(116,60,44)),(420,(206,112,70)),(760,(250,196,118))]);f._poe(S*(1+.05*f.n[...,None]),full);r=np.random.default_rng(3)
    f.forma(bola(600,700,190),(255,226,150),0,mancha=.03,beira=0)
    for c,yy,sd in(((150,84,62),640,1),((112,66,52),700,2)):
        q=np.random.default_rng(sd);P=[(-40,yy+70)]+[(x,yy+q.normal()*26) for x in range(0,1300,150)]+[(1260,2000),(-40,2000)];f.forma(np.vstack([curva(P[:-2]),P[-2:]]),c,5)
    T=[(-40,770)]+[(x,770+r.normal()*9) for x in range(40,1200,90)]+[(1260,770)];C=curva(T);m=f._m(np.vstack([C,[(1260,2040),(-40,2040)]]));G=grad(2000,1200,[(760,(126,76,48)),(1000,(96,56,38)),(1500,(66,38,29)),(2000,(40,23,19))]);d=np.hypot((np.mgrid[0:2000,0:1200][1]-600)/1.0,(y-1180)/1.1);G=G*(1+.62*np.exp(-(d/300)**2))[...,None];f._poe(np.clip(G*(1+.09*f.n+.02*f.fino)[...,None],0,255),m)
    for k in range(3):yy=930+260*k;f.pena(curva([(x,yy+r.normal()*16) for x in range(-20,1260,130)]),4,cor=(52,30,23),afina=False)
    for k in range(34): # pedras
        x,yy=r.random()*1200,860+r.random()*1100
        if math.hypot(x-600,yy-1180)<330:continue
        a=14+r.random()*38;f.forma(bola(x,yy,a,a*(.6+.25*r.random()),r.random()*60-30,18),[(150,118,92),(120,92,74),(172,140,110)][k%3],4.5);f.pena(curva([(x-a*.5,yy-a*.2),(x-a*.1,yy-a*.42),(x+a*.3,yy-a*.32)]),3,cor=(214,186,152))
    for k in range(130):x,yy=r.random()*1200,820+r.random()*1160;f.pena([(x,yy),(x+4+r.random()*9,yy+r.normal()*3)],2.6,cor=(44,26,20))
    for k in range(150): # capim
        x=r.random()*1200;yb=float(np.interp(x,C[:,0],C[:,1]))+4;h=16+r.random()*40;b=r.normal()*14;f.pena(curva([(x,yb),(x+b*.4,yb-h*.6),(x+b,yb-h)],n=6),5,cor=[(74,104,56),(98,128,64),(52,76,44)][k%3])
    f.pena(C,8,afina=False);return np.clip(f.c,0,255)
def planta(murcha=False):
    f=Folha(620,1000,61,2);cx,cy=310,560;r=np.random.default_rng(7);cr=(214,184,138) if not murcha else (120,96,78)
    for a,l in((78,250),(100,300),(122,220),(60,200),(140,170),(90,350)): # raízes
        P=[(cx,cy+60)];an=math.radians(a)
        for k in range(6):P.append((P[-1][0]+l/6*math.cos(an)+r.normal()*9,P[-1][1]+l/6*math.sin(an)));an+=r.normal()*.22
        C=curva(P);f.pena(C,15,cor=TINTA);f.pena(C,8,cor=cr)
        for k in(2,4):q=P[k];f.pena(curva([q,(q[0]+(-1)**k*22,q[1]+16),(q[0]+(-1)**k*34,q[1]+40)]),5,cor=cr)
    if not murcha:C=curva([(cx,cy-70),(cx-14,cy-190),(cx+16,cy-310),(cx+4,cy-390)]);vd,fo=(126,164,82),((122,176,84),(100,152,72));LF=[((cx+4,cy-384),-52,190),((cx+6,cy-380),-132,176),((cx+6,cy-250),-24,110)]
    else:C=curva([(cx,cy-70),(cx-6,cy-190),(cx+30,cy-280),(cx+96,cy-300),(cx+138,cy-236)]);vd,fo=(128,112,70),((142,112,66),(118,90,56));LF=[((cx+138,cy-236),84,170),((cx+124,cy-262),44,120),((cx+4,cy-220),112,100)]
    f.pena(C,30,afina=False);f.pena(C,18,cor=vd,afina=False)
    for k,((x,y),g,l) in enumerate(LF): # folhas
        a=math.radians(g);T=lambda P:[(x+(u*math.cos(a)-v*math.sin(a))*l,y+(u*math.sin(a)+v*math.cos(a))*l) for u,v in P];w=.30 if not murcha else .19
        f.forma(curva(T([(0,0),(.25,-w),(.62,-w*.95),(1,0),(.66,w*.82),(.28,w*.78)]),True),fo[k%2],6.5);f.pena(curva(T([(.03,0),(.5,-.02),(.92,0)])),4)
        for u in(.3,.5,.7):f.pena(T([(u,-.01),(u+.12,-w*.6)]),2.8);f.pena(T([(u,-.01),(u+.12,w*.5)]),2.8)
    sem=curva([(cx-6,cy-104),(cx+58,cy-70),(cx+84,cy+4),(cx+52,cy+78),(cx-4,cy+100),(cx-62,cy+74),(cx-84,cy),(cx-58,cy-72)],True);m=f.forma(sem,(226,158,72) if not murcha else (128,98,76),9,mancha=.09,beira=.3);f.hachura(m*f._m(caixa(cx+22,cy-100,cx+100,cy+110)),58,11,2.6,.6)
    f.pena(curva([(cx-44,cy-40),(cx-54,cy+4),(cx-38,cy+44)]),9,cor=(255,226,160) if not murcha else (164,136,112));f.pena(curva([(cx+4,cy-96),(cx+20,cy-40),(cx+6,cy+20),(cx+16,cy+80)]),4.5);return f.pronta()
def semente(): # só a semente, na mesma posição da planta
    f=Folha(620,1000,61,2);cx,cy=310,560;sem=curva([(cx-6,cy-104),(cx+58,cy-70),(cx+84,cy+4),(cx+52,cy+78),(cx-4,cy+100),(cx-62,cy+74),(cx-84,cy),(cx-58,cy-72)],True);m=f.forma(sem,(226,158,72),9,mancha=.09,beira=.3);f.hachura(m*f._m(caixa(cx+22,cy-100,cx+100,cy+110)),58,11,2.6,.6);f.pena(curva([(cx-44,cy-40),(cx-54,cy+4),(cx-38,cy+44)]),9,cor=(255,226,160));f.pena(curva([(cx+4,cy-96),(cx+20,cy-40),(cx+6,cy+20),(cx+16,cy+80)]),4.5);return f.pronta()
def rua():
    W=1700;f=Folha(W,1920,71,1);f._poe(grad(1920,W,[(0,(22,24,46)),(760,(52,44,74)),(1180,(120,74,78))])*(1+.05*f.n[...,None]),np.ones_like(f.a));r=np.random.default_rng(12)
    for k in range(90):x,y=r.random()*W,r.random()*760;a=1.5+r.random()*2.6;f._poe((250,232,190),f._m(bola(x,y,a)))
    x=-60;k=0
    while x<W: # casas do morro, lá atrás
        w=90+r.random()*90;h=120+r.random()*230;y=1120-h;f.forma(reta([(x,y),(x+w,y+r.normal()*8),(x+w,1240),(x,1240)]),(58,42,60),4,mancha=.05)
        for j in range(2):
            if r.random()<.55:f.forma(caixa(x+16+j*w*.42,y+30,x+16+j*w*.42+w*.2,y+30+w*.26),(250,196,96),3,beira=0)
        x+=w*.92
    x=-80
    while x<W: # casas da rua
        w=250+r.random()*130;h=330+r.random()*170;y=1420-h;c=[(70,46,52),(58,44,62),(80,52,48)][k%3];f.forma(reta([(x,y),(x+w,y),(x+w,1440),(x,1440)]),c,7,mancha=.07);f.forma(reta([(x-14,y+10),(x+w*.5,y-70-r.random()*30),(x+w+14,y+10)]),(44,28,34),7)
        f.forma(caixa(x+w*.14,y+90,x+w*.42,y+210),(250,190,90) if k%2==0 else (40,30,42),6,beira=.2);f.pena([(x+w*.28,y+90),(x+w*.28,y+210)],5);f.pena([(x+w*.14,y+150),(x+w*.42,y+150)],5);f.forma(caixa(x+w*.58,1420-180,x+w*.84,1436),(46,30,34),6);x+=w+6;k+=1
    f.forma(reta([(-40,1430),(W+40,1430),(W+40,1960),(-40,1960)]),(74,54,60),7,mancha=.08);f.pena([(-20,1520),(W+20,1520)],6,afina=False)
    for y in range(1560,1920,58):
        for x in range(-40,W,150):xx=x+(75 if (y//58)%2 else 0);f.pena(curva([(xx,y),(xx+60,y-7+r.normal()*3),(xx+128,y)]),3.4,cor=(44,30,34))
    for x in(330,1250): # postes
        f.forma(caixa(x-9,760,x+9,1470),(34,24,28),4);f.pena(curva([(x,790),(x+40,740),(x+92,742)]),13,afina=False);f.forma(curva([(x+62,744),(x+92,722),(x+122,744),(x+116,776),(x+68,776)],True),(255,220,130),6)
    return np.clip(f.c,0,255)
def lua():
    f=Folha(260,260,73,2);f.forma(bola(130,130,92),(252,236,194),0,mancha=.06,beira=.10);f.forma(bola(104,108,20),(234,212,164),0,mancha=.05,beira=0);f.forma(bola(158,150,28),(236,216,170),0,mancha=.05,beira=0);f.forma(bola(148,88,11),(236,216,170),0,mancha=.05,beira=0);return f.pronta()
def buraco(): # cova aberta; o ponto (320,640) é o lugar da semente
    f=Folha(640,900,63,2);r=np.random.default_rng(9);E=curva([(96,222),(150,286),(158,372),(186,470),(176,566),(206,672),(268,752),(330,770),(398,744),(446,660),(456,560),(446,462),(478,368),(488,282),(546,222)]);P=np.vstack([E,[(546,214),(96,214)]]);m=f._m(P);y=np.mgrid[0:f.a.shape[0],0:f.a.shape[1]][0].astype('float32')/2;G=np.array([74,44,31],'float32')*(1-.52*np.clip((y-214)/520,0,1))[...,None]
    f._poe(np.clip(G*(1+.12*f.n+.03*f.fino)[...,None],0,255),m)
    for k in range(26):x,yy=190+r.random()*260,300+r.random()*400;f.pena(curva([(x,yy),(x+12+r.random()*16,yy-4+r.normal()*3)],n=5),3,cor=(38,22,17))
    f.pena(E,10,afina=False)
    for lado,P in((-1,[(-6,232),(30,196),(66,176),(104,170),(140,192),(168,236),(120,250),(50,250)]),(1,[(476,236),(500,194),(540,168),(582,176),(616,202),(650,234),(590,250),(520,250)])): # montinhos de terra
        f.forma(curva(P,True),(132,82,54),8,mancha=.12)
        for k in range(7):x=(20+r.random()*120) if lado<0 else (500+r.random()*120);f.forma(bola(x,214+r.random()*24,6+r.random()*5),(104,64,42),3)
    return f.pronta()
def olho():
    f=Folha(940,560,81,2);E=curva([(40,300),(190,150),(430,84),(680,122),(900,290),(720,418),(460,478),(200,430)],True);m=f.forma(E,(244,232,206),0,mancha=.05,beira=.0);d=cv2.distanceTransform((m>.5).astype('uint8'),cv2.DIST_L2,5)/2;f._poe((188,120,84),m*np.exp(-d/34)*.8);r=np.random.default_rng(4)
    for k in range(26):
        a=r.random()*6.28;x,y=470+430*math.cos(a),285+190*math.sin(a);P=[(x,y)]
        for j in range(4):P.append((P[-1][0]+(470-P[-1][0])*.13+r.normal()*9,P[-1][1]+(285-P[-1][1])*.13+r.normal()*9))
        g=Folha(940,560,82,2);g.pena(curva(P),3,cor=(178,52,44));f._poe((178,52,44),g.a*m)
    ir=f._m(bola(470,282,172))*m;f.tinta(ir,(150,146,54),.12,.45)
    for k in range(90):a=k/90*6.283+r.normal()*.02;r0,r1=78+r.random()*16,130+r.random()*34;g=[(470+r0*math.cos(a),282+r0*math.sin(a)),(470+r1*math.cos(a),282+r1*math.sin(a))];f.pena(g,4,cor=(74,70,24) if k%2 else (222,200,96))
    g=Folha(940,560,83,2);g.pena(bola(470,282,172),12,True);f._poe(TINTA,g.a*m);f.forma(bola(470,282,84),(16,10,12),0);f.forma(bola(420,226,34,26,-24),(255,255,250),0,mancha=0,beira=0);f.forma(bola(530,340,13),(255,255,250),0,mancha=0,beira=0)
    f.pena(E,17,True);f.pena(curva([(20,250),(180,96),(430,28),(700,66),(916,232)]),13);f.pena(curva([(180,486),(460,536),(720,474)]),9)
    for x,y,dx,dy in((190,150,-52,-70),(300,112,-34,-82),(430,86,-8,-86),(560,92,18,-84),(690,126,46,-76),(800,196,64,-58)):f.pena(curva([(x,y),(x+dx*.6,y+dy*.7),(x+dx,y+dy)]),15)
    return f.pronta()
def botao(t,cor,ok=False,tc=BR):
    f=Folha(470,150,90,2);f.forma(caixa(14,14,456,132,40),cor,8);f.letra(t,235 if not ok else 206,76,76,tc,borda=4 if tc==BR else 0,cb=TINTA)
    if ok:f.pena(curva([(366,76),(388,98),(428,48)]),14,afina=False)
    return f.pronta()
def senha(n):
    f=Folha(330,330,95,2);f.pena(curva([(60,96),(165,10),(270,96)]),7,afina=False);f.forma(bola(165,14,10),(60,40,30),4);m=f.forma(caixa(14,92,316,316,10),(168,108,62),9,mancha=.1)
    for y in(150,214,268):f.pena(curva([(24,y),(110,y+6),(210,y-5),(306,y+3)]),3,cor=(112,68,38))
    f.letra('SENHA',165,140,62,BR,borda=5,cb=TINTA);f.letra(str(n),165,236,140,OURO,borda=7,cb=TINTA);return f.pronta()
def balao():
    f=Folha(210,200,97,2);f.forma(curva([(105,20),(170,36),(190,86),(166,134),(112,148),(78,146),(40,178),(48,132),(20,90),(42,38)],True),BR,9);[f.forma(bola(x,86,11),TINTA,0) for x in(68,105,142)];return f.pronta()
_a=o+'/cenarios.npz';VER='4'
if os.path.exists(_a) and str(np.load(_a)['ver'])==VER:_z=np.load(_a);CE={k:(_z[k] if k in('terra','rua') else _z[k].astype('float32')) for k in _z.files if k!='ver'}
else:
    from multiprocessing import Pool
    T=[('terra',terra,()),('rua',rua,()),('planta',planta,()),('murcha',planta,(True,)),('semente',semente,()),('lua',lua,()),('buraco',buraco,()),('olho',olho,()),('seguir',botao,('SEGUIR',AZUL)),('seguindo',botao,('SEGUINDO',(206,196,180),True,TINTA)),('senha1',senha,(1,)),('senha2',senha,(2,)),('balao',balao,())]
    with Pool(4) as p:R=[p.apply_async(f,a) for _,f,a in T];CE={n:r.get() for (n,_,_),r in zip(T,R)}
    np.savez(_a,ver=VER,**{k:np.clip(v,0,255).round().astype('uint8') for k,v in CE.items()});CE={k:(np.clip(v,0,255).round().astype('uint8') if k in('terra','rua') else v) for k,v in CE.items()}
if __name__=='__main__':
    P=Image.new('RGB',(1900,1000),(130,76,48));P.paste(Image.fromarray(CE['terra']).resize((540,900),Image.LANCZOS),(5,5));P.paste(Image.fromarray(CE['rua']).resize((797,900),Image.LANCZOS),(550,5));tl=np.zeros((1000,545,3),'float32');tl[:]=(130,76,48)
    cola(tl,CE['planta'],120,230,.42);cola(tl,CE['murcha'],330,230,.42);cola(tl,CE['semente'],480,230,.42);cola(tl,CE['olho'],270,600,.5);cola(tl,CE['seguir'],110,790,.42);cola(tl,CE['seguindo'],330,790,.42);cola(tl,CE['senha1'],80,910,.45);cola(tl,CE['senha2'],240,910,.45);cola(tl,CE['balao'],400,910,.6);cola(tl,CE['buraco'],470,820,.30);cola(tl,CE['lua'],60,700,.4);P.paste(Image.fromarray(tl.clip(0,255).astype('uint8')),(1352,0));P.save(o+'/cenarios.jpg',quality=92)
