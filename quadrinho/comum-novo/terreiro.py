# terreiro em camadas: sala (sem a mesa), mesa recortada, sala desfocada e velas que tremem
import math,numpy as np,cv2
from PIL import Image
LARG,ALT=1080,1920
CHAMAS=[(322,501),(432,501),(305,558),(450,558),(377,577),(292,616),(464,616),(192,639),(564,638),(378,649),(325,682),(432,682)]
def _grande(x,q=.45):
    h,w=x.shape[:2];g=cv2.resize(x,(w*2,h*2),interpolation=cv2.INTER_LANCZOS4);return np.clip(g+(g-cv2.GaussianBlur(g,(0,0),1.6))*q,0,255)
class Terreiro:
    def __init__(s,o,arq='terreiro-original.png'):
        chao=arq!='terreiro-original.png';A=np.array(Image.open(o+'/'+arq).convert('RGB')).astype('float32');H,W=A.shape[:2];s.H,s.W=H,W;yy,xx=np.mgrid[0:H,0:W].astype('float32')
        i=np.arange(H-926);k=i%116;S=A.copy();S[926:]=S[926:] if chao else A[925-np.where(k<58,k,115-k)]*(1-.45*np.clip(i/110,0,1))[:,None,None] # a saia do congá e a parede continuam para baixo da mesa
        s.sala=_grande(S).round().astype('uint8')
        m=np.zeros((H*4,W*4),'uint8');cv2.fillPoly(m,[(np.array([(-4,1013),(0,1009),(79,931.5),(84,930.8),(668,930.8),(674,931.6),(757,1009.5),(760,1013),(760,1344),(-4,1344)])*4).round().astype('int32')],255);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('float32')
        tom=np.array([.99,.94,.86],'float32')*(1-.16*np.exp(-((yy-930)/48).clip(0,None)))[...,None];M=_grande(A*tom);al=np.clip(cv2.resize(m,(W*2,H*2),interpolation=cv2.INTER_CUBIC),0,255);s.mesa=np.dstack([M*(al[...,None]/255),al]).round().astype('uint8')
        s.desf=cv2.GaussianBlur(S,(0,0),4.6).round().astype('uint8')
        def luz(rs,inten,disco):
            G=[]
            for g in range(3):
                z=np.zeros((H,W),'float32')
                for j,(x,y) in enumerate(CHAMAS):
                    if j%3!=g:continue
                    f=.62 if j>=10 else 1;d=np.hypot(xx-x,(yy-y)*(1 if disco else .85))
                    z=np.maximum(z,f*np.clip((rs+.9-d)/1.8,0,1)*(.80+.20*np.clip(d/rs,0,1))) if disco else z+f*np.exp(-(d/rs)**2)
                G.append(np.clip(z*inten*255,0,255).round().astype('uint8'))
            return np.dstack(G)
        s.halo=luz(30,.62,False);s.bola=luz(8.6,.92,True)
    @staticmethod
    def treme(t):return [1+.13*math.sin(t*8.7+k*2.1)+.09*math.sin(t*14.9+k*4.3)+.05*math.sin(t*23.1+k*1.7) for k in range(3)]
    def fundo(s,tl,t,z,foco,pos=(540,860),nitido=False,luz=1,tinta=None):
        "z = quantos pixels da tela por pixel do desenho; foco = ponto do desenho que cai em pos"
        T=lambda k:np.float32([[z/k,0,pos[0]-z*foco[0]],[0,z/k,pos[1]-z*foco[1]]]);im=s.sala if nitido else s.desf
        tl[:]=cv2.warpAffine(im,T(2 if nitido else 1),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);tl*=luz*(np.array(tinta,'float32') if tinta else 1)
        g=cv2.warpAffine(s.halo if nitido else s.bola,T(1),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT).astype('float32')@np.array(s.treme(t),'float32')
        g=g[...,None]*(1/255);cor=np.array([255,176,84] if nitido else [255,206,128],'float32')*(np.array(tinta,'float32')**.5 if tinta else 1)
        if nitido:tl+=g*cor*.62
        else:tl*=1-g*.88;tl+=g*cor
        np.clip(tl,0,255,out=tl)
    def mesa_(s,tl,poe,z,foco,pos,sombras=()):
        x=cv2.warpAffine(s.mesa,np.float32([[z/2,0,pos[0]-z*foco[0]],[0,z/2,pos[1]-z*foco[1]]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        y0=int(pos[1]+z*(929-foco[1]));h=240;yy,xx=np.mgrid[0:h,0:LARG].astype('float32');q=np.ones((h,LARG),'float32')
        for cx,larg,f in sombras:q*=1-f*np.exp(-((xx-cx)/larg)**4)*np.exp(-(yy/120)**2) # sombra de cada um caindo sobre a mesa
        x=x.astype('float32');x[y0:y0+h,:,:3]*=q[...,None];poe(tl,x)
