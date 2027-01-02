# peças do "Você é um Preto-Velho": a África, a família (uma pessoa por vez), as mãos dadas, o Ogã batendo, o terreiro grande, a corrente de ferro, a aba do chapéu e o papel com o nome
import numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/549310663634/scratchpad/';R='/home/user/meuconga-molde/trabalho/elenco-quadrinho/sabado-2-1/';X={};TIN=np.array((20,12,10),'float32')
pre=lambda c,a:np.dstack([np.clip(c,0,255)*(a[...,None]/255.),a]).round().clip(0,255).astype('uint8')
X['africa']=np.array(Image.open(R+'africa.webp').convert('RGB'))
# família: quatro fatias, cortadas onde as mãos se encontram
z=np.load(S+'sab/novos/familia-4x.npz');C,a=z['C'].astype('float32'),z['a'].astype('float32');x0,y0,x1,y1=88,690,1048,1776;C,a=C[y0:y1,x0:x1],a[y0:y1,x0:x1];xx=np.arange(x1-x0,dtype='float32')[None]+x0
B=[-99,440,595,760,9999] # o pai fica: o braço e a mão dele são só dele; a mão do filho segue a linha do desenho
G=np.zeros(a.shape,'uint8');cv2.fillPoly(G,[np.round((np.array([(372,1232),(395,1236),(398,1262),(407,1270),(413,1283),(415,1303),(419,1318),(432,1334),(450,1336),(450,1200),(595,1200),(595,1790),(388,1790),(388,1330),(384,1310),(372,1290)])-(x0,y0))*16).astype('int32')],255,cv2.LINE_AA,4);G=G.astype('float32')/255
for k in range(4):
    m=np.clip((xx-B[k])/6+.5,0,1)*np.clip((B[k+1]-xx)/6+.5,0,1)
    if k==0:m=m*(1-G)
    if k==1:m=G
    X[f'fam{k}']=pre(C,a*m)
z=np.load(S+'sab/novos/maos-4x.npz');C,a=z['C'].astype('float32'),z['a'].astype('float32');q=pre(C,a);X['maos']=cv2.resize(q,(1134,2016),interpolation=cv2.INTER_AREA)
le=lambda n:np.array(Image.open(S+'quadrinho/amp/'+n+'.png').convert('RGBA')).astype('float32')
def meia(x):x=x.copy();x[...,:3]*=x[...,3:]/255;return cv2.resize(x,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA)
A,Bb,br=meia(le('ogan-Aa_40_100')),meia(le('ogan-Ba_40_100')),meia(le('ogan-braco_40_100'));Bb=br+Bb*(1-br[...,3:]/255)
for n,x in(('ogA',A),('ogB',Bb)):X[n]=x[:2000].round().clip(0,255).astype('uint8')
t=np.array(Image.open(S+'branco/terreiro-orixas.png').convert('RGB')).astype('float32');g=cv2.resize(t,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);g=np.clip(g+(g-cv2.GaussianBlur(g,(0,0),1.6))*.5,0,255)
p=np.array(Image.open(S+'quadrinho/amp/orixas_100_300.png').convert('RGB')).astype('float32');print('orixas',p.shape);h,w=p.shape[0]//2,p.shape[1]//2;p=cv2.resize(p,(w,h),interpolation=cv2.INTER_AREA);m=np.zeros((h,w),'float32');m[24:-24,24:-24]=1;m=cv2.GaussianBlur(m,(0,0),9)[...,None];Y,Xx=600,200;h=min(h,g.shape[0]-Y);w=min(w,g.shape[1]-Xx);d=np.abs(g[Y:Y+h,Xx:Xx+w]-p[:h,:w]).mean();print('diferença do encaixe',round(float(d),1))
if d<14:g[Y:Y+h,Xx:Xx+w]=g[Y:Y+h,Xx:Xx+w]*(1-m[:h,:w])+p[:h,:w]*m[:h,:w]
X['ter']=g.round().clip(0,255).astype('uint8')
# corrente de ferro: um elo de frente e um de lado
def elo(frente):
    s=4;w,h=(230,150) if frente else (230,70);M=lambda:np.zeros((h*s,w*s),'uint8');c=(w*s//2,h*s//2);r=np.random.default_rng(3)
    def anel(th,off=(0,0)):
        m=M()
        if frente:cv2.ellipse(m,(c[0]+off[0],c[1]+off[1]),(88*s,48*s),0,0,360,255,th*s,cv2.LINE_AA)
        else:cv2.line(m,(c[0]-86*s+off[0],c[1]+off[1]),(c[0]+86*s+off[0],c[1]+off[1]),255,th*s,cv2.LINE_AA)
        return m.astype('float32')/255
    fo,mi,lu=anel(42),anel(29),anel(9,(-3*s,-8*s));yy=np.linspace(0,1,h*s,dtype='float32')[:,None];n=cv2.resize(r.normal(0,1,(h//5,w//5)).astype('float32'),(w*s,h*s),interpolation=cv2.INTER_CUBIC);base=np.array((112,106,108),'float32')*(1.22-.50*yy)[...,None]+n[...,None]*np.array((16,9,4),'float32');cor=base*(1-lu[...,None]*.8)+np.array((206,206,214),'float32')*lu[...,None]*.8
    k=mi[...,None];rgb=TIN*(1-k)+cor*k;al=fo*255;q=np.dstack([np.clip(rgb,0,255)*fo[...,None],al]);return cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA).round().clip(0,255).astype('uint8')
X['elo0'],X['elo1']=elo(True),elo(False)
# aba do chapéu de palha, vista por quem está usando
W_,H_=1240,430;s=2;cx,cy,Rr=620*s,-1036*s,1186*s;im=Image.new('L',(W_*s,H_*s),0);ImageDraw.Draw(im).ellipse([cx-Rr,cy-Rr,cx+Rr,cy+Rr],fill=255);m=np.array(im).astype('float32')/255;im2=Image.new('L',(W_*s,H_*s),0);d=ImageDraw.Draw(im2)
r=np.random.default_rng(8)
for j,rr in enumerate(range(1186-330,1186-8,15)):d.arc([cx-rr*s,cy-rr*s,cx+rr*s,cy+rr*s],50,130,fill=int(120+60*r.random()),width=4)
for j in range(430):
    an=math.radians(62+56*j/430+r.uniform(-.05,.05));a0=1186-14-r.uniform(0,300);a1=a0-r.uniform(12,30);d.line([cx+math.cos(an)*a0*s,cy+math.sin(an)*a0*s,cx+math.cos(an)*a1*s,cy+math.sin(an)*a1*s],fill=int(70+60*r.random()),width=3)
li=np.array(im2).astype('float32')/255;yy=np.arange(H_*s,dtype='float32')[:,None]/s;xx=np.arange(W_*s,dtype='float32')[None]/s;dist=1186-np.hypot(xx-620,yy+1036);cor=np.array((176,132,72),'float32')*(1.06-.0016*np.clip(dist,0,400))[...,None];cor=cor*(1-.62*li[...,None])+np.array((70,42,18),'float32')*.62*li[...,None];bo=np.clip((11-dist)/2,0,1)[...,None];cor=cor*(1-bo)+TIN*bo;q=np.dstack([np.clip(cor,0,255)*m[...,None],m*255]);X['aba']=cv2.resize(q,(W_,H_),interpolation=cv2.INTER_AREA).round().clip(0,255).astype('uint8')
# papel velho com o nome; cada letra é uma peça
F=ImageFont.truetype(S+'tia/fontes/Kalam-Bold.ttf',236);w,h=940,640;r=np.random.default_rng(5);P=[]
for (ax,ay),(bx,by) in zip(((40,46),(900,30),(908,598),(34,610)),((900,30),(908,598),(34,610),(40,46))):
    n=22
    for j in range(n):f=j/n;P.append((ax+(bx-ax)*f+r.uniform(-7,7),ay+(by-ay)*f+r.uniform(-7,7)))
im=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(im).polygon([(x*2,y*2) for x,y in P],fill=255);m=np.array(im);fo=cv2.dilate(m,np.ones((19,19),'uint8'));n=cv2.GaussianBlur(cv2.resize(r.normal(0,1,(32,47)).astype('float32'),(w*2,h*2),interpolation=cv2.INTER_CUBIC),(0,0),5);yy,xx=np.mgrid[0:h*2,0:w*2].astype('float32');be=np.clip(1-np.minimum(np.minimum(xx-70,w*2-80-xx),np.minimum(yy-70,h*2-70-yy))/130,0,1);cor=np.array((236,214,170),'float32')+n[...,None]*np.array((9,9,8),'float32')-be[...,None]*np.array((52,64,74),'float32')*.8;k=m.astype('float32')[...,None]/255;q=np.dstack([np.clip(TIN*(1-k)+cor*k,0,255)*(fo[...,None]/255.),fo.astype('float32')]);X['papel']=cv2.resize(q.astype('float32'),(w,h),interpolation=cv2.INTER_AREA).round().clip(0,255).astype('uint8')
pos=[];n_=0
for tx,dy in(('MEU',-128),('NOME',132)):
    larg=sum(F.getlength(c) for c in tx);x=(w-larg)/2
    for c in tx:
        lw=F.getlength(c);im=Image.new('L',(int(lw)+80,360),0);ImageDraw.Draw(im).text((40,300),c,font=F,fill=255,anchor='ls');m=np.array(im).astype('float32');X[f'le{n_}']=np.dstack([np.repeat((m/255)[...,None],3,2)*np.array((58,30,20),'float32'),m]).round().astype('uint8');bb=im.getbbox();pos.append((x+lw/2-w/2,dy-((bb[1]+bb[3])/2-180)));n_+=1;x+=lw
X['lepos']=np.array(pos,'float32')
np.savez(S+'vpv/vpv.npz',**X);print({k:v.shape for k,v in X.items()})
def cola_(T,x,p):
    x=x.astype('float32');h,w=x.shape[:2];X0,Y0=int(p[0]),int(p[1]);h=min(h,T.shape[0]-Y0);w=min(w,T.shape[1]-X0);x=x[:h,:w];T[Y0:Y0+h,X0:X0+w]=T[Y0:Y0+h,X0:X0+w]*(1-x[...,3:]/255)+x[...,:3]
T=np.full((1150,2900,3),(96,120,146),'float32');cola_(T,X['aba'],(10,10));cola_(T,X['papel'],(10,460))
for j in range(7):cola_(T,X[f'le{j}'],(10+470+pos[j][0]-X[f'le{j}'].shape[1]/2,460+320+pos[j][1]-180))
cola_(T,X['elo0'],(980,560));cola_(T,X['elo1'],(980,760))
for k in range(4):cola_(T,X[f'fam{k}'],(1240+k*30,30))
cola_(T,cv2.resize(X['ogB'],None,fx=.52,fy=.52,interpolation=cv2.INTER_AREA),(2300,30))
Image.fromarray(T.clip(0,255).astype('uint8')).resize((1450,575),Image.LANCZOS).save(S+'vpv/ver/pecas.jpg',quality=90)
