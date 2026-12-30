# braço da moça com a queimadura de arruda + sol (vermelho e depois bolhinhas), pintado por cima do desenho dela: discreto, sem susto
import numpy as np,cv2,os,math
o=os.path.dirname(os.path.abspath(__file__));z=np.load(o+'/desenhos/moca.npz');a=z['arranca0'].astype('float32');H,L=a.shape[:2];K=L/640.
al=a[...,3:]/255;cor=np.where(al>.02,a[...,:3]/np.maximum(al,.02),0).clip(0,255);lab=cv2.cvtColor((cor/255).astype('float32'),cv2.COLOR_RGB2LAB)
pele=((lab[...,1]>9)&(lab[...,2]>12)&(lab[...,0]>34)&(al[...,0]>.6)).astype('uint8');B=np.zeros((H,L),'uint8');cv2.fillPoly(B,[np.round(np.array([(66,700),(90,620),(130,545),(170,540),(200,590),(186,640),(176,690),(250,668),(286,664),(318,700),(330,742),(270,770),(160,796),(70,786)])*K).astype('int32')],1);pele=cv2.erode(cv2.morphologyEx(pele&B,cv2.MORPH_CLOSE,np.ones((9,9),'uint8')),np.ones((7,7),'uint8'))
r=np.random.default_rng(7);yy,xx=np.mgrid[0:H,0:L].astype('float32');n=cv2.resize(r.normal(size=(H//26+2,L//26+2)).astype('float32'),(L,H),interpolation=cv2.INTER_CUBIC)*.55+cv2.resize(r.normal(size=(H//9+2,L//9+2)).astype('float32'),(L,H),interpolation=cv2.INTER_CUBIC)*.30
M=np.full((H,L),-9.,'float32')
for x,y,w,h,g in((132,610,17,40,24),(118,668,20,30,14),(110,726,28,20,-14),(158,742,30,15,-8),(212,722,36,15,-14),(268,706,24,14,-12),(148,662,9,20,18),(186,764,20,8,-8),(236,748,16,8,-12),(150,574,10,16,30)): # manchas alongadas, como respingo
    c,s=math.cos(math.radians(g)),math.sin(math.radians(g));u=(xx-x*K)*c+(yy-y*K)*s;v=-(xx-x*K)*s+(yy-y*K)*c;M=np.maximum(M,1-np.sqrt((u/(w*K))**2+(v/(h*K))**2)+.20*n)
m=np.clip(M*5+.5,0,1)*cv2.GaussianBlur(pele.astype('float32'),(0,0),1.5);bo=np.clip(1-np.abs(M*6-.35),0,1)*m
def pinta(f,bolha):
    c=cor*(1-m[...,None]*f)+cor*np.array((1.0,.66,.58),'float32')*m[...,None]*f;c*=1-(bo*.30*f)[...,None]*np.array((.5,1,1),'float32')
    if bolha:
        for x,y,q in((112,722,8.5),(128,732,6),(160,741,7.5),(178,745,5.5),(214,722,8),(232,718,5.5),(122,664,6.5),(133,612,7),(140,598,5),(266,706,6)):
            X,Y,R=int(x*K),int(y*K),int(q*K);p=np.zeros((H,L),'uint8');cv2.ellipse(p,(X,Y),(R,int(R*.86)),-15,0,360,255,-1,cv2.LINE_AA);p_=cv2.GaussianBlur(p,(0,0),1).astype('float32')[...,None]/255;c=c*(1-p_*.78)+np.array((250,196,170),'float32')*p_*.78;cv2.ellipse(c,(X,Y),(R,int(R*.86)),-15,0,360,(128,50,40),max(2,int(K*1.1)),cv2.LINE_AA);cv2.ellipse(c,(int(X-R*.30),int(Y-R*.32)),(max(2,int(R*.28)),max(2,int(R*.18))),-30,0,360,(255,250,244),-1,cv2.LINE_AA)
    return np.clip(np.dstack([c*al,a[...,3]]),0,255).round().astype('uint8')
V=pinta(1.,False);P=pinta(1.,True);np.savez(o+'/braco.npz',limpo=z['arranca0'],verm=V,bolha=P)
f=lambda q:cv2.resize((q[...,:3].astype('float32')+np.array((150,110,170),'float32')*(1-q[...,3:].astype('float32')/255)).clip(0,255).astype('uint8')[1080:1860,120:1100],None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA);cv2.imwrite(o+'/ver/braco.jpg',np.hstack([f(z['arranca0']),f(V),f(P)])[...,::-1],[1,90]);print('ok',int(pele.sum()),round(float(m.max()),2))
