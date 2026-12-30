# peças do "Nível difícil": fundos de raios com retícula, moedas, folhas, pipoca, velas, arco-íris e o vulto do velho sentado
import os,sys,math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
AQ=os.path.dirname(os.path.abspath(__file__))
if len(sys.argv)<2:sys.argv.append(AQ)
from nanquim import Folha,curva,reta,caixa,bola,TINTA,_nuvem
LARG,ALT=1080,1920;NPZ=AQ+'/dificil.npz'
def raiado(c1,c2,c0,cx,cy,n,seed,meio=.55,ponto=(0,0,0),fp=.30): # raios em dois tons, clarão no centro e retícula de gibi nas beiradas
    y,x=np.mgrid[0:ALT,0:LARG].astype('float32');a=np.arctan2(y-cy,x-cx);v=np.sin(a*n/2+.22*np.sin(a*3+seed));m=np.clip(v*34+.5,0,1)[...,None];z=np.array(c1,'float32')*(1-m)+np.array(c2,'float32')*m
    d=np.hypot((x-cx)/760,(y-cy)/980);g=np.exp(-(d/.62)**2)[...,None]*meio;z=z*(1-g)+np.array(c0,'float32')*g;p=22;u,w=(x+y)*.7071/p,(x-y)*.7071/p;r=np.hypot(u-np.round(u),w-np.round(w));t=np.clip((d-.55)/1.0,0,1)*.54;h=np.clip((t-r)*p*.9+.5,0,1)[...,None]*fp*(t>.03)[...,None];z=z*(1-h)+np.array(ponto,'float32')*h
    return np.clip(z*(1+.035*cv2.resize(_nuvem(seed,960,540),(LARG,ALT))[...,None])*(1.06-.34*np.clip(d-.55,0,1))[...,None],0,255).round().astype('uint8')
def halo(c1,c2,cx,cy,seed): # noite com luz da cor do Orixá atrás do vulto
    y,x=np.mgrid[0:ALT,0:LARG].astype('float32');d=np.hypot((x-cx)/560,(y-cy)/760);n=cv2.resize(_nuvem(seed,960,540),(LARG,ALT));g=np.clip(np.exp(-(d/.80)**2)*(1+.12*n),0,1.1)[...,None];z=np.array(c1,'float32')*(1-g)+np.array(c2,'float32')*g
    a=np.arctan2(y-cy,x-cx);v=(.5+.5*np.sin(a*15+.4*np.sin(a*4+seed)))**3*np.exp(-((d-.7)/.7)**2);z=z*(1+.30*v[...,None]);p=20;u,w=(x+y)*.7071/p,(x-y)*.7071/p;r=np.hypot(u-np.round(u),w-np.round(w));t=np.clip(1.05-d,0,1)*.42;h=np.clip((t-r)*p*.8+.5,0,1)[...,None]*.20*(t>.04)[...,None];z=z*(1-h)+np.minimum(255,np.array(c2,'float32')*1.35)*h
    return np.clip(z,0,255).round().astype('uint8')
def arco(f,P,cor,e1,e2):f.pena(P,e1,afina=False,treme=.5);f.pena(P,e2,cor=cor,afina=False,treme=.4)
def pipoca(f,x,y,s,seed): # flor de Omolu
    r=np.random.default_rng(seed);B=[(x+s*.46*math.cos(a+r.normal()*.2),y+s*.42*math.sin(a+r.normal()*.2),s*(.36+.14*r.random())) for a in np.linspace(0,6.283,6)[:-1]]+[(x,y,s*.40)]
    m=np.zeros_like(f.a);n=m.copy()
    for a,b,c in B:m=np.maximum(m,f._m(bola(a,b,c+s*.075)));n=np.maximum(n,f._m(bola(a,b,c)))
    f._poe(TINTA,m);f.tinta(n,(250,240,214),.03,.20)
    for a,b,c in B[:5]:f.pena(curva([(a-c*.5,b-c*.1),(a-c*.1,b-c*.55),(a+c*.45,b-c*.35)]),max(2,s*.05),cor=(196,164,110))
    f._poe((206,142,52),f._m(bola(x+s*.05,y+s*.10,s*.15,s*.11))*.85)
def folha(f,x,y,L,g,cor,seed): # folha com nervura
    r=np.random.default_rng(seed);c,n=math.cos(math.radians(g)),math.sin(math.radians(g));T=lambda P:[(x+c*a-n*b,y+n*a+c*b) for a,b in P];w=L*(.24+.06*r.random());b=L*.05*r.normal()
    m=f.forma(curva(T([(-L*.5,0),(-L*.25,-w*.85),(L*.10,-w+b),(L*.5,b),(L*.12,w+b),(-L*.24,w*.85)]),True),cor,max(4,L*.036),mancha=.10,beira=.22);f.pena(curva(T([(-L*.62,0),(-L*.2,-b),(L*.42,b)])),max(3,L*.028),cor=tuple(int(v*.45) for v in cor))
    for k in(-.28,-.06,.16):[f.pena(T([(L*k,0),(L*(k+.13),s*w*.62)]),max(2,L*.018),cor=tuple(int(v*.55) for v in cor)) for s in(-1,1)]
def moeda(tipo): # 220 x 220
    f=Folha(220,220,40+len(tipo),2);cor=dict(q=(60,34,26),q5=(150,26,28),nana=(116,66,160),oxumare=(36,120,96),omolu=(104,62,34),ossaim=(44,120,58))[tipo];f.forma(bola(110,110,100),(240,182,66),9,mancha=.06,beira=.25);f.forma(bola(110,110,77),cor,6,mancha=.08,beira=.30)
    if tipo in('q','q5'):f.letra('?',110,114,118,(255,226,130) if tipo=='q' else (255,244,214),borda=5,cb=TINTA)
    if tipo=='nana':arco(f,curva([(88,168),(96,128),(98,92),(104,66),(126,54),(148,66),(148,90),(130,100),(118,90)]),(246,238,250),30,18);[f.pena([(84+6*k*.3,150-k*26),(108+4*k*.3,146-k*26)],5,cor=(116,66,160)) for k in range(3)]
    if tipo=='oxumare':[f._poe(c,f._m(bola(110,146,r_))*(np.mgrid[0:440,0:440][0]<292)) for r_,c in((66,TINTA),(60,(222,52,44)),(48,(250,196,50)),(36,(74,190,92)),(24,(60,128,214)),(13,TINTA),(9,(36,120,96)))]
    if tipo=='omolu':pipoca(f,110,112,58,5)
    if tipo=='ossaim':folha(f,112,110,122,-48,(120,206,96),6)
    return f.pronta()
def chama(k):
    r=np.random.default_rng(70+k);l=r.uniform(-9,9);h=r.uniform(-6,8);f=Folha(84,140,90+k,2);P=lambda e,dy:curva([(42,124-dy*.25),(42-20*e,112-dy*.2),(42-24*e,92),(42-15*e+l*.3,66+dy*.3),(42+l,14+h+dy),(42+14*e+l*.3,64+dy*.3),(42+25*e,90),(42+19*e,112-dy*.2)],True)
    f.forma(P(1,0),(244,116,28),5,mancha=.03);f.forma(P(.70,24),(255,190,58),0,mancha=.02);f.forma(P(.38,52),(255,248,212),0,mancha=0);return f.pronta(0)
def vela(k):
    r=np.random.default_rng(20+k);H=(300,230,360)[k];f=Folha(130,H+40,50+k,2);T_=26;f.pena([(65,T_+6),(66,T_-18)],5);f.forma(curva([(30,T_+8),(46,T_),(65,T_+4),(86,T_),(100,T_+10),(101,H*.5),(102,H+20),(66,H+28),(28,H+20),(29,H*.5)],True),(244,234,212),7,mancha=.03,beira=.22)
    for x,l in((40,.30+.2*r.random()),(62,.18+.2*r.random()),(88,.34+.2*r.random())):f.forma(curva([(x-9,T_+8),(x-8,T_+H*l*.7),(x,T_+H*l),(x+8,T_+H*l*.7),(x+9,T_+8)],True),(253,247,230),4,mancha=.02)
    return f.pronta()
def arcoiris():
    y,x=np.mgrid[0:ALT,0:LARG].astype('float32');d=np.hypot(x-540,np.minimum(y-1290,0)*.98);n=cv2.resize(_nuvem(63,960,540),(LARG,ALT));d=d+3*n;Z=np.zeros((ALT,LARG,4),'float32');R0=792;e=44;C=[(222,50,46),(244,128,40),(252,212,64),(84,186,92),(58,140,214),(66,76,176),(134,72,176)]
    a=np.clip(np.minimum(R0+8-d,d-(R0-7*e-8))+.5,0,1);cor=np.zeros((ALT,LARG,3),'float32');cor[:]=TINTA
    for k,c in enumerate(C):m=np.clip(np.minimum(R0-k*e-3-d,d-(R0-(k+1)*e+3))+.5,0,1)[...,None];cor=cor*(1-m)+np.array(c,'float32')*(1+.05*n[...,None])*m
    Z[...,:3]=np.clip(cor,0,255)*a[...,None];Z[...,3]=a*255;return Z.round().astype('uint8')
def velho(): # Preto-Velho no banquinho, chapéu de palha, costas curvas e a mão na bengala: só a forma
    W,H=1000,1500;m=np.zeros((H*2,W*2),'uint8');F=lambda P:cv2.fillPoly(m,[np.round(np.array(P)*2*16).astype('int32')],255,cv2.LINE_AA,4);L_=lambda P,e:cv2.polylines(m,[np.round(np.array(P)*2*16).astype('int32')],False,255,e*2,cv2.LINE_AA,4)
    F(caixa(236,1080,640,1122,12));L_([(286,1110),(262,1424)],34);L_([(590,1110),(612,1424)],34);L_([(276,1270),(602,1270)],20) # banquinho
    F(curva([(430,452),(352,492),(286,566),(244,672),(232,790),(244,910),(262,1010),(286,1092),(600,1096),(650,1010),(612,930),(578,840),(566,740),(572,650),(566,576),(524,508)],True)) # costas curvas
    F(curva([(412,470),(396,390),(408,300),(470,250),(560,250),(606,296),(616,342),(640,378),(618,400),(622,424),(616,470),(604,530),(574,590),(530,628),(500,590),(466,540)],True)) # rosto e barba
    F(bola(520,290,206,34,7));F(curva([(400,292),(404,206),(436,154),(516,140),(590,160),(616,222),(632,304)],True)) # chapéu
    F(curva([(372,610),(446,578),(530,650),(612,732),(700,748),(772,738),(800,770),(786,808),(706,832),(600,838),(500,806),(404,730)],True)) # braço
    for dx,dy in((-104,-6),(0,0)):F(curva([(470+dx,990),(600+dx,962),(724+dx,968),(792+dx,1002),(806+dx,1064),(784+dx,1120),(640+dx,1126),(500+dx,1112)],True));F(curva([(708+dx,1046),(804+dx,1052),(796+dx,1180),(782+dx,1300),(780+dx,1376),(706+dx,1380),(704+dx,1280),(694+dx,1150)],True));F(curva([(700+dx,1364),(782+dx,1360),(842+dx,1388),(884+dx,1404),(880+dx,1424),(694+dx,1424)],True)) # pernas e pés no chão
    L_(curva([(742,762),(748,724),(784,712),(812,736),(816,900),(824,1160),(834,1424)]),24);return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)
def vulto(al,luz,luz2=(255,226,170),grosso=0): # figura escura com um fio de luz de cada lado (o que é fino fica escuro)
    al=al.astype('float32');g=cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx(al,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(grosso,grosso))),np.ones((9,9))),(0,0),4)[...,None]/255 if grosso else 1;b=cv2.GaussianBlur(al,(0,0),8);e=np.clip(al-np.roll(b,(9,12),(0,1)),0,255)/255;d=np.clip(al-np.roll(b,(9,-12),(0,1)),0,255)/255;x=np.array([14,9,15],'float32')*(al[...,None]/255)+(e[...,None]*np.array(luz,'float32')*.95+d[...,None]*np.array(luz2,'float32')*.60)*g;return np.dstack([np.minimum(x,al[...,None]),al]).round().astype('uint8')
LUZ=dict(nana=(176,120,236),oxumare=(250,214,80),omolu=(236,170,86),ossaim=(120,214,104),velho=(255,178,84))
def faz():
    Z={};D=AQ+'/desenhos/'
    Z['oga']=raiado((206,48,34),(232,84,38),(255,190,84),560,860,26,1,.62,(96,10,18),.42);Z['ogab']=raiado((228,120,30),(246,156,46),(255,226,130),540,900,22,2,.60,(150,52,12),.36);Z['ogac']=raiado((96,22,32),(118,30,36),(196,70,44),540,960,30,3,.5,(24,6,14),.5);Z['ogav']=raiado((30,104,56),(44,130,66),(166,214,110),540,900,24,4,.55,(8,48,30),.42)
    Z['nana']=raiado((104,62,150),(130,84,176),(222,196,246),620,960,24,5,.70,(48,20,86),.40);Z['oxumare']=raiado((86,176,214),(120,200,226),(240,248,232),620,980,24,6,.70,(24,96,150),.34);Z['omolu']=raiado((176,104,52),(198,128,66),(252,222,160),620,960,24,7,.70,(84,34,16),.42);Z['ossaim']=raiado((62,142,66),(86,166,78),(214,240,160),620,960,24,8,.70,(16,76,44),.40)
    Z['moca']=raiado((34,146,150),(56,170,166),(196,238,214),540,900,22,9,.60,(8,76,92),.36);Z['sei']=raiado((238,86,118),(248,122,132),(255,220,170),560,960,24,10,.62,(150,24,72),.36)
    for n,(a,b) in dict(nana=((22,10,40),(134,84,190)),oxumare=((6,30,34),(214,188,70)),omolu=((22,12,8),(172,104,48)),ossaim=((6,26,16),(86,166,74)),velho=((14,8,18),(196,112,50))).items():Z['h_'+n]=halo(a,b,540,880 if n!='velho' else 960,11+len(n))
    for t in('q','q5','nana','oxumare','omolu','ossaim'):Z['m_'+t]=np.clip(moeda(t),0,255).round().astype('uint8')
    for k in range(3):f=Folha(150,150,60+k,2);pipoca(f,75,75,52,30+k);Z[f'pip{k}']=np.clip(f.pronta(),0,255).round().astype('uint8')
    for k,c in enumerate(((70,150,62),(116,186,74),(46,116,64),(156,190,70))):f=Folha(230,150,64+k,2);folha(f,115,75,176,(-6,8,-14,12)[k],c,40+k);Z[f'fol{k}']=np.clip(f.pronta(),0,255).round().astype('uint8')
    for k in range(6):Z[f'cha{k}']=np.clip(chama(k),0,255).round().astype('uint8')
    for k in range(3):Z[f'vel{k}']=np.clip(vela(k),0,255).round().astype('uint8')
    Z['iris']=arcoiris()
    for n in('nana','oxumare','omolu','ossaim'):Z['v_'+n]=vulto(np.load(D+n+'.npz')['a'][...,3],LUZ[n])
    Z['v_velho']=vulto(velho(),LUZ['velho'],grosso=71);np.savez(NPZ,**Z);print('peças',len(Z))
if __name__=='__main__' or not os.path.exists(NPZ):faz()
_z=np.load(NPZ);PE={k:_z[k] for k in _z.files}
def grito(txt,tam=236,cor=(255,214,66),fora=(176,20,26),larg=990): # letra de gibi: contorno preto, miolo vermelho e frente dourada
    z=2;f=ImageFont.truetype(AQ+'/fontes/Bangers.ttf',tam*z);w_=sum(f.getlength(c)+3*z for c in txt)/z+60
    if w_>larg:tam=int(tam*larg/w_);f=ImageFont.truetype(AQ+'/fontes/Bangers.ttf',tam*z)
    xs=[];x=0
    for c in txt:xs.append(x);x+=f.getlength(c)+(3*z if c!=' ' else 26*z)
    W,H=int(x+150*z),int(tam*z*1.75);L=[Image.new('L',(W,H),0) for _ in range(3)];n=len(txt)
    for i,c in enumerate(txt):
        if c==' ':continue
        w=int(f.getlength(c));u=(i-(n-1)/2)/max(1,(n-1)/2);gi=-7*u+3.5*(-1)**i;dy=int((16*u*u-7*(-1)**i)*z*tam/236);cx,cy=int(75*z+xs[i]+w/2),H//2+dy
        for j,b in enumerate((25,13,0)):
            q=Image.new('L',(w+140*z,H),0);ImageDraw.Draw(q).text((q.width/2,H/2),c,font=f,fill=255,anchor='mm',stroke_width=int(b*z*tam/236));q=q.rotate(-gi,Image.BICUBIC);L[j].paste(255,(cx-q.width//2,cy-H//2),q)
    a,b,c=(np.array(l).astype('float32')/255 for l in L);yy_=np.linspace(0,1,H)[:,None];som=np.zeros_like(a);d=int(9*z);som[d:,d//2:]=a[:-d,:-(d//2)];al=np.maximum(a,som*.65)
    ink=np.array([22,8,8],'float32');ver=np.array(fora,'float32');o1=np.array(cor,'float32');o2=np.minimum(255,np.array(cor,'float32')*.45+140);k=np.clip((yy_-.30)/.34,0,1)[...,None];fr=np.broadcast_to(o2*(1-k)+o1*k,(H,W,3));C=ink*al[...,None];C=C*(1-b[...,None])+ver*b[...,None];C=C*(1-c[...,None])+fr*c[...,None];r=np.dstack([C,al*255]);return cv2.resize(r,(W//z,H//z),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    from nanquim import cola
    S=Image.new('RGB',(7*300,3*540));N=[k for k in PE if PE[k].shape[:2]==(ALT,LARG) and k!='iris']
    for i,n in enumerate(N[:14]):S.paste(Image.fromarray(PE[n][...,:3]).resize((296,526),Image.LANCZOS),((i%7)*300,(i//7)*540))
    t=np.zeros((540,2100,3),'float32');t[:]=(120,150,170);[cola(t,PE['m_'+m].astype('float32'),90+k*170,90,.75) for k,m in enumerate(('q','q5','nana','oxumare','omolu','ossaim'))];[cola(t,PE[f'pip{k}'].astype('float32'),90+k*150,260) for k in range(3)];[cola(t,PE[f'fol{k}'].astype('float32'),540+k*220,260) for k in range(4)];[cola(t,PE[f'cha{k}'].astype('float32'),60+k*90,430) for k in range(6)];[cola(t,PE[f'vel{k}'].astype('float32'),640+k*130,400,.6) for k in range(3)];cola(t,PE['v_velho'].astype('float32'),1240,270,.34);cola(t,PE['iris'].astype('float32'),1500,270,.26);[cola(t,PE['v_'+n].astype('float32'),1680+k*110,270,.21) for k,n in enumerate(('nana','oxumare','omolu','ossaim'))]
    S.paste(Image.fromarray(np.clip(t,0,255).astype('uint8')),(0,1080));S.save(AQ+'/pecas.jpg',quality=90)
