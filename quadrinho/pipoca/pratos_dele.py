# amplia e recorta as comidas desenhadas por ele. uso: pratos_dele.py <parte> ; depois: pratos_dele.py junta
import sys,time,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';E='/home/user/meuconga-molde/trabalho/elenco-quadrinho/jogo-pipoca/';O=S+'pipoca/desenhos/'
Z=dict(pipoca=('comidas-2',(110,95,662,550),2),quiabo=('comidas-2',(660,192,1340,726),2),canjica=('comidas-2',(1350,108,1892,542),2),acaraje=('comidas-2',(110,578,814,1046),2),feijoada=('comidas-2',(1180,550,1890,1068),2),soltosa=('comidas-2',(792,748,1214,1024),4),soltosb=('comidas-1',(784,830,1148,1066),4))
def corta(I,f): # tira o azul: fundo local, e no contorno desfaz a mistura do azul com o traço
    H,W=I.shape[:2];B=np.median(np.r_[I[:6*f].reshape(-1,3),I[-6*f:].reshape(-1,3)],0);d=np.abs(I-B).max(2);m=(d<15).astype('uint8');c,l,st,_=cv2.connectedComponentsWithStats(m,connectivity=4);bor=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0};keep=[i for i in range(1,c) if i in bor or(st[i,4]>120*f*f and np.abs((I-B)[l==i].mean(0)).max()<7)];print('  vãos',[tuple(int(v) for v in st[i]) for i in keep if i not in bor]);bg=np.isin(l,keep).astype('uint8')
    L=cv2.GaussianBlur(I*bg[...,None],(0,0),14*f)/(cv2.GaussianBlur(bg.astype('float32'),(0,0),14*f)[...,None]+1e-3);g=cv2.GaussianBlur(bg.astype('float32'),(0,0),14*f)[...,None];L=np.where(g>.02,L,B).astype('float32')
    dt=cv2.distanceTransform((bg==0).astype('uint8'),cv2.DIST_L2,5);ed=(dt>0)&(dt<2.6*f);K=np.array((34,22,18),'float32');v=L-K;a=((L-I)*v).sum(2)/(v*v).sum(2);a=np.clip((a-.05)/.72,0,1);A=(bg==0).astype('float32');A[ed]=np.maximum(a[ed],np.clip((dt[ed]-1.3*f)/(1.3*f),0,1));C=I.copy();e=(A>.02)&(A<1);C[e]=np.clip((I[e]-(1-A[e,None])*L[e])/A[e,None],0,255);C[A<=.02]=0;return np.dstack([C*A[...,None],A*255])
if sys.argv[1]!='junta':
    sys.path.insert(0,S+'trancarua')
    from amplia import Ampliador
    AM=Ampliador(fios=2)
    for n in sys.argv[1:]:
        t=time.time();arq,(x0,y0,x1,y1),f=Z[n];a=cv2.imread(E+arq+'.jpg')[y0:y1,x0:x1,::-1].copy();H,W=a.shape[:2];r=AM.rgb(a);r=cv2.resize(r.astype('float32'),(W*f,H*f),interpolation=cv2.INTER_AREA);b=cv2.resize(a.astype('float32'),(W*f,H*f),interpolation=cv2.INTER_CUBIC);np.save(O+f'am-{n}.npy',(r*.66+b*.34).clip(0,255).round().astype('uint8'));print(n,W*f,H*f,round(time.time()-t),'s',flush=True)
else:
    D={};G=[]
    for n,(arq,_,f) in Z.items():
        R=corta(np.load(O+f'am-{n}.npy').astype('float32'),f);A=R[...,3];c,l,st,_c=cv2.connectedComponentsWithStats((A>90).astype('uint8'));o=sorted(range(1,c),key=lambda i:-st[i,4])
        if not n.startswith('soltos'):i=o[0];x,y,w,h,ar=st[i];k=cv2.dilate((l==i).astype('uint8'),np.ones((9,9)))[...,None];D[n]=(R*k)[max(0,y-6):y+h+6,max(0,x-6):x+w+6];print(n,w,h,'sobras',[int(st[j,4]) for j in o[1:4]])
        else:
            for i in o:
                x,y,w,h,ar=st[i]
                if ar>9000:k=cv2.dilate((l==i).astype('uint8'),np.ones((7,7)))[...,None];G.append((R*k)[max(0,y-6):y+h+6,max(0,x-6):x+w+6]);print('  solta',n,w,h,ar)
    np.savez(O+'pratos-dele.npz',**{k:v.clip(0,255).round().astype('uint8') for k,v in D.items()},**{f'g{i}':v.clip(0,255).round().astype('uint8') for i,v in enumerate(G)})
    F=np.zeros((1180,1900,3),'float32')+np.array((96,60,130),'float32');x=y=10;hm=0
    for k,v in list(D.items())+[(f'g{i}',v) for i,v in enumerate(G)]:
        e=.44 if not k[0]=='g' or k=='g' else .5;v=cv2.resize(v,None,fx=e,fy=e,interpolation=cv2.INTER_AREA);h,w=v.shape[:2]
        if x+w>1890:x=10;y+=hm+10;hm=0
        q=F[y:y+h,x:x+w];q[:]=q*(1-v[:q.shape[0],:q.shape[1],3:]/255)+v[:q.shape[0],:q.shape[1],:3];x+=w+12;hm=max(hm,h)
    cv2.imwrite(S+'pipoca/ver/pratos-dele.jpg',np.clip(F[:y+hm+10,...,::-1],0,255).astype('uint8'),[1,90])
