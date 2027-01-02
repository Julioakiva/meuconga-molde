# Obaluaê sem a palha (desenho dele, fundo verde): amplia e recorta as duas poses. python3 obaluae_dele.py amplia triste|danca ; python3 obaluae_dele.py recorta
import sys,time,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';sys.path.insert(0,S+'trancarua');cv2.setNumThreads(1)
Z=dict(triste=(150,500,860,1090,3),danca=(1100,30,1870,1090,2));D='/home/user/meuconga-molde/trabalho/elenco-quadrinho/historia-pipoca/obaluae-sem-palha.jpg'
def amplia(n):
    from amplia import Ampliador
    x0,y0,x1,y1,E=Z[n];t=time.time();a=cv2.imread(D)[y0:y1,x0:x1,::-1].copy();H,W=a.shape[:2];r=Ampliador(fios=2).rgb(a);r=cv2.resize(r.astype('float32'),(W*E,H*E),interpolation=cv2.INTER_AREA);b=cv2.resize(a.astype('float32'),(W*E,H*E),interpolation=cv2.INTER_CUBIC);np.save(S+f'historia/desenhos/am-{n}.npy',(r*.70+b*.30).clip(0,255).round().astype('uint8'));print(n,W*E,H*E,round(time.time()-t),'s',flush=True)
if __name__=='__main__' and sys.argv[1]=='amplia':amplia(sys.argv[2])
def recorta(n):
    a=np.load(S+f'historia/desenhos/am-{n}.npy').astype('float32');E=Z[n][4];H,W=a.shape[:2];B=np.array((76.,122.,85.),'float32');r,g,b=a[...,0],a[...,1],a[...,2];K=g-np.maximum(r,b)
    palha=np.clip((r-b-14)/22,0,1);aK=np.clip((33-K)/30.,0,1) # palha e brasa: pela falta de verde
    F=np.array((196.,220.,246.),'float32');d=F-B;aG=np.clip(((a-B)*d).sum(-1)/(d*d).sum(),0,1.3) # luz: quanto já virou azul-branco
    sol=np.maximum(aK*palha,np.clip((aG-.55)/.20,0,1));m=(sol>.5).astype('uint8');k=max(3,2*E+1);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((k,k),'uint8'))
    f=np.zeros((H+2,W+2),'uint8');q=m.copy();cv2.floodFill(q,f,(0,0),2);dentro=(q!=2).astype('uint8') # tudo que o contorno fecha
    # vãos de fundo presos dentro do contorno (entre fios de palha, entre braço e perna): verde puro
    vao=((K>26)&(aG<.16)).astype('uint8');vao=cv2.morphologyEx(vao,cv2.MORPH_OPEN,np.ones((3,3),'uint8'));nv,lv,sv,_=cv2.connectedComponentsWithStats(vao);bons=np.zeros_like(vao)
    for i in range(1,nv):
        if sv[i,4]>10*E*E:bons[lv==i]=1
    dentro[bons>0]=0;n_,l,s_,_=cv2.connectedComponentsWithStats(dentro);dentro=(l==1+np.argmax(s_[1:,4])).astype('uint8') if n_>1 else dentro
    ds=cv2.GaussianBlur(dentro.astype('float32'),(0,0),.45*E);al=np.clip((ds-.30)/.45,0,1);al=np.where(palha>.5,np.minimum(al,np.maximum(aK,cv2.erode(al,np.ones((3,3))))),al);C=np.where(al[...,None]>.02,(a-(1-al[...,None])*B)/np.maximum(al[...,None],.25),a).clip(0,255)
    lim=np.maximum(C[...,0],C[...,2])+4;C[...,1]=np.minimum(C[...,1],np.where(palha>.4,C[...,0]*.90,lim)) # tira o verde que sobrou na beirada
    x=np.dstack([C*al[...,None],al*255]).round().clip(0,255).astype('uint8');ys,xs=np.where(x[...,3]>20);print(n,x.shape,'caixa',xs.min(),ys.min(),xs.max(),ys.max());return x
def brasas(x): # acha as marcas de brasa no corpo e devolve (centro, raio) e o corpo sem elas
    c=x[...,:3].astype('float32');r,g,b=c[...,0],c[...,1],c[...,2];m=((r-b>70)&(r>170)&(x[...,3]>200)).astype('uint8');n,l,s,ce=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),'uint8')));return m,[(ce[i],s[i]) for i in range(1,n) if s[i,4]>12]
if __name__=='__main__' and sys.argv[1]=='recorta':
    D_={n:recorta(n) for n in Z if __import__('os').path.exists(S+f'historia/desenhos/am-{n}.npy')};np.savez(S+'historia/desenhos/obaluae-dele.npz',**D_)
    for n,x in D_.items():
        k=900/max(x.shape[:2]);V=[]
        for cor in((30,22,60),(240,196,110)):f=np.full(x.shape[:2]+(3,),cor,'float32');f=f*(1-x[...,3:]/255.)+x[...,:3];V.append(cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
        cv2.imwrite(S+f'historia/ver/rec-{n}.jpg',np.hstack(V)[...,::-1].clip(0,255),[1,92])
