# expressões do Seu Zé de perto: olhar que muda de lado e sobrancelhas que sobem e descem
import numpy as np,cv2
import base as B
K=B.K;h,w=B.CAB[0,0].shape[:2];gy,gx=np.mgrid[0:h,0:w].astype('float32');X0,Y0=gx/K,gy/K
def ramp(x,a,b,c,d):return np.clip((x-a)/(b-a),0,1)*np.clip((d-x)/(d-c),0,1)
sv=lambda u:u*u*(3-2*u)
def campo(olho=0,frente=(0,0,0),fundo=(0,0,0),testa=0):
    """olho = quanto a íris anda para a direita; frente/fundo = quanto cada sobrancelha sobe na ponta de fora, no meio e na ponta de dentro"""
    X,Y=X0.copy(),Y0.copy()
    if olho:
        for (a,b,c,d),(y0,y1,y2,y3),f in (((354,388,414,433),(549,556,578,584),1),((503,527,549,570),(562,569,588,594),.86)):
            sob=0;m=sv(ramp(X0,a,b,c,d))*sv(ramp(Y0,y0,y1,y2,y3));X-=olho*f*m
    for (xs,yc,al,pts) in ((np.array([330,395,462]),np.array([508,506,522]),30,frente),(np.array([515,560,600]),np.array([536,522,524]),24,fundo)):
        if any(pts):
            q=np.interp(X0,xs,pts).astype('float32');c=np.interp(X0,xs,yc).astype('float32');lado=np.clip((X0-(xs[0]-34))/34,0,1)*np.clip((xs[-1]+26-X0)/26,0,1);u=Y0-(c-q*.5);v=np.where(u<0,np.exp(-(np.abs(u)/al)**2.4),np.exp(-(np.abs(u)/(al*.80))**2.4));Y+=q*sv(lado)*v
    return X*K,Y*K
def muda(im,c):
    y0,y1,x0,x1=440*K,620*K,290*K,650*K;r=im.copy();r[y0:y1,x0:x1]=cv2.remap(im,c[0][y0:y1,x0:x1].astype('float32'),c[1][y0:y1,x0:x1].astype('float32'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);return r
EXP={'lado':dict(olho=17),'desc':dict(olho=17,frente=(9,15,3),fundo=(-5,-8,-9)),'serio':dict(olho=15,frente=(-3,-5,-8),fundo=(-3,-5,-7)),'mole':dict(olho=0,frente=(-2,-6,-3),fundo=(-2,-5,-3)),'moleL':dict(olho=17,frente=(-2,-6,-3),fundo=(-2,-5,-3)),'terno':dict(olho=17,frente=(0,3,8),fundo=(0,3,7))}
CABE={'normal':B.CAB}
def faz(n,lids=(0,.5,1)):
    if n not in CABE:c=campo(**EXP[n]);CABE[n]={(b,l):muda(B.CAB[b,l],c) for b in (0,1) for l in lids}
def ze(tl,boca,lid,s,foco,pos,giro=0,dy=0,resp=1,exp='normal'):
    "igual ao base.ze, mas com expressão"
    if exp=='normal':return B.ze(tl,boca,lid,s,foco,pos,giro,dy,resp)
    ant=B.CAB
    try:B.CAB=CABE[exp];B.ze(tl,boca,lid,s,foco,pos,giro,dy,resp)
    finally:B.CAB=ant
if __name__=='__main__':
    from PIL import Image
    L=[('normal',0,0),('lado',0,1),('desc',0,0),('desc',.5,1),('serio',0,1),('moleL',.5,0),('mole',.5,0),('terno',0,0)];[faz(n) for n,_,_ in L if n!='normal'];P=Image.new('RGB',(4*440,2*440))
    for i,(n,l,b) in enumerate(L):
        tl=np.zeros((1920,1080,3),'float32');tl[:]=(120,66,40);ze(tl,b,l,2.0,(450,600),(540,860),exp=n);P.paste(Image.fromarray(tl[330:1410].clip(0,255).astype('uint8')).resize((436,436),Image.LANCZOS),((i%4)*440,(i//4)*440))
    P.save(B.Z.o+'/expressoes.jpg',quality=93)
