# moça nova (tranças, blusa verde): quatro poses, duas bocas, cabeça e mãos que se mexem
import os,sys,math,numpy as np,cv2
from PIL import Image
import flow
o=os.path.dirname(os.path.abspath(__file__));D=o+'/desenhos/';K=1.30;NPZ=D+'moca.npz'
# centro do rosto, quanto aumentar para a cabeça ficar sempre do mesmo tamanho, e os pontos que se mexem
POSE={'aflita':dict(c=(566,600),e=1.0,piv=(566,850),pts=dict(topo=(530,190),testa=(560,420),queixo=(568,800),orE=(385,600),orD=(745,600),rabo=(290,780),rab2=(800,800),pesc=(566,900),omE=(210,960),omD=(925,960),maoE=(330,1200),maoD=(830,1360),cotE=(130,1500),cotD=(1010,1500),peito=(566,1250),cint=(566,1680),bE=(240,1960),bD=(900,1960)),cab=('topo','testa','queixo','orE','orD')),
 'desconfiada':dict(c=(545,690),e=1.0,piv=(560,900),pts=dict(topo=(600,270),testa=(530,500),queixo=(545,850),orE=(385,700),orD=(715,690),rabo=(850,800),pesc=(620,960),omE=(200,1010),omD=(930,1010),mao=(540,980),pul=(480,1130),cotE=(230,1560),cotD=(950,1600),peito=(620,1350),cint=(560,1760),bE=(230,1960),bD=(880,1960)),cab=('topo','testa','queixo','orE','orD','mao')),
 'animada':dict(c=(540,830),e=1.19,piv=(600,1030),pts=dict(topo=(680,500),testa=(550,660),queixo=(540,985),orD=(735,840),face=(440,850),rabo=(840,900),pesc=(620,1080),omE=(330,1130),omD=(900,1130),dedo=(180,860),mao=(205,1060),pul=(200,1180),cotE=(150,1560),cotD=(1000,1650),peito=(560,1400),cint=(560,1740),mao2=(540,1840),bE=(260,1960),bD=(870,1960)),cab=('topo','testa','queixo','orD','face')),
 'impressionada':dict(c=(505,690),e=1.05,piv=(590,930),pts=dict(topo=(670,370),testa=(520,500),queixo=(485,870),orD=(735,710),face=(395,700),rabo=(860,800),pesc=(590,990),omE=(200,1090),omD=(970,1080),mao=(520,1220),pul=(660,1380),cotE=(170,1600),cotD=(960,1720),peito=(500,1500),cint=(550,1800),bE=(180,1960),bD=(870,1960)),cab=('topo','testa','queixo','orD','face')),
 'arranca':dict(c=(600,800),e=1.19,piv=(660,1010),pts=dict(topo=(760,510),testa=(625,640),queixo=(560,1005),orD=(812,830),face=(505,790),rabo=(960,980),rab2=(900,1420),pesc=(690,1050),omE=(400,1080),omD=(790,1100),cotA=(135,690),brA=(330,700),mao=(400,880),pul=(290,980),cotE=(160,1340),peito=(560,1250),cint=(540,1720),bE=(290,1960),bD=(880,1960)),cab=('topo','testa','queixo','orD','face'))}
VERDE=np.array([54.,-27.,30.],'float32') # a mesma cor de blusa em todos os desenhos (Lab)
def iguala(cor,al): # a blusa vem um pouco diferente em cada desenho: puxa todas para o mesmo verde
    lab=cv2.cvtColor((cor/255).astype('float32'),cv2.COLOR_RGB2LAB);h=lab.shape[0];m=((lab[...,1]<-9)&(lab[...,2]>4)&(al>.6)).astype('uint8');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),'uint8'));n,L,st,_=cv2.connectedComponentsWithStats(m);g=np.isin(L,[k for k in range(1,n) if st[k,4]>1500]);med=np.median(lab[g],0);s=cv2.GaussianBlur(g.astype('float32'),(0,0),1.4)[...,None];lab+=s*(VERDE-med)*np.array([.75,.9,.9],'float32');return np.clip(cv2.cvtColor(lab,cv2.COLOR_LAB2RGB)*255,0,255),med
def limpa(cor,al,c): # risquinhos do fundo azul que ficaram presos entre as tranças viram cabelo
    u=cor.round().clip(0,255).astype('uint8');lab=cv2.cvtColor(u.astype('float32')/255,cv2.COLOR_RGB2LAB);H,W=al.shape;y,x=np.mgrid[0:H,0:W];rosto=((x-c[0])/150)**2+((y-c[1])/215)**2<1
    m=(((lab[...,2]<-2.5)&(lab[...,0]>34)&(al>.05)&~rosto)|((lab[...,2]<3.6)&(lab[...,0]>50)&(lab[...,1]>-6)&(al>.05)&~rosto&(y<c[1]+345))).astype('uint8');n,L,st,_=cv2.connectedComponentsWithStats(m);g=np.isin(L,[k for k in range(1,n) if st[k,4]>=10]).astype('uint8');g=cv2.dilate(g,np.ones((5,5),'uint8'));r=cv2.inpaint(u,g,5,cv2.INPAINT_TELEA).astype('float32');s=cv2.GaussianBlur(g.astype('float32'),(0,0),.8)[...,None];print('  risquinhos azuis:',int(m.sum()),'pontos');return cor*(1-s)+r*s
SO=None
def faz():
    Z={}
    for n in (SO or POSE):
        f,a=[np.asarray(Image.open(f'{D}{n}-{j}.png').convert('RGB')) for j in(0,1)];c,al=flow.recorta(Image.fromarray(f));c2,_=flow.recorta(Image.fromarray(a));muda=np.abs(f.astype(int)-a.astype(int)).max(2)>0;c2=np.where(cv2.dilate(muda.astype('uint8'),np.ones((5,5)))[...,None]>0,c2,c);c=limpa(c,al,POSE[n]['c']);c2=limpa(c2,al,POSE[n]['c'])
        c,med=iguala(c,al);c2,_=iguala(c2,al);print(n,'verde antes',med.round(1),'boca muda',int(muda.sum()),'pontos');Z[n+'0']=flow.aumenta(c,al,K);Z[n+'1']=flow.aumenta(c2,al,K)
    np.savez(NPZ,**Z)
if not os.path.exists(NPZ):
    SO=['arranca'];_v=dict(np.load('/tmp/claude-0/s/549310663634/scratchpad/porta/desenhos/moca.npz'));_g=NPZ;NPZ=_g+'.tmp.npz';faz();_v.update(np.load(NPZ));os.remove(NPZ);NPZ=_g;np.savez(NPZ,**_v)
_z=np.load(NPZ);B={n:flow.Boneco([_z[n+'0'],_z[n+'1']],K,p['pts'],p['cab'],p['piv']) for n,p in POSE.items()}
def figura(qual,b,z,pos,giro=0,dy=0,t=0,cab=None,mexe=None,resp=None):
    p=POSE[qual];k=z*p['e'];g=1.1*math.sin(t*2.3+.6) if cab is None else cab;r=.004*math.sin(t*2.6) if resp is None else resp;m=dict(rabo=(5*math.sin(t*3.1),0)) if 'rabo' in p['pts'] else {}
    if qual=='aflita':m.update(maoE=(0,9*math.sin(t*8.5)),maoD=(0,9*math.sin(t*8.5+1.2)),rab2=(4*math.sin(t*3+2),0))
    if qual=='animada':m.update(dedo=(5*math.sin(t*10),0))
    if qual=='arranca':m.update(mao=(7*math.sin(t*13),5*math.sin(t*17)),rab2=(9*math.sin(t*5+1),0))
    m.update(mexe or {});return B[qual].desenha(b,k,p['c'],pos,giro*.5,(g+giro*.5,0,dy/k),m,r)
def desenha(tl,qual,b,z,pos,giro=0,dy=0,t=0,**k):
    x=figura(qual,b,z,pos,giro,dy,t,**k);tl*=1-x[...,3:]/255;tl+=x[...,:3]
if __name__=='__main__':
    S=Image.new('RGB',(5*400,2*706))
    for i,n in enumerate(POSE):
        for j in(0,1):
            tl=np.zeros((1920,1080,3),'float32');tl[:]=(150,84,48);desenha(tl,n,j,.92,(560,760),(-1)**j*3,0,1.0+j);S.paste(Image.fromarray(tl.clip(0,255).astype('uint8')).resize((396,704),Image.LANCZOS),(i*400,j*706))
    S.save(o+'/moca-nova.jpg',quality=92)
