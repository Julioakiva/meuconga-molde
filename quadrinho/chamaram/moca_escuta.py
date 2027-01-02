# a moça com a mão em concha na orelha (desenho dele): recorta, encaixa a boca aberta na fechada e faz os olhos fechados
# python3 moca_escuta.py <1|3>   (1 = teste rápido com o desenho original; 3 = o ampliado)
import sys,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';O=S+'chamaram/desenhos/';sys.path.insert(0,S+'copo');sys.path.insert(0,S+'pipoca')
from PIL import Image
import flow,olhos as OL
K=int(sys.argv[1]);CORTE=dict(moca0=(130,90,850,1125),moca1=(1118,90,1838,1125));ss=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
if K==1:
    q=cv2.imread('/home/user/meuconga-molde/trabalho/elenco-quadrinho/chamaram-nome/moca-escuta.jpg')[...,::-1];I=[q[y0:y1,x0:x1].copy() for x0,y0,x1,y1 in CORTE.values()]
else:I=[np.load(O+f'moca{j}-3x.npy') for j in(0,1)]
R=[flow.recorta(Image.fromarray(a)) for a in I]
A,B=[r[0].astype('float32') for r in R];a0,a1=[r[1].astype('float32') for r in R];H,W=a0.shape
# ---- encaixa o rosto da segunda no da primeira: só os pontos do rosto e do cabelo contam
def pontos(x):g=cv2.cvtColor(x.round().clip(0,255).astype('uint8'),cv2.COLOR_RGB2GRAY);m=np.zeros(g.shape,'uint8');cv2.rectangle(m,(int(170*K),int(20*K)),(int(520*K),int(330*K)),255,-1);return cv2.SIFT_create(5000).detectAndCompute(g,m)
p,q=pontos(A),pontos(B);mt=[m for m,n in cv2.BFMatcher().knnMatch(p[1],q[1],k=2) if m.distance<.72*n.distance];P,Q=np.float32([p[0][m.queryIdx].pt for m in mt]),np.float32([q[0][m.trainIdx].pt for m in mt]);M,ins=cv2.estimateAffinePartial2D(Q,P,ransacReprojThreshold=2.2*K)
print('pontos',len(mt),'certos',int(ins.sum()),'escala',round(float(np.hypot(M[0,0],M[1,0])),4),'giro',round(float(np.degrees(np.arctan2(M[1,0],M[0,0]))),2),'anda',M[:,2].round(1))
B2=cv2.warpAffine(B,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);b2=np.clip(cv2.warpAffine(a1,M,(W,H),flags=cv2.INTER_LINEAR),0,1)
np.savez(O+f'_alinha{K}.npz',A=A.round().clip(0,255).astype('uint8'),B=B2.round().clip(0,255).astype('uint8'),a=(a0*255).round().astype('uint8'),b=(b2*255).round().astype('uint8'))
d=np.abs(cv2.GaussianBlur(A,(0,0),1.2*K)-cv2.GaussianBlur(B2,(0,0),1.2*K)).max(2)*np.maximum(a0,b2)
def ver(c,a,cor=(150,60,140)):return c*a[...,None]+np.array(cor,'float32')*(1-a[...,None])
v=np.hstack([ver(A,a0),ver(B2,b2),np.repeat(np.clip(d*3,0,255)[...,None],3,2)]);cv2.imwrite(S+'chamaram/ver/moca-alinha.jpg',cv2.resize(v.clip(0,255).astype('uint8')[...,::-1],None,fx=.62/K*1.0,fy=.62/K*1.0,interpolation=cv2.INTER_AREA),[1,90]);print('ok')
