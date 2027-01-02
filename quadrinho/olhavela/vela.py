# "Olha bem pra essa vela": uma vela só, e quem assiste conta quantas vezes ela muda; no fim, a vela apaga e o pedido não
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image,ImageDraw
o=sys.argv[1];sys.path.insert(0,o);SC='/tmp/claude-0/s/549310663634/scratchpad/'
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_vela as TN
from tempo_vela import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,APERTA,FECHA,PUF,RISCA,PEGA
import flow,gente_m as G,ruiva as RV
from pecas_dificil import grito
# ---------- voz e boca ----------
_wv=wave.open(TN.AUD+'conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 else float(_rm[min(len(_rm)-1,int(a*100))])
fala_=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-4),d=b-a) for f,F in enumerate(FALAS) if QUEM[f]==q for p,a,b in F],lambda t:fala_(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(len(FALAS))) else 0,N+2)
BM,BO=_bocas('M'),_bocas('O');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N+2)],np.hanning(9)/np.hanning(9).sum(),'same')
BO=[1 if i<5 else b for i,b in enumerate(BO)] # o primeiro quadro já fala
# ---------- efeitos que já existem ----------
def _pega(L,n):
    j=next(j for j,l in enumerate(L) if l.startswith(f'def {n}('));k=j+1
    while k<len(L) and L[k].startswith(' '):k+=1
    return '\n'.join(L[j:k])
_f=open(o+'/dificil.py',encoding='utf8').read().split('\n');_est=estrela;exec('\n'.join(l for l in _f if l.startswith(('amola=','pula=','yy8,'))))
_src='\n'.join(_f)
for _n in('estrela','clareia','flash','bate_em','quadrinho','solta','aneis','estoura'):exec(_pega(_f,_n))
exec(_src[_src.index('_c=dict(omE=(240,650)'):_src.index('# ---------- mãos no couro')])
_ri=np.load(o+'/oga_ri.npz');_m2=dict(_c,topo=(520,215),testa=(560,300),orelha=(420,390),queixo=(575,550),face=(640,420),gola=(520,610),dedo=(830,700),mao=(830,790),cotD=(875,960));OGA['terno']=flow.Boneco([_ri['me0'],_ri['me1']],1.7,_m2,_CB,(515,590));OGA['ri']=flow.Boneco([_ri['ri0'],_ri['ri1']],1.7,_m2,_CB,(515,590))
_ES=estrela;estrela=lambda tl,x,y,r,*a,**k:_ES(tl,x,y,r,*a,**k) if r>15 else None
_B=np.load(o+'/banho.npz');_M=np.load(o+'/macumba.npz');PE={k[2:]:_B[k] for k in _B.files if k.startswith('f_')};PE.update({k[2:]:_M[k] for k in _M.files if k.startswith('f_')});_P=np.load(o+'/porta.npz');PE['porta']=_P['pf'][...,:3]
def _de(arq,ks):z=np.load(f'{o}/{arq}.npz');return {k:z[k].astype('float32') for k in ks}
X=_de('mais',np.load(o+'/mais.npz').files);X.update(_de('erros',('e1','e2','e3')));X.update(_de('banho',('sol',)));X.update(_de('coluna',('puf',)));RF=np.load(o+'/ruiva_folha.npz');X['mao']=G.MAO
def chao(tl,n,t,giro=0,z=1.0,cx=540,cy=900,luz=1):
    g=math.radians(giro);z*=1.10;c,s=math.cos(g)*z,math.sin(g)*z;tl[:]=cv2.warpAffine(PE[n],np.float32([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if not isinstance(luz,(int,float)) or luz!=1:tl*=np.array(luz,'float32')
_il=open(SC+'iemanja/iemanja.py',encoding='utf8').read().split('\n');exec(_pega(_il,'halo'))
# ---------- cenários ----------
VIN=np.clip(1.08-.62*np.clip(np.hypot((xx-540)/760,(yy-930)/1240)-.35,0,1)**1.3,0,1)[...,None]
_cl=open(SC+'copo/copo.py',encoding='utf8').read().split('\n');ORO=np.array([255,222,140],'float32');exec(_pega(_cl,'poeira'));exec('\n'.join(l for l in _cl if l.startswith(('def _gran(','_GR='))));exec(_pega(_cl,'fofo'))
# ---------- pessoas ----------
P_F=dict(RV.P_A);[P_F.pop(k) for k in('gan','cabi','v1','v2','vE','vD')];P_F.update(fA=(196,996),fB=(748,1056),fC=(440,1300),fD=(420,1700),fE=(120,2040),fF=(690,2040));RU={}
VZ=np.load(o+'/vela.npz')
for _n,_l,_q in(('limpo',('limpo0','limpo1'),VZ),('olhos',('olhos',),RF)):RU[_n]=flow.Boneco([_q[k] for k in _l],1.0,P_F,RV.CAB,(645,1050))
PAPEL=RF['papel'].astype('float32')
def ru(tl,q,z,pos,t,i,b=None,giro=0,cab=None,sobe=0.,dy=0,luz=None,so=False): # a ruiva com a folha: folha e mãos se mexem juntas
    en=EN[min(i,N)] if b is None else 0;s=math.sin;g=(1.2*s(t*2.1+.6) if cab is None else cab)-1.5*en;L=-34*sobe+4*s(t*2.6);m={k:(0,L) for k in('maoE','maoD','fA','fB','fC','fD','fE','fF')};m.update(cotE=(0,L*.5),cotD=(0,L*.4),cabE=(4*s(t*2.9),0),cabD=(4*s(t*2.9+.7),0));x=RU[q].desenha(BM[i] if b is None else b,z,(640,840),pos,giro,(g,0,dy-6*en),m,.0035*s(t*2.4))
    if luz is not None:x=np.clip(x*np.append(np.array(luz,'float32'),1),0,255)
    if so:return x
    poe(tl,x)
def ogo(tl,q,b,z,foco,pos,t,i,giro=0,cab=0,**k):k.setdefault('luz',(1.0,.97,.96));ogao(tl,q,b,z,foco,pos,t,i,giro,cab,**k)

# ---------- a vela, a janela e a luz ----------
RV.B['susto']=(flow.Boneco([VZ['susto0'],VZ['susto1']],1.0,RV.P_S,RV.CAB,(580,1020)),(578,815)) # abraçada no papel do pedido
X.update({k:VZ[k].astype('float32') for k in('corpo','apagada','pires','folha','aceito','dificil','bal0','bal1','bal2','fosforo')});_J=np.load(o+'/janela.npz');X['mesa']=np.load(o+'/copo.npz')['mesa'].astype('float32')
exec(_pega(open(SC+'turvo/turvo.py',encoding='utf8').read().split('\n'),'aroma'))
WX,WY,MK=-18,-20,.90;AB=(203,354,878,1299) # canto e tamanho da parede no mundo; vão da janela
def _parede(fechada=0,s=0.,ceu=1): # a parede de barro com a janela: aberta (noite e lua) ou fechada (frestas com luar)
    q=np.zeros((ALT+80,LARG+80,3),'float32');q[:]=(20,24,52);x0,y0,x1,y1=AB;cola(q,np.dstack([_J['ceu'].astype('float32'),np.full(_J['ceu'].shape[:2],255,'float32')]),540,800,1.0)
    clareia_(q,340,520,300,(150,170,230),.30);cola(q,_J['lua'].astype('float32'),340,520,.34);cola(q,_J['n1'].astype('float32'),650,700,.42,0,.9);cola(q,_J['n2'].astype('float32'),300,640,.34,0,.95)
    if fechada:
        for k,(xa,xb) in enumerate(((x0,(x0+x1)/2),((x0+x1)/2,x1))):f=X['folha'] if k==0 else X['folha'][:,::-1];cola(q,f,(xa+xb)/2,(y0+y1)/2,1,0,1,ex=(xb-xa+4)/f.shape[1],ey=(y1-y0+6)/f.shape[0])
        for xa,yb,l in(((x0+x1)/2,y0+8,y1-y0-10),(x0+64,y0+60,300),(x1-82,y0+520,330)):m=np.zeros(q.shape[:2],'float32');cv2.line(m,(int(xa),int(yb)),(int(xa),int(yb+l)),1.,4,cv2.LINE_AA);g=cv2.GaussianBlur(m,(0,0),7)*2.2;q+=(m*.9+g*.55)[...,None]*np.array((120,150,230),'float32')
    cola(q,_J['mold'].astype('float32'),WX+1240*MK/2,WY+2140*MK/2,MK)
    q=np.clip(q[:ALT,:LARG],0,255)
    return cv2.GaussianBlur(q,(0,0),s) if s else q
def clareia_(q,x,y,r,cor,f):yy_,xx_=np.mgrid[0:q.shape[0],0:q.shape[1]].astype('float32');q+=(f*np.exp(-((xx_-x)**2+(yy_-y)**2)/(r*r)))[...,None]*np.array(cor,'float32')
PA={(f,s):_parede(f,(0,2.2)[s]) for f in(0,1) for s in(0,1)}
class Cam: # câmera: mundo -> tela
    def __init__(s,cx=540,cy=960,z=1.,h=(0,0)):s.cx,s.cy,s.z,s.h=cx,cy,z,h
    def __call__(s,x,y):return 540+(x-s.cx)*s.z+s.h[0],960+(y-s.cy)*s.z+s.h[1]
def parede(tl,c,fechada=0,borra=1,par=.62): # o fundo anda menos do que a vela
    z=1+(c.z-1)*par;cx,cy=540+(c.cx-540)*par,960+(c.cy-960)*par;tl[:]=cv2.warpAffine(PA[fechada,borra],np.float32([[z,0,540-z*cx+c.h[0]*.5],[0,z,960-z*cy+c.h[1]*.5]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
MESAY=1330
def mesa(tl,c):x,y=c(540,MESAY+414);cola(tl,X['mesa'],x,y,c.z*1.02)
def ilumina(tl,x,y,f,amb,R=820.,cor=(1.10,.82,.50)): # a luz da chama em cima de tudo; amb = o que sobra sem ela
    m=np.exp(-(((xx8-x)**2+((yy8-y)*.92)**2)/(R*R))**.80)[...,None];L_=np.array(amb,'float32')+f*m*np.array(cor,'float32');tl*=cv2.resize(L_,(LARG,ALT),interpolation=cv2.INTER_LINEAR)
def chama(tl,x,y,h,w,inc=0.,t=0.,trem=1.,al=1.,brilho=1.): # x,y = ponta do pavio; inc = quanto a ponta deita
    if h<6 or al<=.02:return
    w=min(w,h*.34);inc=max(-h*.80,min(h*.80,inc))
    u=np.linspace(0,1,34);r=u**.56*(1-u)**.92;r=r/r.max()*w;cx=x+inc*u**1.65+trem*w*.20*np.sin(2*math.pi*(u*1.1-t*1.9))*u**1.4;cy=y+h*.10-u*h+abs(inc)*.24*u**2;tx,ty=np.gradient(cx),np.gradient(cy);m=np.hypot(tx,ty)+1e-6;nx,ny=-ty/m,tx/m
    if brilho>0:clareia(tl,x+inc*.45,y-h*.45,h*.95+150,(255,150,56),.42*al*brilho);clareia(tl,x+inc*.45,y-h*.42,h*.50+70,(255,214,130),.40*al*brilho)
    def camada(k,e,cor,a_,ini=0.,fim=1.):
        q=(u>=ini)&(u<=fim);v=(u[q]-ini)/(fim-ini);rr=np.interp(v,u,r)*k+e*np.minimum(1,np.minimum(v,1-v)*9+.12);xs,ys=np.interp(ini+(fim-ini)*v,u,cx),np.interp(ini+(fim-ini)*v,u,cy);P=np.r_[np.c_[xs+nx[q]*rr,ys+ny[q]*rr],np.c_[xs-nx[q]*rr,ys-ny[q]*rr][::-1]];x0,y0=np.floor(P.min(0)).astype(int)-3;x1,y1=np.ceil(P.max(0)).astype(int)+4;x0,y0,x1,y1=max(0,x0),max(0,y0),min(LARG,x1),min(ALT,y1)
        if x1<=x0 or y1<=y0:return
        M=np.zeros((y1-y0,x1-x0),'uint8');cv2.fillPoly(M,[np.round((P-(x0,y0))*16).astype('int32')],255,cv2.LINE_AA,4);k_=M.astype('float32')[...,None]/255*a_*al;g=tl[y0:y1,x0:x1];g*=1-k_;g+=k_*np.array(cor,'float32')
    e=max(3.,w*.10);camada(1,e,(92,30,12),.95);camada(1,0,(255,132,30),1.);camada(.74,0,(255,196,58),1.,.03,.82);camada(.44,0,(255,248,206),1.,.05,.60);camada(.62,0,(96,140,230),.34,0.,.16)
def fumo(tl,t,x,y,t0,al=.8,alto=620,cor=((176,176,190),(226,228,238),(70,70,92)),larg=30): # fio de fumaça do pavio que apagou
    e=t-t0
    if e>0:aroma(tl,[(x,y),(x+16,y-alto*.22),(x-26,y-alto*.46),(x+34,y-alto*.72),(x-10,y-alto)],t,cor,larg,min(1,e/.8),0.,30,1.7,al*min(1,e/.15),0,4.)
VK=.56;PAV=(263,100) # escala da vela no mundo; ponta do pavio no desenho
def lagrima(tl,p,k,x,t,t0,L,r=15,v=1.5,luz=(1,1,1)): # cera que escorre
    e=t-t0
    if e<=0:return
    l=L*(1-math.exp(-e*v));n=max(4,int(l/10));Y=np.linspace(166,166+l,n);Xs=x+7*np.sin(Y*.021+x);Q=np.array([p(a,b) for a,b in zip(Xs,Y)]);f=(int(round(Q[-1][0]*16)),int(round(Q[-1][1]*16)));lz=lambda c_:tuple(float(a_*b_) for a_,b_ in zip(c_,luz))
    G_=(r*1.42+8)*k+4;x0,y0=max(0,int(Q[:,0].min()-G_)),max(0,int(Q[:,1].min()-G_));x1,y1=min(LARG,int(Q[:,0].max()+G_)),min(ALT,int(Q[:,1].max()+G_))
    if x1-x0<2 or y1-y0<2:return
    d=np.array((x0,y0));g=tl[y0:y1,x0:x1]
    def pinta(M,cor):a=M.astype('float32')[...,None]/255;g[:]=g*(1-a)+a*np.array(cor,'float32')
    for cor,ex in((lz((58,34,24)),6.5),(lz((255,242,212)),0)): # contorno e cera, com beira lisa
        R_=(r+ex)*k;A_=np.linspace(math.pi,2*math.pi,9);to=np.c_[Q[0][0]+R_*np.cos(A_),Q[0][1]+R_*np.sin(A_)];P=np.vstack([to,np.c_[Q[:,0]+R_,Q[:,1]],np.c_[Q[:,0]-R_,Q[:,1]][::-1]])-d;M=np.zeros(g.shape[:2],'uint8');cv2.fillPoly(M,[np.round(P*16).astype('int32')],255,cv2.LINE_AA,4);cv2.circle(M,(f[0]-x0*16,f[1]-y0*16),int((r*1.42+ex)*k*16),255,-1,cv2.LINE_AA,4);pinta(M,cor)
    b=Q[1:-1]+np.array((-r*.42*k,0))-d
    if len(b)>1:M=np.zeros(g.shape[:2],'uint8');cv2.polylines(M,[np.round(b*16).astype('int32')],False,255,max(1,int(r*.5*k)),cv2.LINE_AA,4);pinta(M,lz((255,255,250)))
def normal(t,h=230,w=54):return dict(h=h*(1+.045*math.sin(t*8.3)+.03*math.sin(t*21.7)),w=w,inc=9*math.sin(t*2.1),trem=1.)
def vela(tl,c,vx,t,fl,L=(),ac=1.,amb=(1,1,1),ev=1.): # pires, vela, lágrimas e chama; ac = acesa; fl = a chama
    k=VK*c.z*ev;bx,by=c(vx,1404);x,y=c(vx,1398);sm=np.array(amb,'float32');lu=np.append(sm*(1-ac)+np.array((1.02,.99,.94),'float32')*ac,1).astype('float32')
    cola(tl,np.clip(X['pires']*np.append(sm*(1-ac)+np.array((1.,.93,.82),'float32')*ac,1).astype('float32'),0,255),x,y,.62*c.z*(.4+.6*ev))
    im=X['corpo']*ac+X['apagada']*(1-ac) if 0<ac<1 else X['corpo' if ac else 'apagada'];cola(tl,np.clip(im*lu,0,255),bx,by,k,0,1,ancora=(260,1196));p=lambda a,b:(bx+(a-260)*k,by+(b-1196)*k)
    for a in L:lagrima(tl,p,k,*a[:1],t,*a[1:],luz=lu[:3])
    if ac>0 and fl:x,y=p(*PAV);chama(tl,x,y+10*k,fl['h']*c.z*ev,fl['w']*c.z*ev,fl['inc']*c.z*ev,t,fl.get('trem',1),1.,fl.get('brilho',1.))
    return p(*PAV)
def cena_(tl,c,vx,t,fl,amb=(.60,.58,.74),f=None,L=(),fechada=0,borra=1,quem=None,ac=1.,R=820.,ev=1.): # tudo junto: fundo, gente, mesa, luz e vela
    parede(tl,c,fechada,borra);quem and quem(tl);mesa(tl,c);px,py=c(vx,1404-(1196-PAV[1])*VK*ev);h=fl['h'] if fl else 0;f=(.62*(h/230)**.45 if f is None else f)*ac
    if f>0:ilumina(tl,px+fl['inc']*.5,py-h*.4*c.z,f,amb,R*(.75+.25*c.z)*(.8+.2*h/230))
    else:tl*=np.array(amb,'float32')
    return vela(tl,c,vx,t,fl,L,ac,amb,ev)
def carimba_(tl,n,x,y,esc,giro,al):
    im=X[n];h,w=im.shape[:2]
    if n not in _CF:m=np.zeros((h,w),'uint8');cv2.rectangle(m,(22,22),(w-22,h-22),255,-1);m=cv2.GaussianBlur(m.astype('float32')/255,(0,0),7)*.80;_CF[n]=np.dstack([np.array((255,250,232),'float32')*m[...,None],m*255]).astype('float32')
    cola(tl,_CF[n],x,y,esc,giro,al);cola(tl,im,x,y,esc,giro,al)
_CF={}
def muda(tl,t,t0,x,y,cor=(255,236,170)): # a vela mudou: anel de luz e faíscas
    e=t-t0
    if 0<=e<.7:
        aneis(tl,e,x,y,cor,50,1200,.40);clareia(tl,x,y,360,cor,.40*math.exp(-e/.16))
        for j in range(8):w=2*math.pi*j/8+.2;r=150+190*sai(e/.5);s=1-ss(.30,.6,e);s>0 and estrela(tl,x+r*math.cos(w),y+r*1.05*math.sin(w),34*s,20*j)
def pufe(tl,x,y,r,al=1.,cor=(250,250,252)): # tufo de fumaça com contorno
    r=max(3,r);nuvem_(tl,[(x-r*.7,y+r*.2,r*.7),(x+r*.7,y+r*.25,r*.66),(x,y-r*.3,r*.9),(x+r*.1,y+r*.5,r*.6)],al,cor)
def nuvem_(tl,B,a,cor):
    x0=int(min(x-r for x,y,r in B))-6;x1=int(max(x+r for x,y,r in B))+7;y0=int(min(y-r for x,y,r in B))-6;y1=int(max(y+r for x,y,r in B))+7;X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(LARG,x1),min(ALT,y1)
    if a<=0 or X1<=X0 or Y1<=Y0:return
    m=np.zeros((y1-y0,x1-x0),'uint8');n=m.copy()
    for x,y,r in B:c_=(int((x-x0)*8),int((y-y0)*8));cv2.circle(m,c_,int((r+4)*8),255,-1,cv2.LINE_AA,3);cv2.circle(n,c_,int(r*8),255,-1,cv2.LINE_AA,3)
    k=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0));m=m[k][...,None]/255*a;n=n[k][...,None]/255*a;q=tl[Y0:Y1,X0:X1];q*=1-m;q+=np.array([30,18,13],'float32')*(m-n)+np.array(cor,'float32')*n
def balde(tl,t,t0,n,x,y,s=.8,t1=99): # balão de pensamento que entra, boia e estoura
    if t0<=t<t1:solta(tl,X[f'bal{n}'],t,t0,x+8*math.sin(t*1.7+n),y+10*math.sin(t*2.1+n*2),s,3*math.sin(t*1.3+n),.5,3)
    elif t1<=t<t1+.35:e=(t-t1)/.35;[pufe(tl,x+190*e*s*math.cos(w),y+160*e*s*math.sin(w),(40-22*e)*s,1-e*e) for w in np.linspace(.3,2*math.pi+.3,8,endpoint=False)]
def feixes_(tl,t,cx,cy,n,f,cor,r0=60,r1=1500,seed=0): # raios de luz
    B=np.zeros((ALT//4,LARG//4),'uint8')
    for j in range(n):a=2*math.pi*j/n+.16*t+seed;d=.055+.03*math.sin(j*2.3+t*1.7);P=np.array([(cx+math.cos(a+e_)*r_,cy+math.sin(a+e_)*r_) for e_,r_ in((-d*.4,r0),(d*.4,r0),(d,r1),(-d,r1))]);cv2.fillPoly(B,[np.round(P/4*16).astype('int32')],int(150+100*math.sin(j*1.9+t*2.3)),cv2.LINE_AA,4)
    q=cv2.resize(cv2.GaussianBlur(B,(0,0),4),(LARG,ALT)).astype('float32')[...,None]/255*f;tl+=q*np.array(cor,'float32')
# ---------- papel e cartão ----------
def papel_(tl,im,x,y,s,g,al=1.):
    h,w=im.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),-g,s);M[0,2]+=x+16-w/2;M[1,2]+=y+22-h/2;m=cv2.warpAffine(im[...,3],M,(LARG,ALT),flags=cv2.INTER_LINEAR);m=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(LARG//4,ALT//4)),(0,0),4),(LARG,ALT))[...,None]/255*.42*al;tl*=1-m;cola(tl,im,x,y,s,g,al)
_mac=open(SC+'macumba/macumba.py',encoding='utf8').read();exec(_mac[_mac.index('def _cartao(foi)'):_mac.index('@plano\ndef segue(')])
def cartao(tl,t,a,x=540,y=452,k=1.,h=(0,0)): # o cartão do canal: aperta em a e vira SEGUINDO
    e=t-a;foi=e>=0;ap=math.exp(-max(0,e)/.07) if foi else 0;z=(1-.035*ap)*k;foi and clareia(tl,x,y+18,560,(200,255,190),.34*math.exp(-e/.30));z>.02 and cola(tl,CART[int(foi)],x+h[0],y+h[1]*.5,z,-1.5+1.2*math.sin(t*3)+2.2*ap)
    if foi and e<.7:
        for j in range(3):aneis(tl,e-.05*j,x+266,y+128,(255,250,236),60,1500,.34)
        for j in range(10):w=2*math.pi*j/10+.3;r=370+300*sai(e/.55);s=1-ss(.35,.62,e);s>0 and estrela(tl,x+r*1.05*math.cos(w),y+10+r*.66*math.sin(w),50*s,20*j)
def dedo(tl,t,a,x=806,y=578): # o dedo vem da direita, encosta no botão e volta um pouco
    e=t-a;ap=math.exp(-max(0,e)/.07) if e>=0 else 0;G_=-50;S_=1.72;tx=lerp(1400,x,sai((e+.42)/.22));ty=y+40*(1-ss(-.13,-.01,e))-6*ap;tx+=30*(1-ss(-.13,-.01,e))+(46*ss(.16,.40,e) if e>=0 else 0);ty+=46*ss(.16,.40,e) if e>=0 else 0;c,s=math.cos(math.radians(G_)),math.sin(math.radians(G_));vx,vy=18.7*S_,-170*S_
    e>-.44 and cola(tl,X['mao'],tx-(vx*c-vy*s),ty-(vx*s+vy*c),S_,G_,ancora=G.MAOC)

# ---------- letreiros ----------
VM,CR,VD,AM=(206,46,42),(255,248,232),(38,128,74),(255,214,66)
TIT=placa('QUANTAS VEZES\nESSA VELA MUDA?',132,AM);PERG=placa('QUANTAS VEZES\nELA MUDOU?',140,AM);COME=placa('COMENTA O NÚMERO',112,VD,CR)
OURO=(255,211,77,255);BRANCO=(255,250,240,255);COR=dict(M=BRANCO,O=OURO)
# texto*tamanho, na ordem das palavras da fala
LE={(0,0,4):'Olha bem*236|pra essa vela.*172',(0,5,9):'Quantas vezes*186|ela vai mudar?*176',(1,0,2):'Alta e parada.*170',(1,3,5):'Muita gente lê:*156',(1,6,7):'pedido aceito.*172',(2,0,0):'Sobe*260',(2,1,2):'e desce.*240',(2,3,6):'Sua cabeça*204|está longe.*206',(2,7,9):'Volta*250|pro pedido.*204',(3,0,3):'Segue o Meu Congá,*112',(3,4,9):'e aprende*220|a olhar a sua.*172',(4,0,0):'Chorou.*244',(4,1,2):'Pedido difícil.*168',(4,3,6):'Reza mais*222|um pouco.*222',(5,0,0):'Dançou.*244',(5,1,3):'Antes de tudo,*166',(5,4,6):'fecha a janela.*164',(6,0,0):'Apagou!*244',(6,1,4):'E o meu pedido?*154',(7,0,2):'A vela apaga.*180',(7,3,6):'O seu pedido,*180|não.*270',(8,0,2):'Acende de novo,*150',(8,3,6):'e fica*240|perto dela.*206',(9,0,1):'E aí,*250',(9,2,5):'quantas vezes*188|ela mudou?*204'}
LEG=[]
for (f,a_,b_),tx in LE.items():
    i_=a_
    for c_ in tx.split('|'):
        c_,_,q_=c_.partition('@');c_,tam=c_.split('*');n_=int(q_) if q_ else len(c_.split());a=W(f,i_)-.03;i_+=n_;z=W(f,i_)-.03 if i_<=b_ else E(f,b_)+.24
        if i_<=b_ and z-E(f,i_-1)>.40:z=E(f,i_-1)+.26
        z=min([z]+[c for c in CORT if E(f,i_-1)-.06<=c<z]);LEG.append((a,z,c_,COR[QUEM[f]],int(tam),1530))
    assert i_==b_+1,(f,i_)
LEG=[(a,min(z,LEG[k+1][0]) if k+1<len(LEG) else z,*r) for k,(a,z,*r) in enumerate(LEG)];LEG[0]=(0.,*LEG[0][1:]);LI=[legenda(x[2],x[3],x[4]) for x in LEG]
for f,F in enumerate(FALAS):assert sorted(w for (g,a,b) in LE if g==f for w in range(a,b+1))==list(range(len(F))),('legenda',f)
from entrega import arroba
_ar=np.array(arroba(o)).astype('float32')[:260];AR_=(_ar[...,:3]*_ar[...,3:]/255,1-_ar[...,3:]/255)
exec(open(o+'/cenas_o.py',encoding='utf8').read())
