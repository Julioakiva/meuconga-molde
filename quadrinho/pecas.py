# prepara as peças do Seu Zé: rosto, remendo da boca aberta e piscada feita por deformação da pálpebra
import sys,numpy as np,cv2
from PIL import Image
o=sys.argv[1];a=np.array(Image.open(o+'/ze-original.png').convert('RGB'));b=np.array(Image.open(o+'/ze-aberta-original.png').convert('RGB'));H,W=a.shape[:2]
cv=lambda p:(lambda xs,ys:(lambda x:np.interp(x,xs,ys)))(*np.array(p,float).T)
OLHOS=[dict(x=(351,434),c=cv([(351,559),(360,551.5),(370,545),(380,541.2),(390,539.6),(400,539.6),(410,540.4),(420,545),(428,554),(434,563)]),
            t=cv([(351,564.5),(360,559.5),(370,555.5),(380,553.5),(390,552.3),(400,552.5),(410,553.8),(415,555),(420,558.5),(425,562.5),(430,568),(434,571)]),
            b=cv([(351,567),(360,565),(370,561),(380,559),(390,558),(398,558.5),(410,559.8),(415,562),(420,566),(425,569.5),(430,572.5),(434,575)]),
            l=cv([(351,567),(360,568),(365,571.5),(370,574.5),(375,576.5),(380,577.6),(390,578.6),(400,579),(410,578.4),(420,576.6),(425,576),(430,576),(434,575.5)])),
       dict(x=(504,567),c=cv([(504,577),(510,571.5),(515,567),(520,563),(525,560.6),(530,559.2),(540,558.8),(545,560),(550,562),(555,564.5),(560,569.5),(563,574.5),(567,580)]),
            t=cv([(504,580),(508,576.5),(512,573),(516,570.5),(520,568),(525,566.5),(530,566),(535,566),(540,566.3),(545,567),(550,568.3),(555,570),(560,573.5),(565,578.5),(567,580.5)]),
            b=cv([(504,582.5),(508,581),(512,578.5),(516,576),(520,574),(525,572),(530,571),(538,571),(545,572.3),(550,574),(555,577.5),(558,580.5),(562,583),(567,583)]),
            l=cv([(504,583),(510,584),(515,585),(520,586.8),(525,588),(530,588.6),(535,589.6),(540,590.2),(545,589.8),(550,588.6),(555,586.6),(558,585),(562,584.2),(567,583)]))]
def _pele(w,h): # acha um pedaço liso de pele, para dar à pálpebra o mesmo grão do papel
    L=cv2.cvtColor(a,cv2.COLOR_RGB2LAB).astype('float32')[...,0];tw,th=34,22;best=None
    for y in range(585,800,4):
        for x in range(255,540,4):
            p=L[y:y+th,x:x+tw];s=p.std()+max(0,85-p.min())
            if best is None or s<best[0]:best=(s,x,y)
    s,x,y=best;q=a[y:y+th,x:x+tw].astype('float32');q=q-cv2.GaussianBlur(q,(0,0),5);q=np.vstack([q,q[::-1]]);q=np.hstack([q,q[:,::-1]]);return np.tile(q,(h//q.shape[0]+1,w//q.shape[1]+1,1))[:h,:w]
def palpebra(im,k): # troca a pele esticada por uma pintura lisa, com luz no meio e sombra na dobra
    r=im.astype('float32');yy,xx=np.mgrid[0:H,0:W].astype('float32')
    for e in OLHOS:
        x0,x1=e['x'];X=np.arange(W,dtype='float32');c,t,bb,l=(e[n](X).astype('float32') for n in 'ctbl');s_=np.maximum(0,k*(l+.6-bb));t2=t+s_
        dentro=((xx>=x0+3)&(xx<=x1-3)&(yy>c[None]+2.6)&(yy<t2[None]-1.6)).astype('float32')
        if dentro.sum()<20:continue
        m=cv2.GaussianBlur(dentro,(0,0),.8);x2=(x0+x1)//2;cy=int(c[x0:x1].min());M=np.array([178,134,104] if x0<450 else [154,114,88],'float32') # cor da pele em volta de cada olho
        v=np.clip((yy-c[None])/np.maximum(3,t2-c)[None],0,1.2);u=np.clip((xx-x0)/(x1-x0),0,1);on=.035*np.sin(xx*.55+1.3*np.sin(yy*.7))+.03*np.sin(yy*.9+xx*.21)
        deg=lambda q,f:np.clip(q/f+.5,0,1);som=deg(.30-v+on,.10)*.5+deg(np.abs(u-.5)-.36+on,.10)*.5;luz=deg(1-np.hypot((u-.47)/.27,(v-.62)/.25)+on*3,.35)
        h=int(t2[x0:x1].max()-c[x0:x1].min())+8;w=x1-x0+8;g=np.zeros_like(r);gy,gx=cy-3,x0-4;g[gy:gy+h,gx:gx+w]=_pele(w,h)
        nova=M*(1-.26*np.clip(som,0,1)+.12*luz)[...,None]+g*2.0
        r=r*(1-m[...,None])+nova*m[...,None]
    return r.clip(0,255).round().astype('uint8')
def pisca(img,k):
    if k<=0:return img.copy()
    my,mx=np.mgrid[0:H,0:W].astype('float32');sy=my.copy()
    for e in OLHOS:
        for x in range(e['x'][0],e['x'][1]+1):
            c,t,bb,l=(float(e[n](x)) for n in 'ctbl');s=max(0,k*(l+.6-bb));t2,b2=t+s,bb+s;y=np.arange(int(c),int(b2)+2,dtype='float32')
            src=np.where(y<=c,y,np.where(y<t2,c+(y-c)*(t-c)/max(.5,t2-c),np.where(y<=b2,y-s,y)));sy[int(c):int(b2)+2,x]=src
    sy2=sy.copy()
    for e in OLHOS: # tira degraus entre colunas vizinhas
        x0,x1=e['x'];y0,y1=530,600;sy2[y0:y1,x0-2:x1+3]=cv2.GaussianBlur(sy[y0:y1,x0-2:x1+3]-my[y0:y1,x0-2:x1+3],(0,0),.7)+my[y0:y1,x0-2:x1+3]
    return palpebra(cv2.remap(img,mx,sy2,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),k)
# remendo da boca: só entra a parte que mudou de verdade, com borda macia
la,lb=(cv2.cvtColor(q,cv2.COLOR_RGB2LAB).astype(float) for q in (a,b));d=cv2.GaussianBlur(np.sqrt(((la-lb)**2).sum(2)),(0,0),2.5)
m=((d>9)&(np.mgrid[0:H,0:W][0]>600)&(np.mgrid[0:H,0:W][0]<915)&(np.mgrid[0:H,0:W][1]>240)&(np.mgrid[0:H,0:W][1]<600)).astype('uint8')
n,L,st,_=cv2.connectedComponentsWithStats(m);m=(L==1+np.argmax(st[1:,4])).astype('uint8');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((31,31)));m=cv2.dilate(m,np.ones((9,9)))
mk=cv2.GaussianBlur(m.astype('float32'),(0,0),3.5)[...,None]
aberta=(a*(1-mk)+b*mk).round().clip(0,255).astype('uint8')
fora=np.abs(aberta.astype(int)-a).max(2)[m==0];print('fora do remendo, maior diferença:',int(fora[cv2.dilate(m,np.ones((25,25)))[m==0]==0].max()),'| tamanho do remendo',st[1+np.argmax(st[1:,4])][:4])
if __name__=='__main__':
    R=(300,430,620,900);z=2;w,h=(R[2]-R[0])*z,(R[3]-R[1])*z
    Q=[a,pisca(a,.5),pisca(a,1),aberta,pisca(aberta,1)];P=Image.new('RGB',(w*3+20,h*1),(20,20,20))
    for i,q in enumerate([pisca(a,.5),pisca(a,1),pisca(aberta,1)]):P.paste(Image.fromarray(q).crop(R).resize((w,h),Image.LANCZOS),(i*(w+10),0))
    P.save(o+'/piscada.jpg',quality=92);Image.fromarray(aberta).save(o+'/ze-aberta.png');Image.fromarray(pisca(a,1)).save(o+'/ze-piscando.png')
