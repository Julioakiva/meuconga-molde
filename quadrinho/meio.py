# plano médio: tronco e rosto dos desenhos de corpo inteiro, ampliados, com boca que fala e cabeça que mexe
import numpy as np,cv2,math
from PIL import Image
import sys
o=sys.argv[1] if len(sys.argv)>1 else '.'
LARG,ALT=1080,1920;KM=3 # KM = pixels guardados por pixel do desenho
ler=lambda n:np.array(Image.open(f'{o}/amp/{n}.png').convert('RGBA')).astype('float32')
def _pl(p,W,H,s):m=np.zeros((H,W),'uint8');cv2.fillPoly(m,[np.round(np.array(p)*16).astype('int32')],255,cv2.LINE_AA,4);return cv2.GaussianBlur(m.astype('float32')/255,(0,0),s)[...,None]
def remenda(base,bo,q,qo,poly,s=5): # cola um pedaço ampliado (boca ou rosto) por cima do outro; bo, qo = canto de cada um no desenho
    b=base.copy();X,Y=(qo[0]-bo[0])*4,(qo[1]-bo[1])*4;h,w=q.shape[:2];m=_pl([((x-qo[0])*4,(y-qo[1])*4) for x,y in poly],w,h,s);z=b[Y:Y+h,X:X+w];z[:]=z*(1-m)+q*m;return b
_r=np.random.default_rng(4)
def fecha(a): # textura de papel e tamanho de uso
    h,w=a.shape[:2];g=cv2.resize(_r.normal(size=(h//5+1,w//5+1)).astype('float32'),(w,h),interpolation=cv2.INTER_CUBIC)+.8*cv2.resize(_r.normal(size=(h//2+1,w//2+1)).astype('float32'),(w,h),interpolation=cv2.INTER_LINEAR);c=a[...,:3]*(1+.017*g)[...,None]
    al=a[...,3:]/255;x=np.dstack([np.clip(c,0,255)*al,a[...,3]]);return np.clip(cv2.resize(x,(w*KM//4,h*KM//4),interpolation=cv2.INTER_AREA),0,255).round().astype('uint8')
class Meio:
    def __init__(s,bocas,orig,pts):s.im=[fecha(b) for b in bocas];s.o=orig;s.n=list(pts);s.p=np.array([complex(*pts[k]) for k in s.n])
    def desenha(s,b,z,foco,pos,mexe=None,cabeca=(0,0,0),piv=None,grupo=(),giro=0,alfa=1.7,balanco=0,t=0,cab_x=None):
        """z = pixels da tela por pixel do desenho; cabeca = (graus, dx, dy) aplicado aos pontos do grupo em volta de piv"""
        q=10;gy,gx=np.mgrid[0:ALT+q:q,0:LARG+q:q].astype('float64');V=((gx-pos[0])+1j*(gy-pos[1]))/z*np.exp(-1j*np.radians(giro))+complex(*foco);P=s.p.copy();g,dx,dy=cabeca
        for i,n in enumerate(s.n):
            if n in grupo:P[i]=(P[i]-complex(*piv))*np.exp(1j*np.radians(g))+complex(*piv)+dx+1j*dy
            if mexe and n in mexe:P[i]+=complex(*mexe[n])
        f=V.ravel();d=np.abs(P[None]-f[:,None])**2+1e-3;W=d**-alfa;Ws=W.sum(1);pc=(W@P)/Ws;qc=(W@s.p)/Ws;a=(W*np.conj(P[None]-pc[:,None])*(s.p[None]-qc[:,None])).sum(1);a/=np.abs(a)+1e-9;V=(a*(f-pc)+qc).reshape(V.shape)
        X,Y=V.real.copy(),V.imag.copy()
        if balanco and cab_x:lado=np.clip((np.abs(X-cab_x[0])-cab_x[1])/50,0,1)*np.clip((Y-130)/80,0,1)*np.clip((470-Y)/60,0,1);X+=balanco*lado*np.sin(t*7.5+Y/40+(X>cab_x[0])*1.9);Y+=.5*balanco*lado*np.sin(t*6.1+Y/30)
        M=lambda u:cv2.warpAffine(u.astype('float32'),np.float32([[q,0,0],[0,q,0]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        im=s.im[b];r=cv2.remap(im,M((X-s.o[0])*KM),M((Y-s.o[1])*KM),cv2.INTER_LINEAR if z<=KM else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT).astype('float32');return np.clip(r,0,255)
# ---------- moça ----------
BOCA=[(252,298),(300,288),(345,286),(392,300),(394,330),(380,362),(345,376),(300,376),(270,356),(254,326)]
ROSTO=[(262,215),(285,196),(330,186),(372,196),(394,226),(396,300),(384,340),(350,368),(318,372),(290,358),(268,330),(256,290),(255,250)]
g0=ler('moca-graca-f_60_60');G=[g0,remenda(g0,(60,60),ler('moca-graca-a_230_270'),(230,270),BOCA)]
an=ler('moca-anima-f_240_100');A0=remenda(g0,(60,60),an,(240,100),[(258,175),(290,150),(350,142),(388,165),(400,215),(400,300),(386,342),(352,372),(318,376),(288,362),(262,330),(251,290),(251,230)],7);AN=[A0,remenda(A0,(60,60),ler('moca-anima-a_230_270'),(230,270),BOCA)]
D0=remenda(g0,(60,60),ler('moca-anda-original_240_100'),(240,100),[(258,175),(290,150),(350,142),(388,165),(400,215),(400,300),(386,342),(352,372),(318,376),(288,362),(262,330),(251,290),(251,230)],7)
PTM=dict(topo=(345,85),testa=(320,190),queixo=(318,350),nuca=(440,300),cabE=(230,270),cabD=(530,290),cabB=(505,405),pesc=(365,400),ombE=(290,430),ombD=(480,420),cotE=(270,560),maoE=(110,700),cotD=(590,540),maoD=(630,720),peito=(380,520),cint=(420,680))
CABM=('topo','testa','queixo','nuca','cabE','cabD','cabB')
GRACA=Meio(G,(60,60),PTM);ANIMA=Meio(AN,(60,60),PTM);SUSTO=Meio([D0],(60,60),PTM)
def moca_meio(quem,b,z,foco,pos,g=0,dx=0,dy=0,t=0,cab=0,**k):return quem.desenha(b,z,foco,pos,cabeca=(g,dx,dy),piv=(360,392),grupo=CABM,balanco=cab,t=t,cab_x=(335,95),**k)
# ---------- Seu Zé ----------
z0=ler('ze-inteiro-olha-lado_100_50');RZ=[(318,172),(340,163),(372,153),(398,146),(408,150),(413,168),(416,190),(412,215),(404,240),(392,258),(372,262),(352,250),(338,232),(326,205)]
PTZ=dict(copa=(352,72),abaE=(290,190),abaD=(462,130),testa=(365,160),queixo=(378,275),orelha=(428,195),pesc=(385,300),ombE=(250,320),ombD=(530,330),maoC=(235,215),cotC=(150,430),peito=(380,480),cotD=(590,560),maoB=(610,700),cint=(380,680))
CABZ=('copa','abaE','abaD','testa','queixo','orelha')
LADO=Meio([z0],(100,50),PTZ);SERIO=Meio([remenda(z0,(100,50),ler('ze-inteiro-olha-serio_290_130'),(290,130),RZ,8)],(100,50),PTZ);NORMAL=Meio([remenda(z0,(100,50),ler('ze-inteiro_290_130'),(290,130),RZ,8)],(100,50),PTZ)
def ze_meio(quem,z,foco,pos,g=0,dx=0,dy=0,t=0,**k):return quem.desenha(0,z,foco,pos,cabeca=(g,dx,dy),piv=(385,298),grupo=CABZ,**k)
if __name__=='__main__':
    P=Image.new('RGB',(5*436,775));f=np.zeros((ALT,LARG,3),'float32');f[:]=(120,66,40)
    for i,x in enumerate((moca_meio(GRACA,0,2.75,(330,300),(540,760)),moca_meio(GRACA,1,2.75,(330,300),(540,760),g=-4,cab=3,t=1),moca_meio(ANIMA,0,2.75,(330,300),(540,760)),moca_meio(ANIMA,1,2.75,(330,300),(540,760),g=5),ze_meio(LADO,2.9,(370,230),(540,700),g=3))):
        r=f*(1-x[...,3:]/255)+x[...,:3];P.paste(Image.fromarray(r.clip(0,255).astype('uint8')).resize((430,764),Image.LANCZOS),(i*436,5))
    P.save(o+'/meio.jpg',quality=92)
