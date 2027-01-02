# a moça encantada (desenho dele, moca-encantada-1): só o rosto novo entra no corpo que já está no vídeo. python3 moca_encantada.py casa | amplia | monta
import sys,time,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';D='/home/user/meuconga-molde/trabalho/elenco-quadrinho/historia-pipoca/';O=S+'historia/desenhos/'
I=cv2.imread(D+'moca-encantada-1.jpg')[...,::-1].copy();e=I.shape[1]/2000.;z=np.load(S+'pipoca/desenhos/ruiva-dele.npz');F=[z[k].astype('float32') for k in('f0','f1','f2')]
AZ=np.array((168,214,243),'float32');base=(F[0][...,:3]+(1-F[0][...,3:]/255)*AZ).clip(0,255).astype('uint8')
L=(int(170*e),int(90*e),int(910*e),int(1125*e));R=(int(1110*e),int(90*e),int(1850*e),int(1125*e)) # esquerda = boca fechada; direita = boca aberta
def casa(c):
    a=I[c[1]:c[3],c[0]:c[2]];s=cv2.SIFT_create(6000);ka,da=s.detectAndCompute(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY),None);b=base[300:2000];kb,db=s.detectAndCompute(cv2.cvtColor(b,cv2.COLOR_RGB2GRAY),None);m=cv2.BFMatcher().knnMatch(da,db,k=2);g=[p for p,q in m if p.distance<.72*q.distance];P=np.float32([ka[p.queryIdx].pt for p in g]);Q=np.float32([kb[p.trainIdx].pt for p in g])+(0,300)
    M,ok=cv2.estimateAffinePartial2D(P,Q,ransacReprojThreshold=6,maxIters=6000);ok=ok.ravel()>0;r=np.linalg.norm(P[ok]@M[:,:2].T+M[:,2]-Q[ok],axis=1);return M,len(g),ok.sum(),r.mean()
if sys.argv[1]=='casa':
    Ms=[]
    for c in(L,R):M,n,k,r=casa(c);print('pares',n,'certos',k,'erro médio',round(r,2),'escala',round(float(np.hypot(M[0,0],M[1,0])),4),'giro',round(float(np.degrees(np.arctan2(M[1,0],M[0,0]))),2),M[:,2].round(1));Ms.append(M)
    np.save(O+'moca-casa.npy',np.array(Ms));v=[base[:2000]]
    for c,M in zip((L,R),Ms):a=I[c[1]:c[3],c[0]:c[2]];w=cv2.warpAffine(a,np.float32(M),(1152,2000),flags=cv2.INTER_AREA,borderValue=(168,214,243));v.append(w);v.append((base[:2000]*.5+w*.5).astype('uint8'))
    cv2.imwrite(S+'historia/ver/moca-casa.jpg',cv2.resize(np.hstack(v),None,fx=.44,fy=.44,interpolation=cv2.INTER_AREA)[...,::-1],[1,88])
if sys.argv[1]=='monta':
    sys.path.insert(0,S+'pipoca');import olhos as OL
    Ms=np.load(O+'moca-casa.npy');A=F[0][...,3];H,W=A.shape;d=cv2.distanceTransform((A>250).astype('uint8'),cv2.DIST_L2,5);Y=np.mgrid[0:H,0:W][0].astype('float32');ss=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
    w=ss(15,30,d)*(1-ss(1060,1110,Y)) # o miolo da cabeça; o contorno do cabelo fica o que já era limpo
    nb,l,s,_=cv2.connectedComponentsWithStats((w>.02).astype('uint8'));w*=(l==l[760,576]);G=[]
    for c,M in zip((L,R),Ms):
        a=I[c[1]:c[3],c[0]:c[2]];n=cv2.warpAffine(a,np.float32(M),(W,H),flags=cv2.INTER_AREA,borderValue=(168,214,243)).astype('float32');b=F[0][...,:3];m=(w>.9)&(np.abs(n-b).max(-1)<26);g=np.median(b[m],0)/np.median(n[m],0);print('cor',g.round(3),'iguais',int(m.sum()))
        azul=(n[...,2]-n[...,0]>18)&(b[...,2]-b[...,0]<10);k=w*(1-cv2.GaussianBlur(cv2.dilate(azul.astype('uint8'),np.ones((5,5),'uint8')).astype('float32'),(0,0),1.5));k=k[...,None];q=F[0].copy();q[...,:3]=b*(1-k)+np.clip(n*g,0,255)*k;G.append(q)
    k=ss(848,874,Y)[...,None];G[0]=G[1]*(1-k)+G[0]*k # mesmos olhos e sobrancelhas nos dois: só a boca se mexe na fala
    OLHOS=[((463,766),(502,745),(541,771),(500,783)),((684,764),(645,744),(611,772),(648,783))];f2=OL.fecha_olhos(G[0],OLHOS);u8=lambda a:np.clip(a,0,255).round().astype('uint8')
    np.savez(O+'ruiva-feliz.npz',f0=u8(G[0]),f1=u8(G[1]),f2=u8(f2));v=[x[250:1120,120:1030,:3]+(1-x[250:1120,120:1030,3:]/255)*np.array((96,52,40)) for x in(F[0],G[0],G[1],f2)];cv2.imwrite(S+'historia/ver/moca-feliz.jpg',u8(np.hstack(v))[...,::-1],[1,90]);print('ok')
