# ---------- as 22 cenas de "As feridas viraram pipoca" ----------
from pecas_dificil import grito
SC='/tmp/claude-0/s/549310663634/scratchpad/';X['mao']=GM.MAO
AM,CR,VM,AZ,NT=(255,214,66),(255,250,240),(206,46,42),(36,92,168),(44,46,104);DOU=(255,226,150)
_vl=open(SC+'vpv/cenas_v.py',encoding='utf8').read().split('\n');_V=np.load(SC+'vpv/vpv.npz');PV={'ter':_V['ter']}
TER=PV['ter'].astype('float32');TERB=[cv2.GaussianBlur(cv2.resize(PV['ter'],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),(0,0),_s).astype('float32') for _s in(1.6,5.)]
for _n in('ter','feixes_'):exec(_pega(_vl,_n))
_pp=open(SC+'pipoca/cenas_p.py',encoding='utf8').read().split('\n')
for _n in('folha','_canvas','cam','fundo_app','orixa','_esteira','esteira','_apara','prato','vapor','_folhinha','brilhos','estouro','sobe','ruiva','oferta'):exec(_pega(_pp,_n))
PL=[]
def plano(f):assert f.__name__.rstrip('_')==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
# a aldeia dourada do aplicativo, a esteira e a tigela (as mesmas do jogo de sábado)
ENC=json.load(open(DS+'encaixe.json'));QUAL={'omolu-5-1':'obaluae'};FIG={'obaluae':np.load(SC+'virada-story/fig-obaluae.npy')};CIMA=1280;EMB=760;LUA={};SEM={};CE={n:_canvas(n) for n in QUAL};ZC=.655;TOPO=222;YE,YB=1352,1446
_et=_esteira();_M=cv2.getPerspectiveTransform(np.float32([(0,0),(1500,0),(1500,760),(0,760)]),np.float32([(36,40),(1044,40),(1500,800),(-420,800)]));EST=np.clip(cv2.warpPerspective(_et,_M,(LARG,800),flags=cv2.INTER_AREA),0,255);_sb=cv2.GaussianBlur(EST[...,3],(0,0),9)[...,None]/255
_z=np.load(DS+'pratos.npz');PT={'pipoca':_apara(_z['pipoca'])};GR=[_z[f'g{k}'].astype('float32') for k in range(8)];GRAO=_z['grande'].astype('float32');GR5=[cv2.resize(g_,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA) for g_ in GR]
FO=[_folhinha(a_,b_,k_) for k_,(a_,b_) in enumerate((((206,132,44),(110,58,20)),((168,92,36),(84,42,16)),((140,150,52),(70,80,24))))]
_r=np.load(DS+'ruiva-dele.npz');RU=[_r['f0'],_r['f1'],_r['f2']];PISCA=(E(3)+.08,E(9)+.10);ROS=tuple(float(v) for v in _r['rosto'])
# ---------- os cenários que ele desenhou ----------
CN={}
for _n,_a in(('festa','festa-potes'),('porta','porta-por-fora'),('patio','patio-porta-aberta'),('lamp','festa-lampioes')):_c=np.load(DS+f'c-{_a}.npy');CN[_n]=[(1125,cv2.resize(_c,(1125,2000),interpolation=cv2.INTER_AREA)),(1600,cv2.resize(_c,(1600,2844),interpolation=cv2.INTER_AREA)),(2250,_c)]
def lugar(tl,n,z=1.,cx=540,cy=960,luz=(1,1,1),b=0,h=(0,0)): # (cx,cy) = ponto do cenário (em medidas de tela cheia) que fica no meio; devolve quem leva um ponto do cenário para a tela
    cx=min(max(cx,540/z),1080-540/z);cy=min(max(cy,960/z),1920-960/z);w,im=CN[n][0 if z<=1.06 else 1 if z<=1.5 else 2];s=z*1080/w
    tl[:]=cv2.warpAffine(im,np.float32([[s,0,540-z*cx+h[0]],[0,s,960-z*cy+h[1]]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);tl*=np.array(luz,'float32')
    if b:borra(tl,b)
    return lambda x,y:(540+z*(x-cx)+h[0],960+z*(y-cy)+h[1])
def borra(tl,b):tl[:]=cv2.resize(cv2.GaussianBlur(cv2.resize(tl,(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),b),(LARG,ALT),interpolation=cv2.INTER_LINEAR)
FOGO=dict(festa=[(150,890,1.5),(258,945,1.1),(323,975,.9),(803,975,.9),(868,945,1.1),(977,890,1.5),(176,268,1.3),(390,365,.8),(440,410,.9),(218,440,.9),(702,330,.9),(992,205,1.3),(614,455,1.1),(757,470,.8),(868,480,1.),(365,720,.9),(488,705,.6),(581,695,.6),(683,668,.6),(793,640,.9),(433,760,.5),(531,795,.7),(632,800,.5),(719,803,.5)],
 lamp=[(156,920,1.5),(262,965,1.1),(327,995,.9),(797,985,.9),(862,960,1.1),(970,920,1.5),(475,1005,.6),(650,1000,.6),(320,530,.9),(434,540,1.2),(567,500,.9),(729,465,1.2),(863,395,.9),(345,645,.7),(437,680,1.),(556,710,.7),(636,740,1.),(710,738,.7),(760,750,.8),(366,768,.6),(497,785,.8),(441,858,.7),(613,868,.6),(685,858,.7)],
 patio=[(150,890,1.5),(976,890,1.5),(176,268,1.3),(390,365,.8),(440,410,.9),(218,440,.9),(702,330,.9),(992,205,1.3),(614,455,1.1),(757,470,.8),(868,480,1.),(365,720,.9),(488,705,.6),(581,695,.6),(683,668,.6),(793,640,.9)],porta=[])
def lumes(tl,n,P,z,t,f=1.): # as chamas vivas: cada uma treme no seu tempo
    brilhos(tl,[(*P(x*.96,y*.96),62*k*z,(255,168,80),f*(.24+.10*math.sin(t*(8.3+j%4)+j*1.9)+.06*math.sin(t*(15.1+j%3)+j))) for j,(x,y,k) in enumerate(FOGO[n])])
def fagulhas(tl,t,n,seed,x0=60,x1=1020,y0=1700,y1=500,f=1.): # pontinhos de fogo subindo
    r=np.random.default_rng(seed)
    for j in range(n):
        a,b,c_,d=r.random(4);u_=(a+t*(.16+.22*b))%1;x=x0+(x1-x0)*c_+34*math.sin(t*1.7+j)*u_;y=lerp(y0,y1,u_);e=(1-u_)*min(1,u_*7)*f
        if e>.05:cv2.circle(tl,(int(x),int(y)),int(2+4*d),tuple(float(v) for v in np.array((255,206,110))*e+np.array(tl[min(ALT-1,max(0,int(y))),min(LARG-1,max(0,int(x)))])*(1-e)),-1,cv2.LINE_AA)
def sombras(tl,L): # as sombras no chão, todas de uma vez
    g=np.ones_like(xx8)
    for x,y,rx,ry,f in L:g*=1-f*np.exp(-(((xx8-x)/rx)**2+((yy8-y)/ry)**2)**1.3)
    tl*=cv2.resize(g,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]
# ---------- as figuras ----------
_h=np.load(DS+'historia.npz');HP={k:_h[k] for k in _h.files};NOVOS=os.path.exists(DS+'iansa-ogum.npz')
if NOVOS:_h=np.load(DS+'iansa-ogum.npz');HP.update({k:_h[k] for k in _h.files})
_i=np.load(DS+'iemanja-frente.npz') # Iemanjá de frente (desenho dele): dança na roda; 'iemanja_a' = de braços abertos
for _k in _i.files:HP[_k]=_i[_k]
for _s in('','.5','.25'):HP['iemanja'+_s]=_i['iemanja_d'+_s]
HP['x_iemanja']=_i['x_iemanja_d']
GENTE=('xango','ogum','oxossi','oxum','iansa','iemanja','oxala','nana')
for _n in GENTE:HP[_n+'.25']=cv2.resize(HP[_n+'.5'],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
for _n,_a in(('obaluae',(.5,.966)),('danca',(736/1540,2030/2120)),('triste',(1050/2130,1620/1770)),('limpo',(1050/2130,1620/1770))):HP['x_'+_n]=np.array(_a)
_GX={}
def _malha(h,w):
    if (h,w) not in _GX:_GX[h,w]=np.meshgrid(np.arange(w,dtype='float32'),np.arange(h,dtype='float32'))
    return _GX[h,w]
def balanca(im,t,f,a): # o corpo que dança: quadril para um lado, cabeça para o outro, pé no chão
    h,w=im.shape[:2];y=np.linspace(0,1,h,dtype='float32');s=math.sin(2*math.pi*t+f);d=w*.060*a*(np.interp(y,(0,.10,.34,.58,.80,.965,1),(-.75,-.70,.15,1,.72,0,0))*s+.40*np.clip((y-.55)/.3,0,1)*np.clip((.985-y)/.08,0,1)*np.sin(2*math.pi*t+f-1.3-y*3));X_,Y_=_malha(h,w)
    return cv2.remap(im,X_-cv2.GaussianBlur(d.astype('float32')[:,None],(1,0),0,sigmaY=h*.02) if False else X_-d.astype('float32')[:,None],Y_,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
BT=.472 # um tempo do atabaque (o mesmo do som)
def gente(tl,n,x,y,h,t=0,giro=0,al=1,ex=1,ey=1,luz=None,danca=0,fase=0): # (x,y) = o chão no meio dos pés; h = altura na tela
    im=HP[n if h>980 else n+'.5' if h>470 else n+'.25'];H_,W_=im.shape[:2];ax,ay=HP['x_'+n]
    if danca:im=balanca(im,t/(2*BT),fase,danca)
    if luz is not None:im=np.clip(im*np.append(np.array(luz,'float32'),1),0,255)
    cola(tl,im,x,y,h/(H_*.965),giro,al,ex,ey,(ax*W_,ay*H_))
RODA=('oxala','iemanja','xango','oxum','oxossi','nana','iansa','ogum')
def roda(tl,P,z,t,cx=540,cy=1380,rx=385,ry=135,h=600,v=.30,danca=1.,luz=(1,1,1),sem=(),fundo=.80,abre=0.,meio=None,al=1.,fase=0.): # os Orixás dançando em roda; meio = o que fica no centro
    L=[];Q=[n for n in RODA if n not in sem]
    for j,n in enumerate(Q):
        a=2*math.pi*j/len(Q)+v*t+fase;d=.5+.5*math.sin(a);e=t/BT+j*.5;L.append((cy+ry*math.sin(a),n,cx+(rx+abre)*math.cos(a),d,e,j))
    L.sort();sombras(tl,[(*P(x,y),h*z*.17,h*z*.035,.50*al) for y,n,x,d,e,j in L]);feito=meio is None
    for y,n,x,d,e,j in L:
        if not feito and y>cy:meio();feito=True
        k=lerp(fundo,1,d);p=-15*danca*abs(math.sin(math.pi*e))*k;X_,Y_=P(x,y+p);gente(tl,n,X_,Y_,h*z*k*(.90 if n=='nana' else .96 if n in('oxum','iemanja','oxala') else 1),t,2.2*danca*math.sin(math.pi*e+.6),al,luz=tuple(c_*lerp(.80,1.,d) for c_ in luz),danca=danca,fase=j*math.pi)
    if not feito:meio()
BRP=[tuple(p) for p in HP['bp']];NB=len(BRP);UM,ZERO=[1.]*NB,[0.]*NB
def _acende(p,meia): # o corpo com cada brasa no seu ponto de luz
    k=.5 if meia else 1.;sf='.5' if meia else ''
    if max(p)<=0:return HP['limpo'+sf]
    if min(p)>=1:return HP['triste'+sf]
    im=HP['limpo'+sf].copy()
    for j,f in enumerate(p):
        if f<=0:continue
        x0,y0,x1,y1=(int(v*k) for v in HP['bx'][j]);m=HP[f'bm{j}'];m=cv2.resize(m,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype('float32')[...,None]/255*min(1,f);im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-m)+HP['triste'+sf][y0:y1,x0:x1]*m
    return im
def o_triste(tl,x,y,s,p,t,luz=None,giro=0,ex=1,h=.5,cor=(190,216,255),grad=None,brasa=1.,al=1.): # sentado, abraçando os joelhos; (x,y) = chão; s = tamanho; p = brasas acesas
    meia=s<.50;im=_acende(p,meia);f=2 if meia else 1;H_,W_=im.shape[:2];ax,ay=HP['x_triste'];v=folha(im,x,y,s*f,giro,ex,(ax*W_,ay*H_),luz,1+.006*math.sin(t*2.2))
    if grad is not None:v[...,:3]*=grad
    v=np.clip(v,0,255)*al;h>0 and halo(tl,v,cor,h*al,46);poe(tl,v);g=math.radians(giro);c,n=math.cos(g)*s,math.sin(g)*s;onde=lambda a,b_:(x+c*ex*(a-ax*2130)-n*(b_-ay*1770),y+n*ex*(a-ax*2130)+c*(b_-ay*1770))
    brasa>0 and brilhos(tl,[(*onde(*BRP[j]),max(18,(62+16*(j%3))*s*1.35),(255,128,40),brasa*min(1.6,p[j])*(.25+.07*math.sin(t*(4.1+j%3)+j*2.1))) for j in range(NB) if p[j]>0]);return onde
_MV={}
def sopra(im,n,t,amp,lado=1.): # o vento mexe só na palha
    H_,W_=im.shape[:2];h,w=H_//4,W_//4
    if (n,h) not in _MV:_MV[n,h]=cv2.resize(HP['v_'+n],(w,h),interpolation=cv2.INTER_AREA).astype('float32')/255
    v=_MV[n,h];X_,Y_=_malha(h,w);e=H_/2000.;dx=v*amp*e*(lado*(.55+.45*np.sin(t*7.3+Y_/(17*e)+X_/(38*e)))+.26*np.sin(t*12.7+Y_/(8*e)));dy=v*amp*e*.42*(.5+.5*np.sin(t*9.1+X_/(21*e)))
    gx,gy=_malha(H_,W_);return cv2.remap(im,gx-cv2.resize(dx.astype('float32'),(W_,H_),interpolation=cv2.INTER_LINEAR),gy+cv2.resize(dy.astype('float32'),(W_,H_),interpolation=cv2.INTER_LINEAR),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def _corpo(tl,n,x,y,h,t,luz,giro,f,cor,vento,lado,al,ex,grad,b):
    im=HP[n+'.5'] if h<980 and n=='danca' else HP[n];H_,W_=im.shape[:2];ax,ay=HP['x_'+n]
    if vento:im=sopra(im,n,t,vento,lado)
    s=h/(H_*.93);v=folha(im,x,y,s,giro,ex,(ax*W_,ay*H_),luz)
    if grad is not None:v[...,:3]*=grad
    v=np.clip(v,0,255)*al;f>0 and halo(tl,v,cor,f*al,b);poe(tl,v);g=math.radians(giro);c,q_=math.cos(g)*s,math.sin(g)*s;k=W_/HP[n].shape[1];return v,(lambda a,b_:(x+c*ex*(a*k-ax*W_)-q_*(b_*k-ay*H_),y+q_*ex*(a*k-ax*W_)+c*(b_*k-ay*H_)))
def o_danca(tl,x,y,h,t,luz=None,giro=0,f=.9,cor=(255,240,206),vento=14,lado=1.,al=1.,ex=1,b=60):return _corpo(tl,'danca',x,y,h,t,luz,giro,f,cor,vento,lado,al,ex,None,b) # em pé, de braços abertos, a palha voando
def o_palha(tl,x,y,h,t,luz=None,giro=0,f=.55,cor=(255,232,176),vento=8,lado=1.,al=1.,ex=1,b=46):return _corpo(tl,'obaluae',x,y,h,t,luz,giro,f,cor,vento,lado,al,ex,None,b) # coberto de palha
# ---------- palha solta, folhas e vento ----------
FI=[HP[f'fio{k}'].astype('float32') for k in range(8)]
def fios(tl,t,a,cx,cy,n,seed,larg=330,alt=820,vx=620,vy=1150,esc=(.34,.86),dur=.45,vida=1.7,lado=0.): # fios que o vento arranca e leva para cima
    r=np.random.default_rng(seed)
    for k in range(n):
        p,q_,v,s,h,w,d=r.random(7);e=t-a-d*dur
        if 0<e<vida:cola(tl,FI[k%8],cx+(p-.5)*larg+(p-.5)*vx*e+lado*e+70*math.sin(e*5+h*6)*min(1,e*2),cy-q_*alt-vy*(.45+.75*v)*e*(1+.35*e),lerp(*esc,s),(h-.5)*90+e*(230 if k%2 else -210),min(1,e/.05,(vida-e)/.3),ex=.5+.5*abs(math.cos(e*6+w*6)))
def tece(tl,t,a,b,cx,cy,n,seed,w=260,h=900,R=1050,esc=(.34,.74),dur=.72): # fios que chegam rodando de todo lado e viram roupa
    r=np.random.default_rng(seed)
    for k in range(n):
        p,q_,v,s,g=r.random(5);f=lerp(a+dur*.5,b,(k+v)/n);u_=(t-f+dur)/dur
        if 0<u_<1:m=(1-u_)**1.5;an=2*math.pi*g+2.6*(1-u_);cola(tl,FI[k%8],cx+(p-.5)*w+R*m*math.cos(an),cy-h*q_+R*.85*m*math.sin(an),lerp(*esc,s)*(1+.5*m),math.degrees(an)*m+(p-.5)*16,min(1,u_*5))
def vento(tl,t,f=1.,lado=1,n=9,seed=8,cor=(255,255,255)): # riscos de ar e folhas
    if f<=.02:return
    r=np.random.default_rng(seed);B=np.zeros((ALT//2,LARG//2),'uint8')
    for j in range(n):y,v,g,l=r.random(4);x=((g+t*(1.3+.8*v))%1.5-.25)*1500-200;xs=np.linspace(x-(300+320*l),x,24);ys=280+1060*y+34*np.sin(xs/150+j)-60*(xs/1080);cv2.polylines(B,[np.round(np.c_[xs if lado>0 else 1080-xs,ys]/2*16).astype('int32')],False,int(120+100*v),3,cv2.LINE_AA,4)
    k=cv2.resize(cv2.GaussianBlur(B,(0,0),1.3),(LARG,ALT)).astype('float32')[...,None]/255*min(1,f);tl+=(np.array(cor,'float32')-np.clip(tl,0,255))*k*.80
    for j in range(int(18*min(1.4,f))):y,v,g,l=r.random(4);x=((g+t*(1.0+.8*v))%1.3-.15)*1080;x=x if lado>0 else 1080-x;yy=240+1150*y+52*math.sin(t*4+j)-90*x/1080;cola(tl,FO[j%3],x,yy,.48+.50*l,t*300*(1 if j%2 else -1)+j*40,min(1,f*1.3),ex=.3+.7*abs(math.cos(t*5+j)))
# ---------- pipoca e brasa ----------
def chuva(tl,t,a,n,seed,v=(380,900),esc=(.13,.56),al=1.,luz=(1,1,1),livre=None): # pipoca caindo do céu; perto = maior e mais rápida
    r=np.random.default_rng(seed);G_=[]
    for k in range(n):
        p,f,h,w,d=r.random(5);d=d**1.7;y=(t-a)*lerp(*v,d)-f*1500-90
        if y<-88:continue
        y=(y+120)%2170-120;x=p*1200-60+34*math.sin(t*1.3+h*9)*(1-d)
        if livre is None or math.hypot(x-livre[0],(y-livre[1])*livre[3])>livre[2]:G_.append((d,k,x,y,h))
    for d,k,x,y,h in sorted(G_):e=lerp(*esc,d);im=GR5[k%8] if e<.34 else GR[k%8];im=im if tuple(luz)==(1,1,1) else im*np.append(np.array(luz,'float32'),1);cola(tl,im,x,y,e*(2 if e<.34 else 1),h*360+t*(95 if k%2 else -80),al)
def estala(tl,x,y,e,k,s=.7,giro=0.): # a brasa que estala e vira pipoca
    if e<0:return
    f=math.exp(-e/.10);brilhos(tl,[(x,y,150*s+260*s*min(1,e/.2),(255,236,180),.95*f)]);e<.30 and [estrela(tl,x+(70+300*e)*s*1.5*math.cos(w),y+(70+300*e)*s*1.5*math.sin(w),46*s*max(0,1-e/.30),30*w) for w in(.4+j*math.pi/3 for j in range(6))];cola(tl,GR[k%8],x,y,s*pula(e+.01,.08,.34),giro)
# a brasa grande, pintada ponto a ponto (para a cena de perto)
def _brasa_grande(n=640):
    r=np.random.default_rng(5);Y,X_=np.mgrid[0:n,0:n].astype('float32');c=n/2;a=np.arctan2(Y-c,X_-c);R=np.hypot(X_-c,Y-c)/(n*.40);b=1+.10*np.sin(3*a+.6)+.07*np.sin(5*a+2.1)+.04*np.sin(9*a+4);d=R/b
    def ru(s_):g=cv2.GaussianBlur(r.normal(0,1,(n,n)).astype('float32'),(0,0),s_);return g/g.std()
    nu=.55*ru(38)+.35*ru(16)+.18*ru(7);ra=np.abs(ru(20)+.4*ru(9));rac=np.clip(1-ra/.20,0,1);q_=np.clip(1.20-d**1.6+.20*nu,0,1.25);q_=np.maximum(q_,rac*np.clip(1.15-d,0,1)*1.3)
    cor=np.stack([np.interp(q_,(0,.18,.42,.72,1.,1.25),v) for v in((44,112,226,255,255,255),(16,24,74,146,226,250),(18,16,20,40,110,214))],-1);al=np.clip((1-d)*n*.40/9,0,1);return np.dstack([cor*al[...,None],al*255]).astype('float32')
BRG=_brasa_grande();BRM=[cv2.resize(np.rot90(BRG,k_).copy(),None,fx=.22,fy=.22,interpolation=cv2.INTER_AREA) for k_ in range(4)] # a grande e a pequena
def brasa(tl,j,x,y,s,t,f=1.,giro=0): # uma brasa solta, com a luz dela; s=1 dá uns 110 pontos
    if s<=.02:return
    brilhos(tl,[(x,y,84*s,(255,120,36),.46*f),(x,y,36*s,(255,190,90),.22*f)]);cola(tl,BRM[j%4],x,y,s*(.84+.05*(j%5)),giro+j*37,1,1 if j%2 else .86)
# ---------- a noite fria de quem está de fora ----------
_fy=np.linspace(0,1,ALT,dtype='float32')[:,None,None];_fx=np.linspace(0,1,LARG,dtype='float32')[None,:,None]
FRIO=1-(np.clip((_fy-.40)/.55,0,1)**1.1)*(1-np.array((.40,.46,.70),'float32'))
LADO=np.array((.50,.60,.98),'float32')*(1-np.clip((_fx-.30)/.42,0,1))+np.array((1.10,.92,.74),'float32')*np.clip((_fx-.30)/.42,0,1)
# ================= cenas =================
P1=placa('NINGUÉM QUIS',156,AM);P2=placa('DANÇAR COM ELE',140,NT,CR)
def cena0(tl,t,i,z=1.): # ele encolhido no escuro, e a festa acontecendo atrás
    k=1.30*z;P=lugar(tl,'festa',k,540,1040,(1.06,.96,.84));roda(tl,P,k,t,cy=1235,ry=46,rx=400,h=420,v=.80,danca=1.8,fundo=.90,fase=.35);lumes(tl,'festa',P,k,t,1.3);borra(tl,2.0);tl*=FRIO;fagulhas(tl,t+5,26,17,20,1060,1500,520,.8);sombras(tl,[(540,1648,470,62,.70)])
    o_triste(tl,548,1668+4*math.sin(t*2.2),.545*z,UM,t,(.90,.95,1.06),0,1,.62,(176,208,255),None,1.15);cola(tl,P1,540,326,.96,-2+.5*math.sin(t*2.1));p=.10*math.exp(-max(0,t-W(0,2)+.05)/.10)*(t>=W(0,2)-.05);cola(tl,P2,540,500,.93*(1+p),1.2+.5*math.sin(t*1.9+1)+14*p*math.sin(t*50))
@plano
def sozinho(tl,t,q,u,i):cena0(tl,t,i,1+.075*u) # ninguém quis dançar com ele
@plano
def comquem(tl,t,q,u,i): # com quem?
    ter(tl,1.15,756,1230,(.84,.78,.78),2,t);clareia(tl,540,800,640,(255,214,140),.22);ruiva(tl,BM[i],1.06+.05*u,540,648,t,-1.0+1.4*u,(.99,.96,.95),.5,(255,222,160))
@plano
def nome(tl,t,q,u,i): # Obaluaê: o Ogã conta, e ele cresce em luz por trás
    k=sai(min(1,q/.50));ter(tl,1.06,756,1180,(.40,.38,.54),2,t);feixes_(tl,t,690,640,16,.34*k,DOU);o_palha(tl,720,1800+70*(1-k),1640*(.96+.04*k),t,(1.03,.99,.94),0,.95,(255,224,150),9,1,k);ogo(tl,'terno',BO[i],.86+.03*u,(585,520),(292,1090),t,i,0,2.2*math.sin(t*2.1),luz=(.98,.92,.90))
@plano
def festa_(tl,t,q,u,i): # era festa dos Orixás: a câmera desce do céu para a roda
    k=sai(min(1,q/1.0));z=lerp(1.55,1.14,k)+.05*u;P=lugar(tl,'lamp',z,540,lerp(520,1120,k),(1.05,1.,.93));clareia(tl,*P(540,1380),520*z,(255,206,120),.20);roda(tl,P,z,t,cy=1390,ry=150,rx=372,h=590,v=.85,danca=1.9,fase=2.31);lumes(tl,'lamp',P,z,t);fagulhas(tl,t,46,3)
def la_dentro(tl,P,z,t,k=1.): # a festa vista pela porta: vultos dançando na luz
    (x0,y0),(x1,y1)=P(486,760),P(596,1132);x0,x1,y0,y1=(int(round(v)) for v in(max(0,x0),min(LARG,x1),max(0,y0),min(ALT,y1)))
    if x1-x0<8 or y1-y0<8:return
    A=tl.copy()
    for j,n in enumerate(('oxum','xango','iemanja','ogum')):a=t*.55+j*1.57;gente(A,n,*P(541+62*math.cos(a),1120+5*math.sin(a)),215*z*(.94+.06*math.sin(a)),t,2*math.sin(t*5.6+j),.62*k,luz=(.86,.62,.38),danca=1.3,fase=j*2.)
    tl[y0:y1,x0:x1]=A[y0:y1,x0:x1];clareia(tl,*P(541,960),190*z,(255,222,140),.16+.05*math.sin(t*6))
@plano
def porta(tl,t,q,u,i): # e ele ficou parado na porta: do calor da festa para o frio de fora
    k=sai(min(1,q/.62));z=lerp(3.2,1.04,k)+.11*max(0,u-.25);P=lugar(tl,'porta',z,540-120*max(0,u-.25),lerp(960,1000,k),(.80,.82,1.02));la_dentro(tl,P,z,t);tl*=lerp(1.,1.,k);a=ss(.10,.45,q);x,y=P(345,1660);sombras(tl,[(x-20,y-14,330,46,.62*a)]);o_triste(tl,x,y,.385*z/1.04,UM,t,None,0,1,.34*a,(150,186,255),LADO,.9*a,a);flash(tl,q,.16,.45,(255,232,180))
@plano
def porque(tl,t,q,u,i): # por que ele não entrava?
    ter(tl,1.25,700,1210,(.74,.68,.72),2,t);clareia(tl,560,820,620,(255,206,140),.20);ruiva(tl,BM[i],1.0+.04*u,540,690,t,1.2-1.6*u,(.97,.94,.96),.5,(255,214,150))
ORDEM=sorted(range(NB),key=lambda j:BRP[j][1]+.25*BRP[j][0]);VEZ={j:k for k,j in enumerate(ORDEM)}
@plano
def vergonha(tl,t,q,u,i): # vergonha; o corpo dele era coberto de feridas: as brasas acendem uma a uma
    a,b=W(4,2)-.10,E(4,7)-.05;k=ss(a-.35,b+.15,t);P=lugar(tl,'porta',lerp(2.1,1.7,k),330,1120,(.36,.40,.58),7);s=lerp(.94+.075*min(1,q/max(.4,a-.35-C['vergonha'])),.60,k)*(1+.008*math.sin(t*2.1));p=[ss(0,.16,t-lerp(a,b,VEZ[j]/(NB-1))) for j in range(NB)];bate=sum(math.exp(-max(0,t-lerp(a,b,j/(NB-1)))/.10)*(t>=lerp(a,b,j/(NB-1))) for j in range(NB))
    x,y=lerp(300,530,k),lerp(1830,1470,k);tl*=1-.05*min(1,bate);o_triste(tl,x,y,s,p,t,tuple(lerp(c0,c1,k) for c0,c1 in zip((.70,.74,.86),(.88,.92,1.03))),0,1,.50,(150,190,255),None,1.25+.5*min(1.5,bate));tl*=VIN**.7
def nova(tl,n,x,y,s,t,luz=None,giro=0,ex=1,f=.6,cor=(255,214,150),vento=10,lado=1.,al=1.,anc=None,mostra=None,b=46): # os desenhos novos de Iansã e Ogum; (x,y) = onde fica a âncora (os pés, se não disser outra)
    im=HP[n+'.5'] if s<.5 else HP[n];H_,W_=im.shape[:2];k=W_/HP[n].shape[1];a=HP['p_'+n] if anc is None else anc
    if vento:im=sopra(im,n,t,vento,lado)
    if mostra is not None and mostra<1: # a palha vai nascendo de cima para baixo
        w=cv2.resize(HP['w_'+n],(W_,H_),interpolation=cv2.INTER_LINEAR).astype('float32')[...,None]/255;y0,y1=HP['yy_'+n];g=np.clip((mostra*1.30-(np.linspace(0,1,H_,dtype='float32')[:,None,None]-y0)/(y1-y0))/.24,0,1);im=im.astype('float32');lu=im[...,:3].mean(-1,keepdims=True)/255;ou=np.dstack([np.repeat(im[...,3:],3,2)*np.float32((1.,.88,.58))*(.74+.42*lu),im[...,3:]]);im=np.clip(im*(1-w*(1-g))+ou*w*(1-g),0,255)
    v=folha(im,x,y,s/k,giro,ex,(a[0]*k,a[1]*k),luz);v=np.clip(v,0,255)*al;f>0 and halo(tl,v,cor,f*al,b);poe(tl,v);g_=math.radians(giro);c,q_=math.cos(g_)*s,math.sin(g_)*s;return lambda px,py:(x+c*ex*(px-a[0])-q_*(py-a[1]),y+q_*ex*(px-a[0])+c*(py-a[1]))
def sopro(tl,x,y,s,t,f,al=1.): # o sopro que sai da boca: cresce da boca para a frente, em ondas
    im=HP['sopro'].astype('float32');h,w=im.shape[:2];bx,by=HP['boca']-HP['sopro_xy'];xn=np.linspace(0,1,w,dtype='float32')[None,:,None]
    for o_ in(0,.5):
        u_=(t*1.15+o_)%1;k=s*(.80+.75*u_);a=al*min(1,u_*5)*(1-u_)**.8*f;m=np.clip((u_*2.2+.15-xn)/.35,0,1);a>.02 and cola(tl,np.clip(im*m*1.5,0,255),x+60*s*u_,y-20*s*u_,k,-4+8*math.sin(t*3+o_*6),a,1,1,(bx,by))
@plano
def ogum_(tl,t,q,u,i): # Ogum viu; fez uma roupa de palha
    a=W(5,2)-.16
    if t<a:
        k=ss(W(5,1)-.08,W(5,1)+.16,t);z=lerp(1.75,2.55,k)*(1+.03*u);P=lugar(tl,'porta',z,540,lerp(1085,985,k),(.84,.82,.94));clareia(tl,*P(541,960),240*z,(255,216,130),.34);feixes_(tl,t,*P(541,960),14,.24,DOU,60,1300);h=470*z;x,y=P(540,1318);sombras(tl,[(x,y-4,150*z,18*z,.6)]);v=folha(HP['ogum'],x,y,h/(1848*.965),0,1,(HP['x_ogum'][0]*838,HP['x_ogum'][1]*1848),(1.0,.96,.92));halo(tl,v,(255,214,130),.85,44);poe(tl,v)
    else:
        e=t-a;b=W(5,7)-.14;r=ss(a+.10,b-.25,t);P=lugar(tl,'porta',1.55,560,1090,(.56,.54,.72),2.6);clareia(tl,430,1000,560,(255,214,130),.16+.24*r);k=.76*(1+.05*u);nova(tl,'ogum_m',742,1830,k,t,(1.02,.99,.95),0,1,.55+.35*r,(255,216,140),9+10*(1-r),1,1,None,.10+r*1.05);tece(tl,t,a-.35,b-.10,400,1560,70,5,300,980)
def lado_a_lado(tl,P,z,t,f=1.,hx=1.,o=1.): # Ogum de um lado, com a luz da porta atrás
    x,y=P(800,1500);sombras(tl,[(x,y-4,190*z,26*z,.55)]);v=folha(HP['ogum'],x,y,930*z*hx/(1848*.965),0,1,(HP['x_ogum'][0]*838,HP['x_ogum'][1]*1848),(.96,.93,.94));halo(tl,v,(255,214,130),.5*f,40);poe(tl,v*o)
@plano
def veste(tl,t,q,u,i): # cobriu ele e disse: entra
    a=W(5,9)-.03;b=W(5,11)-.05;z=1.06+.04*u+.10*ss(b-.05,b+.35,t);c=ss(b-.02,b+.30,t);h=tranco(t,a,10) if t>=a else (0,0);P=lugar(tl,'porta',z,500,1010,tuple(lerp(c0,c1,c) for c0,c1 in zip((.74,.76,.98),(1.02,.96,.92))),0,h);la_dentro(tl,P,z,t,.9);clareia(tl,*P(541,960),330*z,(255,220,140),.10+.50*c);feixes_(tl,t,*P(541,980),16,.34*c,DOU,50,1500);t>=a and lado_a_lado(tl,P,z,t,1+c);x,y=P(330,1640)
    if t<a:o_triste(tl,x+10,y+14,.40*z,UM,t,None,0,1,.34,(150,186,255),LADO,.9);e=ss(C['veste']-.1,a,t);X1,Y1=P(lerp(800,742,e),lerp(1470,1566,e));nova(tl,'ogum_c',X1,Y1,.545*z,t,(1.0,.97,.94),lerp(3,-5,e*e),1,.55,(255,214,130),14,1)
    else:sombras(tl,[(x,y-4,210*z,28*z,.6)]);o_palha(tl,x,y,1080*z*(1+.05*math.exp(-(t-a)/.08)),t,(1.02,.98,.94),0,.45+.35*c,(255,226,150),18*math.exp(-(t-a)/.5)+6)
    tece(tl,t,a-.20,a+.35,x,y,34,11,300,1000,700);t>=a and fios(tl,t,a,x,y,16,21,420,900,900,330,(.28,.6),.10,.8);flash(tl,t-a,.16,.55,(255,240,206)) if t>=a else None;flash(tl,t-b,.20,.45,(255,236,190)) if t>=b else None
@plano
def entrou(tl,t,q,u,i): # ele entrou: aparece na luz da porta e vem andando
    k=ss(-.1,1.25,q);z=1.20+.06*u;P=lugar(tl,'patio',z,540,1030,(1.0,.94,.88));feixes_(tl,t,*P(540,940),16,.30,DOU,40,1400);y_=lerp(1118,1400,k);hh=lerp(300,720,k);p=abs(math.sin(math.pi*q/.36));x,y=P(540,y_);sombras(tl,[(x,y+2,hh*.22*z,hh*.035*z,.55)]);o_palha(tl,x,y-9*p*z*k,hh*z,t,(1.0,.97,.93),1.6*math.sin(math.pi*q/.36),.70,(255,226,150),12);lumes(tl,'patio',P,z,t)
    flash(tl,q,.18,.5,(255,232,180))
@plano
def longe(tl,t,q,u,i): # e mesmo assim, ninguém chegou perto: a roda se afasta e ele fica sozinho no meio
    k=ss(.15,1.7,q);z=lerp(1.26,1.03,sai(min(1,u*1.1)));P=lugar(tl,'festa',z,540,lerp(1110,985,k),tuple(lerp(c0,c1,k) for c0,c1 in zip((1.,.94,.86),(.58,.60,.80))));lumes(tl,'festa',P,z,t,lerp(1,.5,k));clareia(tl,*P(540,1480),400*z,(206,222,255),.20*k)
    for j,(n,x0,x1,y_,h_) in enumerate((('oxala',420,265,1262,430),('nana',660,815,1262,420),('xango',300,92,1330,520),('oxossi',780,985,1330,520),('oxum',170,-90,1440,560),('iansa',900,1170,1440,580))):x_=lerp(x0,x1,sai(min(1,k*1.05)));X_,Y_=P(x_,y_);sombras(tl,[(X_,Y_,h_*.17*z,h_*.035*z,.45)]) if 0<X_<1080 else None;gente(tl,n,X_,Y_,h_*z,t,0,1,luz=tuple(lerp(c0,c1,k) for c0,c1 in zip((.95,.90,.86),(.46,.48,.66))),danca=1.2*(1-ss(.1,.9,q)),fase=j*math.pi)
    x,y=P(540,1612);sombras(tl,[(x,y,210*z,30*z,.62)]);o_palha(tl,x,y,960*z,t,tuple(lerp(c0,c1,k) for c0,c1 in zip((1.02,.97,.92),(.88,.92,1.04))),0,.45,(196,214,255),5);tl*=VIN**(.6*k)
def _iansa(tl,x,y,h,t,luz,f=.7,cor=(255,196,190),al=1.,ex=1,danca=.5): # Iansã inteira e nítida
    im=balanca(HP['iansa'] if h>700 else HP['iansa.5'],t/1.5,0,danca);H_,W_=im.shape[:2];ax,ay=HP['x_iansa'];v=np.clip(folha(im,x,y,h/(H_*.965),0,ex,(ax*W_,ay*H_),luz),0,255)*al;halo(tl,v,cor,f*al,50);poe(tl,v)
@plano
def iansa_(tl,t,q,u,i): # até que Iansã foi; e um silêncio, ela bem perto dele
    a=E(7,3)+.16
    if t<a:k=sai(min(1,max(0,q-.05)/1.0));z=1.12+.10*u;P=lugar(tl,'festa',z,540,1080,(.74,.62,.78),1.2);vento(tl,t,.35,1,6,8,(255,226,226));x1,y1=P(540,lerp(1290,1640,k));h1=lerp(470,1120,k);sombras(tl,[(x1,y1,h1*.20,h1*.03,.5)]);_iansa(tl,x1,y1,h1*1.06,t,(1.02,.97,.97));fagulhas(tl,t,16,9,60,1020,1700,500,.7)
    else:v=(t-a)/max(.2,C['soprou']-a);z=1.34+.05*v;P=lugar(tl,'festa',z,560,1060,(.66,.56,.74),2.2);o_palha(tl,840,1790+20*v,1330*(1+.03*v),t,(.96,.93,.97),0,.5,(214,222,255),5+5*v,1);nova(tl,'iansa_s',230,1760+20*v,.66*(1+.03*v),t,(1.0,.96,.98),-1+1.5*v,1,.65,(255,200,196),12)
@plano
def soprou(tl,t,q,u,i): # e soprou: o vento dela sai da boca e atravessa a tela
    a=W(7,5)-.06;f=ss(-.04,.22,q);g=ss(a-.05,a+.15,t);h=tranco(t,a,16) if t>=a else (0,0);P=lugar(tl,'festa',1.5,600,1020,(.78,.66,.82),2.6,h);o_palha(tl,905+h[0]+9*math.sin(t*33)*g,2270,1830,t,(1.,.96,.97),5.5*g,.6,(255,224,226),14+80*g,1)
    vento(tl,t,1.25*g,1,16,4)
    s=.94*(1+.04*u);onde=nova(tl,'iansa_s',382+h[0]*.5,660+h[1]*.5,s,t,(1.05,.99,.98),-2+2.5*g,1,.85,(255,196,190),14+30*g,-1,1,HP['boca']);sopro(tl,392+h[0]*.5,660,s*1.05,t,f);fios(tl,t,a-.06,930,2060,44,31,420,1500,500,620,(.44,1.05),.55,1.4,900);flash(tl,t-a,.16,.45,(255,236,236)) if t>=a else None
PELE=[(389,577),(271,459),(777,777),(706,907),(824,942),(871,648),(1036,537),(1213,447),(471,1354),(537,1542),(812,1507),(777,1707),(930,790),(690,660)] # onde as feridas estão no corpo de pé
def _voo(j,e,x,y,s): # a ferida que pula do corpo
    r=np.random.default_rng(70+j);a,b=r.random(2);l=(x-540)/300.;return x+(l*330+(a-.5)*300)*e*s,y-(760+420*b)*e*s+.5*1250*e*e*s
@plano
def palha(tl,t,q,u,i): # a palha subiu; as feridas pularam do corpo dele
    a=W(8,2)-.05;b=W(8,3)-.20;k=ss(b,b+.55,t);f=ss(a-.02,a+.14,t);z=lerp(1.16,1.34,k);h=tranco(t,a,14) if t>=a else (0,0);P=lugar(tl,'festa',z,540,1010,tuple(lerp(c0,c1,f) for c0,c1 in zip((.74,.64,.80),(.90,.80,.84))),1.8,h)
    hh=1160*lerp(1,1.62,k)*(1+.02*u);x,y=540+h[0],lerp(1690,2290,k)+h[1];f>0 and (clareia(tl,540,900,620,(255,236,196),.30*f),feixes_(tl,t,540,lerp(820,900,k),18,.30*f,(255,240,214),60,1500))
    if t<a:v=ss(C['palha'],a,t);sombras(tl,[(x,y,230,32,.55)]);o_palha(tl,x,y,hh*(1+.02*v),t,(1.02,.98,.96),2.5*math.sin(t*9)*v,.55+.5*v,(255,232,200),30+70*v,1)
    else:
        _,onde=o_danca(tl,x,y,hh*(1+.05*math.exp(-(t-a)/.09)),t,(1.02,1.,1.),1.6*math.sin(t*2.4),.95,(232,240,255),24);t0,t1=W(8,5)-.06,E(8,8)+.16
        for n_,j in enumerate((7,0,2,10,5,1,8,3,12,6,11,4,9,13)):
            e=t-lerp(t0,t1,n_/13);x_,y_=onde(*PELE[j]);s=.40*hh/1160
            if e<0:brasa(tl,j,x_,y_,s*(1+.06*math.sin(t*6+j)),t,1.)
            else:e<.5 and brilhos(tl,[(x_,y_,150*s,(226,240,255),.62*math.exp(-e/.14))]);X_,Y_=_voo(j,e,x_,y_,1.);brasa(tl,j,X_,Y_,s*(1+1.1*min(1,e*1.6)),t,1.1,e*260*(1 if j%2 else -1))
    t>=a-.25 and fios(tl,t,a-.25,x,y-60,58,41,430,1050,780,1500,(.36,1.0),.60,1.6);flash(tl,t-a,.20,.70,(255,246,226)) if t>=a else None
@plano
def virou(tl,t,q,u,i): # e viraram pipoca
    a=W(8,11)-.06;f=ss(a-.02,a+.25,t);z=1.07+.04*u;h=tranco(t,a,12) if t>=a else (0,0);P=lugar(tl,'lamp',z,540,1000,tuple(lerp(c0,c1,f) for c0,c1 in zip((.80,.72,.82),(1.10,1.02,.94))),0,h);lumes(tl,'lamp',P,z,t,1);clareia(tl,540,900,640,(255,236,190),.24+.24*f);feixes_(tl,t,540,900,18,.24+.22*f,DOU,60,1500)
    f>0 and chuva(tl,t,a,46,61,(700,1300),(.10,.34),f)
    for n,x_,y_,h_ in(('oxala',250,1262,440),('oxum',815,1262,430),('xango',92,1400,600),('iemanja_a',968,1400,580)):gente(tl,n,*P(x_,y_),h_*z,t,0,1,luz=(.92,.86,.82),danca=.9*f,fase=x_)
    x,y=P(540,1640);sombras(tl,[(x,y,220,32,.5)]);o_danca(tl,x,y,1010*z,t,(1.04,1.02,1.),1.8*math.sin(t*2.6),1.0,(255,240,206),22)
    for j in range(NB):
        w=math.pi*(1.10+.80*((j*5)%NB)/(NB-1));R_=(360+150*((j*7)%5)/4);X_,Y_=540+R_*1.05*math.cos(w),980+R_*1.45*math.sin(w)+22*math.sin(t*5+j);e=t-a-.028*((j*3)%NB)
        if e<0:brasa(tl,j,X_,Y_,.94+.06*math.sin(t*9+j),t,1.1,40*math.sin(t*2+j))
        else:estala(tl,X_,Y_+.5*900*max(0,e-.25)**2,e,j,.66,e*150*(1 if j%2 else -1))
    t>=a and (estouro(tl,t,a+.05,540,1700,26,62,520,2300,2500,(.30,.72),.35,760,1.,.22),chuva(tl,t,a,26,63,(900,1500),(.34,.80),1));flash(tl,t-a,.20,.85,(255,250,232)) if t>=a else None
_z=np.load(DS+'ruiva-feliz.npz');RF=[_z[k] for k in('f0','f1','f2')]
def encantada(tl,b,z,x,y,t,giro=0,luz=(1,1,1),h=.6,cor=(255,236,190)): # a mesma moça, emocionada; as lágrimas brilham
    g=giro+.6*math.sin(t*1.9);v=folha(RF[2 if b==0 and any(0<=t-p<.13 for p in PISCA) else int(b>0)],x,y,z,g,1,ROS,luz,1+.004*math.sin(t*2.3));halo(tl,v,cor,h,46);poe(tl,v);r=math.radians(g);c_,s_=math.cos(r)*z,math.sin(r)*z
    brilhos(tl,[(x+c_*(px-ROS[0])-s_*(py-ROS[1]),y+s_*(px-ROS[0])+c_*(py-ROS[1]),rr,(255,255,255),max(0,math.sin(t*fq+fa))**2*.55) for px,py,rr,fq,fa in((477,808,9,3.1,.3),(670,796,8,2.7,2.0),(512,757,5,2.2,1.),(640,757,5,2.4,2.6))])
@plano
def debaixo(tl,t,q,u,i): # e debaixo da palha?
    ter(tl,1.15,780,1230,(.90,.82,.78),2,t);clareia(tl,540,800,640,(255,222,150),.26);chuva(tl,t,C['debaixo']-3,16,71,(300,560),(.14,.30),.95);encantada(tl,BM[i],1.06+.06*u,540,668,t,.9-1.4*u,(1.02,.99,.96),.7);chuva(tl,t,C['debaixo']-3,9,72,(520,900),(.34,.60),1,(1,1,1),(540,660,330,.8))
@plano
def luz_(tl,t,q,u,i): # só luz; era o mais bonito da festa
    a=W(10,2)-.14
    if t<a:
        v=q/max(.1,a-C['luz']);lugar(tl,'festa',1.7,540,1000,(.62,.52,.52),6);feixes_(tl,t,540,980,20,.62,(255,238,196),40,1700);clareia(tl,540,1000,760,(255,238,200),.42);_,onde=o_danca(tl,500,lerp(2620,2560,v),2140*(1+.05*v),t,(1.10,1.08,1.05),1.0*math.sin(t*2),1.05,(255,244,214),20,1,1,1,80);X_,Y_=onde(777,800);p=.85+.15*math.sin(t*5);clareia(tl,X_,Y_,250,(255,250,236),.30*p);brilhos(tl,[(X_+(j%5-2)*120,Y_+(j%3-1)*150,26,(255,255,250),.5+.4*math.sin(t*6+j*2)) for j in range(9)]);sobe(tl,t,12,81,540,1000,1500,300,.16,(.12,.26),.9);flash(tl,q,.22,.9,(255,252,240))
    else:
        e=t-a;k=sai(min(1,e/.75));z=lerp(1.45,1.10,k)+.03*u;P=lugar(tl,'lamp',z,540,lerp(1130,1020,k),(1.10,1.02,.93));lumes(tl,'lamp',P,z,t);feixes_(tl,t,*P(540,980),20,.42,DOU,60,1600);clareia(tl,*P(540,1100),520*z,(255,232,176),.34);f=lambda:o_danca(tl,*P(540,1600),980*z,t,(1.07,1.05,1.02),1.6*math.sin(t*2.6),1.25,(255,244,210),18,1,1,1,74);chuva(tl,t,C['luz']-4,24,82,(260,520),(.10,.26),.9);roda(tl,P,z,t,cy=1330,ry=95,rx=430,h=520,v=.36,danca=1.2,fundo=.80,fase=5.24);f();chuva(tl,t,C['luz']-4,12,83,(500,820),(.30,.50),1,(1,1,1),(540,800,300,.6))
@plano
def dele(tl,t,q,u,i): # por isso a pipoca é dele
    k=sai(min(1,q/.40));d_=ss(W(11,5)-.06,W(11,5)+.18,t);z=lerp(.80,ZC,k)*(1+.05*u);oferta(tl,'omolu-5-1',z,TOPO,t,(1.05,1.0,.93),540,(255,232,176),.60+.55*d_,0,lambda f_:(feixes_(f_,t,540,620,16,.36,DOU),sobe(f_,t,14,12,540,1000,1400,220,.20,(.18,.38),.95)));y=lerp(YE+560,YE,k);esteira(tl,y,(1.03,.97,.88));prato(tl,'pipoca',540,y+94,560*(1+.03*u+.06*math.exp(-max(0,t-W(11,5)+.06)/.12)*(t>=W(11,5)-.06)),0,(1.02,1.,.96));clareia(tl,540,y-60,360,(255,232,170),.26+.14*d_);t>=W(11,5)-.06 and estouro(tl,t,W(11,5)-.06,540,y-170,10,16,300,1250,2600,(.24,.44),.14,360);sobe(tl,t,8,15,540,520,y-40,760,.30,(.20,.34),1);flash(tl,q,.16,.55,(255,240,206))
@plano
def sarou(tl,t,q,u,i): # é a ferida que sarou: a brasa vira pipoca
    a=W(11,10)-.05;e=t-a;f=ss(a-.02,a+.20,t);A=np.array((30,26,66),'float32')*(1-f)+np.array((232,166,70),'float32')*f;tl[:]=A*(1.05-.45*np.hypot(_gx/540-1,_gy/900-1)[...,None]);f>0 and feixes_(tl,t,540,860,18,.50*f,(255,238,190),60,1600)
    if e<0:p=math.exp(-((q%.52))/.13)+.6*math.exp(-(((q+.36)%.52))/.13);treme=ss(a-.45,a,t);x,y=540+9*treme*math.sin(t*83),860+9*treme*math.sin(t*71);clareia(tl,x,y,470,(255,120,40),.66+.22*p);clareia(tl,x,y,230,(255,196,90),.40+.20*p);cola(tl,BRG,x,y,(.92+.05*p+.10*treme)*pula(q+.05,.10,.10),6*math.sin(t*1.3));fagulhas(tl,t,30,91,250,830,1100,300,1)
    else:clareia(tl,540,860,560,(255,244,210),.55);aneis(tl,e,540,860,(255,248,220),240,1500,.45);estouro(tl,t,a,540,980,18,92,900,1900,2200,(.24,.52),.06,300,1.,.25);cola(tl,GRAO,540,860,1.42*pula(e+.03,.11,.24)*(1+.03*u),-8+14*e);[estrela(tl,540+(330+230*min(1,e/.4))*math.cos(w),860+(330+230*min(1,e/.4))*math.sin(w),66*max(0,1-e/.7),30*w) for w in(.3+j*math.pi/5 for j in range(10))];flash(tl,e,.22,.95,(255,252,238))
@plano
def segue(tl,t,q,u,i): # segue o Meu Congá, que aqui ninguém dança sozinho: a roda inteira, com ele no meio
    z=1.08+.04*u;P=lugar(tl,'festa',z,540,1030,(1.10,1.01,.92));lumes(tl,'festa',P,z,t,1.1);clareia(tl,*P(540,1250),540,(255,226,160),.24);f=lambda:o_danca(tl,*P(540,1640),890*z,t,(1.05,1.03,1.),2.4*math.sin(math.pi*t/BT),.95,(255,240,206),16);chuva(tl,t,C['segue']-4,22,101,(300,560),(.10,.26),.95);roda(tl,P,z,t,cy=1375,ry=120,rx=425,h=540,v=.80,danca=1.9,fundo=.78,fase=4.31);f();k=pula(q-.04,.12,.16) if q>.04 else 0;k>0 and cartao(tl,t,APERTA,540,452,.94*k,tranco(t,APERTA,7));dedo(tl,t,APERTA,790+620*ss(.50,.95,t-APERTA),572);chuva(tl,t,C['segue']-4,9,102,(620,950),(.32,.52),1,(1,1,1),(540,452,420,1.6))
@plano
def voce(tl,t,q,u,i): # e você?
    ter(tl,1.15,756,1230,(.66,.60,.66),2,t);clareia(tl,540,800,620,(255,214,140),.26);chuva(tl,t,C['voce']-4,12,111,(220,420),(.14,.28),.95);ogo(tl,'terno',BO[i],1.22+.08*u,(585,520),(540,880),t,i,0,2.2*math.sin(t*2.0),luz=(1.,.97,.94))
Q1=placa('QUAL FERIDA SUA',138,AM);Q2=placa('JÁ VIROU PIPOCA?',132,NT,CR);_rn=np.random.default_rng(31);CEU=[]
while len(CEU)<34: # as pipocas que viram estrela: longe da lua e do meio
    _x,_y,_s,_f=_rn.random(4);_x,_y=20+1040*_x,560+860*_y
    if math.hypot(_x-540,_y-960)>300 and all(math.hypot(_x-a_,_y-b_)>112 for a_,b_,*_ in CEU):CEU.append((_x,_y,_s,_f))
@plano
def fim(tl,t,q,u,i): # qual ferida sua já virou pipoca?
    a=W(13,6)-.05;e=t-a;v=ss(D-.34,D-.02,t);g=1.5*math.sin(t*.5);P=lugar(tl,'festa',1.62,540,596+10*math.sin(t*.4)-40*u,(.56,.58,.86),1.1);lumes(tl,'festa',P,1.62,t,.5);L=[];G_=[]
    for j,(x,y,s_,f) in enumerate(CEU):
        w=t-a-.10-1.1*f
        if w>0:c=.72+.28*math.sin(t*3.1+j*1.9);L.append((x,y,42+30*s_,(255,240,200),.36*min(1,w/.3)*c));G_.append((GR5[j%8],x,y,2*(.13+.16*s_)*pula(w,.08,.16),j*50+t*12,min(1,w/.2)))
    brilhos(tl,L);[cola(tl,*g_) for g_ in G_];y=900-26*ss(0,2.5,e)+12*math.sin(t*1.7);f=ss(a-.02,a+.2,t);o_palha(tl,540,1850,700*(1+.012*u),t,tuple(lerp(c0,c1,f) for c0,c1 in zip((.66,.60,.66),(1.0,.97,.94))),0,.35+.45*f,tuple(lerp(c0,c1,f) for c0,c1 in zip((255,170,110),(255,236,190))),7)
    if e<0:clareia(tl,540,y,360,(255,120,40),.50+.10*math.sin(t*6));clareia(tl,540,y,170,(255,196,90),.34);cola(tl,BRG,540,y,.56*(1+.03*math.sin(t*6))*pula(q+.04,.12,.14),8*math.sin(t*1.2))
    else:clareia(tl,540,y,330,(255,238,196),.34+.8*math.exp(-e/.16));aneis(tl,e,540,y,(255,246,212),150,1200,.45);cola(tl,GRAO,540,y,1.05*pula(e+.03,.11,.24),8*math.sin(t*1.1)+t*5);[estrela(tl,540+lerp(190,400,min(1,e/.5))*math.cos(w),y+lerp(190,380,min(1,e/.5))*math.sin(w),58*max(0,1-e/.6),30*w) for w in(.3+j*math.pi/4 for j in range(8))];flash(tl,e,.18,.45,(255,246,220))
    solta(tl,Q1,t,C['fim']+.06,540,284,1.0,-2,.45,4);t>W(13,5)-.06 and solta(tl,Q2,t,W(13,5)-.06,540,458,1.0,1.2,.45,4)
    if v>0:c=np.zeros_like(tl);cena0(c,t-D,0);y=int(ALT*(1-v));y<ALT and tl.__setitem__(slice(y,None),c[:ALT-y])
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j,(a,_) in enumerate(PL) if a<=t+1e-6) if t<D else len(PL)-1;a,f=PL[k];b=CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z:carimba(tl,im,t,x,540,y,0,.16 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(n,round(c,2)) for n,c in zip(TN.NOMES,CORT)])
