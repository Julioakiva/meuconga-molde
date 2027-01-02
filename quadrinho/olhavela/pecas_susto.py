# a ruiva assustada abraçada no papel do pedido (no lugar do vestido)
import sys,math,numpy as np,cv2
o='.';sys.path.insert(0,o);sys.argv=[sys.argv[0],'.']
import pecas_canela as PC
S='/tmp/claude-0/s/549310663634/scratchpad/';z=np.load(S+'branco/desenhos/ruiva.npz')
BRACO=[(150,2047),(150,1560),(240,1492),(273,1455),(320,1438),(387,1425),(447,1395),(507,1365),(560,1332),(587,1312),(600,1283),(618,1248),(664,1209),(690,1189),(716,1176),(730,1188),(724,1209),(700,1236),(727,1240),(760,1223),(793,1213),(822,1215),(834,1232),(822,1248),(806,1260),(832,1262),(845,1280),(838,1296),(840,1313),(834,1330),(822,1338),(830,1350),(828,1369),(804,1385),(760,1395),(713,1412),(667,1422),(640,1422),(587,1455),(533,1495),(440,1580),(360,1700),(300,2047)]
def limpo(): # só o título: a legenda passa por cima do resto
    from PIL import ImageDraw
    w,h=760,860;im=PC._folha(w,h,47,(255,246,214));d=ImageDraw.Draw(im)
    for y in range(210,h-60,96):d.line((40,y+44,w-40,y+42),fill=(150,186,214,255),width=4)
    d.text((w/2,112),'MEU PEDIDO',font=PC.FT('Bangers',150),fill=(176,40,34,255),anchor='mm');return np.array(im).astype('float32')
def susto(k,papel):
    q=z[k].astype('float32');a=q[...,3:]/255;c=np.where(a>.02,q[...,:3]/np.maximum(a,.02),0).clip(0,255).astype('uint8');h,w=c.shape[:2]
    g=np.zeros((h,w),'uint8');P=np.array([(690,952),(704,934),(724,925),(746,925),(764,940),(768,960),(760,978),(740,994),(729,1008),(724,1026)],'int32');cv2.polylines(g,[P],False,255,17,cv2.LINE_AA);y0,y1,x0,x1=880,1060,640,830;t=c[y0:y1,x0:x1].copy();c[y0:y1,x0:x1]=cv2.inpaint(t,(g[y0:y1,x0:x1]>20).astype('uint8'),7,cv2.INPAINT_TELEA) # tira o gancho do cabide de cima do cabelo
    b=np.dstack([c.astype('float32')*a,a*255]);s,ang=.80,math.radians(-3.5);cs,sn=math.cos(ang)*s,math.sin(ang)*s;H,W_=papel.shape[:2];M=np.float32([[cs,-sn,676-cs*W_/2+sn*H/2],[sn,cs,1360-sn*W_/2-cs*H/2]]);p=cv2.warpAffine(papel.astype('float32'),M,(w,h),flags=cv2.INTER_AREA);som=cv2.GaussianBlur(cv2.warpAffine(papel[...,3].astype('float32'),M+np.float32([[0,0,-10],[0,0,-14]]),(w,h)),(0,0),12)/255*.35
    b[...,:3]*=1-(som*(a[...,0]>.5))[...,None];r=b*(1-p[...,3:]/255)+p
    m=np.zeros((h,w),'uint8');cv2.fillPoly(m,[np.array(BRACO,'int32')*8],255,cv2.LINE_AA,3);f=c.astype('int32');br=(np.abs(f[...,0]-f[...,2])<26)&(f.min(2)>118) # branco e cinza do vestido entre os dedos ficam fora
    br=cv2.morphologyEx(br.astype('uint8'),cv2.MORPH_OPEN,np.ones((5,5)));m=(m*(1-br)).astype('float32');m=cv2.GaussianBlur(m,(0,0),1.0)[...,None]/255*a;return (r*(1-m)+np.dstack([c.astype('float32'),np.full((h,w),255,'float32')])*m).clip(0,255)
if __name__=='__main__':
    G=dict(np.load('vela.npz'));pp=limpo();pp=np.array(pp).astype('float32')
    if pp.shape[2]==4 and pp[...,:3].max()>pp[...,3].max()+1:pass
    for k in('susto0','susto1'):G[k]=susto(k,pp).round().astype('uint8')
    np.savez_compressed('vela.npz',**G);L=[]
    for k in('susto0','susto1'):q=G[k].astype('float32');bg=np.full(q.shape[:2]+(3,),(70,84,130),'float32');L.append((bg*(1-q[...,3:]/255)+q[...,:3])[480:1780])
    cv2.imwrite('ver/susto.jpg',cv2.resize(np.hstack(L)[...,::-1],None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA).clip(0,255).astype('uint8'),[1,90])
