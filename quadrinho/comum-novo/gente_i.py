# personagens do vídeo da Iemanjá: recorta, limpa o vestido molhado, encaixa as bocas e deixa cabeça, braços e cabelo se mexendo
import os,sys,math,numpy as np,cv2
from PIL import Image
import flow
AQ=os.path.dirname(os.path.abspath(__file__));D=AQ+'/desenhos/';E='/home/user/meuconga-molde/trabalho/elenco-quadrinho/iemanja/';NPZ=D+'gente.npz'
CORTE={'iemanja':(60,300,1070,1860),'rosa':(80,440,1060,1860)};ARQ=dict(fecha='moca-molhada-fecha.webp',iemanja='iemanja.webp',rosa='moca-rosa.webp',concha='moca-concha.webp',praia='praia.webp')
le=lambda p:np.array(Image.open(p).convert('RGB'))
def dois(n): # o desenho em 2x (com o pedaço ampliado, se já existir)
    a=le(E+ARQ[n]);r=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);p=D+n+'-2x.png'
    if os.path.exists(p):
        q=le(p);x0,y0,x1,y1=CORTE.get(n,(0,0,a.shape[1],a.shape[0]));b=24;h,w=q.shape[:2];m=np.outer(np.clip(np.minimum(np.arange(h),h-1-np.arange(h))/b,0,1),np.clip(np.minimum(np.arange(w),w-1-np.arange(w))/b,0,1))[...,None] if n in CORTE else 1.;m=m*.62;r=r.astype('float32');z=r[2*y0:2*y1,2*x0:2*x1];z[:]=z*(1-m)+q*m # traço firme da ampliação com a textura do papel do original
    return r.astype('float32')
def pol(P,s,sh):m=np.zeros(sh,'uint8');cv2.fillPoly(m,[np.round(np.array(P,float)*2).astype('int32')],255);return cv2.GaussianBlur(m,(0,0),s).astype('float32')/255
def grao(A,x0,y0,x1,y1,sh): # textura de papel com a mesma força da pele do desenho
    g=A[2*y0:2*y1,2*x0:2*x1].mean(2);g=g-cv2.GaussianBlur(g,(0,0),4);f=np.median(np.abs(g))*1.48;n=cv2.GaussianBlur(np.random.default_rng(4).normal(size=sh).astype('float32'),(0,0),1.5);return n/n.std()*f
def verde(im,y1): # restinho do fundo verde preso no cabelo e no furo do pente fica transparente
    lab=cv2.cvtColor((im/255).clip(0,1),cv2.COLOR_RGB2LAB);m=((lab[...,1]<-5.5)&(lab[...,2]>1)).astype('uint8');m[2*y1:]=0;m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),'uint8')),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)));return cv2.GaussianBlur(m.astype('float32'),(0,0),1.2)
def sorri(C): # fecha a boca aberta da moça da concha sem perder o sorriso: o lábio de baixo sobe
    y,x=np.mgrid[0:4000:4,0:2250:4].astype('float32')/2;X=x[0];tp=np.interp(X,(484,494,510,518,535,550,565,580,592),(902,904,903.5,906,903.5,905,907.5,907,904));bt=np.interp(X,(484,492,500,508,524,540,556,570,582,592),(903,912,924,930,934,931,926,920,912,905));G_=np.where((X>484)&(X<592),np.clip(bt-tp-2.6,0,None),0);J=cv2.GaussianBlur(G_.astype('float32')[None],(0,0),11)[0]*1.0
    yy_,xx_=np.mgrid[0:4000,0:2250].astype('float32');v=yy_/2;f=lambda q:np.interp(np.arange(2250)/2,X,q).astype('float32')[None];sm=lambda a,b,z:(lambda u:u*u*(3-2*u))(np.clip((z-a)/(b-a),0,1));w=sm(948,1000,v);d=(f(G_)*(1-w)+f(J)*.85*w)*(1-sm(1006,1090,v))*(v>f(tp)+1.2);return cv2.remap(C.astype('float32'),xx_,yy_+2*d,cv2.INTER_CUBIC)
def vestido(im): # o vestido molhado fica branco de verdade: tira as manchas cor de pele
    m=pol([(322,1330),(352,1290),(414,1270),(470,1300),(560,1312),(650,1296),(700,1275),(722,1240),(778,1290),(806,1340),(840,1398),(832,1480),(800,1640),(780,1668),(770,1700),(345,1692),(328,1640),(330,1540),(300,1440),(302,1380)],5,im.shape[:2]);lab=cv2.cvtColor((im/255).clip(0,1),cv2.COLOR_RGB2LAB);L=cv2.GaussianBlur(lab,(0,0),3);k=np.clip((L[...,0]-60)/10,0,1)*np.clip((L[...,2]-3.0)/4,0,1)*m;k=cv2.GaussianBlur(k,(0,0),3);lab[...,1]=lab[...,1]*(1-k)+(.1)*k;lab[...,2]=lab[...,2]*(1-k)+(2.6)*k;sa=pol([(338,1688),(775,1690),(905,2004),(225,2004)],5,im.shape[:2])*np.clip((L[...,0]-60)/10,0,1);lab[...,2]=lab[...,2]*(1-sa)+np.minimum(lab[...,2],3.6)*sa;lab[...,0]+=k*np.clip(93-lab[...,0],0,12)*.8;return (cv2.cvtColor(lab,cv2.COLOR_LAB2RGB)*255).clip(0,255)
def rgba(im,tira=None):
    c,a=flow.recorta(Image.fromarray(im.clip(0,255).round().astype('uint8')))
    if tira is not None:a=a*(1-tira)
    return np.dstack([np.clip(c,0,255)*a[...,None],a*255]).round().clip(0,255).astype('uint8')
def faz():
    Z={};sh=(4000,2250);A=dois('fecha');b=le(D+'abre-4x.png');B=cv2.resize(b,(2250,4000),interpolation=cv2.INTER_CUBIC).astype('float32')
    if os.path.exists(D+'boca-4x.png'):q=le(D+'boca-4x.png');x0,y0,x1,y1=BX;q=cv2.resize(q,(2*(x1-x0),2*(y1-y0)),interpolation=cv2.INTER_AREA).astype('float32');B[2*y0:2*y1,2*x0:2*x1]=q
    G=grao(A,480,1130,680,1240,sh);M=pol([(424,780),(446,800),(470,858),(500,868),(590,866),(640,850),(688,862),(706,900),(700,980),(668,1040),(610,1080),(530,1080),(480,1020),(440,930)],5,sh);S=(cv2.cvtColor((B/255).clip(0,1),cv2.COLOR_RGB2LAB)[...,1]>4).astype('float32');AB=A*(1-M[...,None])+(B+(G*S)[...,None])*M[...,None]
    A,AB=vestido(A),vestido(AB);Z['mo0'],Z['mo1']=rgba(A,verde(A,1300)),rgba(AB,verde(AB,1300))
    C=dois('concha');C0=sorri(C);Z['co1'],Z['co0']=rgba(C,verde(C,1260)),rgba(C0,verde(C0,1260));R=dois('rosa');Z['ro0']=rgba(R,verde(R,1240))
    # Iemanjá: as pérolas que caem são refeitas por código, caindo de verdade
    I=dois('iemanja');t=np.zeros(sh,'float32');t[2*1090:2*1400,2*180:2*250]=1;t[2*1090:2*1400,2*868:2*935]=1;Z['ie0']=rgba(I,t)
    np.savez(NPZ,**Z);return Z
BX=(400,760,760,1110)
P_MO=dict(topo=(690,490),testa=(560,640),queixo=(535,990),face=(440,800),orD=(735,830),pente=(840,760),rabo=(840,930),rab2=(860,1070),pesc=(590,1070),omE=(360,1095),omD=(880,1105),cotE=(200,1630),cotD=(965,1670),maoE=(60,1170),maoD=(1070,1190),peito=(560,1450),cint=(560,1690),bE=(240,1990),bD=(890,1990))
P_CO=dict(topo=(690,490),testa=(560,640),queixo=(535,1000),face=(436,800),orD=(735,830),rabo=(840,930),rab2=(860,1080),pesc=(590,1080),omE=(340,1100),omD=(890,1110),cotE=(230,1680),cotD=(870,1740),concha=(450,1330),mao=(430,1500),pul=(640,1560),peito=(700,1400),cint=(560,1720),bE=(240,1990),bD=(890,1990))
P_RO=dict(topo=(610,480),testa=(470,650),queixo=(530,885),orD=(650,740),rabo=(760,800),rab2=(860,1130),pesc=(590,930),omE=(470,1000),omD=(800,960),cotE=(480,1260),cotD=(720,1320),mao=(300,1450),flor=(170,1375),peito=(620,1130),cint=(690,1270),jo=(290,1700),pe=(990,1690),bE=(330,1780),bD=(860,1790))
P_IE=dict(topo=(562,350),testa=(562,470),queixo=(562,615),caE=(480,600),caD=(645,600),pesc=(562,690),omE=(440,720),omD=(690,720),cotE=(330,920),cotD=(800,920),maoE=(215,1030),maoD=(910,1030),cE=(310,850),cD=(835,850),cE2=(365,1190),cD2=(765,1170),mecha=(630,960),peito=(562,830),cint=(562,1010),saiaE=(400,1350),saiaD=(740,1350),bE=(200,1640),bD=(930,1640),bC=(562,1790))
_c=('topo','testa','queixo','face','orD')
def bonecos():
    z=np.load(NPZ);z={k:z[k] for k in z.files};B=flow.Boneco;return dict(mo=B([z['mo0'],z['mo1']],2,P_MO,_c+('pente',),(590,1015)),co=B([z['co0'],z['co1']],2,P_CO,_c,(590,1020)),ro=B([z['ro0']],2,P_RO,('topo','testa','queixo','orD'),(585,880)),ie=B([z['ie0']],2,P_IE,('topo','testa','queixo','caE','caD'),(562,650)))
if __name__=='__main__':
    import time;t=time.time();Z=faz();print({k:v.shape for k,v in Z.items()},round(time.time()-t),'s')
    v=lambda k,s=.21,cor=(48,70,104):(lambda a:a[...,:3]+np.array(cor,'float32')*(1-a[...,3:]/255))(cv2.resize(Z[k],None,fx=s,fy=s,interpolation=cv2.INTER_AREA).astype('float32'));cv2.imwrite(AQ+'/ver/gente.jpg',np.hstack([v(k) for k in('mo0','mo1','co0','co1','ro0','ie0')])[...,::-1].clip(0,255).astype('uint8'))
    r=lambda k,x0,y0,x1,y1:(lambda a:a[...,:3].astype('float32')+np.array((48,70,104),'float32')*(1-a[...,3:]/255))(Z[k][2*y0:2*y1:2,2*x0:2*x1:2]);cv2.imwrite(AQ+'/ver/rostos.jpg',np.hstack([r('mo0',400,560,900,1120),r('mo1',400,560,900,1120),r('co0',400,560,900,1120),r('co1',400,560,900,1120)])[...,::-1].clip(0,255).astype('uint8'))
