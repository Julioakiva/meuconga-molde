# ---------- as 20 cenas de "É a guia ou é o guia?" ----------
import gente_m as GM
from pecas_dificil import grito
SC='/tmp/claude-0/s/549310663634/scratchpad/'
X['mao']=GM.MAO;_V=np.load(SC+'vpv/vpv.npz');PV={k:_V[k] for k in('ter','ogA','ogB','africa')};_G=np.load(o+'/guia.npz');PG={k:_G[k] for k in _G.files}
FOU=((236,206,150),(255,246,214),(96,62,28));ROX=((150,120,196),(226,206,255),(40,22,70));PRETO=np.array((20,16,22),'float32');AM,CR,VM,VD,AZ=(255,214,66),(255,250,240),(206,46,42),(34,120,70),(36,92,168)
_vl=open(SC+'vpv/cenas_v.py',encoding='utf8').read().split('\n')
TER=PV['ter'].astype('float32');TERB=[cv2.GaussianBlur(cv2.resize(PV['ter'],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),(0,0),_s).astype('float32') for _s in(1.6,5.)]
for _n in('ter','feixes_','cinza','vento_'):exec(_pega(_vl,_n))
RUA=np.array(Image.open('/home/user/meuconga-molde/trabalho/elenco-quadrinho/pomba-gira/encruzilhada.webp').convert('RGB')).astype('float32');AFR=PV['africa'].astype('float32')
def cena_de(IM,tl,z,cx,cy,luz=1.):h,w=IM.shape[:2];m=z*1080/w;tl[:]=cv2.warpAffine(IM,np.float32([[m,0,540-m*cx],[0,m,960-m*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR if m>.75 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101);tl*=np.array(luz,'float32')
PL=[]
def plano(f):assert f.__name__.rstrip('_')==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
def folha(im,x,y,s,giro=0,ex=1,ancora=None,luz=None): # a figura sozinha numa tela vazia
    h,w=im.shape[:2];ax,ay=ancora or(w/2,h/2);g=math.radians(giro);c,n=math.cos(g)*s,math.sin(g)*s;q=cv2.warpAffine(im.astype('float32'),np.float32([[c*ex,-n,x-c*ex*ax+n*ay],[n*ex,c,y-n*ex*ax-c*ay]]),(LARG,ALT),flags=cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR)
    if luz is not None:q[...,:3]*=np.array(luz,'float32')
    return np.clip(q,0,255)
# ---------- a tia ----------
TI=[PG['tia0'].astype('float32'),PG['tia1'].astype('float32')];_ty,_tx=np.mgrid[0:TI[0].shape[0],0:TI[0].shape[1]].astype('float32');_tw=np.clip((740-_ty)/170,0,1);_tw=_tw*_tw*(3-2*_tw);ROSTO=(532,415)
def tia(tl,b,z,x,y,t,giro=0,cab=0,ex=1,luz=1.,al=1.,volta=False): # (x,y) = meio do rosto; cab = inclina só a cabeça
    a=math.radians(cab)*_tw;c,s=np.cos(a),np.sin(a);dx,dy=_tx-532,_ty-690;q=cv2.remap(TI[int(bool(b))],532+dx*c+dy*s,690-dx*s+dy*c,cv2.INTER_LINEAR);q[...,:3]*=np.array(luz,'float32');q=np.clip(q,0,255);r=1+.004*math.sin(t*2.1)
    if volta:return folha(q,x,y,z,giro,ex,ROSTO)
    cola(tl,q,x,y,z,giro,al,ex=ex*1.,ey=r,ancora=ROSTO)
PGA,PGO=placa('A GUIA?',158,VM,CR),placa('O GUIA?',158,AZ,CR)
def cena0(tl,t,i,q=9.,luzes=(0,0),z=1.05,x=560,y=1015): # a tia, a guia na mão e as duas plaquinhas
    chao(tl,'mel',t,2*math.sin(t*.5),1.05,540,960);clareia(tl,540,960,640,(255,246,210),.22);xx_=tia(None,BT[min(i,N)],z,x,y,t,.6*math.sin(t*1.3),2.4*math.sin(t*2.2),volta=True);halo(tl,xx_,(255,250,226),.55,40);poe(tl,xx_)
    a,b=luzes;cola(tl,PGA,300,316,.86*(1+.16*a),-6+1.2*math.sin(t*2.3));cola(tl,PGO,770,452,.86*(1+.16*b),5+1.2*math.sin(t*2+1))
@plano
def abre(tl,t,q,u,i): # é a guia?
    a=W(0,2)-.06;cena0(tl,t,i,luzes=(pulso(t,a,a+.12,E(0,2),E(0,2)+.2) if t<C['ouo'] else 0,0),z=1.05+.05*u)
@plano
def ouo(tl,t,q,u,i): # ou é o guia?
    a=W(0,6)-.06;chao(tl,'rosa',t,-3,1.05,540,960);clareia(tl,540,960,640,(255,246,230),.24);z=1.20+.05*u;x=tia(None,BT[i],z,500,1090,t,-1,-3+5*ss(a-.1,a+.2,t)+1.4*math.sin(t*2.2),volta=True);halo(tl,x,(255,250,226),.55,40);poe(tl,x);k=pulso(t,a,a+.12,E(0)+.1,E(0)+.4);cola(tl,PGA,250,300,.70,-6+1.2*math.sin(t*2.3),.95);cola(tl,PGO,700,420,.95*(1+.16*k),5+1.2*math.sin(t*2+1))
OS2=[grito('OS DOIS',250),grito('EXISTEM!',250)]
@plano
def dois(tl,t,q,u,i): # os dois existem!
    a,b=W(1)-.02,W(1,2)-.04;h=tranco(t,b,10);chao(tl,'azul',t,3,1.05,540,1100);clareia(tl,540,1060,680,(220,240,255),.24);ogo(tl,'grita',BO[i],1.06+.05*u,(585,520),(560+h[0],1130+h[1]),t,i,0,2*math.sin(t*3));t>a and solta(tl,OS2[0],t,a,540+h[0],300,.88,-4,.7,6);t>b and solta(tl,OS2[1],t,b,540+h[0],510,.88,3,.8,8)
# ---------- a guia: as contas ----------
def oval(cx,cy,rx,ry,n):
    a=np.linspace(-math.pi/2,1.5*math.pi,1441);x,y=cx+rx*np.cos(a),cy+ry*np.sin(a)*(1+.10*np.sin(a));d=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))];s=np.linspace(0,d[-1],n+1)[:-1];return np.c_[np.interp(s,d,x),np.interp(s,d,y)]
NC=36;CONTA=[PG['c0'].astype('float32'),PG['c1'].astype('float32'),PG['c2'].astype('float32')]
def guia_(tl,t,cx,cy,rx,ry,e=None,esc=.74,giro=0,luz=0): # as contas vão entrando de cima para baixo, pelos dois lados; e = segundos desde a primeira
    P=oval(0,0,rx,ry,NC);g=math.radians(giro);c,s=math.cos(g),math.sin(g);Q=[(cx+x*c-(y+ry)*s,cy-ry+x*s+(y+ry)*c) for x,y in P];f=1. if e is None else min(1,max(0,e/.95));m=np.zeros((ALT,LARG),'uint8');k_=int(f*NC/2)
    for l in(range(0,k_+1),range(NC-k_,NC+1)):
        L=[Q[j%NC] for j in l];len(L)>1 and cv2.polylines(m,[np.round(np.array(L)*16).astype('int32')],False,255,int(9*esc),cv2.LINE_AA,4)
    a=m.astype('float32')[...,None]/255;tl*=1-a;tl+=a*np.array((70,40,30),'float32')
    for j in list(range(NC//2))+list(range(NC-1,NC//2,-1))+[NC//2]:
        d=min(j,NC-j)/(NC/2);ee=9 if e is None else e-.95*d
        if ee<=0:continue
        x,y=Q[j];k=pula(ee,.10,.14);o_=j==NC//2;cola(tl,CONTA[2 if o_ else j%2],x,y,esc*k*(1.42 if o_ else 1)*(1+.10*luz*math.sin(t*9-j*.7)),giro*2+j*31)
    return Q
AG_=placa('A GUIA',176,VM,CR);OG_=placa('O GUIA',150,AZ,CR);AGp=placa('A GUIA',118,VM,CR)
@plano
def colar(tl,t,q,u,i): # a guia é o colar: a parede de guias do terreiro, e uma se forma na frente
    k=1.75+.10*u;ter(tl,k,330,1120,(.62,.56,.56),1,t);clareia(tl,540,800,700,(255,214,140),.26);a=.04;e=q-a;g=3.2*math.sin(max(0,e-1.05)*4.2)*math.exp(-max(0,e-1.05)/1.2) if e>1.05 else 0;guia_(tl,t,540,790,372,520,e,.76,g,1 if e>1.1 else 0);p=W(1,4)-.06;t>p and solta(tl,AG_,t,p,540,740,.98,-3,.6,5)
    if e>1.0:estrela(tl,560,1330,80*max(0,1-abs(e-1.12)/.16),20)
# ---------- o guia: quem caminha com você ----------
def guia_luz(tl,t,x,y,z,p,al=1.,giro=0): # o guia feito de luz: aqui, um Boiadeiro
    if al<=.02:return
    v=folha(PG['boia'],x,y,z,giro,1,(422,330),(1.26,1.14,.92));v[...]*=np.clip((y+980-_gy)/420,0,1)[...,None];v=fantasma(v,t,FOU,p,(x,y));halo(tl,v,(255,214,120),1.15*al,70);poe(tl,v*al)
def rua_tia(tl,t,i,k,z=1.,dx=0,dy=0,p=.72,al=1.): # ela andando na rua de noite, com o guia logo atrás
    b=abs(math.sin(t*math.pi*1.55));s=math.sin(t*math.pi*1.55);cena_de(RUA,tl,1.10+.16*k,562,1010+4*b,(.80,.80,.90));clareia(tl,330,760,560,(255,206,120),.30*al);guia_luz(tl,t,330+dx+5*s,620+dy-8*b,1.42*z,p,al);x=tia(None,BT[i],1.06*z,650+dx-7*s,1080+dy-15*b,t,1.0*s,-1.5*s,luz=(.92,.90,.98),volta=True);halo(tl,x,(255,210,130),.55*al,44);poe(tl,x);poeira(tl,t,6,40,(40,300,760,1500),(0,-90),(3,9),ORO,al);return b,s
@plano
def caminha(tl,t,q,u,i): # o guia é quem caminha com você
    a=W(1,9)-.10;k=ss(a,a+.55,t);rua_tia(tl,t,i,u,p=lerp(.12,.60,k),al=.80*k);t>a+.10 and solta(tl,OG_,t,a+.10,740,300,.96,3,.6,5)
@plano
def nome(tl,t,q,u,i): # e ela ganhou o nome dele: a plaquinha dele desce até a guia
    a=W(2,2)-.10;b=W(2,4)+.04;k=ss(a,b,t);z=1.0+.10*ss(0,.5,q);b_,s=rua_tia(tl,t,i,1+.5*u,z,-10,-20,.60,.80);nx,ny=650,1350;OX=(740,300);cola(tl,OG_,*OX,.96,3+1.2*math.sin(t*2))
    if 0<k:
        x,y=lerp(OX[0],nx,k),lerp(OX[1],ny,k)-190*math.sin(math.pi*k);g=lerp(3,-4,k)+20*math.sin(math.pi*k)
        if k<1:cola(tl,OG_ if k<.5 else AG_,x,y,.96*lerp(1,.86,k)*abs(math.cos(math.pi*k)) if False else lerp(.96,.80,k),g,ex=max(.06,abs(math.cos(math.pi*k))))
        else:e=t-b;clareia(tl,nx,ny,330,(255,226,150),.55*math.exp(-e/.5));aneis(tl,e,nx,ny,(255,244,206),70,900,.5);solta(tl,AG_,t,b,nx,ny,.80,-4,.6,4)
CO_=placa('CONGÁ?',190,VD,CR)
@plano
def conga(tl,t,q,u,i): # e o congá?
    a=W(3,2)-.08;chao(tl,'fogo',t,4,1.05,540,960);clareia(tl,540,960,640,(255,240,200),.22);z=1.16+.06*u;x=tia(None,BT[i],z,560,1050,t,1,3*math.sin(t*2.4)+4*ss(a-.1,a+.15,t),-1,volta=True);halo(tl,x,(255,250,226),.55,40);poe(tl,x);t>a and solta(tl,CO_,t,a,540,340,1.,-4,.7,6)
VELAS=((754,1303),(650,1372),(862,1372),(583,1244),(929,1244),(381,1273),(1129,1273),(607,1123),(904,1118),(645,1018),(864,1021))
CG_=placa('CONGÁ',200,VD,CR)
def altar_(tl,t,z,cx,cy,k,acesas=99): # k = luz da sala
    P=ter(tl,z,cx,cy,tuple(lerp(a,b,k) for a,b in zip((.15,.12,.15),(1.0,.95,.90))),0,t*1. if k>0 else 0)
    for j,(vx,vy) in enumerate(VELAS):
        if j<acesas:x,y=P(vx,vy);f=.85+.15*math.sin(t*13+j*2.1);clareia(tl,x,y,40*z*f,(255,232,170),.62*(1-.80*k));clareia(tl,x,y,190*z,(255,176,90),.17*(1-.88*k)*f)
    return P
@plano
def altar(tl,t,q,u,i): # congá é o altar do terreiro: as velas acendem no escuro, uma a uma, e a sala aparece
    a=W(4,3)-.10;n=0 if q<.05 else 1+int((q-.05)/.055);k=ss(a-.16,a+.22,t);z=lerp(1.42,.98,ss(a-.3,C['segue'],t));altar_(tl,t,z,756,lerp(1240,1190,u),k,n);feixes_(tl,t,540,700,14,.26*k,(255,226,150));poeira(tl,t,5,40,(60,300,1020,1600),(0,-60),(3,8),ORO,k);t>a and solta(tl,CG_,t,a,540,330,1.,-3,.6,6)
# ---------- o convite: o altar está dentro do celular ----------
def celular(tl,tela,cx,cy,s,giro=0): # a tela cheia vira a tela do aparelho
    m=PG['telm'].astype('float32');h,w=m.shape;r=1590/1920;q=cv2.resize(tela,(int(1080*r),1590),interpolation=cv2.INTER_AREA);f=np.zeros((h,w,4),'float32');a=(q.shape[1]-w)//2;f[25:25+1590,:,:3]=q[:,a:a+w];f[...,3]=255;f*=m[...,None]/255;T_=PG['tel'].astype('float32');f=f*(1-T_[...,3:]/255)+T_;cola(tl,f,cx,cy,s,giro)
@plano
def segue(tl,t,q,u,i): # e o Meu Congá é aqui. Segue!
    p=sai(min(1,max(0,q-.10)/.42));s=lerp(1.50,.93,p);h=tranco(t,APERTA,8);chao(tl,'azul',t,3*math.sin(t*.6),1.08,540,960,.92);clareia(tl,540,960,760,(220,240,255),.22);b=np.zeros_like(tl);altar_(b,t,lerp(1.0,1.12,p),756,1190,1.);celular(tl,b,540+h[0]*.4,lerp(960,1010,p)+h[1]*.4,s,1.2*math.sin(t*1.4)*p);k=pula(t-W(5,2)+.05,.12,.16) if t>W(5,2)-.05 else 0;k>0 and cartao(tl,t,APERTA,540,600,k,h);dedo(tl,t,APERTA,806,726)
PT_=placa('PONTO?',190,(116,52,156),CR)
@plano
def ponto(tl,t,q,u,i): # e ponto?
    a=W(6,1)-.08;chao(tl,'ceu',t,-4,1.05,540,960);clareia(tl,540,960,640,(255,250,220),.24);z=1.30+.06*u;x=tia(None,BT[i],z,520,1120,t,-1.5,-4+3*math.sin(t*2.3),volta=True);halo(tl,x,(255,250,226),.55,40);poe(tl,x);t>a and solta(tl,PT_,t,a,540,340,1.,4,.7,6)
# ---------- o ponto cantado e o ponto riscado ----------
BATE=[C['sao2']+.02+.24*k for k in range(24)]
def ogan_bate(tl,t,z,x,y,luz=1.): # uma mão de cada vez no couro
    k=sum(1 for b in BATE if b<=t);e=t-(BATE[k-1] if k else -9);A=(PV['ogA'] if k%2 else PV['ogB']).astype('float32')
    if luz!=1:A=np.clip(A*np.append(np.array((luz,)*3 if isinstance(luz,(int,float)) else luz,'float32'),1),0,255)
    cola(tl,A,x,y+10*math.exp(-e/.06),z,.8*math.sin(t*6),1,ancora=(742,860));return e
_r=np.random.default_rng(7);_b=cv2.GaussianBlur(cv2.resize(_r.random((60,34)).astype('float32'),(1200,2100),interpolation=cv2.INTER_CUBIC),(0,0),14);_g2=_r.normal(0,1,(2100,1200)).astype('float32');CHAO=np.array((104,54,38),'float32')*(.72+.56*_b[...,None])+(_g2*5.5+cv2.GaussianBlur(_g2,(0,0),2.2)*22)[...,None];GIZ=np.clip(.62+.38*cv2.GaussianBlur(_g2,(0,0),1.6)*3.0+.10*_g2,.10,1.)
def _arco(cx,cy,r,a,b,n=60,ry=None):w=np.radians(np.linspace(a,b,n));return np.c_[cx+r*np.cos(w),cy+(ry or r)*np.sin(w)]
_es=np.array([(312+(108 if k%2==0 else 45)*math.cos(math.radians(-90+36*k)),850+(108 if k%2==0 else 45)*math.sin(math.radians(-90+36*k))) for k in range(11)])
_on=np.c_[np.linspace(250,750,70),1062+30*np.sin(np.linspace(0,4*math.pi,70))]
_lu=np.r_[_arco(684,850,104,-52,-308,60),_arco(728,850,85,-286,-74,46)]
TRACO=[_arco(500,880,390,-90,270,150),np.array([(500,1200),(500,570)],'float32'),np.array([(424,668),(500,564),(576,668)],'float32'),_es,_lu,_on] # desenho inventado: roda, seta, estrela, lua e onda. Não é ponto de ninguém
_TD=[]
for _p in TRACO:
    _p=np.asarray(_p,'float32');_d=np.r_[0,np.cumsum(np.hypot(*np.diff(_p,axis=0).T))];_s=np.linspace(0,_d[-1],max(8,int(_d[-1]/9)));_TD.append(np.c_[np.interp(_s,_d,_p[:,0]),np.interp(_s,_d,_p[:,1])])
_LT=[len(p) for p in _TD];_NT=sum(_LT)
def risco(tl,t,f,z=1.,cx=540,cy=960,ouro=0.,mao=True): # f = quanto já foi riscado
    M=lambda p:np.c_[cx+(p[:,0]-500)*z,cy+(p[:,1]-880)*z];m=np.zeros((ALT,LARG),'uint8');n=f*_NT;pt=None
    for p in _TD:
        k=int(min(len(p),max(0,n)));k>1 and cv2.polylines(m,[np.round(M(p[:k])*16).astype('int32')],False,255,max(3,int(15*z)),cv2.LINE_AA,4);n-=len(p)
        if k>0 and (k<len(p) or n<=0):pt=M(p[k-1:k])[0]
    a=cv2.GaussianBlur(m,(0,0),1.1).astype('float32')/255*GIZ[:ALT,:LARG];a=a[...,None]
    if ouro>0:b=cv2.GaussianBlur(cv2.resize(m,(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),7);b=cv2.resize(b,(LARG,ALT)).astype('float32')[...,None]/255;tl+=b*1.9*ouro*np.array((255,196,96),'float32')
    tl*=1-a;tl+=a*(np.array((250,246,236),'float32')*(1-ouro)+np.array((255,240,196),'float32')*ouro)
    if mao and pt is not None:cola(tl,PG['pemba'].astype('float32'),pt[0]+3*math.sin(t*40),pt[1]+3*math.sin(t*33),.74*max(.8,z),-4+3*math.sin(t*5),ancora=(26,118))
def terra_chao(tl,t,x=300,y=420,luz=1.):tl[:]=CHAO[60:60+ALT,60:60+LARG]*luz;tl*=.62+.0*t;clareia(tl,x,y,980,(255,206,130),.34+.03*math.sin(t*9));tl*=VIN**.55
CT_,RS_=placa('CANTADO',124,AM),placa('RISCADO',124,CR);_ma=np.zeros((ALT,LARG),'uint8');cv2.fillPoly(_ma,[np.array([(0,0),(LARG,0),(LARG,820),(0,1180)])],255,cv2.LINE_AA);_ma=_ma.astype('float32')[...,None]/255
@plano
def sao2(tl,t,q,u,i): # também são dois: a tela se divide
    a,b=W(7)-.02,W(7,2)-.06;A=np.zeros_like(tl);ter(A,1.0,700,1160,(1.0,.94,.88),1,t);ogan_bate(A,t,.74,660,930);k=sai(min(1,max(0,q)/.25));B=np.zeros_like(tl);terra_chao(B,t,900,1000);risco(B,t,.30+.16*u,.62,500,1500);A=cv2.warpAffine(A,np.float32([[1,0,-1080*(1-k)],[0,1,0]]),(LARG,ALT));B=cv2.warpAffine(B,np.float32([[1,0,1080*(1-k)],[0,1,0]]),(LARG,ALT));tl[:]=A*_ma+B*(1-_ma);cv2.line(tl,(int(-20),1187),(1100,813),(18,12,12),30,cv2.LINE_AA);cv2.line(tl,(-20,1187),(1100,813),(255,250,240),14,cv2.LINE_AA)
    t>a and solta(tl,CT_,t,a+.05,262,268,.92,-4,.5,4);t>b and solta(tl,RS_,t,b,770,1110,.96,3,.5,4)
_cg=np.load(SC+'impossivel/desenhos/cigana.npz')['a'];_cyx=np.where(_cg[...,3]>40);CIG=_cg[_cyx[0].min():_cyx[0].max()+1,_cyx[1].min():_cyx[1].max()+1]
@plano
def cantado(tl,t,q,u,i): # o cantado chama a entidade: a música sai da boca dele e ela chega dançando
    a=W(7,5)-.16;k=ss(a,E(7,7)-.05,t);ter(tl,.92,756,1230,(.86,.80,.80),1,t);clareia(tl,790,900,620,(255,214,130),.20+.32*k);feixes_(tl,t,790,900,14,.34*k,(255,226,150))
    if k>.02:v=folha(CIG,752+10*math.sin(t*2.6),1392,1.60+.03*u,2.2*math.sin(t*2.6),1,None,(1.16,1.08,.96));v=fantasma(v,t,FOU,.10+.84*k,(740,860));halo(tl,v,(255,214,130),1.05*k,64);poe(tl,v*min(1,k*1.6))
    for b in BATE:0<=t-b<.5 and aneis(tl,t-b,335,1370,(255,232,170),110,1500,.36)
    ogan_bate(tl,t,.92,335,1290);aroma(tl,[(262,838),(365,862),(480,930),(600,962),(730,930),(870,900)],t,FOU,58,min(1,max(.05,(q+.05)/.75)),0,12,1.0,.86,.4);poeira(tl,t,8,46,(420,300,1060,1500),(0,-110),(3,9),ORO,.3+.7*k)
AS_=placa('A ASSINATURA',132,AM)
@plano
def riscado(tl,t,q,u,i): # o riscado é a assinatura dela
    a=W(7,12)+.10;f=min(1,(q+.02)/(a-C['riscado']))**.92;e=t-a;terra_chao(tl,t);ouro=ss(0,.30,e);risco(tl,t,f,1.04+.03*u,540,880,ouro,e<.02)
    if .02<=e<.6:cola(tl,PG['pemba'].astype('float32'),800+900*e,1070+900*e,.77,-4+30*e,ancora=(26,118))
    if e>0:clareia(tl,540,880,700,(255,214,120),.40*math.exp(-e/.35));solta(tl,AS_,t,a+.02,540,290,1.,-3,.5,5)
    poeira(tl,t,7,36,(140,480,940,1300),(0,-60),(3,8),ORO,.4+.6*ouro)
# ---------- Exu ----------
EX_=placa('E EXU?',210,(28,22,34),AM)
@plano
def exu(tl,t,q,u,i): # e Exu? (ela pergunta baixinho)
    a=W(8,1)-.08;ter(tl,1.2,756,1200,(.50,.46,.62),2,t);z=1.44+.06*u;x=tia(None,BT[i],z,540,1130,t,0,3*math.sin(t*2),luz=(.90,.86,.98),volta=True);halo(tl,x,(255,214,150),.40,46);poe(tl,x);t>a and solta(tl,EX_,t,a,540,350,1.,-3,.6,5);tl*=VIN**.6
@plano
def calou(tl,t,q,u,i): # silêncio: o Ogã pede respeito
    ter(tl,1.25,756,1200,(.40,.36,.46),2,t);clareia(tl,540,900,560,(255,196,110),.16+.03*math.sin(t*11));ogo(tl,'psiu',0,1.40+.06*u,(585,520),(560,900),t,i,0,1.2*math.sin(t*1.4),luz=(.86,.80,.80));tl*=VIN**.7
def vulto(im,x,pe,s,luz=(18,12,20)):q=folha(im,x,pe,s,0,1,(im.shape[1]/2,im.shape[0]-10));q[...,:3]=np.array(luz,'float32')*q[...,3:]/255;return q
_me=np.zeros((ALT,LARG),'uint8');cv2.fillPoly(_me,[np.array([(0,0),(600,0),(480,ALT),(0,ALT)])],255,cv2.LINE_AA);_me=_me.astype('float32')[...,None]/255
def raio_(tl,t,al=1.):
    r=np.random.default_rng(4);P=np.array([(lerp(600,480,y/ALT)+(0 if j in(0,12) else(26 if j%2 else -26))+6*math.sin(t*20+j),y) for j,y in enumerate(np.linspace(-10,ALT+10,13))],'float32')
    for w,c in((34,(18,12,20)),(16,(255,246,214))):cv2.polylines(tl,[np.round(P*16).astype('int32')],False,c,w,cv2.LINE_AA,4)
@plano
def exu2(tl,t,q,u,i): # Exu também são dois: dois vultos, lado a lado
    a=W(9,3)-.06;h=tranco(t,a,12);k=pulso(t,a,a+.1,a+.25,a+.6);A=np.zeros_like(tl);chao(A,'ouro',t,3,1.05,300,860);B=np.zeros_like(tl);chao(B,'roxo',t,-3,1.05,800,860,.86);tl[:]=A*_me+B*(1-_me);s=1+.03*u+.05*k
    for im,x,s_,c in((PG['exuo'],272,.62,(255,240,190)),(PG['exug'],792,.60,(226,206,255))):v=vulto(im,x+h[0],1470+h[1],s_*s);halo(tl,v,c,1.1,52);poe(tl,v)
    raio_(tl,t);flash(tl,t-a,.16,.7) if t>=a else None
EO_=placa('EXU ORIXÁ',164,VM,CR)
@plano
def orixa(tl,t,q,u,i): # um é Orixá, o mensageiro: a mensagem sai da mão dele e sobe
    a=W(10,2)-.08;m=W(10,3)-.05;cena_de(AFR,tl,1.10+.06*u,562,900,(1.0,.90,.84));clareia(tl,540,900,640,(255,226,150),.34);feixes_(tl,t,540,860,16,.40,(255,232,170));s=.545+.015*u;v=folha(PG['exuo'],520,1462,s,.8*math.sin(t*1.6),1,(468,1826),(1.04,1.0,.96));pes(tl,530,1454,220,28,.5);halo(tl,v,(255,238,180),1.0,56);poe(tl,v);hx,hy=520+(880-468)*s,1462+(860-1826)*s;k=min(1,max(0,t-m)/.75)
    if t>m:aroma(tl,[(hx,hy),(hx+90,hy-90),(hx+20,hy-260),(hx+110,hy-430),(hx+10,hy-620),(hx+80,hy-900)],t,FOU,50,max(.05,k),max(0,k-.9)*0,18,1.5,.92,.2);clareia(tl,hx,hy,170,(255,240,180),.55*(1+.1*math.sin(t*8)));[estrela(tl,hx+60*math.sin(j*2.2+t*3),hy-900*((t*.55+j*.13)%1)*k,34,40*j) for j in range(7)]
    poeira(tl,t,9,40,(40,300,1040,1500),(0,-90),(3,9),ORO,1.);t>a and solta(tl,EO_,t,a,540,284,1.,-3,.6,6)
# ---------- o retrato antigo ----------
_co=np.load(SC+'tia/passantes.npz')
def _retrato():
    w,h=860,1120;R_=cv2.warpAffine(RUA,np.float32([[.92,0,-90],[0,.92,-560]]),(w,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101)*1.15;f=np.dstack([R_,np.zeros((h,w),'float32')]);G=np.zeros((h,w,4),'float32')
    def p(tl_,im,x,y,alt):s=alt/im.shape[0];q=cv2.warpAffine(im.astype('float32'),np.float32([[s,0,x-s*im.shape[1]/2],[0,s,y-s*(im.shape[0]-8)]]),(w,h),flags=cv2.INTER_AREA);tl_[...,:3]=tl_[...,:3]*(1-q[...,3:]/255)+q[...,:3];return q
    d1=p(f,_co['b10'],180,1090,900);d2=p(f,_co['c20'],690,1090,880);e=np.load(SC+'trancarua/cache/exupe.npy');y,x=np.where(e[...,3]>30);e=e[y.min():y.max()+1,x.min():x.max()+1].astype('float32')
    if float((e[::5,::5,:3].max(2)-e[::5,::5,3]).max())>4:e[...,:3]*=e[...,3:]/255
    q=p(f,e,436,1130,1000);c=f[...,:3].copy();g=(c@np.array((.30,.58,.12),'float32'))[...,None];sep=np.clip(g*np.array((1.06,.90,.68),'float32')*.92+18,0,255);r=np.random.default_rng(2);sep+=r.normal(0,7,(h,w,1)).astype('float32')
    B=60;P=np.zeros((h+2*B+70,w+2*B,4),'float32');P[...,:3]=(246,238,220);P[...,3]=255;P[B:B+h,B:B+w,:3]=np.clip(sep,0,255);Q=np.zeros_like(P);Q[B:B+h,B:B+w]=q;d=d1*(1-d2[...,3:]/255)+d2;d*=1-q[...,3:]/255;U=np.zeros_like(P);U[B:B+h,B:B+w]=d;return P,np.clip(Q,0,255),np.clip(U,0,255)
RET,RETC,RETV=_retrato()
@plano
def terra_(tl,t,q,u,i): # o outro já viveu na Terra, como eu e você: um retrato antigo, e ele no meio do povo
    a=C['guardiao']-.42;b=W(11,6)-.06;chao(tl,'vinho',t,2,1.05,540,960,.52);clareia(tl,540,900,760,(255,206,140),.26);k=sai(min(1,q/.30));v=ss(.12,1,u);s=lerp(1.18,.92,k)+.20*v;g=lerp(-9,-2.4,k)+.6*math.sin(t*1.2);y=880+70*v;sh=RET.copy();sh[...,:3]=0;cola(tl,sh,566,y+34,s,g,.40);cola(tl,RET,540,y,s,g);m_=ss(b,b+.30,t);c=ss(a,a+.30,t)
    if m_>0:cola(tl,RETV,540,y,s,g,m_*(1-.55*c));clareia(tl,250,y-10,300*s,(255,226,160),.22*m_*(1-c));clareia(tl,830,y-10,300*s,(255,226,160),.22*m_*(1-c)) # como eu e você
    if c>0:cola(tl,RETC,540,y,s*(1+.05*c),g,c);clareia(tl,534,y-60,420,(255,226,160),.45*c) # e ele, por último
    tl*=VIN**.4
GU_=grito('GUARDIÃO',250)
@plano
def guardiao(tl,t,q,u,i): # hoje, é guardião
    a=W(11,12)-.06;h=tranco(t,a,10);cena_de(RUA,tl,1.16+.06*u,562,1010,(.74,.74,.90));clareia(tl,540,900,620,(196,170,255),.24);feixes_(tl,t,540,860,14,.26,(214,190,255));k=pula(q+.03,.14,.20);s=.60*lerp(.90,1,min(1,k))+.015*u;v=folha(PG['exug'],540+h[0],1552+h[1],s,.6*math.sin(t*1.5),1,(558,1876));pes(tl,540,1544,270,34,.6);halo(tl,v,(226,200,255),1.0,58);poe(tl,v);r=np.random.default_rng(5);B=[]
    for j in range(18):w=j/17;vv=sai(min(1,q/.9));z_=(80+50*r.random())*(1-.55*min(1,q/1.4));B.append((540+(w-.5)*2*(260+260*vv),1580-40*r.random()-60*vv*math.sin(math.pi*w),z_))
    fofo(tl,B,.62,(150,120,196),(24,14,40),t);poeira(tl,t,8,44,(60,300,1020,1500),(0,-80),(3,8),np.array((226,206,255),'float32'),1.);flash(tl,q,.18,.8);t>a and solta(tl,GU_,t,a,540,282,.80,-3,.7,7)
# ---------- qual dessas você confundia? ----------
def _quadros():
    L=[];w,h=470,440
    def mold(f,txt,cor,tinta):
        P=np.zeros((h+28,w+28,4),'float32');P[...,3]=255;P[...,:3]=(18,12,12);P[7:-7,7:-7,:3]=(255,250,240);P[16:16+h-4,16:16+w-4,:3]=np.clip(f[2:h-2,2:w-2],0,255);pl=placa(txt,92,cor,tinta);tmp=np.zeros((h+100,w+28,4),'float32');tmp[:h+28]=P;q=cv2.warpAffine(pl,np.float32([[1,0,(w+28)/2-pl.shape[1]/2],[0,1,h+16-pl.shape[0]/2]]),(w+28,h+100));return tmp*(1-q[...,3:]/255)+q
    b=np.zeros((ALT,LARG,3),'float32');chao(b,'azul',0,3,1.05,540,900);guia_(b,0,540,900,300,400,None,.80);f=cv2.resize(b[430:1410,30:1050],(w,h),interpolation=cv2.INTER_AREA);L.append(mold(f,'GUIA',VM,CR))
    f=cv2.resize(TER[860:1500,414:1098],(w,h),interpolation=cv2.INTER_AREA);L.append(mold(f,'CONGÁ',VD,CR))
    b[:]=0;terra_chao(b,0);risco(b,0,1.,1.,540,880,.35,False);f=cv2.resize(b[430:1330,60:1020],(w,h),interpolation=cv2.INTER_AREA);L.append(mold(f,'PONTO',(116,52,156),CR))
    A=np.zeros((ALT,LARG,3),'float32');chao(A,'ouro',0,3,1.05,300,860);B=np.zeros_like(A);chao(B,'roxo',0,-3,1.05,800,860,.86);b=A*_me+B*(1-_me);v=folha(PG['exuo'],300,760,.98,0,1,(468,240));poe(b,v);v=folha(PG['exug'],800,800,1.10,0,1,(558,190));poe(b,v);f=cv2.resize(b[470:1430,30:1055],(w,h),interpolation=cv2.INTER_AREA);L.append(mold(f,'EXU',(28,22,34),AM));return L
QD=_quadros();QL_=placa('QUAL VOCÊ CONFUNDIA?',112,AM);MANDA=placa('MANDA PRA QUEM TAMBÉM CONFUNDE',70,VM,CR);POS=((288,600),(792,600),(288,1130),(792,1130))
@plano
def fim(tl,t,q,u,i): # qual dessas você confundia? As quatro palavras, para a pessoa escolher
    chao(tl,'mel',t,3*math.sin(t*.4),1.06,540,900);clareia(tl,540,900,760,(255,250,220),.20);f=int(max(0,t-E(12)-.1)/.42)%4 if t>E(12)+.1 else -1
    for j,((x,y),im) in enumerate(zip(POS,QD)):
        e=q-.05-.11*j
        if e>0:k=pula(e,.12,.18)*(1+(.07*math.sin(math.pi*min(1,((t-E(12)-.1)%.42)/.42)) if j==f else 0));cola(tl,im,x,y+30,k*.98,(-2,1.6,1.4,-1.8)[j]+.6*math.sin(t*2+j))
    a=W(12)-.04;t>a and solta(tl,QL_,t,a,540,262,.98,-1.6,.5,5);b=E(12)+.50;t>b and solta(tl,MANDA,t,b,540,1660,.98,1.2,.4,3);v=ss(D-.30,D-.02,t)
    if v>0:c=np.zeros_like(tl);cena0(c,t-D,0,z=1.05);y=ALT*(1-v);M_=np.float32([[1,0,0],[0,1,y]]);k=int(y);tl[k:]=c[:ALT-k] if k<ALT else tl[k:]
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j,(a,_) in enumerate(PL) if a<=t+1e-6) if t<D else len(PL)-1;a,f=PL[k];b=CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z:carimba(tl,im,t,x,540,y,0,.16 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(n,round(c,2)) for n,c in zip(TN.NOMES,CORT)])
