# junta as duas tias num corpo só: a boca fechada da tia0 entra no rosto da tia1 (mesma pose, sem pulo)
import numpy as np,cv2
from PIL import Image
S='/tmp/claude-0/s/549310663634/scratchpad/';A=[np.load(S+f'sab/novos/tia{k}-4x.npz') for k in(0,1)];C=[z['C'].astype('float32') for z in A];a=[z['a'].astype('float32') for z in A]
g=[cv2.cvtColor(np.clip(c,0,255).astype('uint8'),cv2.COLOR_RGB2GRAY) for c in C]
f=cv2.SIFT_create(6000);R=[]
for k in(0,1):
    m=np.zeros(g[k].shape,'uint8');m[560:960,360:800]=255;R.append(f.detectAndCompute(g[k],m))
M=cv2.BFMatcher().knnMatch(R[0][1],R[1][1],k=2);G=[p for p,q in M if p.distance<.78*q.distance]
P=np.float32([R[0][0][p.queryIdx].pt for p in G]);Q=np.float32([R[1][0][p.trainIdx].pt for p in G]);H,ok=cv2.estimateAffinePartial2D(P,Q,method=cv2.RANSAC,ransacReprojThreshold=5)
print('pares',len(G),'bons',int(ok.sum()),'escala',round(float(np.hypot(H[0,0],H[1,0])),3),'giro',round(float(np.degrees(np.arctan2(H[1,0],H[0,0]))),2),'desloca',H[:,2].round(1))
T=cv2.warpAffine(C[0],H,(1152,2048),flags=cv2.INTER_CUBIC);np.save(S+'guia/ver/H.npy',H)
q=np.hstack([C[0][520:1010,330:830],T[520:1010,330:830],C[1][520:1010,330:830]]);Image.fromarray(np.clip(q,0,255).astype('uint8')).save(S+'guia/ver/rostos.jpg',quality=90)
