# fecha os olhos de um desenho: a pálpebra desce (cor da pele em volta) e os cílios viram uma curva para baixo
import numpy as np,cv2
def _cur(P,n=14):
    P=np.array(P,'float32');t=np.linspace(0,len(P)-1,(len(P)-1)*n+1);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);O=[]
    for u in t:i=min(int(u),len(P)-2);f=u-i;a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3];O.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
    return np.array(O)
def fecha_olhos(a,olhos,esp=5.4): # olhos = [(canto de fora, alto, canto de dentro, baixo)], em pontos do desenho; a = RGBA premultiplicado (float)
    a=a.copy();z=3
    for fo,al,de,ba in olhos:
        x0,y0=int(min(fo[0],de[0])-34),int(al[1]-34);x1,y1=int(max(fo[0],de[0])+34),int(ba[1]+30);R=a[y0:y1,x0:x1,:3];h,w=R.shape[:2];q=lambda P:np.round((np.array(P,'float32')-(x0,y0))*16).astype('int32')
        mm=(np.array(fo)+np.array(de))/2;ex=lambda p,f:tuple(mm+(np.array(p)-mm)*f);P=np.r_[_cur([ex(fo,1.16),(al[0]*.5+fo[0]*.5,al[1]-3),(al[0],al[1]-9),(al[0]*.5+de[0]*.5,al[1]-4),ex(de,1.10)]),_cur([ex(de,1.10),ba,ex(fo,1.16)])];m=np.zeros((h,w),'uint8');cv2.fillPoly(m,[q(P)],255,cv2.LINE_AA,4);m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));lu=R.mean(2);pele=np.median(lu[m<5]);esc=cv2.dilate((lu<.80*pele).astype('uint8'),np.ones((7,7),'uint8'));I=cv2.inpaint(np.clip(R,0,255).astype('uint8'),((m>20)|(esc>0)).astype('uint8')*255,5,cv2.INPAINT_TELEA).astype('float32');I=cv2.GaussianBlur(I,(0,0),2.2)
        Y=np.mgrid[0:h,0:w][0].astype('float32')+y0;v=np.clip((Y-al[1])/(ba[1]-al[1]),0,1);I*=(1.03-.10*np.abs(v-.15)**1.2)[...,None];k=cv2.GaussianBlur(m,(0,0),2.).astype('float32')[...,None]/255;R[:]=R*(1-k)+I*k
        mx,my=(fo[0]+de[0])/2,ba[1]+1;C=_cur([(fo[0],fo[1]+3),(lerp_(fo[0],mx,.5),lerp_(fo[1]+3,my,.80)),(mx,my),(lerp_(mx,de[0],.5),lerp_(my,de[1]+2,.30)),(de[0],de[1]+2)]);n=len(C);L=np.zeros((h*z,w*z),'uint8');sgn=1 if fo[0]>de[0] else -1
        for i in range(n-1):u=i/(n-1);e=esp*(.45+.75*np.sin(np.pi*min(1,u*.9+.12)))*(1 if u<.8 else 1-(u-.8)*2.5);cv2.line(L,tuple(np.round((C[i]-(x0,y0))*z*16).astype(int)),tuple(np.round((C[i+1]-(x0,y0))*z*16).astype(int)),255,max(1,int(e*z/1.35)),cv2.LINE_AA,4)
        for u,c_,d_ in((.02,15,5),(.14,13,9),(.28,11,11),(.44,8,10)):p=C[int(u*(n-1))];t=p+np.array((sgn*c_*.8,d_*.9));cv2.line(L,tuple(np.round((p-(x0,y0))*z*16).astype(int)),tuple(np.round((t-(x0,y0))*z*16).astype(int)),255,int(2.0*z/1.2),cv2.LINE_AA,4)
        V=np.zeros((h*z,w*z),'uint8');cv2.polylines(V,[np.round((_cur([(fo[0]*.9+de[0]*.1,lerp_(fo[1],al[1],.35)),(al[0],al[1]+2),(fo[0]*.1+de[0]*.9,lerp_(de[1],al[1],.45))])-(x0,y0))*z*16).astype('int32')],False,255,int(1.7*z),cv2.LINE_AA,4)
        for M,c,f in((V,(150,84,62),.75),(L,(28,15,17),.97)):k=cv2.resize(M,(w,h),interpolation=cv2.INTER_AREA).astype('float32')[...,None]/255*f;R[:]=R*(1-k)+np.array(c,'float32')*k
    return a
def lerp_(a,b,t):return a+(b-a)*t
if __name__=='__main__':
    S='/tmp/claude-0/s/549310663634/scratchpad/pipoca/';z=np.load(S+'desenhos/ruiva.npz');a=z['f0'].astype('float32');O=[((463,766),(502,745),(541,771),(500,783)),((684,764),(645,744),(611,772),(648,783))];b=fecha_olhos(a,O);np.savez(S+'desenhos/ruiva.npz',f0=z['f0'],f1=z['f1'],f2=np.clip(b,0,255).round().astype('uint8'),rosto=z['rosto'],tigela=z['tigela']);q=b[600:1000,400:760];q=q[...,:3]+(1-q[...,3:]/255)*200;cv2.imwrite(S+'ver/rosto2.jpg',cv2.resize(np.clip(q,0,255).astype('uint8')[...,::-1],None,fx=2.,fy=2.,interpolation=cv2.INTER_CUBIC),[1,90])
