# fecha os olhos de um desenho, inteiro (f=1) ou pela metade (f=.5); k = tamanho do olho em relação aos 78 pontos do primeiro desenho
import numpy as np,cv2
def _cur(P,n=14):
    P=np.array(P,'float32');t=np.linspace(0,len(P)-1,(len(P)-1)*n+1);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);O=[]
    for u in t:i=min(int(u),len(P)-2);f=u-i;a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3];O.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
    return np.array(O)
L_=lambda a,b,t:a+(b-a)*t
def fecha(a,olhos,f=1.,esp=7.4,sobe=.80,pele=None): # a = RGBA premultiplicado; olhos = [(canto de fora, alto, canto de dentro, baixo)]
    a=a.astype('float32').copy();z=2
    for fo,al,de,ba,*lim in olhos:
        fo,al,de,ba=[np.array(p,'float32') for p in(fo,al,de,ba)];k=abs(fo[0]-de[0])/78.;sgn=1 if fo[0]>de[0] else -1
        x0,y0=int(min(fo[0],de[0])-36*k),int(al[1]-30*k);x1,y1=int(max(fo[0],de[0])+36*k),int(ba[1]+30*k);R=a[y0:y1,x0:x1,:3];h,w=R.shape[:2];o_=np.array((x0,y0),'float32');q=lambda P:np.round((np.array(P,'float32')-o_)*16).astype('int32')
        mm=(fo+de)/2;ex=lambda p,g:mm+(p-mm)*g;C=_cur([(fo[0],fo[1]+3*k),(L_(fo[0],mm[0],.5),L_(fo[1]+3*k,ba[1]+1,sobe)),(mm[0],ba[1]+1),(L_(mm[0],de[0],.5),L_(ba[1]+1,de[1]+2*k,.30)),(de[0],de[1]+2*k)])
        cima=_cur([fo,(al[0]*.45+fo[0]*.55,L_(al[1],fo[1],.25)),al,(al[0]*.45+de[0]*.55,L_(al[1],de[1],.25)),de]);n=len(C);cima=np.c_[np.interp(np.linspace(0,1,n),np.linspace(0,1,len(cima)),cima[:,0]),np.interp(np.linspace(0,1,n),np.linspace(0,1,len(cima)),cima[:,1])];C=cima+(C-cima)*f
        Yg,Xg=np.mgrid[0:h,0:w].astype('float32');Xg+=x0;Yg+=y0;W_=abs(fo[0]-de[0]);el=((Xg-mm[0]-sgn*.06*W_)/(.80*W_))**2+((Yg-(al[1]+ba[1])/2+.06*W_)/(.44*W_))**2<1;el=el&(Xg>=lim[0][0])&(Xg<=lim[0][1]) if lim else el
        m=np.zeros((h,w),'uint8');cv2.fillPoly(m,[q(np.r_[cima,_cur([de,ba,fo])])],255,cv2.LINE_AA,4);m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(9*k)|1,int(9*k)|1)));lu=R.mean(2);pl=np.median(lu[(m<5)&el]);esc=cv2.dilate(((lu<.80*pl)&el).astype('uint8'),np.ones((int(5*k)|1,)*2,'uint8'))
        esc=esc*((Xg>=lim[0][0])&(Xg<=lim[0][1])) if lim else esc;tudo=((m>20)|(esc>0)).astype('uint8');I=cv2.inpaint(np.clip(R,0,255).astype('uint8'),tudo*255,5,cv2.INPAINT_TELEA).astype('float32');I=cv2.GaussianBlur(I,(0,0),3.2*k);pm=np.median(R[(esc<1)&(m<5)&el],0);I=I*.25+pm*(I.mean(2)/pm.mean())[...,None]*.75;v=np.clip((Yg-al[1])/(ba[1]-al[1]),0,1);I*=(1.03-.10*np.abs(v-.15)**1.2)[...,None]
        if f<1: # só a parte de cima da linha vira pálpebra; embaixo o olho continua aberto
            o=np.argsort(C[:,0]);yl=np.interp(Xg[0],C[o,0],C[o,1]);ab=np.clip((Yg-yl[None])/2+.5,0,1);fora=(Xg<C[:,0].min()-2)|(Xg>C[:,0].max()+2);tudo=tudo*(1-np.where(fora,0,ab))
        M=cv2.GaussianBlur(tudo.astype('float32'),(0,0),1.5*k if f==1 else .9)[...,None];R[:]=R*(1-M)+I*M
        S=np.zeros((h*z,w*z),'uint8');p_=lambda P:tuple(np.round((np.array(P)-o_)*z*16).astype(int).tolist())
        for i in range(n-1):u=i/(n-1);e=esp*k*(.45+.75*np.sin(np.pi*min(1,u*.9+.12)))*(1 if u<.8 else 1-(u-.8)*2.5);cv2.line(S,p_(C[i]),p_(C[i+1]),255,max(1,int(e*z/1.35)),cv2.LINE_AA,4)
        for u,c_,d_ in((.02,15,5),(.14,13,9),(.28,11,11),(.44,8,10)):p=C[int(u*(n-1))];cv2.line(S,p_(p),p_(p+np.array((sgn*c_*.8*k,d_*.9*k*(1 if f==1 else .35)))),255,max(1,int(2.0*k*z/1.2)),cv2.LINE_AA,4)
        V=np.zeros((h*z,w*z),'uint8');cv2.polylines(V,[np.round((_cur([(fo[0]*.9+de[0]*.1,L_(fo[1],al[1],.35)),(al[0],al[1]+2*k),(fo[0]*.1+de[0]*.9,L_(de[1],al[1],.45))])-o_)*z*16).astype('int32')],False,255,max(1,int(1.5*k*z)),cv2.LINE_AA,4)
        for Q,c,g in((V,(120,66,48),.55 if f==1 else .35),(S,(28,15,17),.97)):kk=cv2.resize(Q,(w,h),interpolation=cv2.INTER_AREA).astype('float32')[...,None]/255*g;R[:]=R*(1-kk)+np.array(c,'float32')*kk
    return np.clip(a,0,255)
