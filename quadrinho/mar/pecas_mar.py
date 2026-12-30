# peças do vídeo do mar: caras do moço, a sala em Minas, os morros, a casinha, alfinete, balão, coração, peixinho
import sys,math,os,numpy as np,cv2
o=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__));sys.argv=[sys.argv[0],o];sys.path.insert(0,o)
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA,_nuvem
SC='/tmp/claude-0/s/549310663634/scratchpad/'
# ---------- caras do moço: a mesma figura, com sobrancelha e boca puxadas ----------
def puxa(im,L,lupa=()): # L = (x,y,dx,dy,raio): empurra o desenho em volta do ponto; lupa = (x,y,raio,quanto aumenta)
    h,w=im.shape[:2];y0,y1,x0,x1=90,520,240,640;yy,xx=np.mgrid[y0:y1,x0:x1].astype('float32');dx=np.zeros_like(xx);dy=np.zeros_like(xx)
    for x,y,a,b,r in L:g=np.exp(-((xx-x)**2+(yy-y)**2)/(2*r*r));dx+=a*g;dy+=b*g
    for x,y,r,k in lupa:g=np.exp(-((xx-x)**2+(yy-y)**2)/(2*r*r));dx+=(xx-x)*k*g;dy+=(yy-y)*k*g
    q=im.copy();q[y0:y1,x0:x1]=cv2.remap(im,xx-dx,yy-dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);return q
TRISTE=[(404,206,0,-13,15),(466,206,0,-13,15),(350,220,0,8,15),(520,220,0,8,15),(374,338,3,15,17),(496,338,-3,15,17),(435,342,0,-5,20),(350,318,0,6,14),(520,318,0,6,14)]
SUSTO=[(352,226,0,-11,15),(376,212,0,-11,15),(400,207,0,-10,15),(518,226,0,-11,15),(494,212,0,-11,15),(470,207,0,-10,15),(435,392,0,12,34),(374,338,6,3,18),(496,338,-6,3,18)]
def limpa(im): # tira os borrões da gola e das mãos e refaz a linha da gola
    q=im.astype('float32').copy();yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]].astype('float32')
    def remenda(P,dx): # copia as listras da mesma altura, dx para o lado
        m=np.zeros(im.shape[:2],'uint8');cv2.fillPoly(m,[np.round(np.array(P)*16).astype('int32')],255,cv2.LINE_AA,4);m=(cv2.GaussianBlur(m,(0,0),1.6).astype('float32')/255)[...,None];r=np.roll(q,-dx,1);q[:]=q*(1-m)+r*m
    el=lambda x,y,a,b:[(x+a*math.cos(k/24*6.283),y+b*math.sin(k/24*6.283)) for k in range(24)]
    remenda(el(326,562,33,19),-112);remenda(el(553,562,33,19),-339);remenda([(326,758),(363,758),(352,782),(335,806),(326,806)],-60);remenda([(537,726),(561,726),(561,773),(549,769),(531,752)],-40)
    A=np.zeros(im.shape[:2],'uint8')
    for P in([(290,580),(312,573),(334,571),(354,576)],[(588,579),(570,573),(548,572),(527,577)]):cv2.polylines(A,[np.round(curva(P,False,10)*16).astype('int32')],False,255,4,cv2.LINE_AA,4)
    A=(cv2.GaussianBlur(A,(0,0),.7).astype('float32')/255)[...,None];q[...,:3]=q[...,:3]*(1-A)+np.array(TINTA,'float32')*A;return np.clip(q,0,255).round().astype('uint8')
def olhos(im,dx,dy,cy=233): # olhos bem abertos, desenhados a traço; (dx,dy) = para onde olha
    q=im.astype('float32').copy();K=6
    for cx,l in((384,-1),(487,1)):
        x0,y0,n=cx-60,cy-60,120;B=cv2.resize(q[y0:y0+n,x0:x0+n,:3],None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC);f=lambda P:np.round(np.array([((x-x0)*K,(y-y0)*K) for x,y in P])*16).astype('int32')
        cima=curva([(cx+l*34,cy+5),(cx+l*22,cy-14),(cx,cy-22),(cx-l*20,cy-14),(cx-l*32,cy+6)],False,12);baixo=curva([(cx-l*32,cy+6),(cx-l*16,cy+16),(cx+l*4,cy+18),(cx+l*24,cy+13),(cx+l*34,cy+5)],False,12);M=np.zeros(B.shape[:2],'uint8');cv2.fillPoly(M,[f(np.r_[cima,baixo])],255,cv2.LINE_AA,4);m=(M.astype('float32')/255)[...,None]
        G=np.empty_like(B);G[:]=(250,247,240);v=np.linspace(-60,60,B.shape[0],dtype='float32')[:,None,None];G*=1-.26*np.clip((-6-v)/14,0,1);c=(int((60+dx)*K*16),int((60+dy)*K*16))
        for r,k in((14.5,TINTA),(12.4,(112,68,36)),(6.8,(16,10,8))):cv2.circle(G,c,int(r*K*16),k,-1,cv2.LINE_AA,4)
        cv2.circle(G,(c[0]-int(4.5*K*16),c[1]-int(5*K*16)),int(3.4*K*16),(255,255,255),-1,cv2.LINE_AA,4);B=B*(1-m)+G*m
        cv2.polylines(B,[f(cima)],False,TINTA,int(5.6*K),cv2.LINE_AA,4);cv2.polylines(B,[f(baixo)],False,TINTA,int(2.4*K),cv2.LINE_AA,4);q[y0:y0+n,x0:x0+n,:3]=cv2.resize(B,(n,n),interpolation=cv2.INTER_AREA)
    return np.clip(q,0,255).round().astype('uint8')
def caras():
    p=np.load(SC+'tia/passantes.npz');Z={}
    for b in(0,1):
        q=limpa(p[f'c1{b}']);Z[f'nor{b}']=q;Z[f'tri{b}']=puxa(q,TRISTE,((380,238,17,.16),(488,238,17,.16)));e=puxa(q,SUSTO,((380,240,19,.30),(488,240,19,.30)));Z[f'sus{b}']=olhos(e,0,-1);Z[f'lad{b}']=olhos(e,10,3);Z[f'esq{b}']=olhos(e,-10,0)
    return Z
def respingo_(k): # coroa de água, inteira (nada cortado nas beiras)
    r=np.random.default_rng(410+k);W,H=2000,1150;f=Folha(W,H,216+k,1);J=[]
    for j in range(11):a=math.radians(196+148*j/10+9*(r.random()-.5));J.append((a,(560+230*r.random())*(1 if j%2 else .74),.34*(r.random()-.5)))
    def massa(s_,grosso):
        m=np.zeros((H,W),'uint8');cv2.ellipse(m,(1000,900),(int(330*s_),int(120*s_)),0,0,360,255,-1,cv2.LINE_AA)
        for a,R,c in J:
            for q in np.linspace(0,1,40):b=a+c*q*q;x,y=1000+R*s_*q*math.cos(b)*1.12,900+R*s_*q*math.sin(b);cv2.circle(m,(int(x*16),int(y*16)),int(max(9,(74*(1-q)**1.25+15+(16*math.exp(-((q-.97)/.06)**2)))*grosso)*16),255,-1,cv2.LINE_AA,4)
        m=cv2.GaussianBlur(m,(0,0),7).astype('float32');return np.clip((m-118)/14,0,1)
    A,B,C_=massa(1,1),massa(.86,.70),massa(.62,.52);el=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n));f._poe(TINTA,cv2.GaussianBlur(cv2.dilate(A,el(13)),(0,0),1));f.tinta(A,(112,146,176),.07,.16);f.tinta(B,(188,210,226),.05,.06);f.tinta(C_,(250,252,254),.02,0)
    for _ in range(26):a=math.radians(198+144*r.random());R=560+300*r.random();q=9+17*r.random();f.forma(bola(1000+R*math.cos(a)*1.1,900+R*math.sin(a),q*.8,q,n=16),(214,230,242),6,mancha=.03,beira=.12)
    return f.pronta()
# ---------- a sala, com a janela vazada ----------
JAN=(96,372,520,812)
def sala():
    f=Folha(1080,1920,5,1);f.forma(caixa(-40,-40,1120,1330),(250,218,150),0,mancha=.05,beira=0)
    for x in range(-20,1120,92):f.pena([(x,-20),(x,1300)],20,cor=(244,206,132),afina=False,treme=.2)
    f.forma(caixa(-40,1330,1120,1960),(186,120,70),0,mancha=.06,beira=0)
    for y in(1392,1476,1582,1716,1872):f.pena([(-20,y),(1100,y+3)],6,cor=(130,78,42),afina=False)
    for k,(y0,y1) in enumerate(((1340,1392),(1392,1476),(1476,1582),(1582,1716),(1716,1872))):
        for x in range(-100+130*(k%2),1180,360):f.pena([(x+20*k,y0+4),(x+20*k-8,y1-4)],5,cor=(130,78,42),afina=False)
    f.forma(caixa(-40,1284,1120,1340),(246,242,230),10,mancha=.03,beira=.08)
    x0,y0,x1,y1=JAN;f.forma(caixa(x0-34,y0-34,x1+34,y1+34,6),(250,246,236),11,mancha=.03,beira=.08);f.forma(caixa(x0-58,y1+30,x1+58,y1+70,6),(236,226,206),10,mancha=.03,beira=.08)
    # sofá
    f.forma(curva([(660,930),(700,884),(900,872),(1140,880),(1160,1240),(660,1240)],True),(214,92,74),12,beira=.18);f.forma(caixa(640,1110,1160,1250,40),(230,112,90),12,beira=.16);f.forma(curva([(592,1040),(640,1010),(692,1030),(700,1290),(600,1296),(584,1180)],True),(204,82,66),12,beira=.18);f.pena([(920,1112),(920,1244)],8);[f.forma(caixa(x,1290,x+34,1340,6),(96,62,40),9) for x in(626,1040)]
    f.forma(curva([(760,980),(900,960),(930,1090),(800,1116)],True),(96,164,206),10,beira=.16);f.pena([(800,1010),(880,1000)],7,cor=(240,248,255));f.pena([(812,1056),(892,1042)],7,cor=(240,248,255))
    # quadro com um queijo de Minas
    f.forma(caixa(704,430,980,690,8),(150,96,52),12,beira=.18);f.forma(caixa(732,458,952,662,4),(236,246,240),8,mancha=.04,beira=.10);f.forma(curva([(764,560),(790,520),(890,516),(922,552),(920,606),(890,632),(792,634),(764,608)],True),(255,246,214),8,beira=.14);f.pena(curva([(764,562),(800,584),(886,584),(922,554)]),6);f.forma(reta([(842,586),(894,574),(898,626),(844,634)]),(255,238,180),6,beira=.1);[f.forma(bola(x,y,r),(236,214,150),4) for x,y,r in((800,606,8),(824,616,5),(866,604,6))]
    im=f.pronta().astype('float32');m=np.zeros((1920,1080),'uint8');cv2.rectangle(m,(x0,y0),(x1,y1),255,-1);m=(m.astype('float32')/255)[...,None];im*=1-m
    # travessas da janela
    g=Folha(1080,1920,6,1);xm,ym=(x0+x1)/2,(y0+y1)/2;g.forma(caixa(xm-13,y0-6,xm+13,y1+6),(250,246,236),9,mancha=.02,beira=.05);g.forma(caixa(x0-6,ym-13,x1+6,ym+13),(250,246,236),9,mancha=.02,beira=.05);g.pena(caixa(x0,y0,x1,y1),10,True)
    for sx in(-1,1): # cortina
        X=lambda u:(xm+sx*u);g.forma(curva([(X(300),y0-70),(X(150),y0-70),(X(140),y0+110),(X(176),y0+290),(X(210),y1+60),(X(300),y1+66)],True),(108,178,222),11,beira=.18);[g.pena(curva([(X(u),y0-60),(X(u+10),y0+120),(X(u+26),y1+50)]),6,cor=(60,124,172)) for u in(196,236,270)]
    g.forma(caixa(x0-110,y0-96,x1+110,y0-66,12),(150,96,52),10,beira=.14);c=g.pronta().astype('float32');a=c[...,3:]/255;im=im*(1-a)+c;return im
# ---------- mar de morros ----------
def morro(seed,cor,P,arv=0,w=1500,h=900):
    f=Folha(w,h,seed,1);r=np.random.default_rng(seed);m=f.forma([tuple(p) for p in curva(P)]+[(w+60,h+60),(-60,h+60)],cor,12,mancha=.08,beira=.20)
    for _ in range(9): # curvas de capim
        x=r.random()*w;y=h*.45+r.random()*h*.5;f.pena(curva([(x-90,y+10),(x-20,y-12),(x+70,y+6)]),5,cor=tuple(int(c*.72) for c in cor))
    q=curva(P)
    for _ in range(arv):
        x,y=q[int(r.integers(4,len(q)-4))];y+=20+90*r.random();s=.7+.6*r.random();f.forma(caixa(x-5*s,y-20*s,x+5*s,y+10*s),(110,70,40),5);f.forma(bola(x,y-52*s,34*s,40*s),tuple(int(c*.80) for c in cor),7,beira=.22)
    return f.pronta()
def casinha():
    f=Folha(420,400,31,2);f.forma(caixa(80,190,340,370),(252,246,232),10,mancha=.04,beira=.12);f.forma(reta([(50,200),(120,96),(300,96),(370,200)]),(206,92,58),11,beira=.18);[f.pena([(120+30*k-4*k,104),(92+48*k,192)],5,cor=(150,58,36)) for k in range(1,6)];f.forma(caixa(110,246,176,370,4),(66,120,170),8,beira=.14);f.forma(caixa(214,240,306,314,4),(255,222,120),8,mancha=.03,beira=.08);f.pena([(260,242),(260,312)],7);f.pena([(216,277),(304,277)],7);f.forma(caixa(262,60,292,112),(190,120,90),8,beira=.14);return f.pronta()
def igreja():
    f=Folha(300,420,33,2);f.forma(caixa(60,190,240,400),(252,248,238),9,mancha=.04,beira=.12);f.forma(reta([(46,196),(150,96),(254,196)]),(206,92,58),9,beira=.16);f.pena([(150,96),(150,24)],8);f.pena([(124,50),(176,50)],8);f.forma(curva([(122,400),(122,320),(150,292),(178,320),(178,400)],True),(66,120,170),7,beira=.14);f.forma(bola(150,226,22),(120,180,220),7);return f.pronta()
def pino():
    f=Folha(200,280,35,2);f.forma(curva([(100,262),(74,200),(34,140),(30,84),(62,36),(100,26),(138,36),(170,84),(166,140),(126,200)],True),(226,48,48),10,beira=.18);f.forma(bola(100,96,32),(255,250,240),8);f.pena([(62,70),(78,52)],8,cor=(255,206,196));return f.pronta()
def balao():
    f=Folha(560,460,37,2);f.forma(curva([(60,60),(280,28),(500,56),(530,190),(494,322),(290,346),(210,342),(120,432),(140,330),(64,306),(30,186)],True),(255,252,244),12,mancha=.02,beira=.07);return f.pronta()
def coracao():
    f=Folha(640,600,39,2);f.forma(curva([(320,560),(180,430),(56,300),(40,170),(110,74),(220,60),(300,120),(320,170),(340,120),(420,60),(530,74),(600,170),(584,300),(460,430)],True),(228,44,64),16,beira=.20);f.pena(curva([(112,210),(124,146),(178,112)]),22,cor=(255,214,214),treme=.4);f.forma(bola(204,104,12),(255,214,214),0);return f.pronta()
def peixe():
    f=Folha(300,190,41,2);f.forma(reta([(216,96),(286,40),(276,96),(286,152)]),(255,150,60),9,beira=.16);f.forma(curva([(24,96),(80,44),(160,40),(226,92),(160,150),(80,146)],True),(255,176,74),10,beira=.18);f.pena(curva([(96,54),(112,96),(96,138)]),7);f.forma(bola(68,82,13),(255,255,255),5);f.forma(bola(65,83,5),(20,14,12),0);f.pena(curva([(34,106),(50,114),(64,108)]),6);[f.pena(curva([(x,70),(x+12,84),(x,98)]),5,cor=(214,110,30)) for x in(130,160)];return f.pronta()
def num(n):
    f=Folha(200,200,43+n,2);f.forma(bola(100,100,78),(206,46,42),11,beira=.16);f.letra(str(n),100,102,128,(255,250,236),anc='mm');return f.pronta()
def chinelo():
    f=Folha(260,130,47,2);f.forma(curva([(20,66),(50,30),(130,38),(210,28),(244,64),(212,104),(130,92),(50,102)],True),(70,170,120),9,beira=.16);f.pena(curva([(92,36),(66,66),(92,98)]),14,cor=(255,250,240));f.pena(curva([(92,36),(66,66),(92,98)]),4);return f.pronta()
if __name__=='__main__':
    q=os.environ.get('SO','caras sala morros mais agua').split();sv=lambda n,Z:np.savez(o+f'/{n}.npz',**{k:(v if v.dtype==np.uint8 else np.clip(v,0,255).round().astype('uint8')) for k,v in Z.items()})
    'caras' in q and sv('mar_caras',caras());'agua' in q and sv('mar_agua',{f'resp{k}':respingo_(k) for k in(0,1)});'sala' in q and sv('mar_sala',dict(sala=sala()))
    if 'morros' in q:sv('mar_morros',dict(m0=morro(51,(150,190,150),[(-60,520),(120,400),(330,300),(560,420),(760,360),(980,250),(1220,390),(1400,330),(1560,460)]),m1=morro(52,(112,176,96),[(-60,420),(160,300),(400,430),(640,300),(860,240),(1080,380),(1300,280),(1560,400)],5),m2=morro(53,(84,152,72),[(-60,340),(220,430),(480,300),(720,250),(960,400),(1220,300),(1560,360)],6),m3=morro(54,(64,128,62),[(-60,300),(240,260),(520,360),(800,300),(1100,240),(1360,340),(1560,300)],4)))
    if 'mais' in q:sv('mar',dict(casa=casinha(),igreja=igreja(),pino=pino(),balao=balao(),coracao=coracao(),peixe=peixe(),n1=num(1),n2=num(2),n3=num(3),chinelo=chinelo()))
