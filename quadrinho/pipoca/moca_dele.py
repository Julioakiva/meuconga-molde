# a moça dele com a tigela (ruiva-tigela-1): corpo, guia, tigela e mãos do desenho dele; contorno do cabelo, boca aberta e olhos fechados da moça original (o rosto é o mesmo)
import numpy as np,cv2,sys
S='/tmp/claude-0/s/549310663634/scratchpad/';O=S+'pipoca/desenhos/';sys.path.insert(0,S+'pipoca')
import olhos as OL
OLHOS=[((463,766),(502,745),(541,771),(500,783)),((684,764),(645,744),(611,772),(648,783))];W,H=1152,2440;ss=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
M=np.load(O+'encaixe-rosto.npy');e=float(M[0,0]);tx,ty=M[:,2];B0=np.array((169,213,242),'float32') # velho -> recorte 1x
# ---- 1. o desenho dele (3x) na régua da moça original, em tela dobrada
I=cv2.imread(O+'ruiva-tigela-1-3x.png')[...,::-1].astype('float32');f=2/(3*e);I=cv2.resize(I,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);f2=I.shape[1]/760
q=cv2.warpAffine(I,np.float32([[1,0,-tx/e*2],[0,1,-ty/e*2]]),(W*2,1800*2),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=tuple(float(v) for v in B0));YB=int((1045-ty)/e)-6 # última linha boa do desenho
# ---- 2. tira o azul
s=open(S+'saudade/recorta.py',encoding='utf8').read();s=s[:s.index("if __name__=='__main__':")].replace("I=cv2.imread(S+f'desenhos/{n}-2x.png')[...,::-1].astype('float32')","I=q.copy()").replace("R=np.dstack([C*A[...,None],A*255])[y0:y1,x0:x1];return R.round().clip(0,255).astype('uint8'),(x0,y0)","return np.dstack([C*A[...,None],A*255]).clip(0,255).astype('float32'),(x0,y0)");_S=S;_TELA=q;exec(s.replace('I=q.copy()','I=_TELA.copy()'));S=_S
R,_=recorta('moca');R=cv2.resize(R,(W,1800),interpolation=cv2.INTER_AREA);N=np.zeros((H,W,4),'float32');N[:YB]=R[:YB]
# ---- 3. contorno do cabelo: o da moça original, que não é picotado
z=np.load(S+'branco/ruiva/3-susto-fecha-4x.npz');C0=z['R'].astype('float32')*.7+z['L'].astype('float32')*.3;A0=z['M'].astype('float32');A0=A0/255 if A0.max()>2 else A0;z=np.load(S+'branco/ruiva/4-susto-abre-em-3.npz');C1=z['B'].astype('float32');A1=z['a'].astype('float32');A1=A1/255 if A1.max()>2 else A1
Y=np.mgrid[0:2048,0:W][0].astype('float32');X=np.mgrid[0:2048,0:W][1].astype('float32');d=cv2.distanceTransform((A0>.5).astype('uint8'),cv2.DIST_L2,5);w=(1-ss(14,26,d))*(1-ss(1012,1034,Y))
F0=np.dstack([C0*A0[...,None],A0*255]);N[:2048]=N[:2048]*(1-w[...,None])+F0*w[...,None]
# ---- 4. a saia continua para baixo (o desenho terminava ali): as dobras seguem na mesma direção
cx,ay=(380-tx)/e,(355-ty)/e;y0=YB-3;yy,xx=np.mgrid[y0:H,0:W].astype('float32');k=1+(yy-y0)/(y0-ay)*.72;r=np.random.default_rng(4);ond=np.cumsum(r.normal(0,.05,H-y0)).astype('float32')[:,None];mx=cx+(xx-cx)/k;my=np.full_like(xx,y0);b=N.copy();b[y0-1:y0+2]=cv2.GaussianBlur(N[y0-6:y0],(0,0),sigmaX=.8,sigmaY=3)[3:6];N[y0:]=cv2.remap(b,mx.astype('float32'),my.astype('float32'),cv2.INTER_LINEAR);N[y0:,:,:3]*=(1-.10*ss(0,H-y0,yy-y0))[...,None]
# ---- 5. boca aberta: entra só o rosto de baixo, até o queixo, com a sombra macia no pescoço
m=np.zeros((2048,W),'float32');E_=[(884,442),(900,446),(916,452),(932,459),(948,470),(960,480)];D_=[(960,681),(948,686),(932,697),(916,704),(900,709),(884,712)];P=np.array([(464,842),(463,870)]+[(x,y) for y,x in E_]+[(486,966),(518,999),(550,1021),(580,1027),(612,1022),(646,995)]+[(x,y) for y,x in D_]+[(690,870),(690,842)],'float32');cv2.fillPoly(m,[np.round(P*16).astype('int32')],1,cv2.LINE_AA,4);m=cv2.GaussianBlur(m,(0,0),2.2);m*=ss(826,858,Y);g=np.zeros_like(m);cv2.ellipse(g,(580,1012),(66,40),0,0,360,1,-1);g=cv2.GaussianBlur(g,(0,0),11)*ss(1000,1022,Y);m=np.maximum(m,g)[...,None]
C1=np.clip(C1+.75*(C1-cv2.GaussianBlur(C1,(0,0),1.6)),0,255);F1=np.dstack([C1*A1[...,None],A1*255]);vy=1-ss(886,936,Y);F1=cv2.remap(F1,(X+(5.0*ss(624,684,X)-3.0*(1-ss(470,530,X)))*vy).astype('float32'),Y,cv2.INTER_CUBIC);f1=N.copy();f1[:2048]=N[:2048]*(1-m)+F1*m
f2=OL.fecha_olhos(N,OLHOS);u8=lambda a:np.clip(a,0,255).round().astype('uint8')
np.savez(O+'ruiva-dele.npz',f0=u8(N),f1=u8(f1),f2=u8(f2),rosto=np.array((576,760)),tigela=np.array((int(cx),1400)));print('tela',N.shape,'fim do desenho',YB,'meio',round(cx),'vértice',round(ay))
p=np.hstack([a[...,:3]+(1-a[...,3:]/255.)*np.array((176,40,120)) for a in(N,f1,f2)]);cv2.imwrite(S+'pipoca/ver/moca-dele.jpg',cv2.resize(u8(p)[...,::-1],None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA),[1,90])
b=np.hstack([a[470:1130,250:900,:3]+(1-a[470:1130,250:900,3:]/255.)*np.array((170,205,235)) for a in(N,f1,f2)]);cv2.imwrite(S+'pipoca/ver/moca-dele-rosto.jpg',u8(b)[...,::-1],[1,90])
