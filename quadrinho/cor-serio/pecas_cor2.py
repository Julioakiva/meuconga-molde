# peças da versão séria das cores: espada de Ogum, arco de Oxóssi, machado de Xangô, os símbolos do pedido, os três cenários e as roupas que faltavam
import sys,math,os,numpy as np,cv2
o=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__));sys.argv=[sys.argv[0],o];sys.path.insert(0,o)
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA,_nuvem
import pecas_cor as PC
OURO=(246,192,66);OUROc=(255,226,130);R=np.random.default_rng
def lerp3(a,b,v):return np.array(a,'float32')*(1-v)+np.array(b,'float32')*v
def ceu(h,w,P,seed=3,m=.05): # céu em aguada: P = [(altura 0..1, cor)…]
    y=np.linspace(0,1,h);c=np.dstack([np.interp(y,[p for p,_ in P],[q[k] for _,q in P]) for k in range(3)])[0][:,None,:].astype('float32');n=_nuvem(seed,h,w,(150,70,26,10))[...,None];return np.repeat(c,w,1)*(1+m*np.clip(n,-2.2,2.2))
def espada():
    f=Folha(460,1280,21,2);f.forma(reta([(230,26),(286,128),(278,846),(182,846),(174,128)]),(224,232,244),12,mancha=.05,beira=.22);f._poe((250,252,255),f._m(reta([(222,60),(222,836),(190,836),(184,132)]))*.75);f.pena([(230,104),(230,812)],9,cor=(128,140,166),afina=True,treme=.4);f.pena([(256,150),(252,560)],5,cor=(255,255,255),treme=.4)
    f.forma(curva([(40,850),(120,866),(230,846),(340,866),(420,850),(434,884),(400,916),(330,908),(230,918),(130,908),(60,916),(26,884)],True),OURO,12,mancha=.05,beira=.22);f.pena(curva([(70,874),(150,886),(230,872),(310,886),(390,874)]),6,cor=OUROc,treme=.3);f.forma(bola(230,884,34),(190,24,34),9,beira=.25);f.pena(curva([(214,876),(222,864),(238,862)]),6,cor=(255,190,180),treme=.2)
    f.forma(caixa(192,914,268,1130,14),(112,58,30),11,beira=.25)
    for k in range(6):f.pena([(194,944+34*k),(266,926+34*k)],7,cor=(214,150,70),afina=False,treme=.3)
    f.forma(bola(230,1172,58),OURO,12,mancha=.05,beira=.24);f.forma(bola(230,1172,26),(190,24,34),7,beira=.2);return f.pronta()
def arco():
    f=Folha(980,1240,23,2);A=curva([(250,70),(330,120),(470,250),(566,430),(596,620),(566,810),(470,990),(330,1120),(250,1170)]);C=[(268,88),(150,620),(268,1152)]
    f.pena(reta(C,False),9,cor=TINTA,afina=False,treme=.2);f.pena(reta(C,False),4,cor=(250,244,226),afina=False,treme=.1)
    f.pena(A,64,afina=False,treme=.4);f.pena(A,42,cor=(176,106,50),afina=False,treme=.3);f.pena(A+np.array([-9,0]),10,cor=(228,164,96),afina=False,treme=.3)
    for y0,y1 in((300,360),(560,680),(880,940)): # faixas verdes e douradas
        s=[p for p in A if y0<=p[1]<=y1]
        if len(s)>1:f.pena(s,58,afina=False,treme=.2);f.pena(s,46,cor=(30,132,70),afina=False,treme=.2);f.pena([s[0],s[1]],46,cor=OURO,afina=False,treme=.1);f.pena([s[-2],s[-1]],46,cor=OURO,afina=False,treme=.1)
    for x,y,s in((250,66,-1),(250,1174,1)):f.forma(curva([(x-14,y),(x-54,y+10*s),(x-66,y+44*s),(x-34,y+40*s),(x+10,y+18*s)],True),OURO,10,beira=.2)
    f.pena([(146,620),(840,620)],30,afina=False,treme=.3);f.pena([(150,620),(836,620)],15,cor=(236,222,190),afina=False,treme=.2);f.forma(reta([(826,566),(958,620),(826,674),(852,620)]),(222,230,242),12,beira=.2);f.pena([(858,618),(936,620)],6,cor=(140,150,176),treme=.2)
    for s in(-1,1):
        for k in range(2):f.forma(curva([(160+70*k,620+6*s),(120+70*k,620+44*s),(60+70*k,620+62*s),(84+70*k,620+30*s),(104+70*k,620+6*s)],True),(40,150,80) if k==0 else (250,248,238),9,beira=.18)
    return f.pronta()
def oxe():
    f=Folha(980,1240,25,2)
    for s in(-1,1):
        P=[(490+s*40,250),(490+s*150,190),(490+s*300,96),(490+s*380,60),(490+s*448,230),(490+s*462,360),(490+s*448,490),(490+s*380,660),(490+s*300,624),(490+s*150,530),(490+s*40,470)];f.forma(curva(P,True),(206,208,222),13,mancha=.07,beira=.24);f.pena(curva([(490+s*362,96),(490+s*424,230),(490+s*436,360),(490+s*424,490),(490+s*362,624)]),26,cor=OURO,afina=False,treme=.4);f.pena(curva([(490+s*346,104),(490+s*404,234),(490+s*414,360),(490+s*404,486),(490+s*346,616)]),6,afina=False,treme=.4);f.pena(curva([(490+s*70,286),(490+s*180,236),(490+s*300,170)]),8,cor=(250,250,255),treme=.4);f.forma(bola(490+s*150,360,44),(150,88,44),9,beira=.2);f.forma(bola(490+s*150,360,17),OURO,6)
    f.forma(caixa(446,40,534,1200,26),(134,76,38),13,mancha=.08,beira=.26);f.pena([(470,70),(470,1170)],6,cor=(190,124,72),treme=.5)
    for y in(214,470,760,980):f.forma(caixa(434,y,546,y+46,12),OURO,9,beira=.22)
    f.forma(bola(490,40,38,34),OURO,11,beira=.2);return f.pronta()
def balanca():
    f=Folha(660,560,27,2);f.forma(caixa(312,96,348,470,8),OURO,9,beira=.22);f.forma(curva([(220,500),(250,470),(330,458),(410,470),(440,500),(434,526),(226,526)],True),OURO,10,beira=.2);f.forma(bola(330,84,30),OURO,9,beira=.2);T_=curva([(116,150),(224,132),(330,146),(436,132),(544,150)]);f.pena(T_,26,afina=False,treme=.3);f.pena(T_,13,cor=OUROc,afina=False,treme=.3)
    for x in(124,536):
        for d in(-72,72):f.pena([(x,150),(x+d,336)],7,afina=False,treme=.3)
        f.forma(curva([(x-90,334),(x,346),(x+90,334),(x+68,384),(x,404),(x-68,384)],True),OURO,10,beira=.24);f.pena([(x-60,356),(x+30,362)],5,cor=OUROc,treme=.3)
    return f.pronta()
def colo(): # a mãe com o filho no colo
    f=Folha(620,640,37,2);PELE=(150,94,62);PF=(166,106,70);AZ=(150,206,240);BR=(250,250,252)
    f.forma(curva([(300,52),(190,84),(150,190),(150,300),(118,400),(220,440),(400,430),(478,400),(446,300),(448,180),(400,80)],True),(34,24,26),12,mancha=.10,beira=.10) # cabelo
    f.forma(curva([(296,300),(180,350),(104,450),(66,610),(560,610),(522,450),(440,350)],True),AZ,13,mancha=.05,beira=.22) # vestido
    f.forma(curva([(262,250),(338,250),(344,330),(300,356),(256,330)],True),PELE,9,beira=.24);f.forma(bola(302,186,80,96,-8),PELE,11,mancha=.03,beira=.16)
    f.forma(curva([(222,150),(250,96),(310,78),(372,104),(388,160),(350,126),(300,116),(254,128)],True),(34,24,26),8,beira=.08);f.forma(curva([(206,140),(250,92),(312,72),(374,94),(404,146),(392,120),(312,50),(226,92)],True),BR,8,beira=.12)
    [f.pena(curva([(x-22,y),(x,y+11),(x+22,y)]),8,afina=False,treme=.3) for x,y in((270,196),(338,190))];f.pena(curva([(304,204),(298,226),(308,230)]),5,treme=.3);f.pena(curva([(280,248),(306,262),(334,244)]),8,cor=(120,40,36),treme=.3)
    f.forma(curva([(318,398),(420,392),(500,440),(520,520),(470,596),(300,600),(230,540),(244,450)],True),BR,12,mancha=.03,beira=.16) # manta
    f.forma(bola(286,424,70,66,-16),PF,11,mancha=.03,beira=.16);f.forma(curva([(222,408),(236,364),(290,350),(344,372),(356,412),(320,388),(276,384),(244,396)],True),(34,24,26),8,beira=.08);[f.pena(curva([(x-15,y),(x,y+8),(x+15,y)]),7,afina=False,treme=.3) for x,y in((262,430),(312,424))];f.pena(curva([(276,456),(290,464),(306,454)]),6,cor=(120,40,36),treme=.3)
    f.forma(curva([(110,470),(170,520),(300,566),(420,560),(440,600),(400,624),(240,616),(90,560)],True),AZ,12,mancha=.05,beira=.22);f.forma(curva([(410,552),(452,540),(492,546),(500,566),(470,574),(488,588),(450,602),(416,600)],True),PELE,9,beira=.18);return f.pronta()
def cesta():
    f=Folha(640,600,29,2);F=lambda x,y,r,c:(f.forma(bola(x,y,r),c,10,mancha=.06,beira=.26),f.pena(curva([(x-r*.5,y-r*.3),(x-r*.28,y-r*.58),(x+r*.05,y-r*.66)]),7,cor=(255,246,226),treme=.3))
    for dx,g in((-64,-20),(0,2),(62,24)): # espigas de milho
        c,s=math.cos(math.radians(g)),math.sin(math.radians(g));T=lambda u,v:(320+dx+u*c-v*s,300+u*s+v*c);f.forma([T(46*math.sin(a),-120-136*math.cos(a)) for a in np.linspace(0,6.283,40)[:-1]],(250,204,72),10,beira=.2)
        for i in range(-2,3):
            for j in range(9):a,b=T(i*17,-236+27*j);abs(i*17)<44*math.sin(math.pi*(j+1.2)/11)+4 and f.forma(bola(a,b,8,11),(255,226,110),3)
        for q in(-1,1):f.forma(curva([T(q*8,20),T(q*58,-40),T(q*70,-150),T(q*30,-90)],True),(74,158,74),9,beira=.2)
    F(150,318,72,(214,44,46));F(498,322,70,(240,130,40));F(246,340,58,(120,176,60));F(410,346,60,(214,44,46))
    for k,(x,y) in enumerate(((300,322),(338,316),(376,326),(318,352),(356,354),(338,384))):f.forma(bola(x,y,26),(122,58,150),8,beira=.24)
    f.forma(reta([(70,372),(570,372),(500,566),(140,566)]),(188,122,60),12,mancha=.08,beira=.24);m=f._m(reta([(80,380),(560,380),(494,558),(146,558)]))
    for j in range(5):
        y=398+36*j
        for k in range(14):x=66+40*k+20*(j%2);q=f._m(bola(x,y,17,11));f._poe((222,160,92) if (j+k)%2 else (150,92,42),q*m*.9)
    f.forma(caixa(52,352,588,398,20),(206,142,76),11,beira=.2);[f.pena([(74+44*k,358),(96+44*k,392)],7,afina=False,treme=.3) for k in range(12)];return f.pronta()
def escudo():
    f=Folha(520,600,31,2);P=[(260,36),(330,78),(410,96),(478,92),(474,250),(446,390),(372,498),(260,566),(148,498),(74,390),(46,250),(42,92),(110,96),(190,78)];f.forma(curva(P,True),OURO,13,mancha=.05,beira=.2);q=(np.array(P)-(260,290))*.84+(260,290);f.forma(curva(q,True),(186,24,34),10,mancha=.08,beira=.28);S5=[(260+(118 if k%2==0 else 50)*math.cos(-math.pi/2+k*math.pi/5),284+(118 if k%2==0 else 50)*math.sin(-math.pi/2+k*math.pi/5)) for k in range(10)];f.forma(reta(S5),OUROc,10,beira=.16);f.pena(curva([(104,150),(100,250),(124,360)]),10,cor=(240,110,104),treme=.4);return f.pronta()
def f_ogum(): # a estrada de Ogum no amanhecer
    h,w=1920,1080;f=Folha(w,h,41,1);yy,xx=np.mgrid[0:h,0:w].astype('float32');q=ceu(h,w,[(0,(74,8,18)),(.24,(142,20,28)),(.46,(222,72,38)),(.585,(255,184,84)),(.60,(255,204,110)),(1,(255,204,110))],5,.07);a=np.arctan2(yy-1130,xx-540);r_=np.clip(np.sin(a*13)*4,-1,1)*.5+.5;d=np.hypot(xx-540,yy-1130);q+=(r_*np.exp(-d/900))[...,None]*np.array((54,26,10),'float32')+np.exp(-(d/330)**2)[...,None]*np.array((40,46,26),'float32');f.c[:]=q;f.a[:]=1;f.forma(bola(540,1130,176),(255,238,160),9,mancha=.03,beira=.05)
    f.forma(curva([(-60,1180),(60,1060),(190,1012),(300,1078),(420,1130),(540,1150),(680,1124),(800,1050),(930,990),(1050,1050),(1160,1140),(1160,1300),(-60,1300)],True),(128,30,30),10,mancha=.10,beira=.18);f.forma(curva([(-60,1240),(120,1180),(300,1194),(470,1160),(620,1160),(800,1186),(980,1168),(1160,1220),(1160,1990),(-60,1990)],True),(92,26,22),11,mancha=.14,beira=.10)
    E=[(508,1166),(572,1166),(640,1300),(1010,1990),(70,1990),(440,1300)];f.forma(reta(E,passo=40),(206,128,78),12,mancha=.10,beira=.14)
    for k in range(9):u=(k/9)**2.0;y=1190+760*u;x=540+(1 if k%2 else -1)*(10+150*u);f.pena([(x-30*u*4,y),(x+30*u*4,y+6)],3+9*u,cor=(150,78,48),treme=.6)
    rn=R(5)
    for _ in range(26):u=rn.random()**1.4;y=1250+690*u;s=1 if rn.random()>.5 else -1;x=540+s*(90+430*u+260*rn.random());f.forma(curva([(x-18-30*u,y),(x-6,y-16-22*u),(x+20+26*u,y-4),(x+12,y+12)],True),(138,52,38),4+4*u,beira=.2)
    return np.clip(f.c,0,255)
def copa(f,L,cor,e,seed=1,riscos=10): # copa de árvore: união de bolas, com contorno de tinta e folhinhas riscadas
    m=np.zeros((f.h,f.w),'uint8')
    for x,y,r in L:cv2.circle(m,(int(x),int(y)),int(r),255,-1)
    for c in cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]:
        if len(c)>60:f.forma(c[::7,0].astype(float),cor,e,mancha=.13,beira=.24,treme=.9)
    r=R(seed);cl=tuple(min(255,int(c*1.30+14)) for c in cor);es=tuple(int(c*.62) for c in cor)
    for k in range(riscos*len(L)//6):
        x,y,q=L[int(r.integers(0,len(L)))];a=r.random()*6.28;x+=q*.6*math.cos(a);y+=q*.6*math.sin(a);g=17+10*r.random();f.pena(curva([(x-g,y+g*.3),(x,y-g*.5),(x+g,y+g*.2)]),4.5,cor=cl if k%2 else es,treme=.7)
def folhona(f,x,y,l,ang,cor,e=8,larg=.26): # folha grande na frente
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang));T=lambda u,v:(x+u*c-v*s,y+u*s+v*c);k=l*larg;f.forma(curva([T(0,0),T(l*.25,-k*.8),T(l*.6,-k),T(l,0),T(l*.6,k),T(l*.25,k*.8)],True),cor,e,mancha=.10,beira=.24);cc=tuple(int(q*.60) for q in cor);f.pena(curva([T(l*.03,0),T(l*.5,-k*.08),T(l*.94,0)]),6,cor=cc,treme=.6);[f.pena(curva([T(l*u,0),T(l*(u+.12),q*k*.36),T(l*(u+.18),q*k*.62)]),4,cor=cc,treme=.5) for u in(.18,.34,.50,.66) for q in(-1,1)]
def f_oxossi(): # a mata de Oxóssi, com o sol entrando
    h,w=1920,1080;f=Folha(w,h,43,1);yy,xx=np.mgrid[0:h,0:w].astype('float32');q=ceu(h,w,[(0,(96,168,84)),(.36,(214,238,150)),(.60,(178,218,118)),(1,(70,132,66))],7,.07);q+=np.exp(-(np.hypot(xx-560,(yy-700)/1.2)/420)**2)[...,None]*np.array((60,34,56),'float32');f.c[:]=q;f.a[:]=1;rn=R(11)
    def arvore(x,l,y1,cor,e,inc=0.):
        A=lambda y:x+inc*(y1-y);P=[(A(60)-l*.36,60),(A(700)-l*.42,700),(A(y1-220)-l*.55,y1-220),(A(y1)-l*1.25,y1),(A(y1)-l*.3,y1-30),(A(y1)+l*.5,y1-18),(A(y1)+l*1.3,y1+6),(A(y1-220)+l*.56,y1-220),(A(700)+l*.40,700),(A(60)+l*.34,60)];f.forma(curva(P,True),cor,e,mancha=.13,beira=.28)
        for s,yg in((-1,520),(1,420)):f.pena(curva([(A(yg+130),yg+130),(A(yg)+s*l*.9,yg),(A(yg-120)+s*l*2.4,yg-120)]),l*.34+2*e,treme=.6);f.pena(curva([(A(yg+130),yg+130),(A(yg)+s*l*.9,yg),(A(yg-120)+s*l*2.4,yg-120)]),l*.34,cor=cor,treme=.6)
        for _ in range(int(3+l/14)):y=rn.integers(420,y1-160);d=rn.normal()*l*.14;f.pena(curva([(A(y)+d,y),(A(y)+d+l*.08,y+60),(A(y)+d-l*.05,y+130)]),max(3,e*.55),cor=tuple(int(c*.60) for c in cor),treme=1.)
    def linha(y,r0,passo,amp,seed):r=R(seed);return [(x+r.normal()*12,y+amp*math.sin(x*.012+seed)+r.normal()*16,r0*(.82+.36*r.random())) for x in range(-40,w+60,passo)]
    [arvore(x,l,1420,(150,176,104),6,i) for x,l,i in((250,30,.02),(430,26,-.03),(690,30,.03),(860,34,-.02))];copa(f,linha(1440,70,80,20,3),(140,190,96),6,4,6);copa(f,linha(130,120,90,36,5),(128,186,88),7,6,8)
    [arvore(x,l,1590,(122,104,66),9,i) for x,l,i in((120,62,.03),(945,66,-.03))];copa(f,linha(1610,86,92,24,8),(92,158,74),9,9,10);copa(f,linha(20,170,120,60,9)+[(20,300,130),(1060,320,140),(120,210,120),(960,220,120)],(70,146,66),10,12,18)
    B=np.zeros((h//4,w//4),'uint8')
    for x0,x1,l0,l1 in((60,30,10,34),(104,112,14,44),(150,182,10,38),(196,248,12,40)):cv2.fillPoly(B,[np.array([(x0,-6),(x0+l0,-6),(x1+l1,400),(x1,400)],'int32')],150)
    f.c+=cv2.resize(cv2.GaussianBlur(B,(0,0),6),(w,h)).astype('float32')[...,None]/255*np.clip((1560-yy)/700,0,1)[...,None]*np.array((110,104,44),'float32')
    for x,y,l,a,c in((-20,1700,420,-38,(44,122,60)),(40,1840,460,-20,(58,146,70)),(1100,1690,430,-142,(44,122,60)),(1050,1850,470,-160,(58,146,70)),(-30,1560,330,-58,(36,104,54)),(1110,1550,340,-122,(36,104,54)),(300,1960,360,-60,(74,162,78)),(800,1965,360,-118,(74,162,78)),(560,1980,330,-88,(50,134,64))):folhona(f,x,y,l,a,c,10)
    return np.clip(f.c,0,255)
def f_xango(): # a pedreira de Xangô debaixo do temporal
    h,w=1920,1080;f=Folha(w,h,47,1);q=ceu(h,w,[(0,(44,30,34)),(.30,(96,66,58)),(.55,(188,130,88)),(.66,(226,168,110)),(1,(120,78,52))],9,.12);f.c[:]=q;f.a[:]=1;rn=R(17)
    for y,c,e in((160,(70,50,52),9),(300,(94,68,64),8),(60,(52,38,42),10)): # nuvens carregadas
        P=[(-80,-80)];x=-80
        while x<w+100:P.append((x,y+70*abs(math.sin(x*.0105+y))+26*rn.normal()));x+=66
        P.append((w+100,-80));f.forma(curva(P,True),c,e,mancha=.12,beira=.22)
    def pedra(cx,cy,rx,ry,cor,e,n=9):
        P=[(cx+rx*(1+.10*rn.normal())*math.copysign(abs(math.cos(a))**.72,math.cos(a)),cy+ry*(1+.10*rn.normal())*math.copysign(abs(math.sin(a))**.72,math.sin(a))) for a in np.linspace(0,6.283,n+1)[:-1]];m=f.forma(reta(P,passo=30),cor,e,mancha=.13,beira=.26);f.hachura(m,35,24,3.0,.26);f.pena(curva([(cx-rx*.62,cy-ry*.40),(cx-rx*.10,cy-ry*.62),(cx+rx*.42,cy-ry*.52)]),6,cor=tuple(min(255,int(c*1.42)) for c in cor),treme=1.2)
        for _ in range(2):x=cx+rx*(rn.random()-.5);y=cy+ry*(rn.random()-.3)*.8;f.pena(curva([(x,y),(x+26*rn.normal(),y+46),(x+30*rn.normal(),y+96)]),5,treme=1.4)
    for p in((40,1180,190,120),(1050,1150,200,140),(250,1290,170,110),(840,1300,190,120)):pedra(*p,(164,112,78),9)
    for p in((-10,1010,170,150),(1100,980,170,160),(90,1430,250,150),(1000,1450,260,160)):pedra(*p,(134,86,58),11)
    pedra(540,1560,330,150,(176,120,82),12,11);[pedra(*p,(108,68,46),12) for p in((190,1740,290,170),(900,1760,300,170),(540,1880,340,150))];return np.clip(f.c,0,255)
def panos(): # roupas da ruiva nas cores que faltavam
    PC.TEC['marrom']=((12,6,4),(36,18,9),(78,42,21),(108,61,32),(136,82,46),(184,128,84));PC.TEC['cru']=((34,26,20),(96,84,70),(190,176,156),(218,206,188),(234,224,208),(246,240,230));PC.TEC['branco']=((40,34,40),(116,116,132),(196,200,214),(236,238,244),(250,250,252),(255,255,255));return {'A_'+c:PC.veste('animada',PC.VA,c) for c in('branco','marrom','cru')}
F=dict(colo=colo,espada=espada,arco=arco,oxe=oxe,balanca=balanca,cesta=cesta,escudo=escudo,f_ogum=f_ogum,f_oxossi=f_oxossi,f_xango=f_xango)
def faz(n):return n,F[n]().clip(0,255).round().astype('uint8')
if __name__=='__main__':
    from multiprocessing import Pool
    q=os.environ.get('SO','').split() or list(F)
    if 'panos' in q or not os.environ.get('SO'):np.savez(o+'/cor2_ruiva.npz',**panos());q=[k for k in q if k!='panos']
    v=dict(np.load(o+'/cor2.npz')) if os.path.exists(o+'/cor2.npz') else {}
    with Pool(4) as p:v.update(dict(p.map(faz,q)))
    np.savez(o+'/cor2.npz',**v);print({k:a.shape for k,a in v.items()})
