# peças do vídeo das cores: vestido em cada cor (na mão da ruiva e no cabide), tia de oncinha, abebé de Oxum, etiquetas, cachoeira, varal
import sys,math,os,numpy as np,cv2
o=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__));sys.argv=[sys.argv[0],o];sys.path.insert(0,o)
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA,_nuvem
SC='/tmp/claude-0/s/549310663634/scratchpad/';OURO=(255,206,84)
def cola4(tl,im,x,y,esc=1,giro=0): # cola numa peça que também tem transparência
    h,w=im.shape[:2];g=math.radians(giro);c,n=math.cos(g)*esc,math.sin(g)*esc;r=np.clip(cv2.warpAffine(im,np.float32([[c,-n,x-c*w/2+n*h/2],[n,c,y-n*w/2-c*h/2]]),(tl.shape[1],tl.shape[0]),flags=cv2.INTER_LINEAR),0,255);tl*=1-r[...,3:]/255;tl+=r
# ---------- tecidos ----------
Lk=(0,.35,.62,.82,.93,1.)
TEC=dict(ouro=((24,14,11),(60,30,4),(158,92,8),(214,142,20),(242,186,46),(255,226,118)),rosa=((24,14,11),(84,10,52),(204,54,126),(243,106,172),(255,150,202),(255,206,232)),preto=((3,3,4),(6,5,8),(13,12,16),(23,22,28),(36,34,43),(74,72,86)),vermelho=((24,8,8),(80,6,10),(150,14,24),(206,28,38),(232,54,56),(255,126,114)),azul=((14,18,30),(12,48,88),(60,132,196),(108,184,234),(152,214,247),(208,240,255)),verde=((8,20,12),(8,48,24),(20,108,56),(38,150,80),(72,188,108),(156,230,166)),lilas=((20,12,30),(48,20,78),(118,68,168),(158,106,206),(190,146,230),(228,204,252)),velho=((34,26,20),(70,58,46),(158,142,116),(196,180,150),(214,200,170),(226,214,188)),branco=((24,14,11),(80,74,72),(170,166,168),(224,222,222),(246,244,240),(255,254,250)))
def onca(h,w,esc=1.,seed=5): # pele de onça: rosetas quebradas
    r=np.random.default_rng(seed);n=_nuvem(seed,h,w,(90,40,16))[...,None];im=np.array((228,166,86),'float32')*(1+.045*n);im=im.astype('float32');P=[];d=74*esc
    for _ in range(int(h*w/(d*d)*14)):
        x,y=r.random()*w,r.random()*h
        if all((x-a)**2+(y-b)**2>(d*.92)**2 for a,b in P[-1400:]):P.append((x,y))
    for x,y in P:
        R_=d*(.30+.10*r.random());g=r.random()*6.28;ex=.72+.3*r.random();N_=22;W=[(x+R_*(1+.16*math.sin(3*a+g)+.10*r.normal())*math.cos(a)*1.12,y+R_*(1+.16*math.cos(2*a+g)+.10*r.normal())*math.sin(a)*ex) for a in np.linspace(0,6.283,N_,endpoint=False)];cv2.fillPoly(im,[np.round(np.array(W)*8).astype('int32')],(176,108,46),cv2.LINE_AA,3)
        k=int(r.integers(2,4));s=r.random()*6.28
        for j in range(k): # pedaços escuros em volta
            a0=s+j*6.283/k;a1=a0+6.283/k*(.60+.16*r.random());A=np.linspace(a0,a1,12);Q=[(x+R_*1.06*math.cos(a)*1.12,y+R_*1.06*math.sin(a)*ex) for a in A]
            for i,(u,v) in enumerate(Q):cv2.circle(im,(int(u*8),int(v*8)),int(8*d*.095*(.75+.55*math.sin(math.pi*i/11))),(46,26,16),-1,cv2.LINE_AA,3)
    for _ in range(int(len(P)*.8)):x,y=r.random()*w,r.random()*h;min((x-a)**2+(y-b)**2 for a,b in P)>(d*.52)**2 and cv2.circle(im,(int(x*8),int(y*8)),int(8*d*.07),(46,26,16),-1,cv2.LINE_AA,3)
    return np.clip(im,0,255)
def pinta(L,cor,tex=None): # L = claridade do tecido branco (0 a 1)
    if cor=='onca':s=np.interp(L,Lk,(.08,.22,.62,.84,.97,1.06)).astype('float32')[...,None];return np.clip(tex*s,0,255)
    T=np.array(TEC[cor],'float32');return np.dstack([np.interp(L,Lk,T[:,k]) for k in range(3)]).astype('float32')
# ---------- o vestido na mão da ruiva ----------
z=np.load(o+'/desenhos/ruiva.npz');VA=np.load(o+'/desenhos/ruiva-vest.npy')[...,0].astype('float32')/255
def mascara_susto():
    q=z['susto0'].astype('float32');a=q[...,3]/255;c=q[...,:3]/np.maximum(a,.05)[...,None];hsv=cv2.cvtColor((c/255).clip(0,1),cv2.COLOR_RGB2HSV);P=[(430,1050),(560,1060),(600,1110),(660,1100),(700,1060),(870,1040),(950,1150),(910,1250),(890,1340),(865,1500),(855,1650),(865,1800),(915,2060),(245,2060),(318,1760),(375,1500),(352,1300),(400,1180)]
    m=np.zeros(a.shape,'uint8');cv2.fillPoly(m,[np.array(P,'int32')],1);lilas=(c[...,0]>c[...,1]+9)&(c[...,2]>c[...,1]+9);k=((hsv[...,1]<.20)&(hsv[...,2]>.58)&(m>0)&~lilas).astype('uint8');k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21)));lilas=cv2.morphologyEx(((c[...,0]>c[...,1]+14)&(c[...,2]>c[...,1]+14)).astype('uint8'),cv2.MORPH_OPEN,np.ones((7,7),'uint8'));k=k&(1-lilas)
    pele=((hsv[...,1]>.26)&(hsv[...,2]>.35)).astype('uint8');pele=cv2.morphologyEx(pele,cv2.MORPH_OPEN,np.ones((5,5),'uint8'));k=k&(1-cv2.dilate(pele,np.ones((3,3),'uint8')));n,L,st,_=cv2.connectedComponentsWithStats(k);k=np.isin(L,[j for j in range(1,n) if st[j,4]>2500]).astype('uint8');k=cv2.erode(k,np.ones((4,4),'uint8'));return cv2.GaussianBlur(k.astype('float32'),(0,0),1.8)
VS=mascara_susto()
def veste(pose,m,cor,tex=None,extra=None): # só o vestido, colorido, premultiplicado
    q=z[pose+'0'].astype('float32');a=q[...,3]/255;c=q[...,:3]/np.maximum(a,.05)[...,None];L=np.clip(c.mean(2)/246,0,1);r=pinta(L,cor,tex)
    if extra is not None:r=extra(r,L)
    m_=m*a;return np.dstack([r*m_[...,None],m_*255]).clip(0,255).round().astype('uint8')
def remendo(r,L): # vestido do ano passado: um remendo e um fio solto
    h,w=L.shape;f=Folha(240,230,31,2);f.forma(caixa(24,24,214,204,18),(96,140,196),7,mancha=.05,beira=.12)
    for k in range(4):f.pena([(30,56+42*k),(210,56+42*k)],5,cor=(238,240,250),afina=False,treme=.4);f.pena([(54+42*k,30),(54+42*k,200)],5,cor=(238,240,250),afina=False,treme=.4)
    for k in range(5):
        for (x,y,dx,dy) in((40+38*k,24,0,1),(40+38*k,204,0,1),(24,42+36*k,1,0),(214,42+36*k,1,0)):f.pena([(x-12*dx,y-12*dy),(x+12*dx,y+12*dy)],5,cor=(200,40,40),afina=False,treme=.3)
    p=f.pronta();t=np.zeros((h,w,3),'float32');t[:]=r;cola(t,p,*REM,1.0,-9);return t
REM=(640,1210)
def ruivas():
    Z={};T_=onca(2048,1152,1.05)
    for c in('ouro','rosa','preto','azul','vermelho','verde','lilas','onca'):Z['A_'+c]=veste('animada',VA,c,T_)
    for c in('preto','velho','rosa'):Z['S_'+c]=veste('susto',VS,c,T_,remendo if c=='velho' else None)
    return Z
def tudo():
    Z={}
    # ---------- vestido de cabide (ícone) ----------
    V=np.load(SC+'branco/branco.npz')['vestido'].astype('float32');a=V[...,3:]/255;c=V[...,:3]/np.maximum(a,.05);L=np.clip(c.mean(2)/250,0,1);t2=onca(560,420,.72,9)
    for k in('ouro','rosa','preto','azul','vermelho','verde','lilas','velho','branco','onca'):Z['v_'+k]=(np.dstack([pinta(L,k,t2)*a,V[...,3]])).clip(0,255).round().astype('uint8')
    b=np.ascontiguousarray(Z['v_velho'].astype('float32'));f=Folha(110,104,33,2);f.forma(caixa(14,14,96,92,10),(96,140,196),6,mancha=.05,beira=.1);[f.pena([(18,34+20*k),(92,34+20*k)],4,cor=(238,240,250),afina=False,treme=.3) for k in range(3)];p=f.pronta();cola4(b,p,250,400,1.,-10);Z['v_velho']=b.clip(0,255).round().astype('uint8')
    f=Folha(420,230,41,2);f.pena(curva([(210,120),(212,86),(236,70),(236,40),(208,26),(186,44)]),11,afina=False);f.pena(curva([(210,120),(212,86),(236,70),(236,40),(208,26),(186,44)]),4,cor=(206,212,224),afina=False,treme=.3);f.forma(curva([(210,112),(300,150),(392,190),(398,214),(376,216),(210,160),(44,216),(22,214),(28,190),(120,150)],True),(206,146,84),8,beira=.14);Z['cabide']=f.pronta()
    # ---------- a tia de oncinha ----------
    p=np.load(SC+'tia/passantes.npz');tx=onca(2538,903,.80,12)
    for b_ in(0,1):
        q=p[f'c2{b_}'].astype('float32');al=q[...,3]/255;c=q[...,:3]/np.maximum(al,.05)[...,None];R_,G_,B_=c[...,0],c[...,1],c[...,2];yy=np.arange(2538)[:,None];mx=c.max(2)
        blusa=((R_-G_)/np.maximum(R_,1)>.45)&(R_>90)&(yy>470)&(yy<1230);saia=(yy>960)&(B_>R_+14)&(B_>46);saia=cv2.morphologyEx(saia.astype('uint8'),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))>0;saia&=(yy>960)&~((R_>G_+26)&(R_>B_+40));m=(blusa|saia).astype('uint8');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),'uint8')).astype('float32')
        lb=np.where(blusa,mx/240,0).astype('float32');bl=(B_>R_+14)&(yy>960);ls=np.where(bl,mx/178,0).astype('float32');w_=bl.astype('float32');ls=cv2.GaussianBlur(ls,(0,0),4)/np.maximum(cv2.GaussianBlur(w_,(0,0),4),.02);sh=np.where(blusa,lb,ls);sh=np.clip(sh,.12,1.08);tinta=np.clip((62-mx)/40,0,1)*(yy>480);r=tx*sh[...,None]*(1-tinta[...,None])+np.array(TINTA,'float32')*tinta[...,None];m=cv2.GaussianBlur(m,(0,0),1.1)[...,None];c=c*(1-m)+r*m;q=np.dstack([np.clip(c,0,255)*al[...,None],q[...,3]])
        f=Folha(903,800,51,2)
        for k,(ry,n_,rr) in enumerate(((92,17,12),(150,23,13))): # colar de bolas douradas
            for a_ in np.linspace(math.pi*.02,math.pi*.98,n_):f.forma(bola(452+(98+12*k)*math.cos(a_),520+ry*math.sin(a_),rr),(250,196,70) if k else (255,236,190),5,beira=.22)
        for sx in(-1,1): # argola
            f.pena(bola(454+sx*122,420,30,38),12,True);f.pena(bola(454+sx*122,420,30,38),5,True,cor=(255,206,84),treme=.3)
        for sx in(-1,1): # óculos de gatinho
            X=lambda u,v:(455+sx*u,300+v);f.forma(curva([X(10,-24),X(60,-40),X(112,-54),X(136,-66),X(130,-18),X(104,34),X(58,42),X(18,18)],True),(196,30,60),9,beira=.10);f.forma(curva([X(22,-14),X(62,-26),X(104,-36),X(110,-10),X(92,20),X(58,28),X(28,10)],True),(34,22,34),4,beira=.05);f.pena([X(48,-12),X(66,14)],7,cor=(226,226,240),treme=.3);f.pena([X(70,-16),X(80,2)],5,cor=(226,226,240),treme=.3);[f.forma(bola(*X(116+6*j,-50+11*j),4),(255,236,170),2) for j in range(3)]
        f.pena([(440,288),(455,282),(470,288)],10,afina=False);g=f.pronta();t=q[:800].copy();a_=g[...,3:]/255;t=np.dstack([t[...,:3]*(1-a_)+g[...,:3],255*(1-(1-t[...,3:]/255)*(1-a_))]);q[:800]=t;Z[f'tia{b_}']=q.clip(0,255).round().astype('uint8')
    # ---------- abebé: o espelho de Oxum ----------
    f=Folha(760,1160,61,2);f.forma(curva([(346,740),(414,740),(424,860),(410,980),(430,1080),(380,1126),(330,1080),(350,980),(336,860)],True),(240,178,58),13,beira=.22);[f.forma(bola(380,y,46,20),(255,220,110),9,beira=.2) for y in(764,900,1030)]
    P=[]
    for k in range(16*6):a=2*math.pi*k/96;r_=330+26*abs(math.sin(a*8));P.append((380+r_*math.cos(a),390+r_*math.sin(a)))
    f.forma(P,(238,176,54),13,mancha=.08,beira=.20);f.forma(bola(380,390,292),(255,214,96),9,beira=.16)
    for k in range(16):a=2*math.pi*k/16+.196;f.forma(bola(380+314*math.cos(a),390+314*math.sin(a),17),(255,250,228),6,beira=.2)
    for k in range(8): # florzinhas no aro
        a=2*math.pi*k/8;x,y=380+260*math.cos(a),390+260*math.sin(a);[f.forma(bola(x+15*math.cos(b),y+15*math.sin(b),11),(255,244,190),4) for b in np.linspace(0,6.28,6)[:-1]];f.forma(bola(x,y,9),(226,120,30),4)
    f.forma(bola(380,390,218),(170,222,244),11,mancha=.05,beira=.22);[f.pena(P_,e,cor=(255,255,255),treme=.4) for P_,e in(([(250,410),(350,280)],15),([(290,440),(420,268)],11),([(430,520),(500,430)],9))];Z['abebe']=f.pronta()
    # ---------- etiquetas ----------
    f=Folha(250,330,71,2);f.pena(curva([(126,66),(110,40),(120,16)]),7);f.forma(reta([(78,46),(174,46),(226,96),(226,306),(26,306),(26,96)]),(255,246,220),10,mancha=.03,beira=.08);f.forma(bola(126,84,15),(120,90,60),6);f.letra('?',126,206,176,(206,30,40),anc='mm');Z['etq']=f.pronta()
    f=Folha(330,240,73,2);f.pena(curva([(46,120),(20,96),(6,70)]),7);f.forma(reta([(80,30),(306,30),(306,210),(80,210),(28,120)]),(255,246,220),10,mancha=.03,beira=.08);f.forma(bola(72,120,14),(120,90,60),6);f.letra('2026',204,124,92,(60,40,30),anc='mm');Z['e2026']=f.pronta()
    f=Folha(620,430,75,2);f.forma(reta([(140,36),(588,36),(588,394),(140,394),(34,215)]),(255,250,236),14,mancha=.03,beira=.08);f.forma(bola(116,215,24),(120,90,60),9);f.letra('GRIFE FAMOSA',372,116,62,(60,40,30),anc='mm');f.pena([(180,160),(560,160)],6);f.letra('R$ 999',368,262,150,(206,30,40),anc='mm');Z['preco']=f.pronta()
    f=Folha(80,170,77,2);f.forma(reta([(20,12),(38,12),(38,96),(40,156),(24,156),(16,96)]),(222,166,98),6,beira=.1);f.forma(reta([(42,12),(60,12),(64,96),(56,156),(40,156),(42,96)]),(206,146,80),6,beira=.1);f.pena([(14,70),(66,70)],9,cor=(150,156,170),afina=False);Z['pregador']=f.pronta()
    # ---------- cachoeira de Oxum: pedras na frente, água atrás ----------
    f=Folha(1080,1920,81,1);r=np.random.default_rng(4)
    for sx in(0,1):
        for y,rx,ry,dx in((120,330,250,0),(420,250,230,-10),(720,215,220,-20),(1010,250,230,-6),(1290,310,230,20)):
            x=(-60+dx if sx==0 else 1140-dx);Q=[(x+rx*(1+.10*r.normal())*math.cos(a),y+ry*(1+.08*r.normal())*math.sin(a)) for a in np.linspace(0,6.283,11)[:-1]];m=f.forma(curva(Q,True),(98,74,58) if (y//10)%2 else (116,88,66),13,mancha=.12,beira=.30);f.hachura(m,40 if sx else -40,26,3.4,.32)
            for _ in range(3):u=x+(1 if sx==0 else -1)*rx*(.35+.4*r.random());v=y-ry*.45+ry*.5*r.random();f.forma(curva([(u-46,v),(u-10,v-20),(u+44,v-6),(u+30,v+14),(u-24,v+16)],True),(92,140,70),6,beira=.2)
    Z['pedras']=f.pronta();h=1024;q=np.zeros((h,1080),'float32');r=np.random.default_rng(8)
    for _ in range(900):x=r.random()*1080;y=int(r.random()*h);l=int(90+260*r.random());e=1.2+3.6*r.random();v=.35+.65*r.random();[cv2.line(q,(int(x*8),int((y+d)*8)),(int((x+4*r.normal())*8),int((y+d+l)*8)),v,max(1,int(e)),cv2.LINE_AA,3) for d in(-h,0,h)]
    Z['fios']=np.clip(cv2.GaussianBlur(q,(3,9),0),0,1).astype('float16');return Z
if __name__=='__main__':
    q=os.environ.get('SO','tudo ruivas').split();sv=lambda n,Z:np.savez(o+f'/{n}.npz',**{k:(v if v.dtype!=np.float32 else v.clip(0,255).round().astype('uint8')) for k,v in Z.items()})
    'ruivas' in q and sv('cor_ruiva',ruivas());'tudo' in q and sv('cor',tudo());sys.exit()
    Z=tudo();np.savez(o+'/cor.npz',**{k:(v if v.dtype!=np.float32 else v.clip(0,255).round().astype('uint8')) for k,v in Z.items()});print({k:v.shape for k,v in Z.items()},os.path.getsize(o+'/cor.npz')//1048576,'MB')
