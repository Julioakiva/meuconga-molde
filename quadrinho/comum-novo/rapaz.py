# o rapaz da camisa florida: três poses, boca aberta/fechada; cabeça, mãos e ombros se mexem devagar
import os,sys,math,numpy as np,cv2
o=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,o);import flow
PT=dict(
 animado=dict(c=(585,1010),piv=(575,1085),e=1.0,pts=dict(topo=(610,530),testa=(590,700),queixo=(560,1020),orelha=(750,850),gola=(570,1160),ombE=(330,1190),ombD=(900,1190),dedo=(170,870),mao=(210,1060),pulso=(200,1190),cotE=(150,1600),cotD=(1040,1690),mao2=(500,1880),peito=(570,1400),cint=(580,1980))),
 confuso=dict(c=(600,1010),piv=(612,1070),e=1.0,pts=dict(topo=(600,540),testa=(600,700),queixo=(610,1000),orelha=(730,830),maoC=(420,740),gola=(610,1150),pulso=(350,880),cotE=(130,1190),ombE=(330,1090),ombD=(900,1120),mao=(760,1590),cotD=(1050,1640),peito=(590,1400),cint=(590,1950))),
 assustado=dict(c=(590,1010),piv=(590,1070),e=1.0,pts=dict(topo=(590,530),testa=(590,700),queixo=(590,1010),maoE=(440,760),maoD=(760,760),gola=(590,1150),cotE=(110,1180),cotD=(1060,1180),ombE=(330,1090),ombD=(860,1090),peito=(590,1400),cint=(590,1950))))
CAB=dict(animado=('topo','testa','queixo','orelha'),confuso=('topo','testa','queixo','orelha','maoC'),assustado=('topo','testa','queixo','maoE','maoD'))
def _amarelo(c): # quanto cada ponto é camisa amarela
    r,g,b=c[...,0],c[...,1],c[...,2];return np.clip((np.minimum(r,g)-b-38)/40,0,1)*np.clip((g/np.maximum(r,1)-.70)/.06,0,1)
def _prepara():
    z=np.load(o+'/desenhos/rapaz-recorte.npz');Z={k:z[k] for k in z.files};m=_amarelo(Z['animado0c'])*(Z['animado0a']>.9);alvo=(Z['animado0c']*m[...,None]).sum((0,1))/m.sum();B={}
    for p in PT:
        L=[]
        for b in(0,1):
            c,a=Z[f'{p}{b}c'],Z[f'{p}{b}a'];m=_amarelo(c);w=m*(a>.9);q=alvo/((c*w[...,None]).sum((0,1))/w.sum());c=c*(1-m[...,None])+np.clip(c*q,0,255)*m[...,None];L.append(flow.aumenta(c.astype('float32'),a,1.5)) # a camisa com o mesmo amarelo nas três poses
        B[p]=flow.Boneco(L,1.5,PT[p]['pts'],CAB[p],PT[p]['piv'])
    return B
B=_prepara()
def figura(pose,b,z,pos,giro=0,t=0,cab=0,en=0): # pos = onde fica o meio do pescoço
    p=PT[pose];g=cab+1.6*math.sin(t*2.3+.4)-1.5*en;m={}
    if pose=='animado':m=dict(dedo=(9*math.sin(t*5.6),-7*abs(math.sin(t*2.8))),mao=(4*math.sin(t*5.6),-5*abs(math.sin(t*2.8))),pulso=(1.5*math.sin(t*5.6),-2),mao2=(0,3*math.sin(t*2.1)))
    elif pose=='confuso':m=dict(mao=(5*math.sin(t*3.1),-9*abs(math.sin(t*3.1))),cotE=(0,4*math.sin(t*2.2)))
    else:m=dict(cotE=(5*math.sin(t*9),4*math.sin(t*7)),cotD=(-5*math.sin(t*9),4*math.sin(t*7)))
    return B[pose].desenha(b,z*p['e'],p['c'],pos,giro,(g,2*math.sin(t*1.7),-4*en),m,.004*math.sin(t*2.4))
if __name__=='__main__':
    L=[]
    for i,(p,b,t) in enumerate((('animado',1,.2),('animado',0,.9),('confuso',1,.3),('confuso',0,1.1),('assustado',1,.1),('assustado',0,.5))):
        tl=np.zeros((1920,1080,3),'float32');tl[:]=(120,64,40);x=figura(p,b,1.1,(540,1040),0,t);tl=tl*(1-x[...,3:]/255)+x[...,:3];L.append(cv2.resize(tl,(330,587),interpolation=cv2.INTER_AREA))
    cv2.imwrite(o+'/ver/rapaz-poses.jpg',cv2.cvtColor(np.hstack(L).clip(0,255).astype('uint8'),cv2.COLOR_RGB2BGR),[1,92])
