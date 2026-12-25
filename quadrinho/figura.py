# figura de corpo inteiro que se dobra: pontos do corpo (cabeça, ombro, mão, joelho…) puxam o desenho sem quebrar o traço
import numpy as np,cv2
from PIL import Image
LARG,ALT=1080,1920
def premult(im,k=2,q=.45):
    a=np.array(im.convert('RGBA')).astype('float32');al=a[...,3:]/255;x=np.dstack([a[...,:3]*al,a[...,3]]);h,w=x.shape[:2]
    g=cv2.resize(x,(w*k,h*k),interpolation=cv2.INTER_LANCZOS4);s=g+(g-cv2.GaussianBlur(g,(0,0),1.6))*q;A=np.clip(g[...,3],0,255);return np.dstack([np.clip(s[...,:3],0,A[...,None]),A]).round().astype('uint8')
class Figura:
    def __init__(s,arq,pts):s.im=premult(Image.open(arq));s.K=2;s.h,s.w=s.im.shape[0]//2,s.im.shape[1]//2;s.n=list(pts);s.p=np.array([complex(*pts[k]) for k in s.n])
    def desenha(s,z,foco,pos,mexe=None,alfa=1.6,tam=(LARG,ALT),giro=0):
        """z = tamanho; o ponto 'foco' do desenho cai em 'pos' na tela; mexe = {ponto:(dx,dy)} em pixels do desenho; giro em graus em volta do foco"""
        w,h=tam;q=10;gy,gx=np.mgrid[0:h+q:q,0:w+q:q].astype('float64');V=((gx-pos[0])+1j*(gy-pos[1]))/z*np.exp(-1j*np.radians(giro))+complex(*foco)
        if mexe:
            P=s.p+np.array([complex(*mexe.get(k,(0,0))) for k in s.n]);f=V.ravel();d=np.abs(P[None]-f[:,None])**2+1e-3;W=d**-alfa;Ws=W.sum(1);pc=(W@P)/Ws;qc=(W@s.p)/Ws;a=(W*np.conj(P[None]-pc[:,None])*(s.p[None]-qc[:,None])).sum(1);a/=np.abs(a)+1e-9;V=(a*(f-pc)+qc).reshape(V.shape)
        M=lambda u:cv2.warpAffine(u.astype('float32'),np.float32([[q,0,0],[0,q,0]]),(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        return cv2.remap(s.im,M(V.real*s.K+.5),M(V.imag*s.K+.5),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT).astype('float32')
def brilho_volta(x,r=46): # luz em volta da figura
    a=cv2.resize(x[...,3],(270,480),interpolation=cv2.INTER_AREA);return np.clip(cv2.resize(cv2.GaussianBlur(cv2.dilate(a,np.ones((5,5))),(0,0),r/4),(LARG,ALT),interpolation=cv2.INTER_LINEAR)/255,0,1)
def nuvem(seed,h=512,w=512): # mancha de aguada que se repete sem emenda
    r=np.random.default_rng(seed);o=np.zeros((h,w),'float32');a=1
    for s in (96,48,24,12,6):
        n=r.random((h,w)).astype('float32');n=np.fft.ifft2(np.fft.fft2(n)*np.exp(-2*(np.pi*s)**2*((np.fft.fftfreq(h)[:,None])**2+(np.fft.fftfreq(w)[None])**2))).real.astype('float32');n=(n-n.mean())/n.std();o+=a*n;a*=.62
    o=(o-o.mean())/o.std();return o
