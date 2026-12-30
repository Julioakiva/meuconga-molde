# o médium (em pé, agachado) e o Exu Tranca Rua (de perto com três bocas, de corpo inteiro com a capa)
import sys,os,math,numpy as np,cv2
from PIL import Image
o=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,o)
from comum import *
from comum import Meio,_pl
from figura import Figura,brilho_volta
from terreiro import Terreiro
exec('\n'.join(l for l in open(o+'/abertura.py',encoding='utf8').read().split('\n') if l.startswith(('PA=','PB=','PZ=','P1=','P2='))))
ler=lambda n:np.array(Image.open(f'{o}/amp/{n}.png').convert('RGBA')).astype('float32')
AG=[Figura(o+f'/medium-agacha{k}.png',q) for k,q in((1,P1),(2,P2),(3,P3))];MA=Figura(o+'/medium-original.png',PA);MB=Figura(o+'/medium-gira-original.png',PB);AGP=Meio([ler('medium-agacha3_50_370')],(50,370),P3);TC=Terreiro(o,'terreiro-chao.png')
def tinge(x,luz):
    if luz is not None:x[...,:3]*=np.array(luz,'float32')
    return np.clip(x,0,255)
def agacha(tl,k,z,pos,t,tr=1.,luz=None,giro=0): # pos = onde os pés pisam; tr = quanto treme
    b=math.sin(t*88)*5.2*tr+math.sin(t*131+1)*2.6*tr;r=math.sin(t*5.2);m=dict(topo=(b*1.1,-2*r+3*math.sin(t*97)*tr),testa=(b*.8,-2*r),queixo=(b*.5,-1.5*r),gola=(0,-3*r),ombE=(b*.5-2*r,-5*r+b*.7),ombD=(b*.5+2*r,-5*r-b*.7),cotE=(-5*tr+b*.9,-3*r),cotD=(5*tr+b*.9,-3*r),peito=(0,-4*r),joeE=(-4*tr+b*.35,0),joeD=(4*tr+b*.35,0))
    pes(tl,pos[0],pos[1]+6*z,300*z,46*z,.52);poe(tl,tinge(AG[k].desenha(z,(378,1222),pos,m,giro=giro),luz))
def inteiro(F,z,pos,t,m=None,giro=0,alto=1262):return F.desenha(z,(378,alto),pos,m or {},giro=giro)
# ---------- Exu ----------
TR='/tmp/claude-0/s/549310663634/scratchpad/trancarua';_CA=TR+'/cache/'
class Bo(Meio):
    def __init__(s,ims,orig,pts):s.im=ims;s.o=orig;s.n=list(pts);s.p=np.array([complex(*pts[k]) for k in s.n])
guarda=lambda n,f:np.load(_CA+n+'.npy');Boneco=Bo;AQ=TR
_t=open(TR+'/pecas_tr.py',encoding='utf8').read().split('\n')
def _pega(n):
    j=next(j for j,l in enumerate(_t) if l.startswith(f'def {n}('));k=j+1
    while k<len(_t) and _t[k].startswith(' '):k+=1
    return '\n'.join(_t[j:k])
exec('\n'.join(l for l in _t if l.startswith(('PTE=','PTA=','CABX=','ABA=','PTC='))))
for _n in('exu_pe','exu_capa'):exec(_pega(_n))
def _fala(n): # o sorriso aberto vira boca de quem fala: queixo sobe um pouco e os cantos fecham
    p=f'{o}/cache/fala-{n}.npy'
    if not os.path.exists(p):
        a=np.load(f'{_CA}perto-exu-ri-{n}.npy');h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w].astype('float32');x/=KM;y=y/KM+60;lado=np.clip(1-(np.abs(x-440)-165)/70,0,1);lado=lado*lado*(3-2*lado)
        s=np.interp(y.ravel(),[0,786,806,826,930,1010,1500],[0,0,8,17,17,0,0]).reshape(y.shape).astype('float32')*lado;g=np.exp(-(((x-440)/96)**2+((y-808)/52)**2));sx=x+(x-440)*.17*g;sy=y+s;np.save(p,cv2.remap(a,(sx*KM).astype('float32'),((sy-60)*KM).astype('float32'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT))
    return np.load(p)
EP=Bo([np.load(_CA+'perto-exu-perto-tudo.npy'),_fala('tudo'),np.load(_CA+'perto-exu-ri-tudo.npy'),np.load(_CA+'perto-exu-perto-rosto.npy'),_fala('rosto'),np.load(_CA+'perto-exu-ri-rosto.npy'),np.load(_CA+'perto-exu-perto-chapeu.npy')],(0,60),PTC)
def exu_perto(b,z,foco,pos,h=0,g=0,dy=0,giro=0): # b = 0 fechada, 1 falando, 2 rindo; h = 1 cartola cobrindo os olhos
    C=dict(cabeca=(g-1.5*h,0,dy+24*h),piv=(400,985),grupo=CABC,giro=giro)
    if h<.012:return EP.desenha(b,z,foco,pos,**C)
    r=EP.desenha(3+b,z,foco,pos,**C);d=128*h*z;c=EP.desenha(6,z,foco,(pos[0]-4*h*z,pos[1]+d),**C);s=cv2.GaussianBlur(cv2.warpAffine(c[...,3],np.float32([[1,0,0],[0,1,30*z]]),(LARG,ALT)),(0,0),9*z)/255*.62;r[...,:3]*=(1-s)[...,None];return c+r*(1-c[...,3:]/255)
# ---------- a mão do Ogã com o antebraço ----------
_MP=[(833,690),(845,693),(850,705),(846,722),(853,732),(866,736),(875,745),(878,762),(887,772),(891,786),(895,798),(899,812),(897,826),(907,843),(921,862),(930,885),(932,905),(928,935),(918,958),(904,975),(885,983),(868,979),(845,971),(822,959),(809,940),(803,920),(801,900),(802,876),(806,851),(808,842),(798,839),(785,831),(778,820),(765,816),(757,807),(748,799),(745,785),(750,771),(762,762),(778,757),(785,747),(797,734),(803,724),(808,711),(813,699),(822,691)]
def _mao():
    a=np.load(o+'/desenhos/oga.npz')['grita0'];K=1.7;x0,y0,x1,y1=735,680,945,995;c=a[int(y0*K):int(y1*K),int(x0*K):int(x1*K)].astype('float32');h,w=c.shape[:2];m=np.zeros((h*4,w*4),'uint8');cv2.fillPoly(m,[np.round((np.array(_MP,float)-[x0,y0])*K*4).astype('int32')],255);m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype('float32')/255;claro=((c[...,:3].min(2)>150)&(c[...,3]>0)).astype('uint8');perto=(cv2.distanceTransform((m>.5).astype('uint8'),cv2.DIST_L2,5)<16).astype('uint8');k=cv2.dilate(claro*perto,np.ones((3,3),'uint8'));m=m*(1-cv2.GaussianBlur(k.astype('float32'),(0,0),.7));x=c*m[...,None];k=cv2.dilate((m>.5).astype('uint8'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)));k=cv2.GaussianBlur(k.astype('float32'),(0,0),1.0).clip(0,1);r=np.dstack([np.float32([24,14,11])*k[...,None],k*255]);return x+r*(1-x[...,3:]/255) # contorno de nanquim em volta
MAO=_mao();MAOC=((822-735)*1.7,(790-680)*1.7) # centro do punho no recorte
