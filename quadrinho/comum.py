# ferramentas do quadrinho sem os personagens: tempos, bocas, riscos, placas, fumaça, luz e o boneco de meio corpo
import re,math,json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
import os
AQUI=os.path.dirname(os.path.abspath(__file__));FONTES=next(p for p in (AQUI+"/fontes",os.environ.get("FONTES","")) if os.path.isdir(p))
FPS=30;LARG,ALT=1080,1920
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))));pulso=lambda t,a,b,c,d:ss(a,b,t)*(1-ss(c,d,t));lerp=lambda a,b,u:a+(b-a)*u
sai=lambda u:1-(1-min(1,max(0,u)))**3
def tranco(t,t0,amp,f=11,cai=.13): # sacudida curta da câmera
    if t<t0:return 0,0
    k=amp*math.exp(-(t-t0)/cai);return k*math.sin((t-t0)*f*6.283),k*.7*math.sin((t-t0)*f*6.283*1.31+1.2)
V='aeiouáàâãéêíóôõúü'
def silabas(p):
    p=re.sub(r'[^a-zà-úç]','',p.lower());p=re.sub(r'([qg])u(?=[eiéêí])',r'\1',p);nuc=[];i=0
    while i<len(p):
        if p[i] in V:
            j=i+1
            while j<len(p) and p[j] in 'iuoae' and not(p[j-1] in V and p[j] in 'ae' and p[j-1] not in 'iuãõ'):j+=1
            nuc.append((i,j));i=j
        else:i+=1
    r=[]
    for k,(a,b) in enumerate(nuc):
        con=p[0 if k==0 else nuc[k-1][1]:a]
        if k and len(con)>1 and con[-2:] not in('nh','lh','ch','rr','ss','pr','tr','br','cr','dr','fr','gr','pl','cl','bl','fl','gl'):con=con[-1:]
        elif k and len(con)>2:con=con[-2:]
        r.append((con,p[a:b]))
    return r
def boca(palavras,energia,N):
    """palavras = [{w,s,d}] em tempo de vídeo; devolve 0/1 por quadro: fecha na consoante, abre na vogal"""
    alvo=[];ab=0
    for w in palavras:
        sl=silabas(w['w']);pes=[1+(.9 if k==len(sl)-1 and w['w'][-1] in '…!?.' and w['d']>.5 else 0) for k in range(len(sl))];t=w['s']
        for (con,vog),pz in zip(sl,pes):
            ab=ab if alvo and not con else t;d=w['d']*pz/sum(pes);f=(.066 if alvo and t-ab>.26 else 0) if not con else min(.11,max(.055,d*(.42 if con[0] in 'mbpfv' else .34)));alvo.append((t+f-.03,t+d-.03));t+=d
    est=[];s=0;h=9
    for i in range(N):
        t=(i+.5)/FPS;q=int(any(a<=t<z for a,z in alvo) and energia(t+.03)>.06)
        if q!=s and h>=2:s=q;h=0
        h+=1;est.append(s)
    return est
def poe(tl,x):
    L=np.where(x[::4,::4,3].any(1))[0]
    if not len(L):return
    a,b=max(0,L[0]*4-4),L[-1]*4+8;x=x[a:b].astype('float32');q=tl[a:b];q*=cv2.merge([1-x[...,3]*(1/255)]*3);q+=x[...,:3]
# ---------- traços de quadrinho ----------
def _riscos(seed,cx,cy,rx,ry,n,larg):
    r=np.random.default_rng(seed);z=2;im=np.zeros((ALT//1,LARG//1),'uint8')
    for i in range(n):
        a=2*math.pi*(i+r.random()*.9)/n;w=larg*(.25+r.random()**2);k=.86+r.random()*.55;p0=(cx+rx*k*math.cos(a),cy+ry*k*math.sin(a));R=2400
        p=[p0,(cx+R*math.cos(a-w),cy+R*math.sin(a-w)),(cx+R*math.cos(a+w),cy+R*math.sin(a+w))];cv2.fillPoly(im,[np.round(np.array(p)*16).astype('int32')],255,cv2.LINE_AA,4)
    return im.astype('float32')
_cr={}
def riscos(tl,t,centro=(540,900),raio=(560,860),n=84,larg=.020,cor=(20,11,9),forca=1,seed=1):
    v=int(t*10)%3;k=(centro,raio,n,larg,seed,v)
    if k not in _cr:_cr[k]=_riscos(seed*10+v,*centro,*raio,n,larg)
    a=_cr[k][...,None]/255*forca;tl*=1-a;tl+=np.array(cor,'float32')*a
def _gota():
    im=Image.new('RGBA',(240,320),(0,0,0,0));d=ImageDraw.Draw(im);p=[];
    for i in range(73):
        a=math.pi*2*i/72-math.pi/2;r=78;x=120+r*math.cos(a)*(1-.0);y=205+r*math.sin(a)
        if math.sin(a)<0:k=-math.sin(a);x=120+r*math.cos(a)*(1-.55*k**1.4);y=205-k*(r+95)*(.55+.45*k)
        p.append((x,y))
    d.polygon(p,fill=(196,230,244,255));d.line(p+[p[0]],fill=(18,13,14,255),width=15,joint='curve');d.ellipse((84,196,108,244),fill=(255,255,255,255));x=np.array(im.resize((120,160),Image.LANCZOS)).astype('float32');x[...,:3]*=x[...,3:]/255;return x
GOTA=_gota()
def gota(tl,x,y,s=1,rot=0,al=1):
    c,n=math.cos(rot)*s,math.sin(rot)*s;m=np.float32([[c,-n,x-c*60+n*80],[n,c,y-n*60-c*80]]);poe(tl,np.clip(cv2.warpAffine(GOTA,m,(LARG,ALT),flags=cv2.INTER_LINEAR)*al,0,255))
# ---------- letras ----------
FT=lambda n,s:ImageFont.truetype(f'{FONTES}/{n}.ttf',s)
def legenda(txt,cor=(255,211,77,255),tam=104,fonte='Kalam-Bold',borda=11,tinta=(24,11,7,255)):
    f=FT(fonte,tam);im=Image.new('RGBA',(1080,360),(0,0,0,0));d=ImageDraw.Draw(im);w=d.textlength(txt,font=f)
    while w>930:tam-=4;f=FT(fonte,tam);w=d.textlength(txt,font=f)
    d.text((540,180),txt,font=f,fill=cor,anchor='mm',stroke_width=borda,stroke_fill=tinta);z=np.array(im).astype('float32');z[...,:3]*=z[...,3:]/255;sb=cv2.GaussianBlur(z[...,3],(0,0),12)*.55;return np.dstack([z[...,:3],z[...,3]+sb*(1-z[...,3]/255)])
def carimba(tl,im,t,a,x=540,y=1490,giro=0,forca=.14):
    k=1-forca*(1-sai((t-a)/.13));c,n=math.cos(math.radians(giro))*k,math.sin(math.radians(giro))*k;hx,hy=im.shape[1]/2,im.shape[0]/2;poe(tl,np.clip(cv2.warpAffine(im,np.float32([[c,-n,x-c*hx+n*hy],[n,c,y-n*hx-c*hy]]),(LARG,ALT),flags=cv2.INTER_LINEAR),0,255))
def estrela(tl,x,y,r,rot=0,al=1): # brilho de quatro pontas
    n=int(r*2.6)+4;z=4;im=np.zeros((n*z,n*z),'uint8');mi=im.copy();c=n*z/2
    def pt(k):
        P=[]
        for i in range(96):
            a=2*math.pi*i/96;u,v=math.cos(a),math.sin(a);u,v=math.copysign(abs(u)**3.6,u)*.72,math.copysign(abs(v)**3.6,v);P.append((c+k*z*(u*math.cos(rot)-v*math.sin(rot)),c+k*z*(u*math.sin(rot)+v*math.cos(rot))))
        return [np.round(np.array(P)).astype('int32')]
    cv2.fillPoly(im,pt(r),255);cv2.fillPoly(mi,pt(r),255);im=cv2.dilate(im,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(6*z+1,6*z+1)));R=lambda q:cv2.resize(q,(n,n),interpolation=cv2.INTER_AREA).astype('float32')[...,None]/255
    A,B=R(im)*al,R(mi)*al;x0,y0=int(x-n/2),int(y-n/2);q=tl[y0:y0+n,x0:x0+n];q*=1-A;q+=np.array([26,14,10],'float32')*(A-B)+np.array([255,244,196],'float32')*B
def placa(txt,tam=92,cor=(255,208,56),tinta=(20,12,10)): # caixa de narrador de gibi (aceita mais de uma linha)
    z3=3;tam*=z3;f=FT('Bangers',tam);L=txt.split('\n');n=len(L);d0=ImageDraw.Draw(Image.new('L',(9,9)));w=int(max(d0.textlength(q,font=f) for q in L))+tam;h=int(tam*(1.55+1.18*(n-1)));w//=z3;h//=z3;im=Image.new('RGBA',((w+60)*z3,(h+60)*z3),(0,0,0,0));d=ImageDraw.Draw(im);p3=lambda L:[(a*z3,b*z3) for a,b in L]
    d.polygon(p3([(34,38),(w+34,30),(w+42,h+34),(28,h+42)]),fill=(0,0,0,110));d.polygon(p3([(18,22),(w+18,12),(w+24,h+14),(12,h+24)]),fill=(*tinta,255));d.polygon(p3([(27,31),(w+9,21),(w+14,h+5),(21,h+15)]),fill=(*cor,255))
    for k,q in enumerate(L):d.text(((w/2+18)*z3,(h/2+20)*z3+(k-(n-1)/2)*tam*1.18),q,font=f,fill=(*tinta,255),anchor='mm')
    im=im.resize((w+60,h+60),Image.LANCZOS);z=np.array(im).astype('float32');z[...,:3]*=z[...,3:]/255;return z
yy,xx=np.mgrid[0:ALT,0:LARG].astype('float32')
VIN=(1-.62*np.clip(np.hypot((xx-540)/760,(yy-860)/1240)-.52,0,1)**1.2)[...,None].astype('float32')

# ---------- luz, fumaça e chão ----------
from figura import Figura,brilho_volta,nuvem
def estica(x,ey,px,py,ex=1,rasto=0): # estica ou achata em volta dos pés; rasto = borrão de movimento
    x=cv2.warpAffine(x,np.float32([[ex,0,px-ex*px],[0,ey,py-ey*py]]),(LARG,ALT),flags=cv2.INTER_LINEAR) if (ex,ey)!=(1,1) else x
    return cv2.blur(x,(1,int(rasto)*2+1)) if rasto>=1 else x
NV=[nuvem(k) for k in (3,8)]
R=np.random.default_rng(11);PO=[(R.random(),R.random(),R.random(),R.random()) for _ in range(46)] # poeira dourada
amola=lambda t,f,c:math.exp(-t/c)*math.cos(t*f) if t>0 else 0 # balanço que vai parando
def fumaca(tl,t,cx,base,larg,alto,forca,cor=(255,226,176)):
    h,w=ALT//4,LARG//4;y,x=np.mgrid[0:h,0:w].astype('float32')*4;p=lambda n,vx,vy,e:cv2.remap(np.tile(NV[n],(2,2)),(((x*e+vx*t)%512)).astype('float32'),(((y*e+vy*t)%512)).astype('float32'),cv2.INTER_LINEAR)
    d=p(0,26,190,.55)*.6+p(1,-34,280,.80)*.55;m=np.exp(-((x-cx)/larg)**2)*np.clip((base+60-y)/200,0,1)*np.clip((y-(base-alto))/(alto*.55),0,1);a=np.clip((d+.35)*.75,0,1)**1.3*m*forca;a=cv2.resize(a,(LARG,ALT),interpolation=cv2.INTER_CUBIC).clip(0,.92)[...,None];tl+=(255-tl).clip(0,255)*a*np.array(cor,'float32')/255
def poeira(tl,t,cx,base,forca,larg=430,alto=1250):
    for a,b,c,d in PO:
        u=(t*(.35+.5*b)+a)%1;xx_=cx+(c-.5)*2*larg*(.55+.45*u)+30*math.sin(t*3+a*20);yy_=base-u*alto;r=(3+7*d)*math.sin(math.pi*u)*forca
        if r>1.2 and 0<=xx_<LARG and 0<=yy_<ALT:cv2.circle(tl,(int(xx_*8),int(yy_*8)),int(r*8),(255,226,150),-1,cv2.LINE_AA,3)
def chao(tl,cx,cy,rx,ry,f,cor): # poça de luz no chão
    y,x=np.mgrid[0:ALT//4,0:LARG//4].astype('float32')*4;g=np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2))*f;tl+=cv2.resize(g,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*np.array(cor,'float32')
def pes(tl,cx,cy,rx,ry,f): # sombra dos pés
    y,x=np.mgrid[0:ALT//4,0:LARG//4].astype('float32')*4;g=1-f*np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2)**1.3);tl*=cv2.resize(g,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]
OUROL=np.array([255,186,84],'float32')
def raios(tl,cx,base,f,t): # feixes de luz que sobem do chão
    im=np.zeros((ALT//4,LARG//4),'float32')
    for k in range(9):
        a=(k-4)*.12+.03*math.sin(t*2.3+k*1.7);g=(.45+.55*math.sin(t*5.1+k*2.4)**2);w=.030+.02*math.sin(k*3.1)**2;p=[(cx+(k-4)*34,base),(cx+(k-4)*34+math.sin(a-w)*1700,base-math.cos(a-w)*1700),(cx+(k-4)*34+math.sin(a+w)*1700,base-math.cos(a+w)*1700)];q=np.zeros_like(im);cv2.fillPoly(q,[np.round(np.array(p)/4*16).astype('int32')],g,cv2.LINE_AA,4);im=np.maximum(im,q)
    im=cv2.GaussianBlur(im,(0,0),5);y=np.arange(ALT//4,dtype='float32')[:,None]*4;im*=np.clip((y-(base-1500))/1100,0,1);tl+=cv2.resize(im,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*f*OUROL
def nuvenzinha(tl,B,a): # bolinhas juntas viram uma nuvem com um contorno só
    x0=int(min(x-r for x,y,r in B))-6;x1=int(max(x+r for x,y,r in B))+7;y0=int(min(y-r for x,y,r in B))-6;y1=int(max(y+r for x,y,r in B))+7
    if a<=0 or x0<0 or y0<0 or x1>=LARG or y1>=ALT:return
    m=np.zeros((y1-y0,x1-x0),'uint8');n=m.copy()
    for x,y,r in B:c=(int((x-x0)*8),int((y-y0)*8));cv2.circle(m,c,int((r+3)*8),255,-1,cv2.LINE_AA,3);cv2.circle(n,c,int(r*8),255,-1,cv2.LINE_AA,3)
    m=m[...,None]/255*a;n=n[...,None]/255*a;q=tl[y0:y1,x0:x1];q*=1-m;q+=np.array([30,18,13],'float32')*(m-n)+np.array([222,178,136],'float32')*n
# ---------- boneco de meio corpo ----------
KM=3 # pixels guardados por pixel do desenho
ler=lambda n:np.array(Image.open(n).convert("RGBA")).astype("float32")
def _pl(p,W,H,s):m=np.zeros((H,W),'uint8');cv2.fillPoly(m,[np.round(np.array(p)*16).astype('int32')],255,cv2.LINE_AA,4);return cv2.GaussianBlur(m.astype('float32')/255,(0,0),s)[...,None]
def remenda(base,bo,q,qo,poly,s=5): # cola um pedaço ampliado (boca ou rosto) por cima do outro; bo, qo = canto de cada um no desenho
    b=base.copy();X,Y=(qo[0]-bo[0])*4,(qo[1]-bo[1])*4;h,w=q.shape[:2];m=_pl([((x-qo[0])*4,(y-qo[1])*4) for x,y in poly],w,h,s);z=b[Y:Y+h,X:X+w];z[:]=z*(1-m)+q*m;return b
_r=np.random.default_rng(4)
def fecha(a): # textura de papel e tamanho de uso
    h,w=a.shape[:2];g=cv2.resize(_r.normal(size=(h//5+1,w//5+1)).astype('float32'),(w,h),interpolation=cv2.INTER_CUBIC)+.8*cv2.resize(_r.normal(size=(h//2+1,w//2+1)).astype('float32'),(w,h),interpolation=cv2.INTER_LINEAR);c=a[...,:3]*(1+.017*g)[...,None]
    al=a[...,3:]/255;x=np.dstack([np.clip(c,0,255)*al,a[...,3]]);return np.clip(cv2.resize(x,(w*KM//4,h*KM//4),interpolation=cv2.INTER_AREA),0,255).round().astype('uint8')
class Meio:
    def __init__(s,bocas,orig,pts):s.im=[fecha(b) for b in bocas];s.o=orig;s.n=list(pts);s.p=np.array([complex(*pts[k]) for k in s.n])
    def desenha(s,b,z,foco,pos,mexe=None,cabeca=(0,0,0),piv=None,grupo=(),giro=0,alfa=1.7,balanco=0,t=0,cab_x=None):
        """z = pixels da tela por pixel do desenho; cabeca = (graus, dx, dy) aplicado aos pontos do grupo em volta de piv"""
        q=10;gy,gx=np.mgrid[0:ALT+q:q,0:LARG+q:q].astype('float64');V=((gx-pos[0])+1j*(gy-pos[1]))/z*np.exp(-1j*np.radians(giro))+complex(*foco);P=s.p.copy();g,dx,dy=cabeca
        for i,n in enumerate(s.n):
            if n in grupo:P[i]=(P[i]-complex(*piv))*np.exp(1j*np.radians(g))+complex(*piv)+dx+1j*dy
            if mexe and n in mexe:P[i]+=complex(*mexe[n])
        f=V.ravel();d=np.abs(P[None]-f[:,None])**2+1e-3;W=d**-alfa;Ws=W.sum(1);pc=(W@P)/Ws;qc=(W@s.p)/Ws;a=(W*np.conj(P[None]-pc[:,None])*(s.p[None]-qc[:,None])).sum(1);a/=np.abs(a)+1e-9;V=(a*(f-pc)+qc).reshape(V.shape)
        X,Y=V.real.copy(),V.imag.copy()
        if balanco and cab_x:lado=np.clip((np.abs(X-cab_x[0])-cab_x[1])/50,0,1)*np.clip((Y-130)/80,0,1)*np.clip((470-Y)/60,0,1);X+=balanco*lado*np.sin(t*7.5+Y/40+(X>cab_x[0])*1.9);Y+=.5*balanco*lado*np.sin(t*6.1+Y/30)
        M=lambda u:cv2.warpAffine(u.astype('float32'),np.float32([[q,0,0],[0,q,0]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        im=s.im[b];r=cv2.remap(im,M((X-s.o[0])*KM),M((Y-s.o[1])*KM),cv2.INTER_LINEAR if z<=KM else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT).astype('float32');return np.clip(r,0,255)
