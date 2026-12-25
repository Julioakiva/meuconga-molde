# Seu Zé em peças: fundo da gola, cabeça (boca fechada/aberta × pálpebra), corpo e queixo por cima da gola
import sys,numpy as np,cv2
from PIL import Image
o=sys.argv[1] if len(sys.argv)>1 else '.';sys.argv=[sys.argv[0],o];sys.path.insert(0,o)
import pecas as pc
a,ab=pc.a,pc.aberta;H,W=pc.H,pc.W;K=2 # K = quanto o desenho é ampliado antes de entrar na tela
yy,xx=np.mgrid[0:H,0:W].astype('float32')
def recorte(img):
    lab=cv2.cvtColor(img,cv2.COLOR_RGB2LAB).astype('float32');m=lab[4:160,4:-4].reshape(-1,3).mean(0);d=np.sqrt(((lab-m)**2).sum(2));p=(d<26).astype('uint8')
    n,L=cv2.connectedComponents(p,connectivity=4);b=set(L[0])|set(L[:800,0])|set(L[:800,-1]);b.discard(0);fora=np.isin(L,list(b)).astype('uint8')
    dist=cv2.distanceTransform(1-fora,cv2.DIST_L2,5);Lb,Li=m[0],lab[...,0]
    al=np.where(fora==1,0,1).astype('float32');faixa=(dist<=2.6)|((fora==1)&(cv2.distanceTransform(fora,cv2.DIST_L2,5)<=1.6))
    tinta=np.clip((Lb-Li)/(Lb-32),0,1);escuro=Li<Lb-4;rampa=np.clip((d-6)/20,0,1)
    al=np.where(faixa,np.where(escuro,tinta,np.where(fora==1,0,rampa)),al);cor=img.astype('float32').copy();cor[faixa&escuro]=(18,14,13)
    return cor,al
def poli(p,suave=.8):
    m=np.zeros((H*4,W*4),'uint8');cv2.fillPoly(m,[np.round(np.array(p,float)*4).astype('int32')],255);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('float32')/255;return cv2.GaussianBlur(m,(0,0),suave) if suave else m
GOLA=[(229.5,757),(229.5,770),(232,777),(243,791),(252,804),(263,817),(281,832),(299,849),(316,861.5),(331,873.5),(347,884),(366,894),(386,905),(401,914),(411,920.5),(419,911.5),(429,901.5),(437,892),(443,880)]
def cabeca(queixo):return poli([(0,0),(W,0),(W,757),(560,757)]+queixo+GOLA[::-1]+[(0,757)],.6)
QF=[(505,824),(497,836),(486,845),(474,850),(456,851.5),(449,857),(446,868)];QA=[(512,834),(503,848),(492,858),(480,864),(456,866),(449,867),(446,870)]
c0,a0=recorte(a);c1,a1=recorte(ab)
corpo_m=(1-cabeca(QF))*(1-poli([(227.6,700),(260,700),(260,790),(231,776),(227.6,770)],.5))
# o risco do queixo não pode ficar no corpo: tudo o que está à direita, acima do paletó, é da cabeça
corpo_m*=1-poli([(463,700),(700,700),(700,905),(560,905),(522,889),(497,874),(483,860),(471,851),(463,848)],.6)
# o corpo continua um pouco por baixo do queixo, para o queixo poder se mexer
furo=((cabeca(QF)>.02)&(xx>440)&(xx<500)&(yy>815)&(yy<875)).astype('uint8')
corpo=a.copy();
buraco=poli([(228.5,755),(228.5,771),(231,779)]+[(p[0],p[1]) for p in GOLA[3:]]+[(452,852),(458,846),(455,800),(240,752)],.7) # vão da gola: sombra
def cresce(cor,al,n=16): # estica a pele do pescoço para baixo da gola
    k=(al>.98).astype('uint8');d,l=cv2.distanceTransformWithLabels(1-k,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);py,px=np.where(k==1);ma=np.zeros(l.max()+1,'int64');ma[l[py,px]]=np.arange(len(py));q=ma[l];z=np.where((d<n)[...,None],cor[py[q],px[q]],cor);return z
def prem(cor,al):
    x=np.dstack([cor*al[...,None],al*255]).astype('float32');g=cv2.resize(x,(W*K,H*K),interpolation=cv2.INTER_LANCZOS4)
    s=g+(g-cv2.GaussianBlur(g,(0,0),1.6))*.55;al2=np.clip(g[...,3],0,255);return np.dstack([np.clip(s[...,:3],0,al2[...,None]),al2]).astype('float32')
def palpebra(img,k):
    f=pc.pisca(img,k)
    if k>.8: # fecha o olho com um traço de nanquim
        big=cv2.resize(f,(W*4,H*4),interpolation=cv2.INTER_CUBIC);m=np.zeros((H*4,W*4),'uint8')
        for e in pc.OLHOS:
            xs=np.arange(e['x'][0]+2,e['x'][1]-1,.5);u=(xs-xs[0])/(xs[-1]-xs[0]);g=2.2+2.4*np.sin(np.pi*u)**.7;t=np.array([float(e['l'](x)) for x in xs]);t=cv2.GaussianBlur(t[None].astype('float32'),(0,0),6)[0]
            for x,y,r in zip(xs,t,g):cv2.circle(m,(int(x*4),int((y-.4)*4)),int(r*2),255,-1,cv2.LINE_AA)
        m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('float32')[...,None]/255;f=(f*(1-m)+np.array([20,13,11])*m).round().astype('uint8')
    return f
CAB={}
for b,(img,al,q) in enumerate([(a,a0,QF),(ab,a1,QA)]):
    mc=cabeca(q);pe=((yy>740)&(xx<450)).astype('float32')
    for k in (0,.5,1):
        cor,_=recorte(palpebra(img,k));mm=mc*al
        lum=cor.mean(2);clara=(xx>444)&(xx<474)&(yy>846)&(yy<864)&(lum>70)&(cor[...,0]-cor[...,2]<38);cor[clara]=(18,14,13) # ponta branca da gola que veio grudada no queixo
        den=cv2.distanceTransform((mc>.5).astype('uint8'),cv2.DIST_L2,5);beira=(den<6)&(yy>757)&(xx<447) # faixa do pescoço rente à gola: pele lisa, sem o pontilhado do contorno
        pele=(mc>.98)&~beira&(yy>700)&(xx<446)&(lum>62)&(cor[...,0]-cor[...,2]>24);ext=cresce(cor,np.where(yy>700,pele,1).astype('float32'),26);ext=cv2.GaussianBlur(ext,(0,0),2.2)
        gola2=poli([(232,742),(232,772),(236,790)]+[(p[0]+1,p[1]+11) for p in GOLA[3:]]+[(446,868),(440,800),(250,742)],.6) # pescoço que entra na gola
        aa=np.maximum(mm,gola2*(xx<447)*(yy>745));cc=np.where(((mc>.5)&~beira)[...,None],cor,ext);CAB[b,k]=prem(cc,np.clip(aa,0,1))
QUE=[]
for q in (QF,QA):
    y1=max(p[1] for p in q if p[0]>455)+2;QUE.append(cv2.resize(poli([(432,700),(620,700),(620,y1-16),(500,y1-8),(484,y1-1),(470,y1+1),(432,y1+1)],2.2),(W*K,H*K),interpolation=cv2.INTER_LINEAR)[...,None])
CORPO=prem(c0,a0*corpo_m);VAO=prem(np.full((H,W,3),(30,17,13),'float32'),buraco)
if __name__=='__main__':print('peças prontas',{k:v.shape for k,v in list(CAB.items())[:1]})
