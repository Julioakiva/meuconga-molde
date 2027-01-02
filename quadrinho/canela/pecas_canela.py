# peças de "Soprar canela na porta": mãos com canela, a ruiva com a folha na mão, pote, folhinhas do dia 1, papel do pedido, a casa por dentro, a porta vista de dentro e as sombras de quem chega
import sys,os,math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
o=sys.argv[1] if len(sys.argv)>1 else '.';sys.path.insert(0,o)
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA,_nuvem
S='/tmp/claude-0/s/549310663634/scratchpad/';FT=lambda n,t:ImageFont.truetype(f'{o}/fontes/{n}.ttf',int(t))
CAN,CAN2,CAN3=(186,108,52),(226,150,84),(122,62,28)
def _pm(rgb,a):return np.dstack([rgb*a[...,None],a*255]).astype('float32')
def _monte(w,h,P,seed=3): # monte de canela em pó: grão fino, luz em cima, beira solta
    f=Folha(w,h,seed,2);Q=curva(P,True,10);m=f._m(Q);yy,xx=np.mgrid[0:h*2,0:w*2].astype('float32')/2;r=np.random.default_rng(seed);y0,y1=min(p[1] for p in P),max(p[1] for p in P);v=np.clip((yy-y0)/(y1-y0),0,1)
    g=cv2.GaussianBlur(r.normal(size=(h*2,w*2)).astype('float32'),(0,0),1.1)*2.2;q=(np.array((214,134,72),'float32')*(1-v[...,None])+np.array((134,68,30),'float32')*v[...,None])*(1+.050*np.clip(g,-2.4,2.4)+.030*np.clip(f.n,-2,2))[...,None];f._poe(np.clip(q,0,255),m);cum=[p for p in Q if p[1]<y0+.62*(y1-y0)]
    f.pena(Q,5,True,cor=(84,40,16),treme=1.6)
    for _ in range(620): # grãozinhos soltos na superfície e na beira
        x,y=r.random()*w,r.random()*h
        if m[min(h*2-1,int(y*2)),min(w*2-1,int(x*2))]>.9:f._poe([(104,50,20),(240,172,104)][int(r.random()>.45)],f._m(bola(x,y,1.0+1.5*r.random(),None,0,8))*.7)
    for _ in range(90):x,y=cum[int(r.integers(0,len(cum)))];f._poe(CAN,f._m(bola(x+r.normal()*9,y-abs(r.normal())*8,1.2+2*r.random(),None,0,8)))
    return f
def maos():
    im=cv2.imread(S+'branco/desenhos/concha-2x.png')[2040:4000,240:2040,::-1].astype('float32');H,W=im.shape[:2];d=np.abs(im-np.array((176,194,135),'float32')).max(2);a=np.clip((d-20)/36,0,1);fd=(a<.5).astype('uint8');n,L=cv2.connectedComponents(fd);bd=set(np.r_[L[0],L[:,0],L[:,-1]])-{0};sz=np.bincount(L.ravel());md=np.bincount(L.ravel(),d.ravel())/np.maximum(sz,1);fora=np.isin(L,[k for k in range(1,n) if (k in bd and sz[k]>4000) or (sz[k]>120 and md[k]<17)]);fora=cv2.dilate(fora.astype('uint8'),np.ones((9,9)));a=np.where(fora>0,a,1).astype('float32')
    e=cv2.erode((a>.99).astype('uint8'),np.ones((7,7)));g=im.copy();b=np.clip((im[...,1]-np.maximum(im[...,0],im[...,2]*1.02)),0,255);g[...,1]-=b*(1-e) # tira o verde da beira
    T=lambda x,y:(40+x/.62,260+y/.62);z=2
    f=Folha(W,H,17,1);f.c[:]=g;f.a[:]=a
    leque=[T(*p) for p in((196,225),(200,170),(212,128),(256,80),(326,50),(384,44),(444,62),(506,96),(548,138),(580,190),(582,234),(562,272),(552,300),(470,330),(230,320),(214,292),(292,298),(286,272),(232,232))]
    m=cv2.GaussianBlur(cv2.dilate(f._m(curva(leque,True,8)),np.ones((13,13))),(0,0),5);U=curva([T(*p) for p in((349,-30),(350,40),(372,104),(424,140),(498,152),(566,150),(640,136),(690,106))],False,10);mp=f._m(np.vstack([U,[T(690,-30)]]))[...,None];alca=curva([T(*p) for p in((262,40),(240,104),(216,168),(203,226),(198,272),(202,304))],False,10);mb=f._m(np.vstack([alca,[T(120,304)],[T(120,40)]]))[...,None]
    cor=np.array((250,243,228),'float32')*(1-mp)+np.array((203,133,92),'float32')*mp;cor=cor*(1-mb)+np.array((186,116,78),'float32')*mb;f._poe((cor*(1+.012*np.clip(f.n,-2,2))[...,None]).astype('float32'),m);f.pena(U[:int(len(U)*.86)],8,afina=False);f.pena(alca,7,afina=False)
    for P,e_ in((((300,150),(286,210),(262,262)),4),(((470,200),(520,236),(556,246)),4),(((420,196),(452,250),(470,290)),3.4)):f.pena(curva([T(*p) for p in P]),e_,cor=(150,132,116))
    base=np.dstack([f.c*f.a[...,None],f.a*255]).astype('float32')
    P=[T(*p) for p in((143,322),(176,296),(224,262),(284,226),(340,206),(398,214),(452,244),(508,288),(556,338),(548,362),(522,376),(514,400),(505,434),(462,428),(420,412),(386,414),(356,412),(330,422),(316,440),(304,446),(286,426),(262,416),(246,392),(224,384),(204,368),(184,358),(166,356),(150,344))]
    x0,y0=int(min(p[0] for p in P))-30,int(min(p[1] for p in P))-30;w=int(max(p[0] for p in P))-x0+30;h=int(max(p[1] for p in P))-y0+30;k=_monte(w,h,[(x-x0,y-y0) for x,y in P]);mt=k.pronta();sem=base.copy() # base sem o monte: palma escura no lugar
    fp=Folha(w,h,5,2);fp.forma(curva([(x-x0,max(y-y0,(T(0,300)[1]-y0)+.35*(y-y0-(T(0,300)[1]-y0)))) for x,y in P],True,10),(150,92,62),9,mancha=.04,beira=.32);pal=fp.pronta()
    def poe_(b,q):r=b.copy();A=q[...,3:]/255;r[y0:y0+h,x0:x0+w]=r[y0:y0+h,x0:x0+w]*(1-A)+q;return r
    MK=np.zeros((H,W),'uint8');MK[y0:y0+h,x0:x0+w]=mt[...,3].clip(0,255).astype('uint8');np.save(o+'/monte.npy',MK);cheia,vazia=poe_(base,mt),poe_(base,pal);esc=1.;R=lambda q:q;print('mãos',R(cheia).shape,'monte',((x0+w/2)*esc,(y0+h*.4)*esc));return R(cheia),R(vazia)
# ---------- a ruiva com uma folha na mão (no lugar do vestido) ----------
CARD=[(196,996),(748,1056),(690,2110),(112,2066)] # cantos da folha no desenho dela
def _ruiva_base():
    z=np.load(S+'branco/desenhos/ruiva.npz');R=[]
    for k in('animada0','animada1'):
        q=z[k].astype('float32');m=np.zeros(q.shape[:2],'uint8');cv2.fillPoly(m,[np.array([(330,1050),(330,880),(400,876),(434,896),(448,940),(450,968),(432,1004),(416,1050)],'int32')],1) # o gancho do cabide, fora do cabelo
        c=q[...,:3]/np.maximum(q[...,3:],1)*255;cab=(c[...,0]>120)&(c[...,0]-c[...,2]>62);cab=cv2.dilate(cv2.morphologyEx(cab.astype('uint8'),cv2.MORPH_OPEN,np.ones((3,3))),np.ones((9,9)))*(np.mgrid[0:2048,0:1152][1]>=424);tira=(m>0)&(cab==0);q[tira]=0;R.append(q)
    return R
DEDOS=[[(74,1218),(86,1180),(120,1158),(160,1128),(196,1128),(222,1150),(240,1176),(238,1194),(212,1200),(214,1240),(198,1254),(190,1274),(174,1284),(150,1286),(100,1286),(60,1260)],[(598,1236),(622,1216),(664,1208),(700,1214),(752,1262),(768,1300),(766,1420),(800,1470),(760,1500),(700,1470),(676,1420),(670,1350),(640,1362),(628,1356),(632,1330),(606,1330),(600,1322),(610,1262)]]
def _pele(q,P): # só os dedos (pele e contorno) por cima da folha
    m=np.zeros(q.shape[:2],'uint8');cv2.fillPoly(m,[np.array(P,'int32')],1);c=q[...,:3]/np.maximum(q[...,3:],1)*255;p=(c[...,0]>150)&(c[...,0]-c[...,2]>42)&(c[...,0]-c[...,2]<120);p=cv2.morphologyEx((p&(m>0)).astype('uint8'),cv2.MORPH_CLOSE,np.ones((9,9)));n,L,st,_=cv2.connectedComponentsWithStats(p);p=np.isin(L,[k for k in range(1,n) if st[k,4]>500]).astype('uint8');p=cv2.dilate(p,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))*m;return cv2.GaussianBlur(p.astype('float32'),(0,0),1.1)
def ruiva(folha,W=640,H=1080,fecha=0):
    d=np.float32(CARD);M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),d);k=np.clip(cv2.warpPerspective(folha,M,(1152,2048),flags=cv2.INTER_AREA),0,255);R=[]
    for q in _ruiva_base():
        q=_fecha_olhos(q) if fecha else q;dd=[_pele(q,P) for P in DEDOS];s=q*(1-k[...,3:]/255)+k # sombra da mão na folha
        for m in dd:sh=np.roll(cv2.GaussianBlur(m,(0,0),9),(12,8),(0,1))[...,None]*.35*(k[...,3:]/255);s[...,:3]*=1-sh;a=m[...,None];s=s*(1-a*(q[...,3:]/255))+q*a
        R.append(np.clip(s,0,255).astype('uint8'))
    return R
def _folha(w,h,seed,cor=(255,250,238),e=12,mancha=.02,beira=.07):f=Folha(w,h,seed,2);f.forma(reta([(14,14),(w-14,12),(w-12,h-14),(14,h-12)],True,12),cor,e,mancha=mancha,beira=beira,treme=.5);return Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA')
def folhinha1(): # calendário na mão dela: janeiro, dia 1, sexta-feira
    w,h=640,1080;im=_folha(w,h,41);d=ImageDraw.Draw(im);f=Folha(w,220,43,2);f.forma(reta([(14,14),(w-14,12),(w-14,196),(14,200)],True,12),(206,46,42),12,mancha=.03,beira=.08,treme=.4);t=Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA');im.alpha_composite(t);d=ImageDraw.Draw(im);d.text((w/2+34,110),'JANEIRO',font=FT('Bangers',146),fill=(255,250,240,255),anchor='mm');_um(d,w/2+26,322,250);d.text((w/2+6,760),'SEXTA-FEIRA',font=FT('Bangers',112),fill=(206,46,42,255),anchor='mm');return np.array(im).astype('float32')
PEDIDOS=('saúde','dinheiro?','trabalho','paz')
def _marca(im,cx,cy,rx,ry,cor,e,seed):f=Folha(im.width,im.height,seed,2);a=np.linspace(-2.6,4.1,40);f.pena(np.stack([cx+rx*np.cos(a)*(1+.02*a),cy+ry*np.sin(a)*(1+.02*a)],1),e,cor=cor,afina=False);im.alpha_composite(Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA'))
def pedido(grande=1): # o papel do pedido
    w,h=(640,1080) if grande else (760,860);im=_folha(w,h,47,(255,246,214));d=ImageDraw.Draw(im)
    for y in range(210,h-60,96):d.line((40,y+44,w-40,y+42),fill=(150,186,214,255),width=4)
    d.text((w/2+(36 if grande else 0),112),'MEU PEDIDO',font=FT('Bangers',120 if grande else 150),fill=(176,40,34,255),anchor='mm')
    for k,x in enumerate(PEDIDOS if grande==1 else ('saúde','dinheiro','trabalho','paz')):y=236+k*(104 if grande else 146);d.text((64+(66 if grande else 0),y),'•',font=FT('Kalam-Bold',90),fill=(60,44,90,255),anchor='lm');d.text((112+(62 if grande else 0),y),x,font=FT('Kalam-Bold',88 if grande else 112),fill=(44,40,96,255),anchor='lm')
    if grande==1:_marca(im,378,342,232,62,(206,46,42),9,49)
    return np.array(im).astype('float32')
def pergunta(): # "é da Umbanda?": guia de contas e a interrogação
    w,h=640,1080;im=_folha(w,h,53,(236,244,250));f=Folha(w,h,54,2);n=28;C_=((255,252,244),(60,120,196))
    for k in range(n):a=2*math.pi*k/n-math.pi/2;x,y=356+158*math.cos(a),214+150*math.sin(a)*(1+.12*math.sin(a));f.forma(bola(x,y,19),C_[(k//3)%2],5,mancha=.04,beira=.28)
    f.forma(bola(356,402,24),(206,46,42),6,mancha=.04,beira=.3);im.alpha_composite(Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA'));d=ImageDraw.Draw(im);d.text((356,226),'?',font=FT('Bangers',216),fill=(206,46,42,255),anchor='mm',stroke_width=10,stroke_fill=(24,14,11,255));return np.array(im).astype('float32')
def _fecha_olhos(q): # pálpebras fechadas, serena
    c=q[...,:3].copy();a=q[...,3:]
    for cx,cy,rx,ry,g in((568,814,66,38,-2),(708,801,62,37,-6)):
        m=np.zeros(c.shape[:2],'uint8');cv2.ellipse(m,(cx,cy),(rx,ry),g,0,360,255,-1,cv2.LINE_AA);y0,y1,x0,x1=cy-90,cy+90,cx-120,cx+120;j=c[y0:y1,x0:x1].reshape(-1,3);j=j[(j[:,0]>222)&(j[:,0]-j[:,2]>28)&(j[:,0]-j[:,2]<84)&(j[:,1]>166)];s=np.zeros((y1-y0,x1-x0,3),'float32');s[:]=np.median(j,0);v_=np.linspace(-1,1,y1-y0)[:,None,None];s*=1-.05*np.clip(.6-np.abs(v_+.18)*2,0,1);k=cv2.GaussianBlur(m[y0:y1,x0:x1].astype('float32')/255,(0,0),3)[...,None];c[y0:y1,x0:x1]=c[y0:y1,x0:x1]*(1-k)+s*k
        w=math.radians(g);P=[(cx+u*rx*.92*math.cos(w)-v*math.sin(w),cy+u*rx*.92*math.sin(w)+v*math.cos(w)) for u in np.linspace(-1,1,21) for v in[15*(1-u*u)+3]]
        for j in range(20):cv2.line(c,tuple(int(v*8) for v in P[j]),tuple(int(v*8) for v in P[j+1]),TINTA,int(5+4*(1-abs(j-10)/10)),cv2.LINE_AA,3)
        for u in(-.78,-.46,-.12,.24,.58,.86):x,y=cx+u*rx*.92,cy+15*(1-u*u)+3+u*rx*math.sin(w);cv2.line(c,(int(x*8),int(y*8)),(int((x+u*13)*8),int((y+13)*8)),TINTA,4,cv2.LINE_AA,3)
        cv2.ellipse(c,(cx,cy-24),(int(rx*.82),13),g,195,345,(196,132,104),3,cv2.LINE_AA)
    return np.dstack([c,a])
def moeda():
    f=Folha(200,200,71,2);f.forma(bola(100,100,86),(240,186,62),10,mancha=.05,beira=.24);f.pena(bola(100,100,66),5,True,cor=(150,96,20));f.letra('R$',100,104,84,(120,72,14),'Bangers');return f.pronta()
def lua():
    f=Folha(300,300,73,2);f.forma(bola(150,150,122),(248,240,214),9,mancha=.04,beira=.12);[f.pena(bola(150+a,150+b,c),4,True,cor=(206,196,168)) for a,b,c in((-40,-26,22),(38,34,32),(-14,56,14),(44,-50,12))];return f.pronta()
# ---------- a casa ----------
PX0,PY0,PX1,PY1=190,300,890,1660 # vão da porta no desenho de 1080 × 1920
def casa():
    P=np.load(S+'porta/porta.npz');pf,pa=P['pf'][...,:3].astype('float32'),P['pa'][...,:3].astype('float32');k=np.array(Image.open(S+'cheiro2/desenhos/cozinha-2x.png').convert('RGB')).astype('float32');G={}
    q=k[1119:3710,786:2119].copy();j=q[180:660,440:750];az=np.clip((j[...,2]-j[...,0]+34)/40,0,1)*np.clip((150-j.mean(2))/50,0,1);j[:]=j*(1-.86*az[...,None])+np.array((255,236,176),'float32')*.86*az[...,None] # de dia: a janela clara
    q=cv2.GaussianBlur(q,(0,0),1.);q*=np.array((1.10,1.03,.90),'float32');d=cv2.resize(q,(1400,2720),interpolation=cv2.INTER_AREA);G['dentro']=d
    def pedra(im): # soleira de pedra na frente da porta
        g=Folha(1080,300,131,2);m=g.forma(reta([(70,14),(1010,14),(1052,150),(28,150)],True,14),(222,212,194),10,mancha=.045,beira=.14,treme=.8);g.forma(reta([(28,150),(1052,150),(1048,196),(32,196)],True,14),(178,166,148),9,mancha=.05,beira=.18,treme=.6);r=np.random.default_rng(8);[g.pena(curva([(x,y),(x+26,y+8),(x+50,y-4)]),3,cor=(168,154,134)) for x,y in zip(120+r.random(12)*820,36+r.random(12)*90)];q=g.pronta();x=im.copy();y0=PY1-6;a=q[:1920-y0,:,3:]/255;x[y0:y0+q.shape[0]]=x[y0:y0+q.shape[0]]*(1-a)+q[:1920-y0,:,:3];return x
    pf=pedra(pf)
    ff=pf.copy();ff[PY0:PY1+6,PX0:PX1]=cv2.resize(d,(700,1360),interpolation=cv2.INTER_AREA).repeat(1,0)[:1360].tolist() if False else np.vstack([cv2.resize(d,(700,1360),interpolation=cv2.INTER_AREA),ff[PY1:PY1+6,PX0:PX1]]);G['fora']=ff
    sm=np.zeros((1920,1080),'float32');sm[:PY1+6]=1;sm[PY0-110:PY0-2,PX0-101:PX1+101]=0;sm[PY0-4:PY1+12,PX0-79:PX1+79]=0;sm=cv2.GaussianBlur(sm,(0,0),1.2)[...,None];ch=np.zeros((1920,1080),'float32');ch[PY1+10:]=1;ch=ch[...,None]
    def dentro_(im): # a mesma porta vista de dentro: parede clara, piso de ladrilho, tudo espelhado
        l=im.mean(2,keepdims=True)/112.;x=im*(1-sm)+np.clip(l**.72*np.array((234,212,168),'float32'),0,255)*sm;t_=k[3010:3800,120:1220];t_=cv2.resize(t_,(1080,776),interpolation=cv2.INTER_AREA)[:254];piso=np.zeros_like(x);piso[PY1+10:]=t_[:1920-PY1-10]*np.array((1.02,.98,.92),'float32');x=x*(1-ch)+piso*ch;cv2.line(x,(0,PY1+8),(1080,PY1+8),TINTA,8,cv2.LINE_AA);return x[:,::-1].copy()
    G['int_f']=dentro_(pf);v=pf.copy();v[PY0:PY1+6,PX0:PX1]=0;G['int_a']=dentro_(v);G['folha']=pf[PY0:PY1,PX0:PX1].copy();G['pf']=pf;g=Folha(1080,560,137,2);g.forma(reta([(-40,-60),(1120,-60),(1120,620),(-40,620)],True,14),(150,132,112),2,mancha=.07,beira=0,treme=.4);[g.pena(curva(c),6,cor=(96,80,66)) for c in([(-20,250),(300,244),(700,256),(1100,248)],[(330,250),(322,420),(300,600)],[(760,250),(780,420),(800,600)],[(520,-20),(526,110),(518,250)])];q=g.pronta()[...,:3]
    for n in('pf','fora'):
        x=np.zeros((2400,1080,3),'float32');x[:1920]=G[n];m=np.ones((2400,1080),'float32');m[:1845]=0;m[1845:1853]=(np.arange(8)/8.)[:,None];m=m[...,None];b=np.zeros_like(x);b[1840:]=q;x=x*(1-m)+b*m;G[n]=x
    return {n:np.clip(x,0,255).astype('uint8') for n,x in G.items()}
MESES=('JANEIRO','FEVEREIRO','MARÇO','ABRIL','MAIO','JUNHO','JULHO','AGOSTO','SETEMBRO','OUTUBRO','NOVEMBRO','DEZEMBRO')
def _um(d,cx,cy,h): # o número 1 com pé, para ninguém ler 7
    s=h/470.;d.text((cx,cy),'1',font=FT('Bangers',470*s),fill=(24,14,11,255),anchor='mm');y=cy+164*s;d.polygon([(cx-124*s,y),(cx+92*s,y-6*s),(cx+86*s,y+50*s),(cx-130*s,y+56*s)],fill=(24,14,11,255))
def mes(n):
    w,h=760,760;im=_folha(w,h,60+n);f=Folha(w,200,80+n,2);f.forma(reta([(14,14),(w-14,12),(w-14,176),(14,180)],True,12),(206,46,42),12,mancha=.03,beira=.08,treme=.4);im.alpha_composite(Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA'));d=ImageDraw.Draw(im);d.text((w/2,100),MESES[n],font=FT('Bangers',138),fill=(255,250,240,255),anchor='mm');_um(d,w/2+8,460,500);return np.array(im).astype('float32')
def pote(): # vidro de canela em pó, de lado (a boca à direita)
    w,h=720,460;f=Folha(w,h,91,2);v=f.forma(curva([(60,70),(40,230),(60,390),(420,396),(500,340),(560,330),(560,130),(500,120),(420,64)],True,10),(214,232,232),12,mancha=.02,beira=.14);p=f._m(curva([(70,150),(56,230),(70,378),(416,384),(494,328),(556,318),(556,250),(470,240),(300,196),(160,150)],True,10));f.tinta(p,CAN,.05,.2);f.pena(curva([(74,150),(160,150),(300,196),(470,240),(552,250)]),4,cor=(92,44,18));f.forma(caixa(552,112,588,350,14),(226,240,240),11,mancha=.03,beira=.16);f.forma(reta([(110,186),(390,190),(388,330),(112,334)],True,10),(255,248,226),8,mancha=.02,beira=.08);f.pena(curva([(86,104),(220,92),(380,96)]),9,cor=(255,255,255));q=f.pronta()[:,::-1].clip(0,255);im=Image.fromarray(q.round().astype('uint8'),'RGBA');d=ImageDraw.Draw(im);d.text((470,240),'CANELA',font=FT('Bangers',84),fill=(150,60,24,255),anchor='mm');d.text((470,300),'em pó',font=FT('Kalam-Bold',46),fill=(90,50,30,255),anchor='mm');return np.array(im).astype('float32')
def risco(): # a canela espalhada na soleira
    w,h=1000,220;f=Folha(w,h,95,2);r=np.random.default_rng(4);C=curva([(60,120),(200,78),(380,92),(520,64),(700,88),(860,74),(944,118),(820,158),(640,150),(470,172),(300,152),(160,164)],True,10);m=cv2.GaussianBlur(f._m(C),(0,0),3);g=cv2.GaussianBlur(r.normal(size=m.shape).astype('float32'),(0,0),1.2)*2.3;f._poe(np.clip(np.array((190,110,54),'float32')*(1+.07*np.clip(g,-2.4,2.4)+.06*np.clip(f.n,-2,2))[...,None],0,255),m)
    for _ in range(1500):
        a=C[int(r.integers(0,len(C)))];x,y=a[0]+r.normal()*30,a[1]+r.normal()*16;f._poe([(176,98,46),(120,60,26),(224,150,88)][int(r.integers(0,3))],f._m(bola(x,y,1.1+2.1*r.random(),None,0,8)))
    f.pena(curva([(110,140),(300,150),(470,168),(640,146),(860,140)]),4,cor=(98,46,18));return f.pronta()
def seta(): # flecha grande desenhada
    w,h=520,640;f=Folha(w,h,97,2);f.forma(reta([(260,30),(486,276),(352,270),(372,606),(148,606),(168,270),(34,276)],True,14),(255,211,66),14,mancha=.03,beira=.14,treme=.8);return f.pronta()
if __name__=='__main__':
    if 'maos' in sys.argv:a,b=maos();np.savez_compressed(o+'/maos.npz',cheia=a.clip(0,255).astype('uint8'),vazia=b.clip(0,255).astype('uint8'));q=np.hstack([a,b]);bg=np.full(q.shape[:2]+(3,),(120,160,170),'float32');v=bg*(1-q[...,3:]/255)+q[...,:3];cv2.imwrite(o+'/ver/maos.jpg',cv2.resize(v,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA)[...,::-1].clip(0,255).astype('uint8'),[1,90])
    if 'ruiva' in sys.argv:
        G={}
        for n,c in(('dia',folhinha1()),('pedido',pedido()),('perg',pergunta())):a=ruiva(c);G[n+'0'],G[n+'1']=a
        lf=ruiva(pedido(2),fecha=1);G['olhos']=lf[0];G['papel']=np.clip(pedido(0),0,255).astype('uint8');np.savez_compressed(o+'/ruiva_folha.npz',**G);L=[]
        for n in('dia0','dia1','olhos','perg1'):q=G[n].astype('float32');bg=np.full(q.shape[:2]+(3,),(120,160,170),'float32');v=bg*(1-q[...,3:]/255)+q[...,:3];L.append(cv2.resize(v[480:2048],(560,762),interpolation=cv2.INTER_AREA))
        q=G['dia1'].astype('float32');bg=np.full(q.shape[:2]+(3,),(120,160,170),'float32');v=(bg*(1-q[...,3:]/255)+q[...,:3])[960:1722,20:580];L[1]=v;cv2.imwrite(o+'/ver/ruiva.jpg',np.hstack(L)[...,::-1].clip(0,255).astype('uint8'),[1,90])
    if 'casa' in sys.argv:
        np.savez_compressed(o+'/casa.npz',**(G:=casa()));cv2.imwrite(o+'/ver/casa.jpg',np.hstack([cv2.resize(G[n].astype('float32'),(432,768),interpolation=cv2.INTER_AREA) for n in('fora','int_f','int_a','pf')])[...,::-1].clip(0,255).astype('uint8'),[1,90])
    if 'mais' in sys.argv:
        G={f'm{n}':mes(n) for n in range(12)};G.update(pote=pote(),risco=risco(),seta=seta(),moeda=moeda(),lua=lua());G={k:np.clip(v,0,255).astype('uint8') for k,v in G.items()};np.savez_compressed(o+'/mais.npz',**G);tl=np.zeros((820,2300,3),'float32');tl[:]=(120,160,170);cola(tl,G['m0'].astype('float32'),300,400,.7);cola(tl,G['m1'].astype('float32'),840,400,.7);cola(tl,G['pote'].astype('float32'),1400,230,.8);cola(tl,G['risco'].astype('float32'),1440,640,.9);cola(tl,G['seta'].astype('float32'),2080,400,.9);cv2.imwrite(o+'/ver/mais.jpg',tl[...,::-1].clip(0,255).astype('uint8'),[1,90])
