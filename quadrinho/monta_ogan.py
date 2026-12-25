# monta os quatro desenhos do Ogã: braço A ou braço B, boca fechada ou aberta (o corpo e o rosto são sempre os mesmos, para nada tremer)
import sys,numpy as np,cv2
from PIL import Image
o=sys.argv[1];sys.path.insert(0,o)
from meio import ler,remenda
OC=(40,100);A=ler('ogan-canta_60_100');A=np.pad(A,((0,0),(80,0),(0,0)));B=ler('ogan-troca_40_100');F=ler('ogan-fecha_240_120')
CORPO=[(250,255),(258,185),(290,142),(345,126),(410,146),(436,195),(448,280),(438,360),(420,384),(470,425),(478,560),(440,602),(330,602),(292,560),(286,450),(282,385),(284,335),(256,292)] # rosto, pescoço, guia e meio da blusa
BOCA=[(350,286),(372,272),(402,268),(428,276),(446,292),(446,345),(430,374),(396,386),(360,374),(336,348),(330,312)] # boca e barba
def cola(base,q,qo,poly,s=5): # cola por cima, transparência junto
    r=np.dstack([base[...,:3]*base[...,3:]/255,base[...,3]]);p=np.dstack([q[...,:3]*q[...,3:]/255,q[...,3]]);r=remenda(r,OC,p,qo,poly,s);al=np.maximum(r[...,3:],1e-3);return np.dstack([np.clip(r[...,:3]*255/al,0,255),r[...,3]]).astype('float32')
B=cola(B,A,OC,CORPO,7);L=[cola(A,F,(240,120),BOCA),A,cola(B,F,(240,120),BOCA),B]
for n,x in zip(('Af','Aa','Bf','Ba'),L):Image.fromarray(np.clip(x,0,255).round().astype('uint8')).save(f'{o}/amp/ogan-{n}_40_100.png',compress_level=2)
# antebraço levantado do braço B em camada separada: gira inteiro em volta do cotovelo, sem entortar a mão
ANTE=[(52,640),(56,560),(90,470),(70,400),(66,330),(78,286),(130,284),(150,330),(176,326),(190,350),(184,392),(168,436),(160,452),(155,476),(149.5,520),(154,556),(159,580),(172,602),(177,618),(172,634),(158,662),(128,678),(90,676),(62,664)]
m=np.zeros(B.shape[:2],'uint8');cv2.fillPoly(m,[np.array([((x-40)*4,(y-100)*4) for x,y in ANTE],'int32')],255,cv2.LINE_AA);m=cv2.GaussianBlur(m,(0,0),1.2).astype('float32')[...,None]/255
al=B[...,3:]/255;braco=np.dstack([B[...,:3],B[...,3:]*m]);Image.fromarray(braco.clip(0,255).round().astype('uint8')).save(f'{o}/amp/ogan-braco_40_100.png',compress_level=2)
borda=(cv2.dilate(m,np.ones((9,9)))-m[...,0])[...,None].clip(0,1);borda[(600-100)*4:]=0 # traço de nanquim onde o braço tapava a manga
for n,x in (('Bf',L[2]),('Ba',B)):y=np.dstack([x[...,:3]*(1-borda*.95)+np.array([20,12,10],'float32')*borda*.95,x[...,3:]*(1-m)]);Image.fromarray(y.clip(0,255).round().astype('uint8')).save(f'{o}/amp/ogan-{n}_40_100.png',compress_level=2)
P=Image.new('RGB',(4*520,1000),(150,75,45))
for i,x in enumerate(L):
    c=Image.fromarray(np.clip(x,0,255).round().astype('uint8')).crop((0,80,2640,2640));c=c.resize((515,int(515*c.height/c.width)),Image.LANCZOS);P.paste(c,(i*520,0),c);c=Image.fromarray(np.clip(x,0,255).round().astype('uint8')).crop(((250-40)*4,(130-100)*4,(450-40)*4,(400-100)*4)).resize((350,472),Image.LANCZOS);P.paste(c,(i*520+80,515),c)
P.save(o+'/ogan-4.jpg',quality=92)
