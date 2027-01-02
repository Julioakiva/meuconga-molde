# monta as quatro versões da moça que escuta: f0 boca fechada, f1 boca aberta, f2 olhos quase fechados, f3 olhos fechados (3x)
import numpy as np,cv2
from olhos_c import fecha
O='/tmp/claude-0/s/549310663634/scratchpad/chamaram/desenhos/';z=np.load(O+'_alinha3.npz')
import moca_nova as MN
def pm(c,a): # a blusa no mesmo verde das outras poses
    al=z[a].astype('float32')/255;cor,med=MN.iguala(z[c].astype('float32'),al);print('verde antes',med.round(1));return np.dstack([cor*al[...,None],al*255]).astype('float32')
A,B=pm('A','a'),pm('B','b');H,W=A.shape[:2]
P=[(1010,455),(1100,425),(1200,405),(1300,405),(1390,430),(1440,500),(1480,590),(1540,640),(1545,800),(1545,1030),(1474,1040),(1441,1095),(1408,1140),(1378,1180),(1354,1214),(1349,1300),(1300,1322),(1180,1310),(1080,1262),(1010,1180),(962,1095),(925,1010),(912,930),(912,760),(925,640),(960,560)]
m=np.zeros((H,W),'float32');cv2.fillPoly(m,[np.array(P,'int32')],1);mf=cv2.GaussianBlur(m,(0,0),16);mi=cv2.GaussianBlur(m,(0,0),2.4);X=np.mgrid[0:H,0:W][1];Y=np.mgrid[0:H,0:W][0];duro=np.clip((X-1330)/60,0,1)*np.clip((Y-560)/60,0,1);m=(mf*(1-duro)+mi*duro)
d=cv2.distanceTransform((m>.5).astype('uint8'),cv2.DIST_L2,5);m=np.where(duro<1,np.clip((mf-.5)*2,0,1)*(1-duro)+mi*duro,mi)[...,None].astype('float32');f1=A*(1-m)+B*m
OL=[((1055,742),(1115,700),(1192,748),(1130,764)),((1455,727),(1415,689),(1345,742),(1408,752),(1290,1481))]
f2=fecha(A,OL,.58);f3=fecha(A,OL,1.);u=lambda x:np.clip(x,0,255).round().astype('uint8');np.savez(O+'escuta.npz',f0=u(A),f1=u(f1),f2=u(f2),f3=u(f3))
v=np.hstack([(x[330:1400,820:1580,:3]+(1-x[330:1400,820:1580,3:]/255)*np.array((70,60,110))) for x in(A,f1,f2,f3)]);cv2.imwrite('ver/moca-4.jpg',cv2.resize(u(v)[...,::-1],None,fx=.56,fy=.56,interpolation=cv2.INTER_AREA),[1,92]);print('ok',A.shape)
