# peças de "Seu copo amanheceu turvo?": os sete dias da semana, o saleiro, a etiqueta, a esponja, a caneca, o copo de suco e as duas fotos antigas
import sys,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
o=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,o)
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
SC='/tmp/claude-0/s/549310663634/scratchpad/';FT=lambda n,t:ImageFont.truetype(SC+f'tia/fontes/{n}.ttf',t)
im_=lambda q:Image.fromarray(np.clip(q,0,255).round().astype('uint8'),'RGBA');np_=lambda im:np.array(im).astype('float32')
def dia(l,k): # um dia da semana
    w,h=280,380;f=Folha(w,h,20+k,2);f.forma(reta([(12,14),(w-12,12),(w-10,h-14),(12,h-12)],True,12),(255,250,238),11,mancha=.02,beira=.07,treme=.5);f.forma(reta([(12,14),(w-12,12),(w-12,112),(12,116)],True,12),(206,46,42),11,mancha=.03,beira=.08,treme=.4);im=im_(f.pronta());d=ImageDraw.Draw(im);d.text((w/2,66),l,font=FT('Bangers',92),fill=(255,250,240,255),anchor='mm');return np_(im)
def saleiro():
    w,h=460,820;f=Folha(w,h,41,2);f.forma(curva([(90,250),(66,520),(60,760),(120,796),(340,796),(400,760),(394,520),(370,250)],True,12),(214,232,238),13,mancha=.02,beira=.16);m=f._m(curva([(84,420),(70,560),(70,752),(124,784),(336,784),(390,752),(390,560),(376,410),(300,430),(190,404)],True,12));f.tinta(m,(255,255,252),.02,.10);f.pena(curva([(84,420),(190,404),(300,430),(376,410)]),5,cor=(150,160,170))
    f.forma(curva([(78,250),(84,120),(150,40),(230,24),(310,40),(376,120),(382,250),(230,272)],True,12),(176,184,196),13,mancha=.04,beira=.22);[f.forma(bola(x,y,10,8),(46,48,58),3) for x,y in((230,66),(180,86),(280,86),(205,118),(255,118),(150,130),(310,130))];f.pena(curva([(110,190),(120,130),(150,88)]),10,cor=(240,246,250));f.pena(curva([(92,330),(88,480)]),12,cor=(255,255,255))
    f.forma(reta([(104,520),(356,516),(358,680),(102,684)],True,12),(214,232,250),9,mancha=.02,beira=.08);im=im_(f.pronta());d=ImageDraw.Draw(im);d.text((230,566),'SAL',font=FT('Bangers',92),fill=(30,70,150,255),anchor='mm');d.text((230,640),'FINO',font=FT('Bangers',72),fill=(30,70,150,255),anchor='mm');return np_(im)
def etiqueta():
    w,h=560,400;f=Folha(w,h,51,2);f.pena(curva([(84,196),(40,120),(70,40),(150,16)]),7,cor=(120,84,46),afina=False);f.forma(reta([(36,196),(112,110),(536,104),(540,300),(112,296)],True,12),(250,232,190),12,mancha=.04,beira=.12);f.forma(bola(92,200,17),(120,84,46),5);im=im_(f.pronta());d=ImageDraw.Draw(im);d.text((326,204),'SÓ PRA ISSO',font=FT('Bangers',84),fill=(40,24,16,255),anchor='mm');return np_(im)
def esponja():
    w,h=420,300;f=Folha(w,h,61,2);f.forma(curva([(40,120),(60,250),(200,268),(360,250),(384,120),(210,104)],True,12),(250,206,72),12,mancha=.06,beira=.18);f.forma(curva([(36,70),(40,126),(210,112),(386,126),(388,66),(210,46)],True,12),(74,156,96),12,mancha=.05,beira=.18);r=np.random.default_rng(3);[f.forma(bola(70+290*r.random(),150+86*r.random(),5+7*r.random(),4+5*r.random()),(214,160,40),0) for _ in range(26)];return f.pronta()
def caneca(cor,seed):
    w,h=420,420;f=Folha(w,h,seed,2);f.pena(curva([(296,130),(392,136),(396,270),(290,300)]),36,cor=TINTA,afina=False);f.pena(curva([(296,130),(392,136),(396,270),(290,300)]),16,cor=cor,afina=False);f.forma(curva([(40,80),(52,330),(90,384),(250,384),(290,330),(302,80)],True,12),cor,12,mancha=.04,beira=.18);f.forma(bola(171,80,131,30),(86,52,34),11,mancha=.03,beira=.2);f.pena(curva([(74,140),(80,300)]),13,cor=(255,250,240));return f.pronta()
def suco():
    w,h=320,460;f=Folha(w,h,73,2);f.forma(curva([(30,40),(54,400),(90,436),(230,436),(266,400),(290,40)],True,12),(226,238,242),12,mancha=.02,beira=.14);m=f._m(curva([(42,140),(62,396),(96,424),(224,424),(258,396),(278,140),(160,156)],True,12));f.tinta(m,(250,160,50),.05,.16);f.pena(curva([(42,140),(160,156),(278,140)]),5,cor=(150,80,20));f.pena(curva([(76,90),(88,330)]),11,cor=(255,255,255));return f.pronta()
def foto(im,w,h,seed): # retrato antigo: tom de sépia, borda clara gasta
    H=int(w*im.shape[0]/im.shape[1]);q=cv2.resize(im,(w,H),interpolation=cv2.INTER_AREA)[:h].astype('float32');g=q@np.array((.30,.59,.11),'float32');g=np.clip((g-26)*1.18,0,255)[...,None]/255;s=np.array((58,34,20),'float32')*(1-g)+np.array((250,228,186),'float32')*g;s=s*.90+q*.10;yy,xx=np.mgrid[0:h,0:w].astype('float32');s*=(1.05-.42*np.clip(np.hypot((xx-w/2)/(w*.62),(yy-h/2)/(h*.62))-.45,0,1))[...,None]
    b=38;f=Folha(w+2*b+20,h+2*b+60,seed,2);f.forma(reta([(10,12),(w+2*b+10,10),(w+2*b+8,h+2*b+48),(12,h+2*b+50)],True,14),(244,232,206),9,mancha=.06,beira=.16,treme=.7);r=f.pronta();x0=y0=b+10;r[y0:y0+h,x0:x0+w,:3]=s;r[y0:y0+h,x0:x0+w,3]=255;cv2.rectangle(r,(x0,y0),(x0+w,y0+h),(70,46,30,255),5,cv2.LINE_AA);return r
if __name__=='__main__':
    av=np.array(Image.open(SC+'copo/desenhos/noite-avo-2x.png').convert('RGB'));A=av[1300:2740,900:1980]
    pv=np.load(o+'/desenhos/pv.npz')['calmo0'].astype('float32');h,w=pv.shape[:2];a=pv[...,3:]/255;pm=pv[...,:3].max()<=255 and float((pv[...,:3].max(2)-pv[...,3]).max())<30;bg=np.array((190,176,150),'float32')*np.linspace(1.1,.7,h,dtype='float32')[:,None,None];P=(pv[...,:3] if pm else pv[...,:3]*a)+bg*(1-a);ys,xs=np.where(pv[...,3]>120);print('velho',w,h,ys.min(),ys.max(),xs.min(),xs.max())
    G={f'd{k}':dia(l,k) for k,l in enumerate('STQQSSD')};G.update(saleiro=saleiro(),etiq=etiqueta(),esponja=esponja(),can0=caneca((70,130,190),81),can1=caneca((214,96,72),82),suco=suco(),foto0=foto(A,760,1010,91),foto1=foto(P[max(0,ys.min()-60):],700,930,92));G={k:np.clip(v,0,255).astype('uint8') for k,v in G.items()};np.savez_compressed(o+'/turvo.npz',**G)
    tl=np.zeros((1500,3000,3),'float32');tl[:]=(120,160,170);x=20
    for k,v in G.items():
        v=v.astype('float32')
        if k[0]=='d':cola(tl,v,150+290*int(k[1]),210);continue
        pos=dict(saleiro=(260,900,.9),etiq=(700,620,.8),esponja=(700,900,.8),can0=(560,1240,.8),can1=(900,1240,.8),suco=(1100,900,.8),foto0=(1680,950,.95),foto1=(2540,950,.95))[k];cola(tl,v,*pos)
    cv2.imwrite(o+'/ver/pecas.jpg',cv2.resize(tl,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA)[...,::-1].clip(0,255).astype('uint8'),[1,90]);print({k:v.shape for k,v in G.items()})
