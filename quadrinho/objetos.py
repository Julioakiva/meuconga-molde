# objetos da consulta, desenhados a nanquim: crachá, passagem, foto do casal, celular com as postagens, corações, olho
import sys,math,os,numpy as np,cv2
from PIL import Image
o=sys.argv[1] if len(sys.argv)>1 else '.'
import nanquim as N
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import meio as ME
CREME=(250,238,212);OURO=(255,205,64);CORAL=(232,104,82);AZUL=(74,132,150);VERDE=(98,140,84);PELE=(176,112,72);BR=(255,250,240)
def rosto(im,x0,y0,x1,y1): # recorte do rosto da moça (coordenadas do desenho) em RGBA comum
    a=im[(y0-60)*ME.KM:(y1-60)*ME.KM,(x0-60)*ME.KM:(x1-60)*ME.KM].astype('float32');al=np.maximum(a[...,3:],1)/255;return Image.fromarray(np.dstack([np.clip(a[...,:3]/al,0,255),a[...,3]]).astype('uint8'))
RI=rosto(ME.ANIMA.im[0],180,72,575,560);RIA=rosto(ME.ANIMA.im[1],180,72,575,560);AR=RI.width/RI.height
def cracha():
    f=Folha(560,900,3);
    for a,b in(((150,-20),(262,250)),((410,-20),(298,250))):f.forma(reta([(a[0]-20,a[1]),(a[0]+20,a[1]),(b[0]+16,b[1]),(b[0]-16,b[1])]),AZUL,5)
    f.forma(caixa(244,236,316,300,12),(196,196,190),5);m=f.forma(caixa(50,286,510,880,34),CREME,9);f.forma(caixa(220,306,340,330,12),(120,92,72),4,beira=0)
    q=f._m(caixa(56,352,504,452));f.tinta(q,CORAL);f.pena([(56,352),(504,352)],5,afina=False);f.pena([(56,452),(504,452)],5,afina=False);f.letra('CONTRATADA!',280,404,82,BR,borda=4,cb=TINTA)
    p=f.forma(caixa(150,480,410,744,10),(158,204,208),7);h=250;f.imagem(RI,280-h*AR*1.18/2,492,h*AR*1.18,h*1.18,p);f.pena(caixa(150,480,410,744,10),7,True)
    f.letra('COMEÇA SEGUNDA',280,786,46,TINTA,'Kalam-Bold')
    for y,a,b in((826,130,430),(850,170,390)):f.pena([(a,y),(b,y)],5,cor=(140,110,90))
    f.hachura(m*(f._m(caixa(440,460,510,880))),60,12,2.2,.35);return f.pronta()
def passagem():
    f=Folha(900,480,4);m=f.forma(caixa(24,40,876,440,26),CREME,9);q=f._m(caixa(30,46,870,142));f.tinta(q*m,AZUL);f.pena([(28,142),(872,142)],5,afina=False);f.letra('PASSAGEM',52,96,76,BR,anc='lm',borda=4,cb=TINTA);f.letra('SÓ ALEGRIA',846,96,54,OURO,anc='rm',borda=4,cb=TINTA)
    f.letra('PRAIA!',56,232,136,CORAL,anc='lm',borda=5,cb=TINTA)
    # avião
    A=lambda P:[(492+(x*math.cos(-.28)-y*math.sin(-.28))*.88,268+(x*math.sin(-.28)+y*math.cos(-.28))*1.0) for x,y in P]
    f.forma(curva(A([(-6,-10),(60,-92),(94,-92),(74,-8)]),True),(214,206,190),6);f.forma(curva(A([(-104,-4),(-128,-66),(-98,-64),(-66,-12)]),True),CORAL,6);f.forma(curva(A([(-120,2),(-60,-22),(70,-24),(128,-12),(146,6),(120,20),(20,26),(-70,18)]),True),BR,7);f.forma(curva(A([(0,8),(-34,86),(-4,88),(68,14)]),True),(226,218,204),6)
    for k in range(5):f.forma(bola(*A([(-30+26*k,-6)])[0],6),AZUL,3,beira=0)
    f.pena([(640,150),(640,438)],4,cor=(120,92,72))
    for y in range(160,436,22):f._poe(CREME,f._m(caixa(634,y,646,y+9)))
    r=np.random.default_rng(2);x=672
    while x<838:w=r.choice([4,7,11]);f._poe(TINTA,f._m(caixa(x,180,x+w,330)));x+=w+r.choice([5,8])
    f.letra('EU VOU!',756,382,58,TINTA);f.pena(curva([(60,330),(130,316),(200,338),(270,320),(330,336)]),6,cor=AZUL);f.pena(curva([(60,366),(130,352),(200,374),(270,356),(330,372)]),6,cor=AZUL);f.letra('ida e volta',60,408,38,TINTA,'Kalam-Bold',anc='lm');return f.pronta()
def rapaz(f,x,y,s,contorno=False): # namorado: boné para trás, óculos escuros e sorriso
    T=lambda P:[(x+a*s,y+b*s) for a,b in P];corpo=curva(T([(-150,240),(-138,150),(-78,112),(-34,98),(-30,60),(30,60),(34,98),(78,112),(138,150),(150,240)]));cab=curva(T([(-70,-40),(-66,30),(-40,76),(0,92),(40,76),(66,30),(70,-40),(40,-104),(-40,-104)]),True)
    if contorno:
        for P in(corpo,np.vstack([cab,cab[:3]])):
            d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
            for k in range(0,int(d[-1]),34):u=np.linspace(k,min(k+18,d[-1]),6);f.pena(np.stack([np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1])],1),7*s**.3,cor=(120,92,72),afina=False)
        return
    f.forma(np.vstack([corpo,T([(150,320),(-150,320)])]),(92,112,96),7*s**.4);f.forma(reta(T([(-30,58),(30,58),(32,104),(0,126),(-32,104)])),PELE,5*s**.4);f.forma(bola(*T([(-72,-2)])[0],16*s,24*s),PELE,5*s**.4);f.forma(bola(*T([(72,-2)])[0],16*s,24*s),PELE,5*s**.4);f.forma(cab,PELE,7*s**.4)
    f.forma(curva(T([(-76,-34),(-72,-92),(-30,-128),(30,-128),(72,-92),(76,-34),(0,-52)]),True),CORAL,7*s**.4);f.forma(curva(T([(-40,-46),(0,-60),(40,-46),(30,-34),(-30,-34)]),True),(196,82,66),4*s**.4)
    for k in(-1,1):f.forma(curva(T([(k*8,-18),(k*52,-22),(k*56,6),(k*34,20),(k*12,10)]),True),(34,26,30),5*s**.4);f.pena(T([(k*20,-10),(k*32,2)]),4*s,cor=(220,226,232))
    f.pena(T([(-10,-14),(10,-14)]),6*s);f.pena(curva(T([(-4,14),(6,30),(-6,34)])),4*s);f.forma(curva(T([(-30,46),(0,54),(32,44),(20,66),(0,72),(-18,66)]),True),BR,5*s**.4)
def casal(sumiu=False,dois=True):
    f=Folha(700,760,5 if not sumiu else 6);f.forma(caixa(20,20,680,740,6),BR,9);p=f.forma(caixa(56,56,644,606),(238,176,150),6,mancha=.10)
    for a in range(12):an=a*30;g=[(350,330)]+[(350+520*math.cos(math.radians(an+k)),330+520*math.sin(math.radians(an+k))) for k in(0,14)];f._poe((248,206,178),f._m(reta(g))*p*.7)
    g=Folha(700,760,7);rapaz(g,220,350,1.22,sumiu);a=g.a*p;f.c=f.c*(1-a[...,None])+g.c*a[...,None]
    h=560;f.imagem(RI,318,140,h*AR,h,p);f.pena(caixa(56,56,644,606),7,True)
    if not sumiu:f.letra('EU E MEU AMOR',350,672,66,CORAL,borda=0)
    else:f.letra('EU E…',350,672,66,TINTA)
    return f.pronta()
def coracao(t=150,cor=(226,62,58)):
    f=Folha(t,t,8);a=np.linspace(0,2*np.pi,70,endpoint=False);x=16*np.sin(a)**3;y=-(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a));k=t*.027;f.forma(np.stack([t/2+x*k,t*.47+y*k],1),cor,t*.05);f.pena(curva([(t*.24,t*.40),(t*.27,t*.28),(t*.36,t*.22)]),t*.045,cor=BR);return f.pronta()
def joinha(t=150):
    f=Folha(t,t,9);k=t/150;f.forma(bola(t/2,t/2,t*.44),AZUL,t*.045);T=lambda P:[(a*k,b*k) for a,b in P];f.forma(curva(T([(58,70),(74,56),(78,30),(92,32),(94,58),(116,60),(118,78),(112,104),(92,110),(58,104)]),True,8),BR,t*.03);f.forma(caixa(36*k,66*k,56*k,110*k,4),BR,t*.03);return f.pronta()
LP,AP=560,1020 # tela do celular
def _topo(f):f.forma(bola(58,64,34),OURO,4);f.imagem(RI,28,26,62,62/AR,f._m(bola(58,64,31)));f.letra('Super Reservada',106,56,40,TINTA,'Kalam-Bold',anc='lm');f.letra('agora mesmo',106,90,24,(130,104,88),'Kalam-Bold',anc='lm')
def _pe(f,y,n,leg):f.imagem(Image.fromarray(np.dstack([np.clip(CO[...,:3]/np.maximum(CO[...,3:]/255,.004),0,255),CO[...,3]]).astype('uint8')),20,y,62,62);f.letra(n,92,y+32,40,TINTA,'Kalam-Bold',anc='lm');[f.letra(q,26,y+92+42*k,34,(60,40,32),'Kalam-Bold',anc='lm') for k,q in enumerate(leg)]
CO=coracao(150)
def post(n):
    f=Folha(LP,AP,20+n);f._poe(BR,np.ones_like(f.a));_topo(f);y0,y1=118,800
    p=f._m(caixa(0,y0,LP,y1))
    if n==0:
        f.tinta(p,(150,200,204),.10,0);r=np.random.default_rng(5)
        for k in range(46):x,y=r.random()*LP,y0+r.random()*430;f._poe([OURO,CORAL,BR,VERDE][k%4],f._m(reta([(x,y),(x+16,y+7),(x+11,y+20),(x-4,y+11)]))*p)
        h=720;f.imagem(RI,30,196,h*AR*.92,h*.92,p);q=cv2.resize(CR,(int(230*2),int(370*2)),interpolation=cv2.INTER_AREA);al=np.maximum(q[...,3:],1)/255;f.imagem(Image.fromarray(np.dstack([np.clip(q[...,:3]/al,0,255),q[...,3]]).astype('uint8')).rotate(-9,Image.BICUBIC,expand=True),318,420,280,410,p);f.letra('EMPREGO NOVO!!!',LP/2,182,82,OURO,borda=7,cb=TINTA,giro=2);_pe(f,814,'1.284',['nem assinei ainda kkkk'])
    elif n==1:
        f.tinta(p,(112,176,206),.10,0);f.forma(bola(460,230,62),OURO,6);
        for cx,cy,s in((130,250,1),(420,420,.8)):f.forma(curva([(cx-90*s,cy+24*s),(cx-60*s,cy-14*s),(cx-10*s,cy-34*s),(cx+44*s,cy-22*s),(cx+92*s,cy+20*s),(cx,cy+34*s)],True),BR,5)
        f.tinta(f._m(reta([(0,620),(LP,600),(LP,y1),(0,y1)])),(232,206,150),.08,0);f.tinta(f._m(np.vstack([curva([(0,560),(140,548),(280,566),(420,548),(LP,560)]),[(LP,612),(0,628)]])),(58,132,158),.10,0);f.pena(curva([(0,560),(140,548),(280,566),(420,548),(LP,560)]),5)
        # mala
        f.forma(caixa(330,560,500,760,18),CORAL,8);f.pena([(382,560),(382,524),(448,524),(448,560)],10,afina=False);[f.pena([(x,570),(x,750)],5) for x in(368,462)];f.letra('FALTAM',LP/2-20,318,96,BR,borda=8,cb=TINTA,giro=3);f.letra('30',150,470,250,OURO,borda=10,cb=TINTA,giro=3);f.letra('DIAS!',196,650,120,BR,borda=8,cb=TINTA,giro=3);_pe(f,814,'2.310',['avisei TODO mundo!!'])
    else:
        f.tinta(p,(238,176,150),.1,0);h=430;q=cv2.resize(CS,(1080,1172),interpolation=cv2.INTER_AREA)[90:930,90:990];f.imagem(Image.fromarray(np.dstack([np.clip(q[...,:3],0,255),np.full(q.shape[:2],255)]).astype('uint8')),0,y0,LP,LP*840/900);f._poe(BR,f._m(caixa(0,y0+LP*840/900,LP,AP)));f.pena([(0,y0+LP*840/900),(LP,y0+LP*840/900)],4,afina=False);_pe(f,656,'3.977',[])
        f.letra('AMOR DA',LP/2,540,84,BR,borda=8,cb=TINTA,giro=2);f.letra('MINHA VIDA',LP/2,614,92,OURO,borda=8,cb=TINTA,giro=2)
    return f.pronta()
def textao():
    T='Gente, eu preciso falar. Eu nunca, NUNCA senti isso por ninguém. Quando ele me olhou eu soube na hora. É ele. É pra sempre. Já escolhi o nome dos filhos. Já marquei a mãe dele. Já marquei o pai dele. Já marquei o ex, pra ele ver. Quem torce contra vai ter que engolir. Obrigada, meu amor, por cada segundo. Por cada bom dia. Por cada figurinha. Eu te amo mais que tudo nessa vida e na outra também. Continua nos comentários'
    L=[];l=''
    for w in T.split():
        if len(l)+len(w)>30:L.append(l);l=''
        l=(l+' '+w).strip()
    L.append(l);h=40+44*len(L);f=Folha(LP,h,30);f._poe(BR,np.ones_like(f.a));[f.letra(q,26,34+44*k,34,(60,40,32),'Kalam-Bold',anc='lm') for k,q in enumerate(L)];return f.pronta()
def celular():
    f=Folha(LP+60,AP+130,11);m=f.forma(caixa(8,8,LP+52,AP+122,64),(44,34,36),9,mancha=.05);f.pena(caixa(22,22,LP+38,AP+108,52),3,True,cor=(110,92,88));f.forma(caixa(LP/2-40,26,LP/2+100,48,10),(20,14,14),0);return f.pronta()
def cartao(n):
    f=Folha(330,390,40+n);f.forma(caixa(10,10,320,380,8),BR,7);p=f.forma(caixa(30,30,300,300),(112,176,206) if n%2 else (238,170,120),5,mancha=.1);f.letra('FALTAM',165,72,52,BR,borda=5,cb=TINTA);f.letra(str(n),165,178,170,OURO,borda=7,cb=TINTA);f.letra('DIAS',165,268,52,BR,borda=5,cb=TINTA)
    f.imagem(Image.fromarray(np.dstack([np.clip(CO[...,:3]/np.maximum(CO[...,3:]/255,.004),0,255),CO[...,3]]).astype('uint8')),34,316,46,46);f.letra('curtam!!',92,340,34,(60,40,32),'Kalam-Bold',anc='lm');return f.pronta()
_a=o+'/objetos.npz';VER='7'
if os.path.exists(_a) and str(np.load(_a)['ver'])==VER:_z=np.load(_a);OB={k:_z[k].astype('float32') for k in _z.files if k!='ver'}
else:
    CR=cracha();CS=casal();OB=dict(cracha=CR,passagem=passagem(),casal=CS,casal2=casal(True),coracao=CO,joinha=joinha(),post0=post(0),post1=post(1),post2=post(2),textao=textao(),celular=celular(),**{f'c{n}':cartao(n) for n in range(30,22,-1)});np.savez(_a,ver=VER,**{k:np.clip(v,0,255).round().astype('uint8') for k,v in OB.items()})
if __name__=='__main__':
    tl=np.zeros((1500,2560,3),'float32');tl[:]=(130,76,48);x=20
    for k,e in(('cracha',.8),('passagem',.62),('casal',.72),('casal2',.72)):im=OB[k];cola(tl,im,x+im.shape[1]*e/2,20+im.shape[0]*e/2,e);x+=im.shape[1]*e+14
    x=20
    for k in range(3):cola(tl,OB['celular'],x+230,1110,.62);cola(tl,OB[f'post{k}'],x+230,1106,.62);x+=410
    for k in('textao','c30','c29','coracao','joinha'):im=OB[k];e=.62;cola(tl,im,x+im.shape[1]*e/2+10,820+im.shape[0]*e/2,e);x+=im.shape[1]*e+10
    Image.fromarray(tl.clip(0,255).astype('uint8')).resize((1920,1125),Image.LANCZOS).save(o+'/objetos.jpg',quality=92)
