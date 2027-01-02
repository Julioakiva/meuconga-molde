# Iansã soprando e Ogum com a palha, desenhados por ele: recorte do fundo verde-claro. python3 iansa_ogum.py olha <nome>… | amplia <fios> <nome>… | junta
import sys,time,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';D='/home/user/meuconga-molde/trabalho/elenco-quadrinho/historia-pipoca/'
Q={k:cv2.imread(D+f'iansa-ogum-{k}.jpg')[...,::-1].copy() for k in(1,2)};KE=Q[1].shape[1]/2000.
Z=dict(iansa_s=(1,100,60,880,1100),ogum_c=(1,1110,50,1830,1100),ogum_m=(2,1190,50,1830,1100)) # s = soprando; c = cobrindo; m = mostrando a roupa (medidas na tela de 2000 pontos)
def caixa(n):k,*b=Z[n];return (k,*[int(round(v*KE)) for v in b])
def crop(n):k,x0,y0,x1,y1=caixa(n);return Q[k][y0:y1,x0:x1].copy()
def fundo(k):
    a=Q[k].astype('float32');H,W=a.shape[:2];Y,X=np.mgrid[0:H,0:W].astype('float32');e=KE;m=np.zeros((H,W),bool);m[:int(46*e)]=1;m[-int(30*e):]=1;m[:,:int(70*e)]=1;m[:,-int(110*e):]=1;m[:,int(910*e):int(1080*e)]=1;B=np.stack([np.ones(H*W,'float32'),X.ravel()/W,Y.ravel()/H,(X.ravel()/W)**2,(Y.ravel()/H)**2],1);A=B[m.ravel()];V=a[m];ok=np.abs(V-np.median(V,0)).max(1)<9;r=np.zeros_like(a)
    for c in range(3):q,*_=np.linalg.lstsq(A[ok][::7],V[ok,c][::7],rcond=None);r[...,c]=(B@q.astype('float32')).reshape(H,W)
    return r
FS=np.array((236,243,253),'float32') # a cor da fumaça de luz
def alfa(n):
    k,x0,y0,x1,y1=caixa(n);b=fundo(k)[y0:y1,x0:x1];a=crop(n).astype('float32');H,W=a.shape[:2];d=a-b;ds=cv2.GaussianBlur(d,(0,0),.8)
    f=np.sqrt(np.abs(ds).max(-1)**2+(1.3*(ds[...,2]-ds[...,1]))**2)
    u=FS-b;uu=(u*u).sum(-1);t=(ds*u).sum(-1)/uu;res=np.sqrt(((ds-t[...,None]*u)**2).sum(-1));fum=(res<13)&(t>.05)&(t<1.25)&(ds[...,1]>1.2)&(ds[...,0]>.5) # fumaça: está no caminho do verde para o branco-azulado
    firme=((f>34)&~fum).astype('uint8');firme=cv2.morphologyEx(firme,cv2.MORPH_OPEN,np.ones((3,3),'uint8'))
    nucleo=cv2.erode(firme,np.ones((3,3),'uint8'));_,l=cv2.distanceTransformWithLabels(1-nucleo,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);ys,xs=np.where(nucleo>0);tab=np.zeros((l.max()+1,3),'float32');tab[l[ys,xs]]=cv2.GaussianBlur(a,(0,0),.6)[ys,xs];F=tab[l]
    v=F-b;ap=np.clip((d*v).sum(-1)/np.maximum((v*v).sum(-1),60),0,1) # beirada: quanto da cor de dentro já chegou
    perto=cv2.dilate(nucleo,np.ones((9,9),'uint8'))>0
    al=np.where(nucleo>0,1.,np.where(fum&~(perto&(f>30)),np.clip((t-.06)/.92,0,1),np.where(perto,ap,np.clip((t-.06)/.92,0,1)*(res<16))))
    # o miolo fechado pelo contorno é cheio, menos os vãos por onde se vê o verde
    c_=((al>.5)|(firme>0)).astype('uint8');c_=cv2.morphologyEx(c_,cv2.MORPH_CLOSE,np.ones((3,3),'uint8'));nb,lb,s,_=cv2.connectedComponentsWithStats(1-c_,connectivity=4);den=np.zeros((H,W),'uint8')
    for i in range(1,nb):
        x,y,w_,h_,A_=s[i]
        if x==0 or y==0 or x+w_==W or y+h_==H:continue
        m=lb==i;verde=(f[m]<9).mean()
        if not(A_>7 and verde>.34):den[m]=1
    # risco de fumaça por cima do corpo não abre buraco: fecha os cortes finos, menos onde aparece o verde
    fe=cv2.morphologyEx(firme,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23)));verde_=cv2.dilate((f<8).astype('uint8'),np.ones((3,3),'uint8'));luzc=cv2.GaussianBlur(((a[...,2]>a[...,1]+6)&(firme>0)).astype('float32'),(0,0),9)>.30;den=np.maximum(den,(fe&(1-verde_)&luzc.astype('uint8')))
    dentro=cv2.erode(((c_>0)|(den>0)).astype('uint8'),np.ones((5,5),'uint8'));nb,lb,s,_=cv2.connectedComponentsWithStats(dentro);maior=1+np.argmax(s[1:,4]);so=(lb==maior).astype('uint8')
    grande=(nucleo>0)|(den>0);al=np.where(den>0,1.,al);al=np.maximum(al,cv2.GaussianBlur((so&grande.astype('uint8')).astype('float32'),(0,0),.7)*(so>0))
    al=cv2.GaussianBlur(al.astype('float32'),(0,0),.55);al[al<.03]=0
    C=np.clip((a-(1-al[...,None])*b)/np.maximum(al[...,None],.10),0,255);sm=(fum&(al<.92)&(den==0)&~(perto&(f>30)))[...,None];C=np.where(sm,FS,C);meio=((al>0)&(al<.95)&perto&~sm[...,0])[...,None];C=np.where(meio,.35*C+.65*F,C)
    return al,C.astype('float32')
def sobre(al,C,cor):return np.full(C.shape,cor,'float32')*(1-al[...,None])+C*al[...,None]
if __name__=='__main__':
    if sys.argv[1]=='olha':
        V=[]
        for n in sys.argv[2:]:
            t0=time.time();al,C=alfa(n);np.savez(S+f'historia/desenhos/al-{n}.npz',al=al,C=C.round().astype('uint8'));print(n,al.shape,round(time.time()-t0,1),'s')
            for cor in((24,20,54),(150,70,40)):v=sobre(al,C,cor);V.append(cv2.resize(v,None,fx=1000/v.shape[0],fy=1000/v.shape[0],interpolation=cv2.INTER_AREA))
        cv2.imwrite(S+'historia/ver/io.jpg',np.hstack(V)[...,::-1].clip(0,255).astype('uint8'),[1,90]);print(np.hstack(V).shape)
    if sys.argv[1]=='amplia':
        sys.path.insert(0,S+'trancarua');from amplia import Ampliador
        A=Ampliador(fios=int(sys.argv[2]))
        for n in sys.argv[3:]:t=time.time();a=crop(n);h,w=a.shape[:2];k=2000/h;r=cv2.resize(A.rgb(a),(int(w*k),2000),interpolation=cv2.INTER_AREA);o=cv2.resize(a,(int(w*k),2000),interpolation=cv2.INTER_CUBIC).astype('float32');np.save(S+f'historia/desenhos/am-{n}.npy',(.72*r+.28*o).round().clip(0,255).astype('uint8'));print(n,w,h,'->',r.shape,round(time.time()-t),'s',flush=True)
        print('fim',flush=True)
    if sys.argv[1]=='junta': # cor ampliada + transparência; a fumaça do sopro fica numa peça separada
        R={}
        for n in Z:
            z=np.load(S+f'historia/desenhos/al-{n}.npz');al,C=z['al'],z['C'].astype('float32');h,w=al.shape;H=2000;W=int(w*H/h);al2=cv2.resize(al,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1);P=cv2.resize(C*al[...,None],(W,H),interpolation=cv2.INTER_CUBIC);cor=P/np.maximum(al2[...,None],.02);am=np.load(S+f'historia/desenhos/am-{n}.npy').astype('float32') if __import__('os').path.exists(S+f'historia/desenhos/am-{n}.npy') else cor;m=cv2.GaussianBlur(cv2.erode((al2>.985).astype('float32'),np.ones((5,5))),(0,0),1.6)[...,None];cor=np.clip(am*m+cor*(1-m),0,255);x=np.dstack([cor*al2[...,None],al2*255]).round().clip(0,255).astype('uint8');k=H/h*KE;X0,Y0=Z[n][1],Z[n][2]
            if n=='iansa_s': # o sopro: da boca para a direita, por cima da mão
                pol=np.array([(606,232),(640,150),(740,135),(865,150),(870,345),(775,318),(768,268),(716,262),(668,286),(628,262)],'float32');m=np.zeros((H,W),'uint8');cv2.fillPoly(m,[np.round((pol-(X0,Y0))*k).astype('int32')],255);m=cv2.GaussianBlur(m,(0,0),3).astype('float32')[...,None]/255;s=x.astype('float32')*m;x=(x*(1-m)).round().astype('uint8');ys,xs=np.where(s[...,3]>6);a_,b_,c_,d_=ys.min(),ys.max()+1,xs.min(),xs.max()+1;R['sopro']=s[a_:b_,c_:d_].round().astype('uint8');R['sopro_xy']=np.array([c_,a_]);R['boca']=(np.array((604,240))-(X0,Y0))*k
            nb3,lb3,s3,_=cv2.connectedComponentsWithStats((x[...,3]>40).astype('uint8'));kk3=1+np.argmax(s3[1:,4]);fica=cv2.dilate((lb3==kk3).astype('uint8'),np.ones((7,7),'uint8'));fica=cv2.GaussianBlur(fica.astype('float32'),(0,0),1.2)[...,None];x=(x*fica).round().astype('uint8')
            pe=dict(iansa_s=(470,1068),ogum_c=(1640,1078),ogum_m=(1640,1078))[n];R['p_'+n]=(np.array(pe)-(X0,Y0))*k;R['kk_'+n]=np.array([k]);u_=x[...,:3].astype('float32')/np.maximum(al2[...,None],.06);r_,g_,b_2=u_[...,0],u_[...,1],u_[...,2];yy=np.linspace(0,1,H)[:,None];xx=np.linspace(0,1,W)[None]
            if n=='iansa_s':pano=((r_-g_>38)&(r_-b_2>24)&(al2>.3)).astype('float32');v_=cv2.GaussianBlur(cv2.morphologyEx(pano,cv2.MORPH_CLOSE,np.ones((13,13))),(0,0),8);v_=v_*np.maximum(np.clip((.34-xx)/.24,0,1)*(yy<.47),np.clip((yy-.60)/.32,0,1)*.55) # o lenço que voa e a barra da saia
            else:pano=((r_-b_2>26)&(g_-b_2>8)&(al2>.3)&(xx<.66)&(r_-g_<74)).astype('float32');pano=cv2.morphologyEx(cv2.morphologyEx(pano,cv2.MORPH_OPEN,np.ones((5,5))),cv2.MORPH_CLOSE,np.ones((31,31)));cinto=(n=='ogum_m')*((xx>.545)&(yy>.385)&(yy<.50))+(n=='ogum_c')*((xx>.565)&(yy>.385)&(yy<.50));pano=pano*(1-np.broadcast_to(cinto,pano.shape).astype('float32'));nb_,lb_,s_2,_=cv2.connectedComponentsWithStats(pano.astype('uint8'));pano=(lb_==1+np.argmax(s_2[1:,4])).astype('float32');ys_=np.where(pano.any(1))[0];v_=cv2.GaussianBlur(pano,(0,0),6);R['w_'+n]=cv2.resize((v_*255).astype('uint8'),(W//4,H//4),interpolation=cv2.INTER_AREA);R['yy_'+n]=np.array([ys_.min()/H,ys_.max()/H]);v_=v_*np.clip((yy-ys_.min()/H-.16)/.5,0,1)
            R['v_'+n]=cv2.resize((v_*255).clip(0,255).astype('uint8'),(W//4,H//4),interpolation=cv2.INTER_AREA);R[n]=x;R[n+'.5']=cv2.resize(x,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);print(n,x.shape,'pés',R['p_'+n].round())
        np.savez(S+'historia/desenhos/iansa-ogum.npz',**R);print('ok',list(R))
