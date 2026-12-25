# abre a boca do médium (cabeça para trás) por código: meia boca e boca aberta, para o gemido da incorporação
import sys,numpy as np,cv2
from PIL import Image
o=sys.argv[1];O=(100,40);F=4 # canto e aumento do desenho ampliado
XC,LB=379.5,24.5;yl=lambda x:191.9+5.2*np.clip(np.abs((x-XC)/25),0,1.05)**2.2 # linha entre os lábios
def franze(im,f): # sobrancelhas puxadas para dentro e olhos apertados: esforço, sem dor
    x0,x1,y0,y1=320,440,90,176;q=im[(y0-O[1])*F:(y1-O[1])*F,(x0-O[0])*F:(x1-O[0])*F].astype('float32');h,w=q.shape[:2];Y,X=np.mgrid[0:h,0:w].astype('float32')/F;X+=x0;Y+=y0;U=X.copy();V=Y.copy();b=np.clip(np.minimum.reduce([X-x0,x1-X,Y-y0,y1-Y])/8,0,1)
    for cx,cy,dx,dy,sx,sy in ((365,130,2.4,4.6,11,8),(393,130,-2.4,4.6,11,8),(346,128,.8,1.2,14,8),(412,128,-.8,1.2,14,8),(348,150,0,-1.8,17,7),(409,150,0,-1.8,17,7)):g=np.exp(-((X-cx)/sx)**2-((Y-cy)/sy)**2)*b*f;U-=dx*g;V-=dy*g
    a=im.copy();r=cv2.remap(q,(U-x0)*F,(V-y0)*F,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);a[(y0-O[1])*F:(y1-O[1])*F,(x0-O[0])*F:(x1-O[0])*F]=np.clip(r,0,255).round().astype('uint8');return a
def abre(im,D,LB=24.5,ex=.62):
    a=im.astype('float32').copy();x0,x1,y0,y1=300,460,150,300;q=a[(y0-O[1])*F:(y1-O[1])*F,(x0-O[0])*F:(x1-O[0])*F].copy();h,w=q.shape[:2];xs=x0+(np.arange(w)+.5)/F;ys=y0+(np.arange(h)+.5)/F
    mx=np.repeat(np.arange(w,dtype='float32')[None],h,0);my=np.zeros((h,w),'float32');dentro=np.zeros((h,w),'float32');topo=np.zeros(w);fundo=np.zeros(w)
    for i,x in enumerate(xs):
        L=yl(x);s=L+np.linspace(0,110,900);k=np.clip((s-L)/30,0,1);k=k*k*(3-2*k);u=(x-XC);boca=np.clip(1-(u/LB)**2,0,1)**ex;queixo=np.exp(-(u/40)**4);desce=1-np.clip((s-L-34)/52,0,1)**1.3
        y=s+D*(boca*(1-k)+.80*queixo*k)*desce;y=np.maximum.accumulate(y+np.arange(900)*1e-5);topo[i],fundo[i]=L,y[0];src=np.where(ys<=L,ys,np.interp(ys,y,s));my[:,i]=(src-y0)*F-.5;dentro[:,i]=np.clip((ys-L)*F+.5,0,1)*np.clip((y[0]-ys)*F+.5,0,1)*min(1,max(0,(y[0]-L)*F-.6))
    r=cv2.remap(q,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    Y,X=np.repeat(ys[:,None],w,1),np.repeat(xs[None],h,0);T,B=topo[None],fundo[None];v=np.clip((Y-T)/np.maximum(B-T,.5),0,1)[...,None]
    cor=np.array([34,13,11],'float32')*(1-v)+np.array([74,24,22],'float32')*v
    ling=np.clip(1.15-(((X-XC)/15.5)**2+((Y-(T+D*1.02))/(D*.44))**2),0,1)[...,None]**.5;cor=cor*(1-ling)+np.array([128,54,48],'float32')*ling # língua
    dt=D*.15*np.clip(1-((X-XC)/14)**2,0,1)**.5;den=np.clip((T+1.2+dt-Y)*F*.7+.5,0,1)*np.clip((Y-T-.7)*F*.7+.5,0,1)*(dt>.3);cor=cor*(1-den[...,None])+np.array([176,152,130],'float32')*den[...,None] # dentes de cima
    m=cv2.GaussianBlur(dentro,(0,0),.9)[...,None];r[...,:3]=r[...,:3]*(1-m)+cor*m
    e=np.zeros((h,w),'uint8') # contorno de nanquim da boca aberta
    P=[(int((x-x0)*F*8),int((y-y0)*F*8)) for x,y in zip(xs,fundo) if abs(x-XC)<LB];cv2.polylines(e,[np.array(P,'int32')],False,255,6,cv2.LINE_AA,3);P=[(int((x-x0)*F*8),int((y-y0)*F*8)) for x,y in zip(xs,topo) if abs(x-XC)<LB+.5];cv2.polylines(e,[np.array(P,'int32')],False,255,7,cv2.LINE_AA,3)
    e=(e.astype('float32')/255)[...,None];r[...,:3]=r[...,:3]*(1-e)+np.array([18,10,9],'float32')*e;r=np.clip(r,0,255);r[...,3]=np.where(r[...,3]>250,255,r[...,3])
    b=np.minimum.reduce([X-x0,x1-X,Y-y0,y1-Y]);b=np.clip(b/6,0,1)[...,None];a[(y0-O[1])*F:(y1-O[1])*F,(x0-O[0])*F:(x1-O[0])*F]=q*(1-b)+r*b;return a.round().astype('uint8')
if __name__=='__main__':
    im=np.array(Image.open(f'{o}/amp/medium-gira-original_100_40.png').convert('RGBA'));P=Image.new('RGB',(3*700,820),(225,190,150))
    for i,(D,L,f) in enumerate(((0,0,0),(6,20,.6),(15,20.5,1))):
        r=im if D==0 else abre(franze(im,f),D,L,.36)
        if i:Image.fromarray(r).save(f'{o}/amp/medium-geme{i}_100_40.png',compress_level=3)
        c=Image.fromarray(r[(70-40)*4:(270-40)*4,(290-100)*4:(466-100)*4]).resize((690,784),Image.LANCZOS);P.paste(c,(i*700+5,18),c)
    P.save(o+'/geme.jpg',quality=92)
