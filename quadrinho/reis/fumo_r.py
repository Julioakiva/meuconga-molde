# fumaça de defumação: bolinhas de densidade que sobem, entortadas por ruído, com luz de um lado e sombra do outro
import numpy as np,cv2,math
from scipy.ndimage import gaussian_filter
LARG,ALT=1080,1920;w_,h_=LARG//4,ALT//4
_r=np.random.default_rng(31)
def _ruido(s):q=gaussian_filter(_r.normal(size=(512,512)).astype('float32'),s,mode='wrap');return q/np.abs(q).max()
N1,N2,N3,N4=_ruido(26),_ruido(26),_ruido(9),_ruido(4)
_X,_Y=np.meshgrid(np.arange(w_,dtype='float32'),np.arange(h_,dtype='float32'))
def _am(N,x,y):return cv2.remap(N,x%512,y%512,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
CLARA=((138,132,156),(206,200,212),(255,250,240));DOURADA=((176,122,60),(244,198,120),(255,246,214));ESCURA=((16,10,20),(40,28,46),(84,66,92))
def fumaca(tl,B,t,cor=CLARA,al=.92,ent=1.,forca=1.,luz=(-3,-5),rasga=.55): # B = [(x,y,raio,peso)] em pontos da tela
    if not len(B):return
    D=np.zeros((h_,w_),'float32')
    for x,y,r,a in B:
        if a<=.004 or r<3:continue
        x,y,r=x/4,y/4,r/4;x0,x1,y0,y1=int(max(0,x-2.3*r)),int(min(w_,x+2.3*r+1)),int(max(0,y-2.3*r)),int(min(h_,y+2.3*r+1))
        if x1<=x0 or y1<=y0:continue
        D[y0:y1,x0:x1]+=a*np.exp(-((np.arange(x0,x1,dtype='float32')-x)[None]**2+(np.arange(y0,y1,dtype='float32')-y)[:,None]**2)/(r*r))
    if D.max()<.01:return
    k=ent*15;dx=k*_am(N1,_X*1.1+t*7,_Y*1.1+t*26)+k*.55*_am(N3,_X*1.2,_Y*1.2+t*30);dy=k*_am(N2,_X*1.1-t*9,_Y*1.1+t*26)+k*.55*_am(N3,_X*1.2+99,_Y*1.2+t*30);D=cv2.remap(D,_X+dx,_Y+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    n=.62*_am(N3,_X*1.5+t*5,_Y*1.5+t*34)+.38*_am(N4,_X*1.3-t*4,_Y*1.3+t*40);D=np.clip(D*(1+rasga*n*1.9)-.06*rasga,0,None)*forca
    a=1-np.exp(-1.5*D);S=cv2.GaussianBlur(D,(0,0),3.2);L=S-cv2.warpAffine(S,np.float32([[1,0,luz[0]],[0,1,luz[1]]]),(w_,h_),borderMode=cv2.BORDER_REPLICATE);L=np.clip(.58-.85*L/(.35+S)+.16*n,0,1);L=L*L*(3-2*L)
    c0,c1,c2=[np.array(c,'float32') for c in cor];L=L[...,None];C=np.where(L<.5,c0+(c1-c0)*L*2,c1+(c2-c1)*(L*2-1));G=np.dstack([C*a[...,None],a]).astype('float32');G=cv2.resize(G,(LARG,ALT),interpolation=cv2.INTER_CUBIC);A=np.clip(G[...,3:],0,1)*al;tl*=1-A;tl+=np.clip(G[...,:3],0,255)*al
def sobe(t,base,taxa=9.,vida=2.2,v=(0,-330),r0=26,cresce=120,balanco=40,seed=0,desde=-9.,peso=.62,vento=None): # de onde sai (função do tempo) e como sobe
    B=[];k0=math.floor((t-vida)*taxa)
    for k in range(k0,math.floor(t*taxa)+1):
        t0=k/taxa;e=t-t0
        if t0<desde or e<0 or e>vida:continue
        r=np.random.default_rng((seed*7919+k)%(2**31));u=e/vida;x,y=base(t0);p=r.random(4);ar=1-math.exp(-e*1.9);x+=v[0]*ar/1.9*(.8+.4*p[0])+balanco*(u**.8)*math.sin(t0*2.1+e*2.6+p[1]*1.3)+(p[2]-.5)*24*(1+2*u);y+=v[1]*(.62*e+.38*ar/1.9)*(.85+.3*p[3])
        if vento:dx,dy=vento(e);x+=dx;y+=dy
        B.append((x,y,r0+cresce*u**.75,peso*min(1,e/.10)*(1-u)**1.15))
    return B
def rio(t,P,n=26,vel=.42,r0=50,r1=120,esp=46,a=0.,b=1.,peso=.6,seed=0): # fumaça que corre por um caminho; a..b = o pedaço que já tem fumaça
    P=np.array(P,'float64');d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];d/=d[-1];B=[]
    for k in range(n):
        r=np.random.default_rng(seed*977+k);p=r.random(4);s=(p[0]+t*vel*(.8+.4*p[1]))%1
        if not a<=s<=b:continue
        x,y=np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1]);B.append((x+esp*2*(p[2]-.5)+10*math.sin(t*2+k),y+esp*2*(p[3]-.5)+10*math.cos(t*1.7+k),r0+(r1-r0)*s,peso*min(1,(s-a)/.06+.02)*min(1,(b-s)/.06+.02)))
    return B
def caminho_de(t,base,vida=1.9,v=-430,lado=0.,seed=0,n=9,abre=70): # o fio que sai do defumador: cada ponto saiu de lá há e segundos
    r=np.random.default_rng(seed);f=r.random(3)*6;L=[]
    for k in range(n):
        e=vida*k/(n-1);x,y=base(t-e);ar=(1-math.exp(-e*2.2))/2.2;L.append((x*(1-.30*e/vida)+.30*e/vida*540+lado*ar*2+abre*(e/vida)**1.2*math.sin(e*3.1+f[0]-t*1.2),y+v*(.55*e+.45*ar)+14*math.sin(e*2.3+f[1])))
    return L
if __name__=='__main__':
    import sys;sys.path.insert(0,'.')
    from nanquim import curva
    _c=open('/tmp/claude-0/s/549310663634/scratchpad/cheiro2/cheiro.py',encoding='utf8').read().split('\n');j=next(j for j,l in enumerate(_c) if l.startswith('def aroma('));k=j+1
    while _c[k].startswith(' '):k+=1
    exec('\n'.join(_c[j:k]));L=[];base=lambda s:(540+230*math.sin(s*3.0),1380-60*math.cos(s*3.0))
    for bg,t in(((70,40,28),3.1),((206,160,110),3.5),((40,30,60),4.0),((120,80,60),4.4)):
        tl=np.zeros((ALT,LARG,3),'float32');tl[:]=bg;B=base(t);fumaca(tl,sobe(t,base,7,2.4,(0,-430),40,170,50),t,CLARA,.55)
        for sd,lg,ld in((1,70,-60),(2,46,80)):aroma(tl,caminho_de(t,base,1.9,-460,ld,sd),t,((196,194,210),(255,252,244),(52,44,62)),lg,1.,0,22,1.7,.80,sd,5.,ponta=False)
        cv2.circle(tl,(int(B[0]),int(B[1])),60,(230,180,60),-1);L.append(cv2.resize(tl.clip(0,255).astype('uint8')[...,::-1],(450,800),interpolation=cv2.INTER_AREA))
    cv2.imwrite('ver/fumo.jpg',np.hstack(L),[1,90])
