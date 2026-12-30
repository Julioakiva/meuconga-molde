# Preto-Velho: quatro poses, boca aberta/fechada e olhos que piscam; cabeça, mãos e corpo se mexem devagar
import os,sys,math,numpy as np,cv2
from PIL import Image
import flow
o=os.path.dirname(os.path.abspath(__file__));_z=np.load(o+'/desenhos/pv.npz');CAB=('topo','testa','queixo','orE','orD','abaE','abaD')
POSE=dict(
 calmo=dict(c=(563,700),e=1.0,K=1.45,piv=(563,960),pts=dict(topo=(590,380),testa=(563,560),queixo=(563,930),orE=(400,730),orD=(725,730),abaE=(250,650),abaD=(872,640),pesc=(565,1040),omE=(200,1010),omD=(930,1000),cotE=(110,1600),cotD=(1030,1590),mao=(560,1470),peito=(560,1250),cint=(560,1790),beng=(637,1900),bE=(250,1960),bD=(880,1960))),
 dedo=dict(c=(572,590),e=1.015,K=1.35,piv=(570,850),pts=dict(topo=(580,255),testa=(575,440),queixo=(570,815),orE=(410,600),orD=(722,620),abaE=(275,500),abaD=(868,490),pesc=(570,930),omE=(180,920),omD=(815,880),dedo=(955,660),mao=(925,870),pul=(950,1010),cotD=(1000,1320),cotE=(110,1450),mao2=(530,1560),peito=(540,1200),cint=(540,1800),beng=(610,1900),bE=(230,1960),bD=(800,1960))),
 bencao=dict(c=(566,440),e=1.05,K=1.35,piv=(575,700),pts=dict(topo=(560,130),testa=(565,300),queixo=(570,655),orE=(415,470),orD=(715,440),abaE=(275,420),abaD=(832,300),pesc=(580,780),omE=(330,740),omD=(930,770),dedos=(190,560),mao=(220,700),pul=(205,870),cotE=(150,1210),cotD=(1030,1200),mao2=(830,1480),peito=(580,1050),cint=(580,1750),beng=(755,1850),bE=(310,1960),bD=(880,1960))),
 senta=dict(c=(560,1050),e=1.0,K=1.0,piv=(565,625),pts=dict(topo=(555,240),testa=(560,370),queixo=(565,598),orE=(455,475),orD=(668,465),abaE=(350,440),abaD=(768,370),pesc=(565,660),omE=(330,690),omD=(815,670),mao=(590,890),cotE=(270,1000),cotD=(885,1000),peito=(565,770),cint=(565,1150),jE=(260,1250),jD=(860,1250),toco=(565,1700),peE=(340,1780),peD=(780,1780),beng=(577,1810))))
B={n:flow.Boneco([_z[f'{n}{j}'] for j in range(3) if f'{n}{j}' in _z],p['K'],p['pts'],CAB,p['piv']) for n,p in POSE.items()}
def figura(qual,b,z,pos,giro=0,cab=0,mao=0,t=0,en=0,dy=0):
    if qual in('pisca','bpisca'):qual,b=({'pisca':'calmo','bpisca':'bencao'}[qual],2 if b==0 else b)
    p=POSE[qual];k=z*p['e'];g=cab+.9*math.sin(t*1.5+.4)+1.2*en;m={}
    if qual=='dedo':m=dict(dedo=(9*math.sin(t*5.2)*mao+2*math.sin(t*2),-10*mao),mao=(3*math.sin(t*5.2)*mao,-8*mao),pul=(0,-5*mao))
    elif qual=='bencao':m=dict(dedos=(-10*mao,-6*abs(mao)),mao=(-5*mao,-4*abs(mao)))
    else:m=dict(mao=(0,3*math.sin(t*1.6+1)))
    return B[qual].desenha(b,k,p['c'],pos,giro,(g,1.5*math.sin(t*1.1),(-5*en+dy)/k),m,.0035*math.sin(t*1.9))
if __name__=='__main__':
    S=Image.new('RGB',(5*400,706))
    for i,(n,b,z,pos,m) in enumerate((('calmo',1,1.02,(540,900),0),('pisca',0,1.02,(540,900),0),('dedo',1,1.0,(540,900),1),('bencao',1,1.0,(560,900),1),('senta',0,.8,(540,860),0))):
        tl=np.zeros((1920,1080,3),'float32');tl[:]=(90,54,34);x=figura(n,b,z,pos,0,2,m,.6,.5);tl=tl*(1-x[...,3:]/255)+x[...,:3];S.paste(Image.fromarray(tl.clip(0,255).astype('uint8')).resize((396,704),Image.LANCZOS),(i*400,0))
    S.save(o+'/vovo.jpg',quality=92)
