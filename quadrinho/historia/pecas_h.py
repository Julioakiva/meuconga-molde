# peças da história: corpo sem as brasas, cada brasa separada, a roupa de palha vazia, os fios de palha soltos e as figuras em três tamanhos. python3 pecas_h.py
import sys,math,numpy as np,cv2
o='/tmp/claude-0/s/549310663634/scratchpad/historia';sys.path.insert(0,o);sys.argv=['x',o,'nada']
S='/tmp/claude-0/s/549310663634/scratchpad/';R={}
z=np.load(o+'/desenhos/obaluae-dele.npz');T,D_=z['triste'],z['danca'];m=np.load(o+'/desenhos/brasa-m.npy')
# ---------- o corpo sem brasas e cada brasa
n_,l,s,ce=cv2.connectedComponentsWithStats(m);K=sorted([i for i in range(1,n_) if s[i,4]>100],key=lambda i:-s[i,4]);M=np.isin(l,K).astype('uint8')
al=T[...,3];rgb=T[...,:3].copy();k=2;H,W=al.shape
g=cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)));p=cv2.resize(rgb,(W//k,H//k),interpolation=cv2.INTER_AREA);gm=cv2.resize(g,(W//k,H//k),interpolation=cv2.INTER_NEAREST);I=cv2.inpaint(p,gm*255,9,cv2.INPAINT_TELEA);I=cv2.resize(cv2.GaussianBlur(I,(0,0),3),(W,H),interpolation=cv2.INTER_CUBIC).astype('float32')
c=rgb.astype('float32');alto=c-cv2.GaussianBlur(c,(0,0),14);w=cv2.GaussianBlur(cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(35,35))).astype('float32'),(0,0),7)[...,None]
L=c*(1-w)+I*w
# o avermelhado que a brasa jogava na pele em volta também sai
q=cv2.GaussianBlur(cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(111,111))).astype('float32'),(0,0),18);palha=((c[...,0]-c[...,2]>22)&(c[...,0]-c[...,2]<100)&(c[...,1]-c[...,2]>14)).astype('float32');palha=cv2.GaussianBlur(cv2.morphologyEx(palha,cv2.MORPH_OPEN,np.ones((9,9))),(0,0),5)
ex=np.clip(L[...,0]-(L[...,2]-16),0,80)*q*(1-np.clip(palha*1.5,0,1));L[...,0]-=ex;L[...,1]-=ex*.25
R['limpo']=np.dstack([np.minimum(L,al[...,None].astype('float32')),al]).round().clip(0,255).astype('uint8');R['triste']=T;BX=[];PT=[]
for i in K:
    a=(l==i).astype('uint8');b=cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61))).astype('float32'),(0,0),9);ys,xs=np.where(b>.004);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;j=len(BX);BX.append((x0,y0,x1,y1));PT.append(ce[i]);R[f'bm{j}']=(b[y0:y1,x0:x1]*255).round().astype('uint8')
    f=cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))).astype('float32'),(0,0),2.4)[y0:y1,x0:x1,None];R[f'br{j}']=np.dstack([c[y0:y1,x0:x1]*f,f*255]).round().clip(0,255).astype('uint8')
R['bx']=np.array(BX);R['bp']=np.array(PT);print('brasas',len(BX),np.round(PT).astype(int).tolist())
# ---------- onde é palha (para o vento mexer só nela) e a roupa vazia
O=np.load(S+'virada-story/fig-obaluae.npy');R['danca']=D_;R['obaluae']=O
def pal(x):
    a=x[...,3].astype('float32')/255;u=x[...,:3].astype('float32')/np.maximum(a[...,None],.05);r,g_,b=u[...,0],u[...,1],u[...,2];return ((r-b>26)&(g_-b>8)&(a>.3)).astype('float32')
pD,pO=pal(D_),pal(O)
for n,p_ in(('danca',pD),('obaluae',pO)):
    f=cv2.GaussianBlur(cv2.morphologyEx(p_,cv2.MORPH_CLOSE,np.ones((15,15))),(0,0),10);h,w_=f.shape;y=np.linspace(0,1,h)[:,None]
    if n=='danca':cin=.52;cap=np.clip((y-.13)/.14,0,1)*(y<cin-.05)+0;sai=np.clip((y-.545)/.16,0,1)*(y>=cin-.05);v=np.maximum(cap,sai) # o capuz e a saia: preso em cima, solto embaixo
    else:v=np.clip((y-.12)/.75,0,1)**1.2
    R['v_'+n]=cv2.resize((f*v*255).clip(0,255).astype('uint8'),(w_//4,h//4),interpolation=cv2.INTER_AREA)
n2,l2,s2,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(pO,cv2.MORPH_CLOSE,np.ones((21,21))).astype('uint8'));g=(l2==1+np.argmax(s2[1:,4])).astype('uint8');g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)));g=cv2.morphologyEx(g,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(75,75)));ct,_=cv2.findContours(cv2.morphologyEx(g,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(151,151))),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);g=cv2.drawContours(np.zeros_like(g),ct,-1,1,-1);g[:int(.10*O.shape[0])]=(pO>.5)[:int(.10*O.shape[0])];f=cv2.GaussianBlur(g.astype('float32'),(0,0),3)
V=O.astype('float32').copy();fu=((cv2.morphologyEx(pO,cv2.MORPH_CLOSE,np.ones((9,9)))<.5)&(g>0)).astype('uint8');fu[:int(.20*O.shape[0])]=0;fu=cv2.morphologyEx(fu,cv2.MORPH_OPEN,np.ones((13,13),'uint8'));fu=cv2.dilate(fu,np.ones((15,15),'uint8'));d_=330;s_=np.vstack([V[d_:],V[-d_:]]);wf=cv2.GaussianBlur(fu.astype('float32'),(0,0),4)[...,None];ok=cv2.GaussianBlur((s_[...,3]>200).astype('float32'),(0,0),3)[...,None];wf=wf*ok;V=V*(1-wf)+s_*wf # onde estavam as mãos entra palha de baixo: a roupa não pode ter buracos
V=V*f[...,None];R['roupa']=V.round().clip(0,255).astype('uint8')
# ---------- fios de palha soltos
from nanquim import Folha
def fio(i): # palha de verdade: fita dourada, mais clara no meio, com a beirada marrom bem fina
    r=np.random.default_rng(140+i);e=3;W_,H_=170*e,520*e;u=np.linspace(0,1,60);a1,a2,f0=(22+30*r.random())*e,(5+9*r.random())*e,r.random()*6;x=np.sin(u*math.pi*(.9+.8*r.random())+f0)*a1+a2*np.sin(u*8+f0);x=x-(x.max()+x.min())/2+W_/2;y=14*e+u*(H_-28*e);w=(4.6+2.8*r.random())*e*np.sin(np.pi*np.clip(u*.95+.05,0,1))**.5
    im=np.zeros((H_,W_,4),'float32');cor=np.array([(236,202,130),(216,176,100),(200,158,86),(246,218,150)][i%4],'float32')
    def tira(k,ex,c,al,d=0.):
        m=np.zeros((H_,W_),'uint8');q=np.r_[np.c_[x+w*d-w*k-ex,y],np.c_[x+w*d+w*k+ex,y][::-1]];cv2.fillPoly(m,[np.round(q*16).astype('int32')],255,cv2.LINE_AA,4);a=m.astype('float32')[...,None]/255*al;im[...,:3]=im[...,:3]*(1-a)+np.array(c,'float32')*a;im[...,3:]=im[...,3:]*(1-a)+255*a
    tira(1,1.5*e,(104,70,34),1.);tira(1,0,cor,1.);tira(.42,0,np.minimum(255,cor*1.12+14),.9,-.28);tira(.26,0,cor*.74,.75,.58)
    return cv2.resize(im,(170,520),interpolation=cv2.INTER_AREA).round().clip(0,255).astype('uint8')
for i in range(8):R[f'fio{i}']=fio(i)
# ---------- os outros Orixás, em dois tamanhos (todos com a mesma altura de desenho)
for n in('xango','ogum','oxossi','oxum','iansa','iemanja','oxala','nana'):
    a=np.load(S+f'virada-story/fig-{n}.npy');R[n]=a;R[n+'.5']=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);ys,xs=np.where(a[...,3]>150);p=a[int(a.shape[0]*.90):,:,3]>200;px=np.where(p.any(0))[0];R['x_'+n]=np.array([px.mean()/a.shape[1],ys.max()/a.shape[0]]);print(n,a.shape,'meio dos pés',round(px.mean()/a.shape[1],3),'chão',round(ys.max()/a.shape[0],3))
for n in('danca','obaluae','triste','limpo'):R[n+'.5']=cv2.resize(R[n],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
np.savez(o+'/desenhos/historia.npz',**R)
# folha para conferir
def f_(x,cor=(44,40,80),h=760):a=x.astype('float32');f=np.full(a.shape[:2]+(3,),cor,'float32')*(1-a[...,3:]/255)+a[...,:3];k=h/a.shape[0];return cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
v=np.hstack([f_(R['triste']),f_(R['limpo']),f_(R['roupa'])]);w1=np.hstack([f_(R[f'fio{i}'],h=300) for i in range(8)]+[f_(cv2.resize(R[f'br{i}'],(200,200)),h=300)[:,:200] for i in range(6)]);w1=np.hstack([w1,np.zeros((300,max(0,v.shape[1]-w1.shape[1]),3))])[:,:v.shape[1]]
cv2.imwrite(o+'/ver/pecas.jpg',np.vstack([v,w1])[...,::-1].clip(0,255).astype('uint8'),[1,90]);print('ok')
