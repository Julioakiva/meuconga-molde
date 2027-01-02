# recebe os 3 desenhos dele. uso: recebe.py fecha=<arquivo> abre=<arquivo> comidas=<arquivo>   (pode ser um de cada vez)
# tira o azul, põe a boca aberta no corpo da boca fechada e separa os cinco pratos (pipoca em cima à esquerda, quiabo à direita, canjica, acarajé e feijoada embaixo)
import sys,os,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';O=S+'pipoca/desenhos/'
s=open(S+'saudade/recorta.py',encoding='utf8').read();s=s[:s.index("if __name__=='__main__':")].replace("I=cv2.imread(S+f'desenhos/{n}-2x.png')[...,::-1].astype('float32')","I=LE(n)").replace("R=np.dstack([C*A[...,None],A*255])[y0:y1,x0:x1];return R.round().clip(0,255).astype('uint8'),(x0,y0)","return np.dstack([C*A[...,None],A*255]).round().clip(0,255).astype('uint8'),(x0,y0)");exec(s)
def LE(n):
    im=cv2.imread(ARQ[n]);assert im is not None,ARQ[n];h,w=im.shape[:2];print(n,'tamanho',w,h);f=1152/w if n!='comidas' else 1.;f!=1 and print('  ajusta para 1152 de largura, vezes',round(f,3));im=cv2.resize(im,None,fx=f,fy=f,interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_CUBIC) if abs(f-1)>.002 else im;return im[...,::-1].astype('float32')
def prova(a,nome,e=.4):f=a.astype('float32');g=f[...,:3]+(255-f[...,3:])/255*np.array([170,30,110],'float32');cv2.imwrite(S+f'pipoca/ver/{nome}.jpg',np.clip(cv2.resize(g[...,::-1],None,fx=e,fy=e,interpolation=cv2.INTER_AREA),0,255).astype('uint8'),[1,90])
ARQ=dict(a.split('=',1) for a in sys.argv[1:])
for n in ARQ:
    a,_=recorta(n);np.save(O+f'dele-{n}.npy',a);prova(a,f'dele-{n}')
    if n=='comidas':
        m=(a[...,3]>60).astype('uint8');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));c,l,st,ce=cv2.connectedComponentsWithStats(m);L=sorted(range(1,c),key=lambda i:-st[i,4])[:5];L=sorted(L,key=lambda i:ce[i][1]);top=sorted(L[:2],key=lambda i:ce[i][0]);mei=sorted(L[2:4],key=lambda i:ce[i][0]);D={}
        for nome,i in zip(('pipoca','quiabo','canjica','acaraje','feijoada'),top+mei+L[4:]):
            x,y,w,h,ar=st[i];k=(cv2.dilate((l==i).astype('uint8'),np.ones((7,7)))>0)[...,None];D[nome]=(a*k)[max(0,y-8):y+h+8,max(0,x-8):x+w+8];print('  ',nome,w,h,'área',ar)
        np.savez(O+'pratos.npz',**D)
if all(os.path.exists(O+f'dele-{n}.npy') for n in('fecha','abre')) and ('fecha' in ARQ or 'abre' in ARQ):
    A,B=(np.load(O+f'dele-{n}.npy') for n in('fecha','abre'));g=[cv2.cvtColor(np.clip(x[...,:3].astype('float32')+(255-x[...,3:].astype('float32')),0,255).astype('uint8'),cv2.COLOR_RGB2GRAY) for x in(A,B)];f=cv2.SIFT_create(9000);K=[f.detectAndCompute(x,None) for x in g];M=cv2.BFMatcher().knnMatch(K[1][1],K[0][1],k=2);G=[p for p,q in M if p.distance<.75*q.distance];P=np.float32([K[1][0][p.queryIdx].pt for p in G]);Q=np.float32([K[0][0][p.trainIdx].pt for p in G]);H,ok=cv2.estimateAffinePartial2D(P,Q,method=cv2.RANSAC,ransacReprojThreshold=5);print('encaixe da boca aberta: pares',len(G),'bons',int(ok.sum()),'escala',round(float(np.hypot(H[0,0],H[1,0])),4),'giro',round(float(np.degrees(np.arctan2(H[1,0],H[0,0]))),2),'desloca',H[:,2].round(1))
    T=cv2.warpAffine(B,H,(A.shape[1],A.shape[0]),flags=cv2.INTER_CUBIC);np.save(O+'dele-abre-em-fecha.npy',T);prova(np.hstack([A,T]),'dele-dois',.42)
