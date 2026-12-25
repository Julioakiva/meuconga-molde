# Moça em peças: rosto (boca fechada/aberta) e uma dobra macia no pescoço, para a cabeça virar sem emenda
import sys,numpy as np,cv2
from PIL import Image
o=sys.argv[1] if len(sys.argv)>1 else '.'
A=np.array(Image.open(o+'/moca-original.png').convert('RGBA')).astype('float32');B=np.array(Image.open(o+'/moca-aberta-alinhada.png').convert('RGBA')).astype('float32');MH,MW=A.shape[:2]
yy,xx=np.mgrid[0:MH,0:MW].astype('float32')
def limpa(x): # tira o fiapo cinza-claro em volta dos cachos
    al=x[...,3];fora=(al<12).astype('uint8');d=cv2.distanceTransform(1-fora,cv2.DIST_L2,5);c=x[...,:3];mx,mn=c.max(2),c.min(2);L=c@np.array([.3,.59,.11],'float32')
    k=np.clip((11-d)/5,0,1)*np.clip((46-(mx-mn))/18,0,1)*np.clip((L-58)/30,0,1)*(yy<1700);alvo=np.array([66,46,37],'float32')*np.clip(L/120,.5,1.05)[...,None];return np.dstack([c*(1-k[...,None])+alvo*k[...,None],al])
A,B=limpa(A),limpa(B)
lab=lambda x:cv2.cvtColor((x[...,:3]*(x[...,3:]/255)+255*(1-x[...,3:]/255)).clip(0,255).astype('uint8'),cv2.COLOR_RGB2LAB).astype('float32')
d=cv2.GaussianBlur(np.sqrt(((lab(A)-lab(B))**2).sum(2)),(0,0),4)
zona=np.zeros((MH,MW),'uint8');cv2.fillPoly(zona,[np.array([(330,960),(420,1010),(560,1015),(650,1120),(730,1130),(745,1180),(690,1262),(676,1335),(560,1420),(470,1400),(440,1330),(360,1220),(300,1090),(296,1000)])],1)
m=((d>11)&(zona>0)).astype('uint8');n,L,st,_=cv2.connectedComponentsWithStats(m);m=(L==1+np.argmax(st[1:,4])).astype('uint8');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((61,61)));m=cv2.dilate(m,np.ones((15,15)))*zona;mk=cv2.GaussianBlur(m.astype('float32'),(0,0),5)[...,None]
AB=A*(1-mk)+B*mk;AB[...,3]=np.maximum(AB[...,3],A[...,3]*(1-mk[...,0]))
prem=lambda x:np.dstack([x[...,:3]*(x[...,3:]/255),x[...,3]]).clip(0,255).astype('float32')
MOCA=[prem(A),prem(AB)]
def nitido(x,q=.35):al=x[...,3:];s=x+(x-cv2.GaussianBlur(x,(0,0),1.5))*q;return np.dstack([np.clip(s[...,:3],0,al),al[...,0]]).astype('float32')
MOCA=[nitido(x) for x in MOCA]
PIV=(585.,1480.) # base do pescoço
def moca(boca,T,tam=(1080,1920),giro=0,dx=0,dy=0,resp=0,brow=0,cabelo=0,t=0):
    """desenha a moça: T = matriz desenho→tela (2x3); giro em graus só na cabeça; brow = sobrancelha sobe; cabelo = balanço dos cachos"""
    w,h=tam;q=4;Ti=cv2.invertAffineTransform(np.float32(T)).astype('float32');gy,gx=np.mgrid[0:h+q:q,0:w+q:q].astype('float32');X=Ti[0,0]*gx+Ti[0,1]*gy+Ti[0,2];Y=Ti[1,0]*gx+Ti[1,1]*gy+Ti[1,2]
    if resp:Y=MH-(MH-Y)/(1+resp)
    u=np.clip((1690-Y)/(1690-1330),0,1);p=u*u*(3-2*u);an=np.radians(giro)*p;c,s=np.cos(an),np.sin(an);x0,y0=X-PIV[0]-dx*p,Y-PIV[1]-dy*p;X2=PIV[0]+c*x0+s*y0;Y2=PIV[1]-s*x0+c*y0
    if cabelo:lado=np.clip((np.abs(X2-585)-300)/200,0,1)*np.clip((Y2-420)/200,0,1)*np.clip((1900-Y2)/200,0,1);X2=X2+cabelo*lado*np.sin(t*7.5+Y2/150+(X2>585)*1.9);Y2=Y2+.5*cabelo*lado*np.sin(t*6.1+Y2/110)
    if brow:
        for bx,by,sx in ((365,780,95),(595,775,115)):Y2=Y2+brow*np.exp(-((X2-bx)/sx)**2-((Y2-by)/46)**2)
    sobe=lambda z:cv2.warpAffine(z.astype('float32'),np.float32([[q,0,0],[0,q,0]]),(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    r=cv2.remap(MOCA[boca],sobe(X2),sobe(Y2),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);return r
if __name__=='__main__':
    P=Image.new('RGB',(1640,960),(20,20,20));f=np.full((1920,1080,3),(62,30,22),'float32')
    for i,(b,a) in enumerate([(0,dict()),(1,dict(giro=-3,brow=16,cabelo=5,t=.3)),(1,dict(giro=3,cabelo=5,t=.8))]):
        s=1080/MW*1.02;x=moca(b,[[s,0,540-s*562],[0,s,1920-s*MH+20]],**a);r=f*(1-x[...,3:]/255)+x[...,:3];P.paste(Image.fromarray(r.clip(0,255).astype('uint8')).resize((540,960),Image.LANCZOS),(i*550,0))
    P.save(o+'/moca-peca.jpg',quality=92)
    s=1.45;x=moca(1,[[s,0,540-s*480],[0,s,900-s*1050]],giro=-2);r=f*(1-x[...,3:]/255)+x[...,:3];Image.fromarray(r.clip(0,255).astype('uint8')).save(o+'/moca-perto.png')
