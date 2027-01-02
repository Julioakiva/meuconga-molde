# acha onde a figura de luz (recortada e nítida) cai dentro do cenário ampliado do aplicativo: escala e canto, e se está espelhada
import sys,json,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/'
def f(par):
    cena,fig=par;C=np.load(S+f'pipoca/desenhos/{cena}.npy');F=np.load(S+f'virada-story/fig-{fig}.npy').astype('float32');best=None;e=6;c=cv2.cvtColor(cv2.resize(C,None,fx=1/e,fy=1/e,interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2GRAY).astype('float32')
    for esp in(0,1):
        G=F[:,::-1] if esp else F
        for k in np.arange(.60,1.02,.01):
            g=cv2.resize(G,None,fx=k/e,fy=k/e,interpolation=cv2.INTER_AREA);a=(g[...,3]>225).astype('uint8');t=cv2.cvtColor(np.clip(g[...,:3],0,255).astype('uint8'),cv2.COLOR_RGB2GRAY).astype('float32')
            if t.shape[0]>=c.shape[0] or t.shape[1]>=c.shape[1]:continue
            r=cv2.matchTemplate(c,t,cv2.TM_CCORR_NORMED,mask=a.astype('float32')) if False else cv2.matchTemplate(c,t,cv2.TM_CCOEFF_NORMED,mask=a.astype('float32'));r=np.nan_to_num(r,nan=-1,posinf=-1,neginf=-1);_,v,_,p=cv2.minMaxLoc(r)
            if best is None or v>best[0]:best=(float(v),esp,float(k),p[0]*e,p[1]*e)
    v,esp,k0,x0,y0=best;e=2;G=F[:,::-1] if esp else F;c=cv2.cvtColor(cv2.resize(C,None,fx=1/e,fy=1/e,interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2GRAY).astype('float32');best=None # afina
    for k in np.arange(k0-.012,k0+.0121,.003):
        g=cv2.resize(G,None,fx=k/e,fy=k/e,interpolation=cv2.INTER_AREA);a=(g[...,3]>225).astype('float32');t=cv2.cvtColor(np.clip(g[...,:3],0,255).astype('uint8'),cv2.COLOR_RGB2GRAY).astype('float32');m=24;xa,ya=max(0,x0//e-m),max(0,y0//e-m);R=c[ya:ya+t.shape[0]+2*m,xa:xa+t.shape[1]+2*m]
        if R.shape[0]<t.shape[0] or R.shape[1]<t.shape[1]:continue
        r=np.nan_to_num(cv2.matchTemplate(R,t,cv2.TM_CCOEFF_NORMED,mask=a),nan=-1,posinf=-1,neginf=-1);_,v,_,p=cv2.minMaxLoc(r)
        if best is None or v>best[0]:best=(float(v),esp,float(k),(p[0]+xa)*e,(p[1]+ya)*e)
    return cena,best
if __name__=='__main__':
    from multiprocessing import Pool
    L=[a.split(':') for a in sys.argv[1:]]
    with Pool(3) as p:R=dict(p.map(f,L))
    J=S+'pipoca/desenhos/encaixe.json'
    try:A=json.load(open(J))
    except Exception:A={}
    A.update(R);json.dump(A,open(J,'w'))
    for k,v in R.items():print(k,[round(x,3) for x in v])
