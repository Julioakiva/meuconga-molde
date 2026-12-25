# desenho a nanquim com aguada, feito por código: contorno de pena, tinta com mancha, hachura e letras
import math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import sys
o=sys.argv[1] if len(sys.argv)>1 else '.'
TINTA=(24,14,11)
def _nuvem(seed,h,w,S=(64,28,12,5,2.2)):
    r=np.random.default_rng(seed);z=np.zeros((h,w),'float32');a=1
    for s in S:
        n=r.normal(size=(int(h/s)+3,int(w/s)+3)).astype('float32');z+=a*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);a*=.66
    return (z-z.mean())/z.std()
def curva(P,fecha=False,n=14): # Catmull-Rom: passa pelos pontos com suavidade
    P=np.array(P,float);m=len(P);R=[]
    for i in range(m if fecha else m-1):
        p0,p1,p2,p3=(P[(i-1)%m],P[i],P[(i+1)%m],P[(i+2)%m]) if fecha else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,m-1)])
        for k in range(n):t=k/n;R.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    if not fecha:R.append(P[-1])
    return np.array(R)
def reta(P,fecha=True,passo=16): # cantos vivos, mas com pontos no meio para a pena tremer
    P=np.array(P,float);R=[];m=len(P)
    for i in range(m if fecha else m-1):
        a,b=P[i],P[(i+1)%m];k=max(1,int(np.hypot(*(b-a))/passo));R+=[a+(b-a)*j/k for j in range(k)]
    if not fecha:R.append(P[-1])
    return np.array(R)
def caixa(x0,y0,x1,y1,r=0,n=8):
    if r<=0:return reta([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
    C=[]
    for cx,cy,a in((x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)):
        C+=[(cx+r*math.cos(math.radians(a+90*k/n)),cy+r*math.sin(math.radians(a+90*k/n))) for k in range(n+1)]
    return reta(C)
def bola(cx,cy,rx,ry=None,giro=0,n=48):
    ry=ry or rx;a=np.linspace(0,2*np.pi,n,endpoint=False);x,y=rx*np.cos(a),ry*np.sin(a);g=math.radians(giro);return np.stack([cx+x*math.cos(g)-y*math.sin(g),cy+x*math.sin(g)+y*math.cos(g)],1)
class Folha:
    def __init__(s,w,h,seed=1,z=2):s.w,s.h,s.z=w,h,z;s.c=np.zeros((h*z,w*z,3),'float32');s.a=np.zeros((h*z,w*z),'float32');s.r=np.random.default_rng(seed);s.n=_nuvem(seed,h*z,w*z);s.fino=np.random.default_rng(seed+9).normal(size=(h*z,w*z)).astype('float32')
    def _m(s,P):
        m=np.zeros((s.h*s.z,s.w*s.z),'uint8');cv2.fillPoly(m,[np.round(np.array(P)*s.z*16).astype('int32')],255,cv2.LINE_AA,4);return m.astype('float32')/255
    def _poe(s,cor,m):m3=m[...,None];s.c=s.c*(1-m3)+(cor if isinstance(cor,np.ndarray) and cor.ndim==3 else np.array(cor,'float32'))*m3;s.a=np.maximum(s.a,m) if False else s.a+m*(1-s.a)
    def tinta(s,m,cor,mancha=None,beira=.16,luz=None):
        """aguada: cor com mancha, mais escura na beira"""
        mancha=mancha if mancha is not None else (.026 if min(cor)>200 else .07)
        q=np.array(cor,'float32')*(1+mancha*np.clip(s.n,-2.2,2.2)+.018*s.fino)[...,None]
        if beira:d=cv2.distanceTransform((m>.5).astype('uint8'),cv2.DIST_L2,5)/s.z;q*=(1-beira*np.exp(-d/9))[...,None]
        if luz is not None:q*=luz[...,None]
        s._poe(np.clip(q,0,255),m)
    def pena(s,P,esp=6,fecha=False,cor=TINTA,treme=.9,afina=True):
        """traço de pena: engrossa e afina ao longo do caminho"""
        P=np.array(P,float);z=s.z
        if fecha:P=np.vstack([P,P[:2]])
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];L=d[-1]
        if L<2:return
        u=np.arange(0,L,1.5);x,y=np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1]);k=max(4,int(L/46));T=lambda a:np.interp(u,np.linspace(0,L,k),s.r.normal(size=k)*a);x+=T(treme);y+=T(treme)
        e=esp*(1+T(.17))*(1 if fecha or not afina else np.clip(np.minimum(u,L-u)/(min(L*.35,60)),.18,1)**.7);m=np.zeros((s.h*z,s.w*z),'uint8')
        for a,b,r in zip(x,y,e):cv2.circle(m,(int(a*z*16),int(b*z*16)),max(8,int(r*z*8)),255,-1,cv2.LINE_AA,4)
        s._poe(cor,m.astype('float32')/255)
    def forma(s,P,cor,esp=6,mancha=None,beira=.16,luz=None,treme=.7):m=s._m(P);s.tinta(m,cor,mancha,beira,luz);esp and s.pena(P,esp,True,treme=treme);return m
    def hachura(s,m,ang=45,passo=11,esp=2.0,forca=.55,cor=TINTA): # riscos de sombra só dentro da máscara
        h,w=s.a.shape;y,x=np.mgrid[0:h,0:w].astype('float32')/s.z;a=math.radians(ang);v=(x*math.sin(a)+y*math.cos(a)+1.6*s.n)%passo;t=np.clip((esp/2+.5-np.abs(v-passo/2)),0,1)*np.clip(.62+.4*s.n,0,1);s._poe(cor,t*m*forca)
    def imagem(s,im,x,y,w,h,m=None): # cola uma figura (RGBA) dentro da folha
        q=np.array(im.convert('RGBA').resize((int(w*s.z),int(h*s.z)),Image.LANCZOS)).astype('float32');H,W=s.a.shape;X,Y=int(x*s.z),int(y*s.z);x0,y0,x1,y1=max(0,X),max(0,Y),min(W,X+q.shape[1]),min(H,Y+q.shape[0]);q=q[y0-Y:y1-Y,x0-X:x1-X];a=q[...,3:]/255
        if m is not None:a=a*m[y0:y1,x0:x1,None]
        s.c[y0:y1,x0:x1]=s.c[y0:y1,x0:x1]*(1-a)+q[...,:3]*a;s.a[y0:y1,x0:x1]+=a[...,0]*(1-s.a[y0:y1,x0:x1])
    def letra(s,t,x,y,tam,cor=TINTA,fonte='Bangers',borda=0,cb=(255,250,240),anc='mm',giro=0,m=None):
        f=ImageFont.truetype(f'{o}/fontes/{fonte}.ttf',int(tam*s.z));im=Image.new('RGBA',(s.w*s.z,s.h*s.z),(*cor,0));d=ImageDraw.Draw(im);d.text((x*s.z,y*s.z),t,font=f,fill=(*cor,255),anchor=anc,stroke_width=int(borda*s.z),stroke_fill=(*cb,255) if borda else None)
        if giro:im=im.rotate(giro,Image.BICUBIC,center=(x*s.z,y*s.z))
        q=np.array(im).astype('float32');a=q[...,3]/255;a=a*m if m is not None else a;s._poe(q[...,:3],a)
    def pronta(s,papel=.03): # devolve premultiplicada no tamanho final
        c=s.c*(1+papel*s.fino*.5)[...,None];x=np.dstack([np.clip(c,0,255)*s.a[...,None],s.a*255]);return cv2.resize(x,(s.w,s.h),interpolation=cv2.INTER_AREA).astype('float32') if s.z>1 else x.astype('float32')
def cola(tl,im,x,y,esc=1,giro=0,al=1,ex=1,ey=1,ancora=None): # põe a peça na tela com o centro (ou âncora) em x,y
    H,W=tl.shape[:2];h,w=im.shape[:2];ax,ay=ancora or (w/2,h/2);g=math.radians(giro);c,n=math.cos(g)*esc,math.sin(g)*esc;M=np.float32([[c*ex,-n*ey,x-c*ex*ax+n*ey*ay],[n*ex,c*ey,y-n*ex*ax-c*ey*ay]])
    k=np.array([[0,0,1],[w,0,1],[w,h,1],[0,h,1]])@M.T;x0,y0=max(0,int(k[:,0].min())-2),max(0,int(k[:,1].min())-2);x1,y1=min(W,int(k[:,0].max())+3),min(H,int(k[:,1].max())+3)
    if x1<=x0 or y1<=y0 or al<=0:return
    M[0,2]-=x0;M[1,2]-=y0;r=cv2.warpAffine(im,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if esc<.6 else cv2.INTER_LINEAR);r=np.clip(r,0,255)*al;q=tl[y0:y1,x0:x1];q*=1-r[...,3:]/255;q+=r[...,:3]
