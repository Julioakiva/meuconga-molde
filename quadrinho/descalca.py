# troca os tênis pelos pés descalços (desenho novo do dono do canal, com fundo preto): python3 descalca.py <pasta>
import sys,numpy as np,cv2
from PIL import Image
o=sys.argv[1];N=np.array(Image.open(o+'/moca-descalca-original.png').convert('RGB')).astype('float32');O=np.array(Image.open(o+'/moca-anda-original.png').convert('RGBA')).astype('float32');H,W=O.shape[:2]
ab=np.zeros((H,W),bool);ab[1058:,60:300]=1;ab[1050:,540:720]=1 # janelas dos dois pés
r,g,b=[O[...,k] for k in range(3)];azul=((b>r+8)&(b>60)&(O[...,3]>120)).astype('uint8');azul=cv2.morphologyEx(azul,cv2.MORPH_CLOSE,np.ones((9,9),'uint8'))
n,L,E,_=cv2.connectedComponentsWithStats(azul);J=(L==1+int(np.argmax(E[1:,4]))).astype('uint8') # a calça
K=lambda d:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*d+1,2*d+1))
J=cv2.GaussianBlur(cv2.dilate(J,K(4)).astype('float32'),(0,0),.8)
R,G,B=[N[...,k] for k in range(3)];pele=((R>74)&(R>B+16)&ab).astype('uint8');pele=cv2.morphologyEx(pele,cv2.MORPH_CLOSE,K(4));n,L,E,_=cv2.connectedComponentsWithStats(pele);pe=np.isin(L,[k for k in range(1,n) if E[k,4]>900]).astype('uint8')
c,_=cv2.findContours(pe,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cheio=np.zeros_like(pe);cv2.drawContours(cheio,c,-1,1,-1) # sem buracos entre os dedos
G4=lambda m,d:cv2.resize(cv2.GaussianBlur(cv2.dilate(cv2.resize(m*255,(W*4,H*4),interpolation=cv2.INTER_CUBIC),K(d)).astype('float32'),(0,0),2.6),(W,H),interpolation=cv2.INTER_AREA)/255
dentro=G4(cheio,1).clip(0,1);fora=G4(cheio,11).clip(0,1) # traço preto de uns 2,5 pontos em volta
cor=N*dentro[...,None]+np.array([22,13,10],'float32')*(1-dentro[...,None]);alfa=fora
ab_=cv2.GaussianBlur(ab.astype('float32'),(0,0),.8);aO=O[...,3]/255;pO=O[...,:3]*aO[...,None];pN=cor*alfa[...,None]
j=J[...,None];cJ=pO*j;aJ=aO*J;cP=cJ+pN*(1-aJ[...,None]);aP=aJ+alfa*(1-aJ);m=ab_[...,None];p=pO*(1-m)+cP*m;a=aO*(1-ab_)+aP*ab_
z=np.dstack([np.where(a[...,None]>1e-3,p/np.maximum(a,1e-3)[...,None],0),a*255]).clip(0,255).round().astype('uint8');Image.fromarray(z).save(o+'/moca-anda-descalca.png')
v=Image.new('RGBA',(W,H),(150,92,60,255));v.alpha_composite(Image.fromarray(z));A=v.convert('RGB').crop((70,1030,310,1290)).resize((960,1040),Image.LANCZOS);C=v.convert('RGB').crop((520,1030,700,1290)).resize((720,1040),Image.LANCZOS);T=Image.new('RGB',(1690,1040));T.paste(A,(0,0));T.paste(C,(970,0));T.save(o+'/pes2.jpg',quality=92)
