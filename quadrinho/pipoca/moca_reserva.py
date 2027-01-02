# reserva enquanto o desenho da moça com a tigela não chega: a ruiva assustada, com a tigela na frente dos braços
import numpy as np,cv2,sys
S='/tmp/claude-0/s/549310663634/scratchpad/'
sys.path.insert(0,S+'pipoca');import olhos as OL;OLHOS=[((463,766),(502,745),(541,771),(500,783)),((684,764),(645,744),(611,772),(648,783))]
z=np.load(S+'branco/ruiva/3-susto-fecha-4x.npz');C0=z['R'].astype('float32')*.7+z['L'].astype('float32')*.3;A0=z['M'].astype('float32');z=np.load(S+'branco/ruiva/4-susto-abre-em-3.npz');C1=z['B'].astype('float32');A1=z['a'].astype('float32');A0=A0/255 if A0.max()>2 else A0;A1=A1/255 if A1.max()>2 else A1
def limpa(C): # blusa roxa vira branca; o gancho do cabide some no cabelo
    R,G,B=C[...,0],C[...,1],C[...,2];p=np.clip((np.minimum(R,B)-G-3)/14,0,1);p[:900]=0;p=cv2.GaussianBlur(p,(0,0),.7)[...,None];L=C@np.array((.30,.59,.11),'float32');n=np.interp(L,[0,45,80,105,145,178,255],[0,52,132,190,234,250,255]).astype('float32');u=np.clip((n-130)/110,0,1)[...,None];W=n[...,None]*(np.array((.94,.94,1.0),'float32')*(1-u)+np.array((1.,.988,.962),'float32')*u);C=C*(1-p)+W*p
    x0,y0,x1,y1=676,905,790,1040;Q=C[y0:y1,x0:x1];g=(Q[...,2]>Q[...,0]*.80)&(Q.mean(2)>70);m=cv2.dilate(g.astype('uint8'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)));c,l,st,_=cv2.connectedComponentsWithStats(m);k=1+int(np.argmax(st[1:,4]));m=(l==k).astype('uint8');print('gancho',st[k]);C[y0:y1,x0:x1]=cv2.inpaint(np.clip(Q,0,255).astype('uint8'),m*255,7,cv2.INPAINT_TELEA);return C.astype('float32')
C0=limpa(C0)
T=np.load(S+'pipoca/desenhos/cod-pipoca.npz')['pipoca'].astype('float32');k=.84;T=cv2.resize(T,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);h,w=T.shape[:2];x,y=576-w//2,992;F=[]
H=1540 # abaixo disso a figura não aparece no vídeo; a borda some dentro do quadro
_g=np.load(S+'pipoca/desenhos/cod-soltos.npz')
def gr(f,k,cx,cy,e,giro): # mais umas pipocas no alto do monte, onde sobrava um pedaço de madeira
    a=_g[f'g{k}'].astype('float32');M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),giro,e);M[:,2]+=(cx-a.shape[1]/2,cy-a.shape[0]/2);q_=cv2.warpAffine(a,M,(1152,2048),flags=cv2.INTER_AREA);f[:]=f*(1-q_[...,3:]/255)+q_
for C,A in((C0,A0),(C1,A1)):
    f=np.dstack([C*A[...,None],A*255]);[gr(f,*v) for v in((3,744,1070,.54,20),(5,704,1052,.54,80),(1,660,1047,.52,150),(6,780,1094,.52,250),(0,612,1046,.50,10),(4,566,1044,.50,300),(7,518,1048,.50,60),(2,472,1058,.50,200),(5,430,1074,.48,120))];q=f[y:y+h,x:x+w];q[:]=q*(1-T[...,3:]/255)+T;F.append(np.clip(f,0,255).round().astype('uint8'))
# uma boca só: o corpo é sempre o da boca fechada; da outra entra só o rosto
m=np.zeros((2048,1152),'float32');cv2.ellipse(m,(576,900),(150,170),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),16)[...,None];f1=F[0]*(1-m)+F[1]*m
np.savez(S+'pipoca/desenhos/ruiva.npz',f0=F[0],f1=np.clip(f1,0,255).round().astype('uint8'),f2=np.clip(OL.fecha_olhos(F[0].astype('float32'),OLHOS),0,255).round().astype('uint8'),rosto=np.array((576,760)),tigela=np.array((576,1160)))
p=np.hstack([a[...,:3]+(1-a[...,3:]/255.)*np.array((120,150,190)) for a in(F[0].astype('float32'),f1)]);cv2.imwrite(S+'pipoca/ver/reserva.jpg',cv2.resize(p[...,::-1],None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA),[1,88])
