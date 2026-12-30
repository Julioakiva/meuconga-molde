import sys,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/'
def folha(arq,ks=None,H=380,cor=(120,140,120),L=8):
    z=np.load(S+arq);C=[]
    for k in(ks or z.files):
        a=z[k].astype('float32')
        if a.ndim!=3:continue
        if a.shape[2]==3:a=np.dstack([a,np.full(a.shape[:2],255,'float32')])
        h,w=a.shape[:2];s=min(H/h,420/w);b=cv2.resize(a,(max(1,int(w*s)),max(1,int(h*s))),interpolation=cv2.INTER_AREA);t=np.zeros((H+26,max(b.shape[1],120),3),'float32');t[:]=cor;t[:b.shape[0],:b.shape[1]]=t[:b.shape[0],:b.shape[1]]*(1-b[...,3:]/255)+b[...,:3];t=np.ascontiguousarray(np.clip(t,0,255).astype('uint8'));cv2.putText(t,k,(4,H+20),0,.6,(0,0,0),2);C.append(t)
    R=[np.hstack(C[i:i+L]) for i in range(0,len(C),L)];W=max(r.shape[1] for r in R);return np.vstack([np.hstack([r,np.zeros((r.shape[0],W-r.shape[1],3),'uint8')]) for r in R])
def junta(P,sai,lim=2400):
    W=max(x.shape[1] for x in P);J=np.vstack([np.hstack([x,np.zeros((x.shape[0],W-x.shape[1],3),'uint8')]) for x in P]);s=min(1,lim/W);J=cv2.resize(J,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);cv2.imwrite(sai,J[...,::-1]);print(sai,J.shape)
