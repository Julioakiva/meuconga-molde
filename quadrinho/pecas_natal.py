# peças do vídeo de Natal, desenhadas a nanquim: pisca-pisca, grupo da família, rabanada trancada, calendário e pétalas
import sys,math,os,numpy as np,cv2
from PIL import Image
o=sys.argv[1] if len(sys.argv)>1 else '.'
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
BR=(255,250,240);CREME=(250,238,212);OURO=(255,205,64);CORAL=(232,104,82);VERM=(206,46,42);AZUL=(74,132,150);VERDE=(86,136,78)
LP,AP=560,1020 # tela do celular (igual a objetos.py)
CORES=[((232,58,50),(255,96,70)),((250,196,60),(255,214,110)),((88,168,84),(120,230,110)),((70,140,206),(110,190,255))]
def lampada(cor,acesa):
    f=Folha(90,120,7,3);f.forma(caixa(33,8,57,34,4),(52,84,58),5);P=curva([(45,30),(62,44),(68,66),(58,92),(45,106),(32,92),(22,66),(28,44)],True);c=np.array(cor);f.forma(P,tuple(c if acesa else (c*.42+np.array([26,18,18]))),6,mancha=.04,beira=.10 if acesa else .3)
    f.pena(curva([(34,56),(31,68),(35,80)]),7 if acesa else 4,cor=(255,250,232) if acesa else (150,130,120));return f.pronta()
def arvore(f,x,y,s): # pinheirinho pequeno
    for k,(w,h) in enumerate(((22,0),(30,18),(38,38))):f.forma(reta([(x,y+(h-26)*s),(x+w*s,y+(h+14)*s),(x-w*s,y+(h+14)*s)]),VERDE,3.4*s**.4)
    f.forma(caixa(x-5*s,y+52*s,x+5*s,y+64*s),(120,80,50),3);[f.forma(bola(x+a*s,y+b*s,4*s),c,1.6,beira=0) for a,b,c in((-6,4,VERM),(9,20,OURO),(-14,30,(255,250,240)),(16,44,VERM),(-3,42,OURO))];f.forma(bola(x,y-28*s,5.4*s),OURO,2.2,beira=0)
def tia_foto(f,x,y,r): # a foto clássica de tia no grupo: uma rosa
    s=r/50;f.forma(bola(x,y,r),(206,232,240),4);T=lambda P:[(x+a*s,y+b*s) for a,b in P]
    f.forma(curva(T([(-6,24),(-34,16),(-42,28),(-24,38)]),True),(84,140,76),2.4);f.forma(curva(T([(6,24),(34,16),(42,28),(24,38)]),True),(84,140,76),2.4)
    f.forma(curva(T([(-30,-10),(-24,-30),(0,-36),(24,-30),(30,-10),(24,16),(0,30),(-24,16)]),True),(222,62,92),3);f.forma(curva(T([(-30,-8),(-12,-6),(0,10),(0,30),(-24,16)]),True),(240,96,122),2.4);f.forma(curva(T([(30,-8),(12,-6),(0,10),(0,30),(24,16)]),True),(232,80,108),2.4)
    f.forma(curva(T([(-16,-14),(0,-26),(16,-14),(8,2),(-8,2)]),True),(246,120,142),2.4);f.pena(curva(T([(8,-14),(-2,-18),(-8,-10),(0,-4),(6,-9)])),2.4);f.pena(bola(x,y,r),4,True)
def grupo(n): # n = quantos avisos já chegaram (0 a 3)
    f=Folha(LP,AP,60+n);f._poe((238,222,196),np.ones_like(f.a));r=np.random.default_rng(3)
    for k in range(60):x,y=r.random()*LP,130+r.random()*AP;f._poe((228,208,178),f._m(bola(x,y,5+r.random()*9)))
    f.tinta(f._m(caixa(0,0,LP,128)),(150,58,50),.05,0);f.pena([(0,128),(LP,128)],5,afina=False);f.forma(bola(66,66,42),(206,226,206),4);arvore(f,66,58,.62);f.letra('Família Unida',124,50,50,BR,'Kalam-Bold',anc='lm');f.letra('Tia, Primo, Vó e mais 12',124,96,28,(250,214,190),'Kalam-Bold',anc='lm')
    def balao(y,h,L,tam):
        f.forma(curva([(92,y+14),(72,y+6),(92,y+44)],True),BR,4);m=f.forma(caixa(88,y,536,y+h,24),BR,5);f._poe(BR,f._m(caixa(84,y+16,100,y+36)));f.letra('Tia',114,y+32,34,CORAL,'Kalam-Bold',anc='lm');[f.letra(q,114,y+32+(k+1)*tam*1.12+4,tam,TINTA if k!=dest else VERM,'Bangers',anc='lm') for k,q in enumerate(L)];tia_foto(f,44,y+36,34)
    dest=1
    if n>=1:balao(160,296,['MACUMBEIRO','NÃO TEM','NATAL!!!'],62)
    dest=2
    if n>=2:balao(478,296,['VOCÊS NÃO','ACREDITAM','EM JESUS!!!'],62)
    if n>=3:f.forma(caixa(40,800,LP-40,882,40),(250,226,150),5);f.letra('Tia removeu você do grupo',LP/2,842,36,(96,48,28),'Kalam-Bold')
    f.tinta(f._m(caixa(0,908,LP,AP)),(224,204,174),.03,0);f.pena([(0,908),(LP,908)],3.4,afina=False);f.forma(caixa(24,928,452,1000,34),BR,4);f.letra('Você não participa mais' if n>=3 else 'Mensagem',52,964,32,(150,128,108),'Kalam-Bold',anc='lm');f.forma(bola(506,964,36),(150,58,50) if n<3 else (170,150,132),4);f.forma(reta([(492,948),(526,964),(492,980)]),BR,3);return f.pronta()
def rabanada(): # prato com as fatias
    f=Folha(900,560,31,2);f.forma(bola(450,430,420,104),(228,222,210),8);f.forma(bola(450,418,408,96),BR,6,mancha=.02);f.pena(bola(450,418,350,76),5,True,cor=AZUL);f.forma(bola(450,412,280,56),(240,232,216),0,beira=0)
    def fatia(x,y,g,s=1,c=(214,140,62)):
        a=math.radians(g);T=lambda P:[(x+(u*math.cos(a)-v*math.sin(a))*s,y+(u*math.sin(a)+v*math.cos(a))*s) for u,v in P];F=[(-120,-34),(-84,-66),(0,-74),(86,-66),(122,-32),(118,32),(82,60),(0,68),(-84,60),(-118,30)]
        f.forma(curva(T([(u,v+26) for u,v in F]),True),(134,74,34),7);m=f.forma(curva(T(F),True),c,7,mancha=.13);f.pena(curva(T([(u*.82,v*.78) for u,v in F]),True),4,True,cor=(150,86,38));r=np.random.default_rng(int(x+y))
        for _ in range(34):u,v=r.normal()*52,r.normal()*26;q=T([(u,v)])[0];f._poe((255,246,226) if r.random()<.62 else (120,62,30),f._m(bola(*q,2.4+r.random()*3))*m)
        for _ in range(4):u,v=r.normal()*46,r.normal()*20;f.pena(curva(T([(u,v),(u+14,v-5),(u+28,v)])),3,cor=(168,98,44))
    for x,y,g,s,c in((260,360,-8,1,(206,132,58)),(640,362,7,1,(220,146,66)),(450,384,0,1.06,(214,140,62)),(352,268,-6,.98,(224,152,70)),(560,266,8,.98,(208,134,60)),(452,184,-3,.96,(226,154,72))):fatia(x,y,g,s,c)
    f.forma(curva([(440,112),(470,84),(520,88),(500,116),(462,126)],True),VERDE,5);f.forma(curva([(446,114),(420,82),(372,84),(392,112),(428,126)],True),VERDE,5);[f.forma(bola(x,y,14),VERM,4.5) for x,y in((436,112),(462,104),(450,126))];return f.pronta()
def cupula(): # tampa de vidro
    f=Folha(960,860,33,2);E=curva([(60,760),(60,480),(150,230),(320,110),(480,84),(640,110),(810,230),(900,480),(900,760)]);P=np.vstack([E,[(900,762),(60,762)]]);m=f._m(P);f._poe((206,226,232),m*.26);d=cv2.distanceTransform((m>.5).astype('uint8'),cv2.DIST_L2,5)/2;f._poe((255,255,250),m*np.exp(-d/26)*.42)
    for Q,w in((curva([(130,640),(128,480),(190,320),(280,220)]),26),(curva([(178,650),(178,520),(214,410)]),12),(curva([(836,600),(828,470),(776,340)]),12)):g=Folha(960,860,34,2);g.pena(Q,w,cor=BR);f._poe(BR,g.a*.75)
    f.pena(E,12,afina=False);f.forma(caixa(36,748,924,792,20),(196,160,92),8);f.forma(caixa(452,60,508,92,8),(196,160,92),6);f.forma(bola(480,42,34),(220,182,104),7);return f.pronta()
def corrente(): # corrente cruzada com cadeado
    f=Folha(960,760,35,2)
    def elos(a,b,n):
        a,b=np.array(a,float),np.array(b,float);g=math.degrees(math.atan2(*(b-a)[::-1]));L=np.hypot(*(b-a))/n
        for k in range(n):
            p=a+(b-a)*(k+.5)/n
            if k%2:f.forma(bola(*p,L*.62,L*.16,g),(150,150,156),5,mancha=.05)
            else:
                m=np.clip(f._m(bola(*p,L*.70,L*.40,g))-f._m(bola(*p,L*.42,L*.16,g)),0,1);f._poe(TINTA,np.clip(f._m(bola(*p,L*.70+4,L*.40+4,g))-f._m(bola(*p,L*.42-4,L*.16-3,g)),0,1));f.tinta(m,(176,176,184),.06,.2)
    elos((24,120),(936,640),17);elos((936,120),(24,640),17)
    c,y=480,392;m=np.clip(f._m(caixa(c-74,y-160,c+74,y+20,70))-f._m(caixa(c-42,y-128,c+42,y+20,40)),0,1);f._poe(TINTA,np.clip(f._m(caixa(c-81,y-167,c+81,y+20,76))-f._m(caixa(c-35,y-121,c+35,y+20,34)),0,1));f.tinta(m,(186,186,194),.05,.2)
    f.forma(caixa(c-118,y-40,c+118,y+158,26),(232,176,58),10,mancha=.08);f.pena(caixa(c-98,y-20,c+98,y+138,16),4,True,cor=(160,104,30));f.forma(bola(c,y+42,24),(44,28,20),3);f.forma(reta([(c-11,y+54),(c+11,y+54),(c+18,y+106),(c-18,y+106)]),(44,28,20),3);f.pena(curva([(c-92,y+96),(c-94,y+20),(c-78,y-8)]),9,cor=(255,230,150));return f.pronta()
MESES=['JANEIRO','MARÇO','JUNHO','AGOSTO','OUTUBRO','DEZEMBRO']
def folha_mes(k):
    f=Folha(760,860,70+k,2);f.forma(caixa(24,40,736,836,12),BR,9);q=f._m(caixa(30,46,730,216));c=[AZUL,VERDE,CORAL,(150,104,70),(120,92,130),VERM][k];f.tinta(q,c);f.pena([(28,216),(732,216)],6,afina=False);f.letra(MESES[k],380,134,118 if len(MESES[k])<8 else 108,BR,borda=6,cb=TINTA)
    [f.letra(s,86+98*i,262,40,(150,104,80),'Bangers') for i,s in enumerate('DSTQQSS')];ini,n=[(4,31),(0,31),(1,30),(6,31),(4,31),(2,31)][k] # dia da semana em que cada mês de 2026 começa
    for d in range(1,n+1):i=ini+d-1;x,y=86+98*(i%7),326+92*(i//7);y<840 and f.letra(str(d),x,y,56,VERM if i%7==0 else TINTA,'Kalam-Bold')
    for x in(200,560):f.forma(caixa(x-9,8,x+9,78,8),(150,150,156),5)
    return f.pronta()
def petala(k):
    f=Folha(70,70,90+k,3);a=[.3,1.4,2.6][k];T=lambda P:[(35+u*math.cos(a)-v*math.sin(a),35+u*math.sin(a)+v*math.cos(a)) for u,v in P];f.forma(curva(T([(-24,0),(-8,-13),(14,-11),(25,0),(12,12),(-9,11)]),True),(255,252,244),3.6,mancha=.02,beira=.10);f.pena(curva(T([(-16,0),(0,-2),(14,1)])),1.8,cor=(196,178,150));return f.pronta()
def _grad(h,w,P):y=np.arange(h);return np.stack([np.interp(y,[p[0] for p in P],[p[1][k] for p in P]) for k in range(3)],1).astype('float32')[:,None].repeat(w,1)
def casa(): # fachada da casa da tia na noite de Natal, com a porta aberta
    f=Folha(1080,1920,81,1);full=np.ones_like(f.a);f._poe(_grad(1920,1080,[(0,(20,24,48)),(700,(50,46,84)),(1450,(110,74,92))])*(1+.05*f.n[...,None]),full);r=np.random.default_rng(4)
    for k in range(70):x,y=r.random()*1080,r.random()*620;f._poe((250,236,200),f._m(bola(x,y,1.6+r.random()*2.4)))
    f.forma(bola(150,330,66),(252,238,200),0,mancha=.06,beira=.1)
    for x,h,w in((-60,300,240),(150,380,250)):y=1440-h;f.forma(reta([(x,y),(x+w,y),(x+w,1480),(x,1480)]),(62,46,66),6,mancha=.07);f.forma(reta([(x-14,y+8),(x+w/2,y-74),(x+w+14,y+8)]),(42,30,42),6);f.forma(caixa(x+60,y+90,x+130,y+170),(246,190,92),5,beira=.2)
    f.forma(reta([(346,540),(1140,540),(1140,1500),(346,1500)]),(196,112,86),9,mancha=.08);f.hachura(f._m(reta([(346,540),(420,540),(420,1500),(346,1500)])),52,13,2.4,.40);f._poe((60,28,34),f._m(caixa(346,540,1140,600))*.34)
    for k in range(9):x,y=370+r.random()*320,1020+r.random()*420;f.pena([(x,y),(x+34,y)],3,cor=(140,74,60));f.pena([(x+8,y+12),(x+44,y+12)],3,cor=(140,74,60))
    R=reta([(268,556),(430,330),(1160,330),(1160,556)]);m=f.forma(R,(150,66,48),10,mancha=.08) # telhado
    for j,y in enumerate(range(372,560,46)):
        x0=np.interp(y,[330,556],[430,268])
        for x in np.arange(x0-(j%2)*32,1160,64):P=curva([(x,y-6),(x+16,y+16),(x+48,y+16),(x+64,y-6)],n=6);g=f._m(np.vstack([P,[(x+64,y-20),(x,y-20)]]));f.pena(P,4.5,cor=(70,28,24),afina=False)
    f.forma(caixa(262,548,1160,578,6),(110,60,44),6)
    f.forma(caixa(408,716,662,1002,6),(116,66,44),8);w=f.forma(caixa(430,738,640,980),(255,204,110),5,mancha=.05,beira=.22) # janela com a árvore
    arvore(f,535,800,2.3)
    for x0,x1,s in((430,476,1),(594,640,-1)):f.forma(curva([(x0,738),(x1,738),(x1-6*s,850),(x0+(14 if s>0 else 40),980),(x0,980)],True) if s>0 else curva([(x0,738),(x1,738),(x1,980),(x0+34,980),(x0+4,850)],True),(206,60,50),5)
    f.pena([(535,738),(535,776)],6,afina=False);f.forma(caixa(394,996,676,1022,4),(150,90,62),7)
    f.forma(caixa(728,744,1030,1504,6),(110,62,42),10);d=_grad(1920,1080,[(760,(255,226,150)),(1504,(246,166,84))]);f._poe(d,f._m(caixa(756,772,1002,1504)));f.pena([(756,772),(756,1504)],6,afina=False);f.pena([(1002,772),(1002,1504)],6,afina=False);f.pena([(756,772),(1002,772)],6,afina=False)
    f.forma(caixa(716,640,1042,722,12),(250,236,206),7);f.letra('BEM-VINDOS!',879,682,58,VERM,borda=0)
    f.forma(reta([(-20,1500),(1100,1500),(1100,1940),(-20,1940)]),(92,68,78),8,mancha=.08);f.forma(caixa(700,1496,1058,1540,6),(150,120,112),8)
    for j,y in enumerate(range(1590,1920,74)):
        f.pena(curva([(x,y+r.normal()*5) for x in range(-20,1110,130)]),4,cor=(54,38,46),afina=False)
        for x in range(-60+(j%2)*90,1100,180):f.pena([(x,y),(x-14,y+70)],3.4,cor=(54,38,46))
    return np.dstack([np.clip(f.c,0,255),np.full(f.a.shape,255,'float32')])
def porta(): # folha da porta fechada, com a guirlanda (dobradiça na direita)
    f=Folha(250,736,82,2);f.forma(caixa(3,3,247,733,3),(128,70,44),7,mancha=.08);[f.pena(caixa(*c),5,True,cor=(74,36,24)) for c in((30,34,116,300),(134,34,220,300),(30,420,116,690),(134,420,220,690))];f.forma(bola(30,392,12),(232,184,80),4);r=np.random.default_rng(5)
    for k in range(34):a=k/34*6.283;x,y=128+62*math.cos(a),200+62*math.sin(a);f.forma(bola(x+r.normal()*4,y+r.normal()*4,17+r.random()*5),[(70,116,64),(92,142,80),(56,96,56)][k%3],3)
    for k in range(9):a=k/9*6.283+.3;f.forma(bola(128+62*math.cos(a),200+62*math.sin(a),7),VERM if k%2 else OURO,2.6,beira=0)
    f.forma(curva([(128,262),(96,240),(84,262),(98,284)],True),VERM,5);f.forma(curva([(128,262),(160,240),(172,262),(158,284)],True),VERM,5);f.forma(curva([(122,268),(108,320),(124,312),(130,272)],True),VERM,4);f.forma(curva([(134,268),(150,318),(134,312),(128,272)],True),VERM,4);f.forma(bola(128,264,12),(230,70,62),4);return f.pronta()
PELE=(196,130,92)
def tia_braco(): # só o braço da tia, de blusa de Natal, mandando embora; ombro na direita em (640,110)
    f=Folha(660,230,84,2);cx=lambda x:110+.02*(x-300)
    M=curva([(292,56),(420,50),(560,44),(650,42),(650,184),(560,180),(420,172),(292,166),(286,110)],True);m=f.forma(M,(44,110,72),7,mancha=.07)
    for x0,cor in((352,(236,226,206)),(470,(206,58,50)),(588,(236,226,206))): # barrado de tricô em zigue-zague
        P=[(x0+(14 if k%2 else -14),40+k*14.5) for k in range(11)];Q=[(a+24,b) for a,b in P[::-1]];w=f._m(reta(P+Q))*m;f.c=f.c*(1-w[...,None])+np.array(cor,'float32')*w[...,None]
    for k in range(12):x=318+k*29;f.pena([(x,66),(x+3,76)],2.4,cor=(24,72,46),afina=False);f.pena([(x+6,150),(x+9,160)],2.4,cor=(24,72,46),afina=False)
    f.pena(M,7,True)
    H=curva([(286,72),(240,66),(200,60),(172,60),(150,66),(96,64),(40,66),(20,74),(18,88),(34,97),(96,98),(140,100),(128,112),(126,126),(136,134),(130,146),(138,160),(156,166),(196,166),(240,158),(286,152)],True);f.forma(H,PELE,6.5,mancha=.05,beira=.10)
    f.pena(curva([(140,100),(168,102),(184,98)]),4.4);f.pena(curva([(136,134),(162,134),(178,130)]),4);f.pena(curva([(150,160),(170,150),(182,142)]),3.4);f.pena(curva([(204,62),(184,78),(152,84),(142,96)]),4.4);f.forma(curva([(22,74),(40,70),(46,78),(38,88),(22,88)],True),(214,46,54),2.8,beira=0)
    f.forma(caixa(262,48,304,174,16),(240,232,214),6,mancha=.05);[f.pena([(270,y),(296,y)],2.6,cor=(190,176,150),afina=False) for y in range(66,168,15)];return f.pronta()
_a=o+'/natal.npz';VER='6'
if os.path.exists(_a) and str(np.load(_a)['ver'])==VER:_z=np.load(_a);NA={k:_z[k].astype('float32') for k in _z.files if k!='ver'}
else:
    from multiprocessing import Pool
    T=[(f'l{i}{b}',lampada,(CORES[i][0],b)) for i in range(4) for b in(0,1)]+[(f'g{n}',grupo,(n,)) for n in range(4)]+[('rabanada',rabanada,()),('cupula',cupula,()),('corrente',corrente,())]+[(f'mes{k}',folha_mes,(k,)) for k in range(6)]+[(f'pet{k}',petala,(k,)) for k in range(3)]+[('casa',casa,()),('porta',porta,()),('braco',tia_braco,())]
    if __name__=='__main__':
        with Pool(4) as p:R=[p.apply_async(f,a) for _,f,a in T];NA={n:r.get() for (n,_,_),r in zip(T,R)}
    else:NA={n:f(*a) for n,f,a in T} # dentro de outro programa, um por vez
    np.savez(_a,ver=VER,**{k:np.clip(v,0,255).round().astype('uint8') for k,v in NA.items()})
if __name__=='__main__':
    tl=np.zeros((1500,2560,3),'float32');tl[:]=(130,76,48)
    for i in range(4):
        for b in(0,1):cola(tl,NA[f'l{i}{b}'],60+90*i,70+120*b,1)
    for n in range(4):cola(tl,NA[f'g{n}'],560+330*n,300,.56)
    x=260;cola(tl,NA['rabanada'],x,900,.55);cola(tl,NA['rabanada'],820,900,.55);cola(tl,NA['cupula'],820,800,.60);cola(tl,NA['corrente'],820,830,.55)
    for k in(0,2,5):cola(tl,NA[f'mes{k}'],1300+400*(k//2),950,.52)
    for k in range(3):cola(tl,NA[f'pet{k}'],1900+100*k,300,1.2)
    cola(tl,NA['casa'],2260,640,.62);cola(tl,NA['braco'],1660,1010,.8);cola(tl,NA['porta'],2120,1330,.42)
    Image.fromarray(tl.clip(0,255).astype('uint8')).resize((1920,1125),Image.LANCZOS).save(o+'/pecas-natal.jpg',quality=92)
