# ferramentas do visual de quadrinho: tempos, bocas, personagens, riscos, gotas, legendas e fundo
import re,math,json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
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
# ---------- personagens ----------
import ze as Z,moca as M
from ze import CAB,CORPO,VAO,QUE,K
QX={k:v*QUE[k[0]] for k,v in CAB.items()}
u8=lambda x:np.clip(x,0,255).round().astype('uint8')
CAB={k:u8(x) for k,x in CAB.items()}
for _b in (0,1): # piscadela: só o olho da frente fecha
    for _n,_l in ((1.5,.5),(2,1)):CAB[_b,_n]=CAB[_b,0].copy();CAB[_b,_n][:,:457*K]=CAB[_b,_l][:,:457*K]
QX={k:v*QUE[k[0]] for k,v in CAB.items()};QX={k:u8(x) for k,x in QX.items()};CORPO=u8(CORPO);VAO=u8(VAO);M.MOCA=[u8(x) for x in M.MOCA]
def ze(tl,boca,lid,s,foco,pos,giro=0,dy=0,resp=1):
    base=np.array([[s/K,0,pos[0]-s*foco[0]],[0,s/K,pos[1]-s*foco[1]],[0,0,1]]);px,py=340*K,890*K;c,sn=math.cos(math.radians(giro)),math.sin(math.radians(giro))
    corpo=base@np.array([[1,0,0],[0,resp,1344*K*(1-resp)],[0,0,1]]);sobe=(890-1344)*K*(resp-1);cab=base@np.array([[c,-sn,px-c*px+sn*py],[sn,c,py-sn*px-c*py+dy*K+sobe],[0,0,1]])
    fl=cv2.INTER_AREA if s<.95 else cv2.INTER_CUBIC
    for im,m in ((VAO,corpo),(CAB[boca,lid],cab),(CORPO,corpo),(QX[boca,lid],cab)):poe(tl,cv2.warpAffine(im,m[:2].astype('float32'),(LARG,ALT),flags=cv2.INTER_CUBIC if s>.95 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT))
def moca(tl,boca,s,foco,pos,**k):poe(tl,M.moca(boca,[[s,0,pos[0]-s*foco[0]],[0,s,pos[1]-s*foco[1]]],**k))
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
FT=lambda n,s:ImageFont.truetype(f'{Z.o}/fontes/{n}.ttf',s)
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
