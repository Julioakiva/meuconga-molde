# ---------- as 20 cenas de "Levei pipoca pro Orixá errado!" ----------
import gente_m as GM
from pecas_dificil import grito
SC='/tmp/claude-0/s/549310663634/scratchpad/';X['mao']=GM.MAO
AM,CR,VM,VD,AZ,RX=(255,214,66),(255,250,240),(206,46,42),(34,120,70),(36,92,168),(116,52,156);DOU=(255,226,150)
_vl=open(SC+'vpv/cenas_v.py',encoding='utf8').read().split('\n');_V=np.load(SC+'vpv/vpv.npz');PV={'ter':_V['ter']}
TER=PV['ter'].astype('float32');TERB=[cv2.GaussianBlur(cv2.resize(PV['ter'],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),(0,0),_s).astype('float32') for _s in(1.6,5.)]
for _n in('ter','feixes_','cinza','vento_'):exec(_pega(_vl,_n))
PL=[]
def plano(f):assert f.__name__.rstrip('_')==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
def folha(im,x,y,s,giro=0,ex=1,ancora=None,luz=None,ey=1): # a figura sozinha numa tela vazia
    h,w=im.shape[:2];ax,ay=ancora or(w/2,h/2);g=math.radians(giro);c,n=math.cos(g)*s,math.sin(g)*s;q=cv2.warpAffine(im,np.float32([[c*ex,-n*ey,x-c*ex*ax+n*ey*ay],[n*ex,c*ey,y-n*ex*ax-c*ey*ay]]),(LARG,ALT),flags=cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR).astype('float32')
    if luz is not None:q[...,:3]*=np.array(luz,'float32')
    return np.clip(q,0,255)
# ---------- os Orixás, com o corpo de luz e o cenário do aplicativo ----------
ENC=json.load(open(DS+'encaixe.json'));QUAL={'xango-4-1':'xango','xango-5-1':'xango','omolu-4-1':'obaluae','omolu-5-1':'obaluae','omolu-7-2':'obaluae','oxala-4-1':'oxala','iansa-1':'iansa','iansa-5-1':'iansa','ogum-5-1':'ogum'}
FIG={n:np.load(SC+f'virada-story/fig-{n}.npy') for n in set(QUAL.values())};CIMA=1280
EMB=760;LUA={'omolu-7-2':(1615,305,250)}
def _canvas(n): # o cenário com mais céu por cima e mais chão por baixo; a figura (e a lua) saem antes de espelhar, para não aparecerem duas vezes
    C_=np.load(DS+n+'.npy');v,esp,k,x0,y0=ENC[n];F=FIG[QUAL[n]];F=F[:,::-1] if esp else F;m=cv2.warpAffine(F[...,3].copy(),np.float32([[k,0,x0],[0,k,y0]]),(1824,1920));e=8;P=cv2.resize(C_,(228,240),interpolation=cv2.INTER_AREA);M=cv2.dilate((cv2.resize(m,(228,240),interpolation=cv2.INTER_AREA)>6).astype('uint8'),np.ones((9,9),'uint8'))
    if n in LUA:x,y,r_=LUA[n];cv2.circle(M,(x//e,y//e),r_//e,1,-1)
    I=cv2.inpaint(P,M*255,6,cv2.INPAINT_TELEA);I=cv2.resize(cv2.GaussianBlur(I,(0,0),1.5),(1824,1920),interpolation=cv2.INTER_CUBIC).astype('float32');w=cv2.GaussianBlur(cv2.resize(M*255,(1824,1920),interpolation=cv2.INTER_LINEAR),(0,0),12).astype('float32')[...,None]/255;S_=np.clip(C_*(1-w)+I*w,0,255).astype('uint8')
    C2=np.vstack([S_[1:641][::-1]]);C1=S_[0:640];cima=np.vstack([C1,C2]);baixo=S_[1919-EMB:1919][::-1] # só céu limpo, dobrado duas vezes
    if n in('omolu-7-2',):SEM[n]=np.vstack([cima,S_,baixo])
    return np.vstack([cima,C_,baixo])
SEM={}
CE={n:_canvas(n) for n in QUAL}
def cam(n,z,topo,x=540):v,e,k,x0,y0=ENC[n];h,w=FIG[QUAL[n]].shape[:2];return x0+w*k/2-(x-540)/z,y0+24*k-(topo-960)/z # a câmera que deixa o alto da coroa em y=topo e a figura no x pedido
def fundo_app(tl,n,z,cx,cy,luz=(1,1,1),b=0,sem=False):
    tl[:]=cv2.warpAffine(SEM[n] if sem else CE[n],np.float32([[z,0,540-z*cx],[0,z,960-z*(cy+CIMA)]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);tl*=np.array(luz,'float32')
    if b:tl[:]=cv2.resize(cv2.GaussianBlur(cv2.resize(tl,(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),b),(LARG,ALT),interpolation=cv2.INTER_LINEAR)
def orixa(n,z,cx,cy,luz=(1,1,1)): # a figura nítida no lugar certo do cenário
    v,esp,k,x0,y0=ENC[n];F=FIG[QUAL[n]];F=np.ascontiguousarray(F[:,::-1]) if esp else F;s=z*k;q=cv2.warpAffine(F,np.float32([[s,0,540+z*(x0-cx)],[0,s,960+z*(y0-cy)]]),(LARG,ALT),flags=cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR).astype('float32');q[...,:3]*=np.array(luz,'float32');return np.clip(q,0,255)
# ---------- a esteira de palha e os pratos ----------
def _esteira():
    W_,H_=1500,760;r=np.random.default_rng(11);Y,X_=np.mgrid[0:H_,0:W_].astype('float32');f=np.repeat(r.random(H_//7+2),7)[:H_][:,None];c=np.array((196,148,84),'float32')*(.74+.34*f)[...,None]*np.ones((H_,W_,1),'float32');c*=(1-.38*np.clip(1-np.abs((Y%7)-3)/3.,0,1)**0*(np.abs((Y%7)-0)<1.2))[...,None];g=cv2.GaussianBlur(r.normal(0,1,(H_,W_)).astype('float32'),(0,0),sigmaX=26,sigmaY=1.2);c*=(1+.10*g/g.std())[...,None]
    for x in range(60,W_,120):d=np.abs(X_-x-3*np.sin(Y/9.));k=np.clip(1-d/4.5,0,1)[...,None];c=c*(1-k*.75)+np.array((92,54,26),'float32')*k*.75
    b=26;m=(Y<b)|(X_<b)|(X_>W_-b);c[m]=np.array((150,58,40),'float32')*(.85+.2*f[np.where(m)[0],0])[:,None];c[(np.abs(Y-b)<3)&(X_>b)&(X_<W_-b)]=(60,30,20);return np.dstack([np.clip(c,0,255),np.full((H_,W_),255.,'float32')])
_et=_esteira();_M=cv2.getPerspectiveTransform(np.float32([(0,0),(1500,0),(1500,760),(0,760)]),np.float32([(36,40),(1044,40),(1500,800),(-420,800)]));EST=cv2.warpPerspective(_et,_M,(LARG,800),flags=cv2.INTER_AREA);EST=np.clip(EST,0,255);_sb=cv2.GaussianBlur(EST[...,3],(0,0),9)[...,None]/255
def esteira(tl,y0,luz=(1,1,1),al=1.): # y0 = beirada de lá
    y=int(round(y0))-40;a,b=max(0,y),min(ALT,y+800)
    if b<=a or al<=0:return
    q=tl[a:b];s=EST[a-y:b-y];q*=1-.45*al*_sb[a-y:b-y];q*=1-s[...,3:]/255*al;q+=s[...,:3]*np.array(luz,'float32')*al
_q={};[_q.update({k:np.load(f)[k] for k in np.load(f).files}) for f in sorted(__import__('glob').glob(DS+'cod-*.npz'))]
if os.path.exists(DS+'pratos.npz'):_z=np.load(DS+'pratos.npz');_q.update({k:_z[k] for k in _z.files}) # os desenhos dele entram no lugar dos de código
def _apara(a):y,x=np.where(a[...,3]>24);return a[y.min():y.max()+1,x.min():x.max()+1].astype('float32')
PT={k:_apara(_q[k]) for k in('pipoca','quiabo','canjica','acaraje','feijoada')};GR=[_q[f'g{k}'].astype('float32') for k in range(8)];GRAO=_q['grande'].astype('float32')
def prato(tl,n,x,yb,w,giro=0,luz=(1,1,1),sombra=1.,ey=1.,al=1.): # yb = onde o prato encosta na esteira; w = largura na tela
    im=PT[n];s=w/im.shape[1];h=im.shape[0]*s
    if sombra>0:pes(tl,x,yb-.03*w,w*.46,w*.10,.62*sombra)
    if tuple(luz)!=(1,1,1):im=np.clip(im*np.append(np.array(luz,'float32'),1),0,255)
    cola(tl,im,x,yb,s,giro,al,ey=ey,ancora=(im.shape[1]/2,im.shape[0]));return h
ESC={n:(lambda im:np.dstack([im[...,3:]/255*np.array((26,18,38),'float32'),im[...,3:]]))(PT[n]) for n in PT} # só a sombra do prato
def vulto_prato(tl,n,x,yb,w,giro=0):
    im=ESC[n];s=w/im.shape[1];k=np.zeros((ALT,LARG,4),'float32');q=folha(im,x,yb,s,giro,1,(im.shape[1]/2,im.shape[0]));halo(tl,q,(255,240,200),1.2,40);poe(tl,q)
def vapor(tl,t,x,y,f,seed=0): # o calor da comida: fumacinha macia subindo
    if f<=.01:return
    k=np.zeros_like(xx8)
    for j in range(12):u=(t*.34+j/12+seed*.17)%1;px=x+(j%3-1)*130*(1-.35*u)+46*math.sin(t*1.2+j*2.1+u*4);py=y-430*u;r=46+74*u;k+=.30*math.sin(math.pi*u)**1.3*np.exp(-(((xx8-px)/r)**2+((yy8-py)/(r*1.5))**2))
    k=cv2.resize(np.clip(k*f,0,.5).astype('float32'),(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None];tl+=(np.array((255,252,244),'float32')-np.clip(tl,0,255))*k
def _folhinha(c1,c2,seed): # folha seca levada pelo vento
    F=Folha(150,80,seed);u=np.linspace(0,1,24);w=26*np.sin(np.pi*u)**.8*(1-.25*u);P=np.r_[np.c_[14+122*u,40-w],np.c_[14+122*u,40+w][::-1]];F.forma(P,c1,4);F.pena(np.c_[14+122*u,40+4*np.sin(u*3)],2.4,False,c2);return F.pronta().astype('float32')
FO=[_folhinha(a_,b_,k_) for k_,(a_,b_) in enumerate((((206,132,44),(110,58,20)),((168,92,36),(84,42,16)),((140,150,52),(70,80,24))))]
# ---------- a pipoca solta ----------
def brilhos(tl,L): # muitas luzinhas de uma vez só: soma tudo pequeno e aumenta uma vez
    if not L:return
    B=np.zeros(xx8.shape+(3,),'float32')
    for x,y,r,cor,f in L:
        i0,i1,j0,j1=max(0,int((y-3*r)/8)),min(B.shape[0],int((y+3*r)/8)+2),max(0,int((x-3*r)/8)),min(B.shape[1],int((x+3*r)/8)+2)
        if i0<i1 and j0<j1:B[i0:i1,j0:j1]+=(f*np.exp(-(((xx8[i0:i1,j0:j1]-x)**2+(yy8[i0:i1,j0:j1]-y)**2)/(r*r))))[...,None]*np.array(cor,'float32')
    tl+=cv2.resize(B,(LARG,ALT),interpolation=cv2.INTER_LINEAR)
def estouro(tl,t,a,cx,cy,n,seed,vx=430,vy=1700,g=2500,esc=(.34,.80),atraso=.30,larg=0,luz=1.,vaga=0.): # salta do chão e cai, como no aplicativo; vaga = faixa do meio que fica livre (o rosto)
    r=np.random.default_rng(seed)
    for k in range(n):
        d0,p,v,s,h,w=r.random(6);e=t-a-d0*atraso;p=.5+(1 if p>=.5 else -1)*(vaga+abs(p-.5)*(1-2*vaga)) if vaga else p
        if e<=0:continue
        x=cx+(p-.5)*larg+(p-.5)*2*vx*e;y=cy-vy*(.50+.50*v)*e+.5*g*e*e
        if y<cy+60:cola(tl,GR[k%8] if luz==1 else GR[k%8]*np.array((luz,luz,luz,1),'float32'),x,y,lerp(*esc,s)*min(1,e/.05+.3),h*360+e*(420 if k%2 else -380),min(1,(cy+60-y)/60))
def sobe(tl,t,n,seed,cx,larg,y0,y1,v=.20,esc=(.16,.40),al=1.,brilha=True): # pipoca que sobe devagar e vira luz
    r=np.random.default_rng(seed);L=[];G_=[]
    for k in range(n):
        p,f,s,h,w=r.random(5);u=(f+t*v*(.7+.6*w))%1;x=cx+(p-.5)*larg*(.35+.65*u)+26*math.sin(t*1.4+h*9);y=lerp(y0,y1,u);a=al*min(1,u*6,(1-u)*4)
        if a>.03:brilha and k%2==0 and L.append((x,y,60,(255,232,170),.30*a));G_.append((GR[k%8],x,y,lerp(*esc,s),h*360+t*(50 if k%2 else -44),a))
    brilhos(tl,L);[cola(tl,*g_) for g_ in G_]
# ---------- a moça ----------
_r=np.load(DS+('ruiva-dele.npz' if os.path.exists(DS+'ruiva-dele.npz') else 'ruiva.npz'));RU=[_r['f0'],_r['f1'],_r['f2']];PISCA=(E(4,5)+.10,E(13,5)+.10);ROS=tuple(float(v) for v in _r['rosto']);TIG=tuple(float(v) for v in _r['tigela'])
def ruiva(tl,b,z,x,y,t,giro=0,luz=(1,1,1),h=.55,cor=(255,250,226),olhos=True): # (x,y) = meio do rosto; olhos=False fecha
    v=folha(RU[2 if not olhos or (b==0 and any(0<=t-p<.13 for p in PISCA)) else int(b>0)],x,y,z,giro+.5*math.sin(t*2.0),1,ROS,luz,1+.004*math.sin(t*2.3));h>0 and halo(tl,v,cor,h,42);poe(tl,v)
# ---------- o tempo de responder: o anel que vai se esvaziando ----------
INT=grito('?',330).astype('float32');_by,_bx=np.where(INT[...,3]>60);INT=INT[_by.min():_by.max()+1,_bx.min():_bx.max()+1]
def anel(tl,x,y,r,f,k=1.,esc=1.): # f = quanto falta (1 a 0)
    if k<=.02:return
    r=int(r*k);c=(int(x),int(y));cv2.circle(tl,c,r+15,(20,12,16),-1,cv2.LINE_AA) if False else None;B=tl.copy();cv2.ellipse(B,c,(r,r),0,0,360,(20,12,16),int(46*esc),cv2.LINE_AA);cv2.ellipse(B,c,(r,r),0,0,360,(92,78,84),int(24*esc),cv2.LINE_AA)
    if f>0:cv2.ellipse(B,c,(r,r),-90,0,360*f,(255,214,66) if f>.34 else (255,112,60),int(26*esc),cv2.LINE_AA)
    tl[:]=B
# ================= cenas =================
P1=placa('LEVEI PIPOCA PRO',108,AM);P2=placa('ORIXÁ ERRADO!',156,VM,CR)
def cena0(tl,t,i,q=9.,z=1.0):
    a=W(0,4)-.05;k=pulso(t,a,a+.10,a+.32,a+.62) if 0<=t<C['quem'] else 0;h=tranco(t,a,9) if t>=a else (0,0);chao(tl,'azul',t,2*math.sin(t*.5),1.06,540,900,.96);clareia(tl,540,860,640,(226,242,255),.24);ruiva(tl,BM[min(i,N)],z,540+h[0],802+h[1],t,.7*math.sin(t*1.7))
    cola(tl,P1,540,228,.93,-2+.6*math.sin(t*2.1));cola(tl,P2,540,404,.92*(1+.08*k),1.5+.6*math.sin(t*1.9+1)+2.5*k*math.sin(t*46));t>=a and estouro(tl,t,a+.02,540,1330,12,4,260,1500,3000,(.40,.74),.14,700,1.,.30)
@plano
def abre(tl,t,q,u,i): # levei pipoca pro Orixá errado!
    cena0(tl,t,i,z=1.0+.04*u)
@plano
def quem(tl,t,q,u,i): # pra quem você levou?
    ter(tl,1.15,756,1230,(.66,.60,.66),2,t);clareia(tl,540,800,620,(255,214,140),.24);ogo(tl,'desafia',BO[i],1.20+.07*u,(585,520),(540,900),t,i,0,2.4*math.sin(t*2.2),luz=(1.,.97,.94))
ZC=.655;TOPO=222;YE,YB=1352,1446 # câmera aberta: coroa em 222, pés na beirada da esteira; o prato encosta em 1446
def oferta(tl,n,z,topo,t,luz=(1,1,1),x=540,halo_=(214,232,255),fh=.5,b=0,meio=None): # cenário + Orixá; meio = o que fica entre os dois
    cx,cy=cam(n,z,topo,x);fundo_app(tl,n,z,cx,cy,luz,b);meio and meio(tl);v=orixa(n,z,cx,cy,luz);fh>0 and halo(tl,v,halo_,fh*(1+.12*math.sin(t*3)),50);poe(tl,v);return cx,cy
TEMP,OUR_,CINZ,NOI_=(.66,.66,.80),(1.06,.98,.84),(.66,.68,.74),(.50,.56,.80)
def raio_ceu(tl,t,a,x,seed,y1=900): # um raio que cai no céu
    e=t-a
    if not 0<=e<.34:return
    r=np.random.default_rng(seed);f=(1 if e<.05 else .25 if e<.09 else 1)*(1-e/.34);P=[(x,-20)]
    while P[-1][1]<y1:P.append((P[-1][0]+(r.random()-.5)*190,P[-1][1]+60+70*r.random()))
    Q=[P[0]] # cada trecho reto ganha quebras pequenas: raio de verdade é todo serrilhado
    for p_,q_ in zip(P,P[1:]):
        for w in(.33,.66,1.):Q.append((lerp(p_[0],q_[0],w)+(r.random()-.5)*34*(w<1),lerp(p_[1],q_[1],w)+(r.random()-.5)*20*(w<1)))
    m=np.zeros((ALT,LARG),'uint8');n_=len(Q)
    for j in range(n_-1):cv2.line(m,tuple(np.round(np.array(Q[j])*16).astype(int).tolist()),tuple(np.round(np.array(Q[j+1])*16).astype(int).tolist()),255,max(2,int(8-6*j/n_)),cv2.LINE_AA,4)
    for j in range(4,n_-2,5):
        g_=[Q[j]];s_=1 if r.random()<.5 else -1
        for _ in range(5):g_.append((g_[-1][0]+s_*(18+44*r.random()),g_[-1][1]+26+34*r.random()))
        cv2.polylines(m,[np.round(np.array(g_)*16).astype('int32')],False,190,2,cv2.LINE_AA,4)
    g=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),7),(LARG,ALT)).astype('float32')[...,None]/255;tl+=g*4.6*f*np.array((150,150,255),'float32');k=m.astype('float32')[...,None]/255*min(1,f*2.2);tl*=1-k;tl+=k*np.array((246,244,255),'float32')
@plano
def xango(tl,t,q,u,i): # pra Xangô: tempestade; a pipoca está na frente dele
    z=lerp(.90,ZC,sai(min(1,q/.42)));h=tranco(t,C['xango']+.05,16);oferta(tl,'xango-4-1',z,TOPO+h[1],t,tuple(v*(1+.5*math.exp(-q/.16)) for v in TEMP),540+h[0],(190,206,255),.75,0,lambda f_:(raio_ceu(f_,t,C['xango']+.02,190,3),raio_ceu(f_,t,W(2,1)+.02,900,8)));k=sai(min(1,max(0,q-.06)/.34));esteira(tl,YE+620*(1-k),(.62,.62,.74));prato(tl,'pipoca',540,YB+620*(1-k),480,2.2*math.sin(t*24)*math.exp(-max(0,q-.40)/.30),(.80,.80,.90));flash(tl,q,.20,.85,(226,232,255))
@plano
def quiabo(tl,t,q,u,i): # pra Xangô é quiabo: o prato certo chega, e o céu abre; é o amalá
    a=W(3,3)-.10;b=W(3,6)-.08;k=ss(a-.02,a+.55,t);z=ZC*(1+.035*u);oferta(tl,'xango-4-1',z,TOPO,t,TEMP,540,(190,206,255),.60)
    if k>0:A=np.zeros_like(tl);oferta(A,'xango-5-1',z,TOPO,t,(1.02,.97,.90),540,(255,236,190),.55,0,lambda f_:feixes_(f_,t,540,620,16,.34+.16*ss(b,b+.3,t),DOU));tl*=1-k;tl+=A*k
    L=tuple(lerp(p,r_,k) for p,r_ in zip((.62,.62,.74),(1.02,.96,.88)));esteira(tl,YE,L);s=sai(min(1,max(0,q-.10)/.40));s<1 and prato(tl,'pipoca',540-1100*s,YB,480,-14*s,(.80,.80,.90));e=t-a
    if e>-.16:
        c=sai(min(1,(e+.16)/.20));am=1+.07*ss(b-.10,b+.14,t);prato(tl,'quiabo',540,YB-360*(1-c)**2,lerp(700,540,ss(.0,.34,e))*am,0,(1.02,1.,.96),c,1-.10*math.exp(-max(0,e-.02)/.07)*(e>.02));e>.03 and aneis(tl,e-.03,540,YB-40,(255,240,196),240,900,.40);vapor(tl,t,540,YB-250,ss(.1,.6,e))
    if t>b:clareia(tl,540,YB-170,420,(255,222,150),.30*math.exp(-(t-b)/.5)+.10);[estrela(tl,540+430*math.cos(j*1.3+.4),YB-210+150*math.sin(j*2.1),44*max(0,1-abs(t-b-.10-.07*j)/.16),15*j) for j in range(6)]
@plano
def dequem(tl,t,q,u,i): # e a pipoca é de quem?
    chao(tl,'mel',t,-3+2*u,1.05,540,1100,.98);clareia(tl,540,1000,640,(255,250,220),.24);ruiva(tl,BM[i],1.06+.05*u,540,648,t,-1.2+1.6*u)
def silhueta(v,luz=(16,18,30)):q=v.copy();q[...,:3]=np.array(luz,'float32')*q[...,3:]/255;return q
@plano
def calou(tl,t,q,u,i): # silêncio: um vulto coberto de palha, a tigela e o tempo para responder
    z=ZC*(1+.03*u);cx,cy=cam('omolu-4-1',z,TOPO);fundo_app(tl,'omolu-4-1',z,cx,cy,(.40,.43,.54),3);v=silhueta(orixa('omolu-4-1',z,cx,cy));halo(tl,v,(190,206,236),.85+.15*math.sin(t*7),44);poe(tl,v);esteira(tl,YE,(.56,.58,.66));clareia(tl,540,YB-180,380,(255,226,160),.26);prato(tl,'pipoca',540,YB,500,0,(1.,.98,.94))
    d=C['obaluae']-C['calou'];k=pula(q+.02,.10,.14);anel(tl,540,760,150,max(0,1-max(0,q-.10)/(d-.14)),k);cola(tl,INT,540,760,.62*k*(1+.06*math.exp(-((q*2)%1)/.12)),4*math.sin(t*3));tl*=VIN**.5
@plano
def obaluae(tl,t,q,u,i): # de Obaluaê: a pipoca estoura do chão; "o senhor da cura": a aldeia cinza fica dourada
    a=W(5,1)-.06;b=W(5,3)-.12;h=tranco(t,a,13) if t>=a else (0,0);z=ZC*(1.03+.05*u);p=ss(a-.02,a+.10,t);cx,cy=cam('omolu-4-1',z,TOPO+h[1],540+h[0]);fundo_app(tl,'omolu-4-1',z,cx,cy,tuple(lerp(c0,c1,p) for c0,c1 in zip((.40,.43,.54),(.86,.88,.92))));v=orixa('omolu-4-1',z,cx,cy);w=ss(b,b+.85,t)
    if w>0:
        A=np.zeros_like(tl);fundo_app(A,'omolu-5-1',z,cx,cy,(1.05,1.0,.94));R_=2300*w**1.15;d=np.hypot(_gx-540,(_gy-1000)*.9);m=np.clip((R_-d)/190,0,1)[...,None];tl*=1-m;tl+=A*m;e=np.exp(-((d-R_+60)/90)**2)[...,None]*(1-w)**.5;tl+=e*np.array((255,214,120),'float32')*.9;feixes_(tl,t,540,620,16,.40*w,DOU)
    halo(tl,v,tuple(lerp(c0,c1,w) for c0,c1 in zip((196,214,255),(255,232,176))),(.3+.75*p)*(1+.1*math.sin(t*4)),54);s=silhueta(v);poe(tl,s*(1-p)+v*p);L=tuple(lerp(c0,c1,w) for c0,c1 in zip((.70,.72,.80),(1.03,.97,.88)))
    t>=a and estouro(tl,t,a,540,1400,26,2,360,2000,2700,(.36,.84),.36,560);esteira(tl,YE,L);prato(tl,'pipoca',540,YB,500*(1+.05*math.exp(-max(0,t-a)/.09)*(t>=a)),2*math.sin(t*40)*math.exp(-max(0,t-a)/.25)*(t>=a),(1.,.98,.95));t>=a and estouro(tl,t,a+.05,540,1180,20,7,420,1750,2600,(.40,.98),.60,420);t>=b and sobe(tl,t-b+3,16,5,540,900,1350,240,.20,(.20,.42),w)
    flash(tl,t-a,.18,.80,(255,246,222)) if t>=a else None
DM20=placa('DOMINGO, 20H',170,AM)
_rn=np.random.default_rng(31);ESTR=[]
while len(ESTR)<44: # a pipoca vira estrela: lugares no céu do cenário, longe da figura e da lua
    _x,_y,_s,_f=_rn.random(4);_x,_y=20+1780*_x,-900+1640*_y
    if (abs(_x-905)>230 or _y<20) and math.hypot(_x-1615,_y-305)>190 and all(math.hypot(_x-a_,_y-b_)>130 for a_,b_,*_ in ESTR):ESTR.append((_x,_y,_s,_f))
def noite(tl,t,k=1.,z=.60,topo=470): # a noite: ele sozinho, coberto de palha, e a pipoca que sobe e vira estrela
    cx,cy=cam('omolu-7-2',z,topo);fundo_app(tl,'omolu-7-2',z,cx,cy,(.92,.96,1.06));L=[];G_=[]
    for j,(px,py,s_,f) in enumerate(ESTR):
        x,y=540+z*(px-cx),960+z*(py-cy);e=t-C['domingo']-.05-1.4*f
        if e>0 and -40<x<1120 and -40<y<1400:c=.72+.28*math.sin(t*3.1+j*1.9);L.append((x,y,40+30*s_,(255,240,200),.34*min(1,e/.3)*c));G_.append((GR[j%8],x,y,(.15+.17*s_)*pula(e,.08,.16),j*50+t*12,min(1,e/.2)))
    brilhos(tl,L);[cola(tl,*g_) for g_ in G_]
    sobe(tl,t,20,9,540,560,960+z*(1500-cy),960+z*(-200-cy),.24,(.18,.36),k);v=orixa('omolu-7-2',z,cx,cy,(.92,.96,1.04));halo(tl,v,(176,200,255),.55*(1+.12*math.sin(t*2.4)),46);poe(tl,v)
@plano
def domingo(tl,t,q,u,i): # domingo eu conto a história da pipoca
    noite(tl,t,1.,.60+.03*u,478-8*u);a=W(6)-.03;t>a and solta(tl,DM20,t,a,540,292,.90,-2.4,.6,5);flash(tl,q,.16,.55,(214,226,255))
@plano
def segue(tl,t,q,u,i): # segue o Meu Congá! a câmera sobe para o céu de pipoca
    noite(tl,t,1.,.63,lerp(470,1010,sai(min(1,q/.40))));k=pula(q-.04,.12,.16) if q>.04 else 0;k>0 and cartao(tl,t,APERTA,540,560,.94*k,tranco(t,APERTA,7));dedo(tl,t,APERTA,790,680)
F3=placa('FALTAM 3',176,AM);TRES=(('canjica',196,1424,344),('acaraje',540,1400,360),('feijoada',884,1424,330))
@plano
def rapido(tl,t,q,u,i): # agora responde rápido: três pratos no escuro, em cima da esteira
    a=W(7,1)-.06;chao(tl,'roxo',t,10*u,1.05,540,700,1.04);clareia(tl,540,700,640,(236,214,255),.24);ogo(tl,'desafia',BO[i],1.02+.04*u,(585,520),(540,760),t,i,0,2.4*math.sin(t*2.6),luz=(1.,.97,.96));esteira(tl,1196,(.94,.88,.98))
    for j,(n,x,y,w) in enumerate(TRES):
        e=t-a-.14*j
        if e>-.02:k=pula(e+.03,.10,.15);vulto_prato(tl,n,x,y-60*(1-min(1,(e+.02)/.12)),w*k,1.2*math.sin(t*2.4+j));cola(tl,INT,x,y-.37*w,.46*k,6*math.sin(t*3+j*2))
    t>a+.44 and solta(tl,F3,t,a+.44,540,268,.88,-2,.6,5)
ORD=[placa(s,118,c_,t_) for s,c_,t_ in(('PRIMEIRO',AM,(20,12,10)),('SEGUNDO',AM,(20,12,10)),('O ÚLTIMO',VM,CR))]
def pergunta(tl,t,q,u,i,n,nome,cor,f,larg=880,forte=.98): # o prato grande, o anel e o tempo para a pessoa responder antes
    chao(tl,cor,t,8*q,1.05,540,880,forte);clareia(tl,540,1000,600,(255,250,230),.10);esteira(tl,1214,(1.,.97,.92));k=pula(q+.05,.11,.17);prato(tl,nome,540,1400,larg*k*(1+.03*u),(1-min(1,q/.22))*-9,(1,1,1),min(1,q/.16));vapor(tl,t,540,1400-.56*larg,ss(.15,.5,q)*(0 if nome=='acaraje' else .9))
    a=E(f)+.02;d=PL[i_plano(t)+1][0]-a;r=min(1,max(0,q-.10)/.18);anel(tl,540,540,150,1-min(1,max(0,t-a)/d) if t>a else 1,pula(q-.06,.10,.15) if q>.06 else 0);q>.06 and cola(tl,INT,540,540,.62*pula(q-.06,.10,.15)*(1+.10*math.exp(-((max(0,t-a)*3.2)%1)/.15)*(t>a)),4*math.sin(t*4));cola(tl,ORD[n],540,270,.98*r,-2)
def i_plano(t):return max(j for j,(a,_) in enumerate(PL) if a<=t+1e-6)
def resposta(tl,t,q,u,i,cena,nome,luz,h_,larg=880,alvo=580,efeito=None,meio=None,fh=.55): # o prato fica; o mundo do Orixá aparece atrás dele
    k=sai(min(1,q/.26));z=lerp(.80,ZC,k)*(1+.03*u);oferta(tl,cena,z,TOPO,t,tuple(v*(1+.35*math.exp(-q/.14)) for v in luz),540,h_,fh,0,meio and (lambda f_:meio(f_,t,q)));efeito and efeito(tl,t,q);esteira(tl,lerp(1214,YE,k),luz);prato(tl,nome,540,lerp(1400,YB,k),lerp(larg*1.03,alvo,k),0,tuple(.5+.5*v for v in luz));flash(tl,q,.15,.60)
@plano
def canjica(tl,t,q,u,i):pergunta(tl,t,q,u,i,0,'canjica','azul',7,750)
def _paz(tl,t,q):feixes_(tl,t,540,430,18,.30,(255,255,246));poeira(tl,t,3,40,(40,300,1040,1400),(0,-60),(3,9),np.array((255,255,246),'float32'),1.)
@plano
def oxala(tl,t,q,u,i):resposta(tl,t,q,u,i,'oxala-4-1','canjica',(.90,.92,.97),(236,244,255),750,500,meio=_paz,fh=.34)
@plano
def acaraje(tl,t,q,u,i):pergunta(tl,t,q,u,i,1,'acaraje','rosa',9,870,.86)
def _ventania(tl,t,q): # o vento de Iansã: riscos de ar e folhas
    r=np.random.default_rng(8);B=np.zeros((ALT//2,LARG//2),'uint8')
    for j in range(9):y,v,f,l=r.random(4);x=((f+t*(1.1+.7*v))%1.5-.25)*1500-200;xs=np.linspace(x-(240+260*l),x,24);ys=300+1000*y+30*np.sin(xs/150+j);cv2.polylines(B,[np.round(np.c_[xs,ys]/2*16).astype('int32')],False,int(110+90*v),3,cv2.LINE_AA,4)
    k=cv2.resize(cv2.GaussianBlur(B,(0,0),1.3),(LARG,ALT)).astype('float32')[...,None]/255;tl+=(255-np.clip(tl,0,255))*k*.75
    for j in range(16):y,v,f,l=r.random(4);x=((f+t*(.8+.6*v))%1.3-.15)*1080;yy=260+1060*y+46*math.sin(t*4+j);cola(tl,FO[j%3],x,yy,.50+.45*l,t*260*(1 if j%2 else -1)+j*40,.95,ex=.3+.7*abs(math.cos(t*5+j)))
@plano
def iansa(tl,t,q,u,i):resposta(tl,t,q,u,i,'iansa-1','acaraje',(.96,.92,1.0),(255,206,214),870,560,_ventania,lambda f_,t_,q_:(raio_ceu(f_,t_,C['iansa']+.03,150,5,760),raio_ceu(f_,t_,C['iansa']+.46,950,12,700)))
@plano
def feijoada(tl,t,q,u,i):pergunta(tl,t,q,u,i,2,'feijoada','mel',11,800,.92)
def _forja(tl,t,q): # as fagulhas da forja de Ogum
    r=np.random.default_rng(14);clareia(tl,250,980,420,(255,150,60),.34+.08*math.sin(t*17))
    for j in range(46):a,b,c_,d=r.random(4);u_=(a+t*(.5+.6*b))%1;x=120+900*c_+60*math.sin(t*3+j)*u_;y=1340-1120*u_;e=(1-u_)*min(1,u_*8);cv2.circle(tl,(int(x),int(y)),int(3+6*d),(255,int(150+90*e),int(50+90*e)),-1,cv2.LINE_AA) if e>.08 else None
@plano
def ogum(tl,t,q,u,i):resposta(tl,t,q,u,i,'ogum-5-1','feijoada',(1.0,.95,.90),(255,214,160),800,520,_forja)
@plano
def errar(tl,t,q,u,i): # e se eu errar de novo?
    ter(tl,1.1,756,1210,(.56,.52,.64),2,t);clareia(tl,540,860,600,(255,206,140),.22);ruiva(tl,BM[i],1.0+.04*u,540,690,t,1.0-1.5*u,(.97,.94,.96),.5,(255,214,150))
def _carta(w,h,cena,prato_,fx,z,topo,px,pw): # uma carta: o Orixá e o prato dele
    f=np.zeros((ALT,LARG,3),'float32');cx,cy=cam(cena,z,topo,fx);fundo_app(f,cena,z,cx,cy,(1.,.98,.95));v=orixa(cena,z,cx,cy);halo(f,v,(255,250,236),.40,30);poe(f,v);clareia(f,px,h-90,220,(255,244,214),.28);prato(f,prato_,px,h-40,pw,0);P=np.zeros((h+28,w+28,4),'float32');P[...,3]=255;P[...,:3]=(20,12,16);P[7:h+21,7:w+21,:3]=(255,250,240);P[15:h+13,15:w+13,:3]=np.clip(f[1:h-1,1:w-1],0,255);return P
CARTAS=[(_carta(488,372,c_,p_,fx,.62,tp,px,pw) if w_==1 else _carta(996,372,c_,p_,fx,.62,tp,px,pw),placa(nm,100,AM),x,y,g,nx) for c_,p_,nm,w_,fx,tp,px,pw,x,y,g,nx in(('omolu-5-1','pipoca','OBALUAÊ',1,150,26,346,240,286,396,-1.,250),('xango-5-1','quiabo','XANGÔ',1,150,26,350,256,796,396,1.,760),('oxala-4-1','canjica','OXALÁ',1,176,-60,352,232,286,806,1.,250),('iansa-1','acaraje','IANSÃ',1,150,20,350,262,796,806,-1.,760),('ogum-5-1','feijoada','OGUM',2,330,24,700,290,541,1216,.3,300))]
@plano
def prato_(tl,t,q,u,i): # o prato a gente aprende: as cinco cartas, com os nomes (o quadro para guardar)
    chao(tl,'ouro',t,4*q,1.06,540,900,.96)
    for passo in(0,1):
        for j,(im,pl,x,y,g,nx) in enumerate(CARTAS):
            e=q-.04-.09*j
            if e>0:k=pula(e,.11,.16);cola(tl,im,x,y,k,g+5*(1-min(1,e/.16))) if passo==0 else cola(tl,pl,nx,y+166,.80*k,(-1.6,1.4,1.2,-1.6,-1.)[j])
@plano
def respeito(tl,t,q,u,i): # o respeito a gente traz de casa: ela entrega a pipoca; ele, maior, atrás dela
    k=sai(min(1,q/.55));g=ss(.3,1.3,q);oferta(tl,'omolu-5-1',.98+.03*u,188,t,(.98,.94,.87),540,(255,232,176),.50+.25*g,0,lambda f_:(feixes_(f_,t,540,400,18,.36+.20*g,DOU),sobe(f_,t,18,12,540,1060,1500,220,.20,(.20,.42),.95)));ruiva(tl,0,.60,540,lerp(1460,988,k),t,0,(1.02,.98,.92),.55,(255,236,190),q<.34);esteira(tl,lerp(1960,1648,k),(1.03,.97,.88));clareia(tl,540,lerp(1840,1366,k),280,(255,232,170),.22*g);flash(tl,q,.16,.5,(255,240,206))
PQ=placa('POR QUE PIPOCA?',150,AM);EC=placa('DOMINGO, 20H, EU CONTO',92,VM,CR)
@plano
def fim(tl,t,q,u,i): # e por que pipoca? você sabe?
    fundo_app(tl,'omolu-7-2',.74,905+8*math.sin(t*.5),900,(.74,.80,1.0),2.2,True);clareia(tl,540,860,560,(255,222,150),.20+.03*math.sin(t*2));esteira(tl,1240,(.80,.80,.92));a=W(15,4)-.05;e=t-a;sobe(tl,t,24,15,540,900,1100,300,.22,(.22,.56),min(1,q/.3));prato(tl,'pipoca',540,1440,660,0,(1.,.98,.95))
    y=736+18*math.sin(t*2);b_=.14*math.exp(-max(0,e)/.16)*(e>0);clareia(tl,540,y,300,(255,240,196),.46+2.0*b_);e>0 and aneis(tl,e,540,y,(255,244,206),110,800,.45);cola(tl,GRAO,540,y,(.96+1.1*b_)*pula(q+.02,.14,.16),8*math.sin(t*1.2)+t*7)
    if e>0:[estrela(tl,540+lerp(150,330,min(1,e/.5))*math.cos(w),y+lerp(150,300,min(1,e/.5))*math.sin(w),54*max(0,1-e/.6),30*w) for w in (.3+j*math.pi/4 for j in range(8))]
    t>C['fim']+.10 and solta(tl,PQ,t,C['fim']+.10,540,290,.94,-2,.5,5);b=E(15)+.30;t>b and solta(tl,EC,t,b,540,1540,1.0,1.2,.4,3);v=ss(D-.30,D-.02,t)
    if v>0:c=np.zeros_like(tl);cena0(c,t-D,0);y=int(ALT*(1-v));y<ALT and tl.__setitem__(slice(y,None),c[:ALT-y])
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j,(a,_) in enumerate(PL) if a<=t+1e-6) if t<D else len(PL)-1;a,f=PL[k];b=CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z:carimba(tl,im,t,x,540,y,0,.16 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(n,round(c,2)) for n,c in zip(TN.NOMES,CORT)])
