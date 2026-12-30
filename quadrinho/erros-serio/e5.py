# "5 erros na virada", versão séria: a moça acende a vela e sai, o Ogã ensina os cinco erros, e o quinto ela reconhece em si
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image,ImageDraw
o=sys.argv[1];sys.path.insert(0,o);SC='/tmp/claude-0/s/549310663634/scratchpad/'
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_e5 as TN
from tempo_e5 import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,APERTA,ACENDE
import flow,gente_m as G,moca_nova as MN
from pecas_dificil import grito
# ---------- voz e boca ----------
_wv=wave.open(TN.AUD+'conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 else float(_rm[min(len(_rm)-1,int(a*100))])
fala_=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-4),d=b-a) for f,F in enumerate(FALAS) if QUEM[f]==q for p,a,b in F],lambda t:fala_(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(len(FALAS))) else 0,N+2)
BM,BO=_bocas('M'),_bocas('O');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N+2)],np.hanning(9)/np.hanning(9).sum(),'same')
BM=[1 if i<5 else b for i,b in enumerate(BM)] # o primeiro quadro já fala
# ---------- efeitos que já existem ----------
def _pega(L,n):
    j=next(j for j,l in enumerate(L) if l.startswith(f'def {n}('));k=j+1
    while k<len(L) and L[k].startswith(' '):k+=1
    return '\n'.join(L[j:k])
_f=open(o+'/dificil.py',encoding='utf8').read().split('\n');_est=estrela;exec('\n'.join(l for l in _f if l.startswith(('amola=','pula=','yy8,'))))
_src='\n'.join(_f)
for _n in('estrela','clareia','flash','bate_em','quadrinho','solta','aneis','estoura'):exec(_pega(_f,_n))
exec(_src[_src.index('_c=dict(omE=(240,650)'):_src.index('# ---------- mãos no couro')])
_ri=np.load(o+'/oga_ri.npz');_m2=dict(_c,topo=(520,215),testa=(560,300),orelha=(420,390),queixo=(575,550),face=(640,420),gola=(520,610),dedo=(830,700),mao=(830,790),cotD=(875,960));OGA['terno']=flow.Boneco([_ri['me0'],_ri['me1']],1.7,_m2,_CB,(515,590));OGA['ri']=flow.Boneco([_ri['ri0'],_ri['ri1']],1.7,_m2,_CB,(515,590))
_ES=estrela;estrela=lambda tl,x,y,r,*a,**k:_ES(tl,x,y,r,*a,**k) if r>15 else None
_B=np.load(o+'/banho.npz');_M=np.load(o+'/macumba.npz');PE={k[2:]:_B[k] for k in _B.files if k.startswith('f_')};PE.update({k[2:]:_M[k] for k in _M.files if k.startswith('f_')});_P=np.load(o+'/porta.npz');PE['porta']=_P['pf'][...,:3]
def _de(arq,ks):z=np.load(f'{o}/{arq}.npz');return {k:z[k].astype('float32') for k in ks}
X=_de('erros',np.load(o+'/erros.npz').files);X.update(_de('mulambo',('lixo',)));X.update(_de('dificil',[f'cha{k}' for k in range(6)]+[f'vel{k}' for k in range(3)]));X.update(_de('natal',('mes0',)));X.update(_de('tia',('coracao',)));X.update(_de('risadas',('gr0','gr1','gr2')));X.update(_de('coluna',('crec','puf','clec')));X.update(_de('porta',('chave',)));X.update(_de('copo',('xis',)));X.update(_de('banho',('aviao',)));X['mao']=G.MAO
def chao(tl,n,t,giro=0,z=1.0,cx=540,cy=900,luz=1):
    g=math.radians(giro);z*=1.10;c,s=math.cos(g)*z,math.sin(g)*z;tl[:]=cv2.warpAffine(PE[n],np.float32([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if not isinstance(luz,(int,float)) or luz!=1:tl*=np.array(luz,'float32')
_il=open(SC+'iemanja/iemanja.py',encoding='utf8').read().split('\n');exec(_pega(_il,'halo'))
# ---------- cenários ----------
VIN=np.clip(1.08-.62*np.clip(np.hypot((xx-540)/760,(yy-930)/1240)-.35,0,1)**1.3,0,1)[...,None]
# ---------- pessoas ----------
def mo(tl,q,z,pos,t,i,b=None,giro=0,dy=0,luz=None,so=False,**k):
    en=EN[min(i,N)] if b is None else 0;x=MN.figura(q,BM[i] if b is None else b,z,pos,giro,dy-9*en*z,t,**k)
    if luz is not None:x=np.clip(x*np.append(np.array(luz,'float32'),1),0,255)
    if so:return x
    poe(tl,x)
def ogo(tl,q,b,z,foco,pos,t,i,giro=0,cab=0,**k):k.setdefault('luz',(1.0,.97,.96));ogao(tl,q,b,z,foco,pos,t,i,giro,cab,**k)
def exu(tl,b,z,pos,h=0,g=0,dy=0,giro=0,luz=None,brilho=1.): # Seu Tranca Rua de perto, com um fio de luz em volta
    x=G.exu_perto(b,z,(430,640),pos,h,g,dy,giro);halo(tl,x,(255,196,110),.95*brilho,40);poe(tl,G.tinge(x,luz))
def ampla(p):q=np.zeros((ALT,LARG,3),'float32');return q
# ---------- coisas ----------
exec(_pega(open(SC+'banho/banho.py',encoding='utf8').read().split('\n'),'vapor'))
def vela(tl,x,y,s,t,k=0,acesa=1.,giro=0,al=1.): # x,y = pé da vela
    im=X[f'vel{k%3}'];h=im.shape[0];cola(tl,im,x,y,s,giro,al,ancora=(65,h-6));g=math.radians(giro)
    if acesa>.02:X_,Y_=x+math.sin(g)*(h-16)*s,y-math.cos(g)*(h-16)*s;cola(tl,X[f'cha{(int(t*11)+k)%6}'],X_,Y_,s*(.95+.10*math.sin(t*17+k*2))*acesa,giro,al,ancora=(42,124));clareia(tl,X_,Y_-50*s,150*s,(255,190,90),.30*acesa*al)
def mesa(tl,y,cor=(250,246,238)): # toalha branca da ceia
    y=int(y);P=[(-30,y+16),(300,y),(780,y+4),(1110,y+18),(1110,ALT+40),(-30,ALT+40)];q=[np.round(np.array(P)*16).astype('int32')];cv2.fillPoly(tl,q,cor,cv2.LINE_AA,4);cv2.polylines(tl,q,True,TINTA,11,cv2.LINE_AA,4)
    for x in(90,250,430,610,800,980):cv2.line(tl,(x,y+120),(x-16,ALT),(222,214,204),7,cv2.LINE_AA)
    cv2.line(tl,(-10,y+92),(1090,y+92),(206,46,42),12,cv2.LINE_AA)
def piso(tl,y,cor):y=int(y);tl[y:]=np.array(cor,'float32');cv2.line(tl,(0,y),(LARG,y+4),TINTA,11,cv2.LINE_AA)
def selo(tl,t,n,t0,x=176,y=420,s=.86): # o número do erro, carimbado
    e=t-t0
    if e>-.02:solta(tl,X[f'e{n}'],t,t0,x,y,s,-6+2*math.sin(t*3),.9,10)
_mac=open(SC+'macumba/macumba.py',encoding='utf8').read();exec(_mac[_mac.index('def _cartao(foi)'):_mac.index('@plano\ndef segue(')])
def cartao(tl,t,a,x=540,y=452,k=1.,h=(0,0)): # o cartão do canal: aperta em a e vira SEGUINDO
    e=t-a;foi=e>=0;ap=math.exp(-max(0,e)/.07) if foi else 0;z=(1-.035*ap)*k;foi and clareia(tl,x,y+18,560,(200,255,190),.34*math.exp(-e/.30));z>.02 and cola(tl,CART[int(foi)],x+h[0],y+h[1]*.5,z,-1.5+1.2*math.sin(t*3)+2.2*ap)
    if foi and e<.7:
        for j in range(3):aneis(tl,e-.05*j,x+266,y+128,(255,250,236),60,1500,.34)
        for j in range(10):w=2*math.pi*j/10+.3;r=370+300*sai(e/.55);s=1-ss(.35,.62,e);s>0 and estrela(tl,x+r*1.05*math.cos(w),y+10+r*.66*math.sin(w),50*s,20*j)
def dedo(tl,t,a,x=806,y=578): # o dedo vem da direita, encosta no botão e volta um pouco
    e=t-a;ap=math.exp(-max(0,e)/.07) if e>=0 else 0;G_=-50;S_=1.72;tx=lerp(1400,x,sai((e+.42)/.22));ty=y+40*(1-ss(-.13,-.01,e))-6*ap;tx+=30*(1-ss(-.13,-.01,e))+(46*ss(.16,.40,e) if e>=0 else 0);ty+=46*ss(.16,.40,e) if e>=0 else 0;c,s=math.cos(math.radians(G_)),math.sin(math.radians(G_));vx,vy=18.7*S_,-170*S_
    e>-.44 and cola(tl,X['mao'],tx-(vx*c-vy*s),ty-(vx*s+vy*c),S_,G_,ancora=G.MAOC)
# ---------- a sala de noite: janela com fogos, cortina ao vento e a vela ----------
_tl_=open(SC+'tia/tia.py',encoding='utf8').read();exec(_tl_[_tl_.index('CORF=(('):_tl_.index('FL=((150,430')])
def _janela(): # a noite lá fora, com telhados
    w,h=760,820;q=np.zeros((h,w,3),'float32');v=np.linspace(0,1,h)[:,None,None];q[:]=np.array((22,26,74),'float32')*(1-v)+np.array((92,84,150),'float32')*v;r=np.random.default_rng(5)
    for _ in range(46):cv2.circle(q,(int(r.random()*w),int(r.random()*h*.7)),int(2+3*r.random()),(238,242,255),-1,cv2.LINE_AA)
    for x,y,l,c in((-20,640,210,(46,42,86)),(180,700,190,(38,34,74)),(360,650,240,(50,46,92)),(590,690,200,(40,36,78))):
        P=np.array([(x,h+20),(x,y),(x+l/2,y-70),(x+l,y),(x+l,h+20)],'float32');cv2.fillPoly(q,[np.round(P*16).astype('int32')],c,cv2.LINE_AA,4);cv2.polylines(q,[np.round(P*16).astype('int32')],True,TINTA,7,cv2.LINE_AA,4)
        for k in range(2):cv2.rectangle(q,(int(x+36+k*(l-116)),y+40),(int(x+76+k*(l-116)),y+88),(255,206,110),-1,cv2.LINE_AA)
    return q
JAN=_janela();JX,JY=0,520 # canto da janela na sala
def _parede():
    q=np.zeros((ALT,LARG,3),'float32');v=np.linspace(0,1,ALT)[:,None,None];q[:]=np.array((92,74,120),'float32')*(1-v)+np.array((58,44,84),'float32')*v;r=PE['creme'].astype('float32').mean(2);r=r/cv2.GaussianBlur(r,(0,0),40);q*=np.clip(r,.9,1.1)[...,None]
    for x in range(0,LARG,120):cv2.line(q,(x,0),(x,ALT),(84,66,112),4,cv2.LINE_AA)
    return q
PAR=_parede()
def cortina(tl,t,x0,y0,w,h,sopro,cor=(214,92,96),luz=(1.,1.,1.),fogo_=0.): # pano preso em cima; o vento leva a barra para a esquerda
    X0=max(0,int(x0-420));Y1=min(ALT,int(y0+h*1.04));Y=np.arange(int(y0),Y1,dtype='float32')[:,None];x=np.arange(X0,LARG,dtype='float32')[None];v=(Y-y0)/h
    lg=w*(1-.10*v*sopro+.05*np.sin(t*2.2+v*3)*v);off=-sopro*(212*v**1.5+22*np.sin(t*5.2-v*5.5)*v)+12*np.sin(t*2.1-v*4)*v;u=(x-x0-off)/lg;bar=1-sopro*.10*(1-u)+.012*np.sin(u*34+t*3);a=np.clip((u+.004)*lg,0,1)*np.clip((1.004-u)*lg,0,1)*np.clip((bar-v)*h,0,1);f=u*7.2+.35*np.sin(v*4.2+t*2.4)*v;L=.62+.38*np.sin(2*np.pi*f);k=np.exp(-(((f%1)-.75)/.075)**2)*.75
    c=np.array(cor,'float32')*(.60+.52*L[...,None])*np.array(luz,'float32');c=c*(1-k[...,None])+np.array(TINTA,'float32')*k[...,None]
    e=np.maximum(np.exp(-((u*lg-3)/5.)**2),np.maximum(np.exp(-(((1-u)*lg-3)/5.)**2),np.exp(-(((bar-v)*h-3)/5.)**2)));b_=np.exp(-(((bar-v)*h-34)/6.)**2);c=c*(1-b_[...,None]*.8)+np.array((255,222,150),'float32')*np.array(luz,'float32')*b_[...,None]*.8;c=c*(1-e[...,None])+np.array(TINTA,'float32')*e[...,None]
    if fogo_>0:c+=np.array((120,64,10),'float32')*(fogo_*np.clip(1-u*1.5,0,1)*v**2)[...,None]
    s_=slice(int(y0),Y1);tl[s_,X0:]=tl[s_,X0:]*(1-a[...,None])+c*a[...,None]
def quarto(tl,t,luz=1.,fo=1.): # parede, janela e fogos
    tl[:]=PAR*luz*np.array((.92,.90,1.06),'float32');S_=np.zeros_like(tl);S_[JY:JY+820,JX:JX+760]=JAN
    if fo:fogos(S_,t+12,((JX+200,JY+240,190,.35,1.45),(JX+520,JY+190,210,1.05,1.7),(JX+380,JY+420,150,.05,1.25)),.95*fo)
    tl[JY:JY+820,JX:JX+760]=S_[JY:JY+820,JX:JX+760]*luz
    for (a,b,c,d) in((JX-26,JY-26,JX+786,JY),(JX-26,JY+820,JX+786,JY+852),(JX-26,JY-26,JX,JY+852),(JX+760,JY-26,JX+786,JY+852),(JX+367,JY,JX+391,JY+820),(JX,JY+392,JX+760,JY+414)):cv2.rectangle(tl,(a,b),(c,d),tuple(v*luz for v in(226,206,176)),-1);cv2.rectangle(tl,(a,b),(c,d),TINTA,6,cv2.LINE_AA)
def mesa_(tl,y,cor):
    y=int(y);P=[(-30,y+16),(300,y),(780,y+4),(1110,y+18),(1110,ALT+40),(-30,ALT+40)];q=[np.round(np.array(P)*16).astype('int32')];cv2.fillPoly(tl,q,cor,cv2.LINE_AA,4);cv2.polylines(tl,q,True,TINTA,11,cv2.LINE_AA,4)
    for x in(90,250,430,610,800,980):cv2.line(tl,(x,y+130),(x-16,ALT),tuple(v*.88 for v in cor),7,cv2.LINE_AA)
    cv2.line(tl,(-10,y+96),(1090,y+96),tuple(v*.80 for v in cor),9,cv2.LINE_AA)
def pires(tl,x,y,s):
    for (a,b,dy,c) in((128,30,10,TINTA),(120,24,10,(236,226,214)),(92,16,4,(206,194,184))):cv2.ellipse(tl,(int(x),int(y+dy*s)),(int(a*s),int(b*s)),0,0,360,c,-1,cv2.LINE_AA)
# ---------- o mar e Iemanjá ----------
import gente_i as GI
PRATA=np.array([236,246,255],'float32');ORO=np.array([255,222,140],'float32');X.update(_de('iemanja',('barco','vidro','rosa','flor','onda0','onda1','onda2','resp0','resp1','perola','petala','celofane','pente')))
_G=G;G=GI;_iq=open(SC+'iemanja/iemanja.py',encoding='utf8').read();exec(_iq[_iq.index('# ---------- a praia ----------'):_iq.index('# ---------- pessoas ----------')]);BN=GI.bonecos();G=_G
for _n in('ie','perolas'):exec(_pega(_il,_n))
_cq=open(SC+'iemanja/cenas.py',encoding='utf8').read().split('\n')
for _n in('ceu_ie','feixes','boiando'):exec(_pega(_cq,_n))
_cl=open(SC+'copo/copo.py',encoding='utf8').read().split('\n');exec(_pega(_cl,'poeira'))
_mar0=mar
def mar(tl,t,hz,zc,zm,*a,**k): # o céu sem a beira repetida lá em cima
    _mar0(tl,t,hz,zc,zm,*a,**k);y0=int(max(0,math.ceil(hz-(HZ-2)*zc)+28))
    if hz-(HZ-2)*zc>-6:tl[:y0]=tl[y0:2*y0][::-1].copy()
def halo_(tl,im,x,y,s,giro,cor=(255,214,110),f=.9,r=26,al=1.): # peça com luz em volta
    h,w=im.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),-giro,s);M[0,2]+=x-w/2;M[1,2]+=y-h/2;q=cv2.warpAffine(im,M,(LARG,ALT),flags=cv2.INTER_LINEAR);q=q if al>=1 else q*al;halo(tl,q,cor,f,r);poe(tl,np.clip(q,0,255))
# ---------- o congá ----------
_ALT_=np.array(Image.open(o+'/amp/altar_140_300.png').convert('RGB'));_AB=cv2.GaussianBlur(_ALT_,(0,0),7)
_cc=open(SC+'cor2/cor.py',encoding='utf8').read().split('\n');exec(_pega(_cc,'foto'));exec('\n'.join(l for l in _cc if l.startswith(('def velas(','VA_='))))
# ---------- papéis, meses e lembranças ----------
MES=('JANEIRO','FEVEREIRO','MARÇO','ABRIL','MAIO','JUNHO','JULHO','AGOSTO','SETEMBRO','OUTUBRO','NOVEMBRO','DEZEMBRO')
def _pil(w,h,seed,P,cor,e=11,mancha=.03,beira=.10):f=Folha(w,h,seed,2);f.forma(reta(P,True,9),cor,e,mancha=mancha,beira=beira,treme=.6);return Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA')
def _mes(n): # folha de calendário
    w,h=640,620;im=_pil(w,h,400+n,[(26,34),(w-30,24),(w-24,h-30),(32,h-22)],(255,250,236));d=ImageDraw.Draw(im);f=Folha(w,180,430+n,2);f.forma(reta([(26,36),(w-30,26),(w-29,150),(28,156)],True,9),(206,46,42) if n<11 else (232,176,40),10,mancha=.03,beira=.08,treme=.4);t_=Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA');im.alpha_composite(t_);d=ImageDraw.Draw(im);d.text((w/2,92),MES[n],font=FT('Bangers',92 if len(MES[n])<9 else 84),fill=(255,250,240,255),anchor='mm')
    if n==11:d.text((w/2,370),'31',font=FT('Bangers',330),fill=(176,28,30,255),anchor='mm')
    else:
        for k in range(31):x,y=86+(k%7)*78,206+(k//7)*72;d.text((x,y),str(k+1),font=FT('Kalam-Bold',44),fill=(120,96,80,255),anchor='mm')
    return np.array(im).astype('float32')
FOL_=[_mes(n) for n in range(12)]
def _papel(ano,velho): # a promessa escrita
    w,h=760,860;im=_pil(w,h,470+velho,[(30,40),(w-40,28),(w-28,h-50),(w-90,h-24),(38,h-34)],(236,214,168) if velho else (255,250,236),12,.06 if velho else .02,.16 if velho else .06);d=ImageDraw.Draw(im);c=(96,62,34,255) if velho else (40,34,70,255);d.text((w/2,146),'PROMESSA',font=FT('Bangers',128),fill=c,anchor='mm');d.text((w/2,292),'DE '+ano,font=FT('Bangers',150),fill=(150,60,34,255) if velho else (176,28,30,255),anchor='mm')
    for k,l in enumerate((560,600,470)):d.line([(96+l*j/12,424+k*74+(4 if (j+k)%2 else -3)) for j in range(13)],fill=(*c[:3],150),width=6)
    if velho:d.text((236,712),'cumprida',font=FT('Kalam-Bold',84),fill=c,anchor='lm')
    else:d.text((w/2,712),'eu prometo…',font=FT('Kalam-Bold',84),fill=c,anchor='mm')
    return np.array(im).astype('float32')
PV,PN=_papel('2026',1),_papel('2027',0)
def _caixinha(cor):f=Folha(150,150,488,2);f.forma(reta([(24,28),(124,22),(128,124),(28,128)],True,8),(255,250,236),11,mancha=.02,beira=.05,treme=.5);q=f.pronta().astype('float32');return q
QUAD=_caixinha(0)
def _foto(n): # lembrança em moldura: 0 a casa, 1 o trabalho, 2 o colo da mãe
    w,h=620,680;im=_pil(w,h,500+n,[(26,30),(w-30,22),(w-24,h-32),(34,h-24)],(255,252,244));a=np.array(im).astype('float32');W_,H_=500,470;x0,y0=60,58;g=np.zeros((H_,W_,3),'float32');v=np.linspace(0,1,H_)[:,None,None]
    if n==0:
        g[:]=np.array((126,196,240),'float32')*(1-v)+np.array((232,244,250),'float32')*v;cv2.circle(g,(404,92),46,(255,224,110),-1,cv2.LINE_AA);cv2.ellipse(g,(250,520),(420,190),0,0,360,(120,184,104),-1,cv2.LINE_AA);cv2.ellipse(g,(250,520),(420,190),0,0,360,TINTA,7,cv2.LINE_AA);c=np.load(o+'/mar.npz')['casa'].astype('float32');q=np.zeros((H_,W_,3),'float32');q[:]=g;_cola_(q,c,250,250,.92);g=q
    elif n==1:
        g[:]=np.array((250,214,140),'float32')*(1-v)+np.array((236,170,90),'float32')*v;f=Folha(360,430,517,2);f.forma(reta([(30,30),(330,24),(334,400),(34,406)],True,9),(34,66,128),12,mancha=.05,beira=.12,treme=.5);p=Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA');d=ImageDraw.Draw(p);cv=(246,214,130,255);[d.text((182,y),t_,font=FT('Bangers',s),fill=cv,anchor='mm') for y,t_,s in((104,'CARTEIRA',62),(164,'DE TRABALHO',50))];d.ellipse((122,222,242,342),outline=cv,width=9);d.text((182,284),'BR',font=FT('Bangers',58),fill=cv,anchor='mm');_cola_(g,np.array(p).astype('float32'),250,238,1.0,-5)
    else:
        g[:]=np.array((255,206,150),'float32')*(1-v)+np.array((240,150,120),'float32')*v;c=np.load(SC+'cor2/cor2.npz')['colo'].astype('float32');_cola_(g,c,250,252,.72)
    a[y0:y0+H_,x0:x0+W_,:3]=g.clip(0,255);cv2.rectangle(a,(x0,y0),(x0+W_,y0+H_),(*TINTA,255),7,cv2.LINE_AA);im=Image.fromarray(a.clip(0,255).round().astype('uint8'),'RGBA');d=ImageDraw.Draw(im);d.text((w/2,592),('a sua casa','o seu trabalho','a sua família')[n],font=FT('Kalam-Bold',72),fill=(60,40,32,255),anchor='mm');return np.array(im).astype('float32')
def _cola_(g,im,x,y,s,giro=0): # cola dentro de uma fotinho
    h,w=im.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),-giro,s);M[0,2]+=x-w/2;M[1,2]+=y-h/2;q=cv2.warpAffine(im,M,(g.shape[1],g.shape[0]),flags=cv2.INTER_AREA);g*=1-q[...,3:]/255;g+=q[...,:3]
FOT=[_foto(n) for n in range(3)]
# ---------- a lista para salvar ----------
def lista():
    w,h=960,840;im=_pil(w,h,951,[(26,40),(w-34,24),(w-20,h-46),(40,h-26)],(255,248,226),12);d=ImageDraw.Draw(im);y=56
    for n,t_ in enumerate(('Vela acesa sozinha','Plástico no mar','Promessa sem cumprir','Pedir sem agradecer','Só lembrar na virada'),1):
        c=y+72;e=Image.fromarray(np.clip(X[f'e{n}'],0,255).round().astype('uint8'),'RGBA').resize((116,116),Image.LANCZOS);im.paste(Image.composite(e,im.crop((58,c-58,174,c+58)),e.getchannel('A')),(58,c-58));d=ImageDraw.Draw(im);d.text((206,c+4),t_,font=FT('Kalam-Bold',69),fill=(44,28,20,255),anchor='lm');n<5 and d.line((70,y+146,w-80,y+144),fill=(206,184,146,255),width=4);y+=147
    return np.array(im).astype('float32')
# ---------- letreiros ----------
VM,CR,VD=(206,46,42),(255,248,232),(38,128,74)
TIT=placa('5 ERROS NA VIRADA',126,(255,214,66));FICA=placa('SÓ ACENDE SE VAI FICAR',100,VD,CR);PAGA=placa('PRIMEIRO, A ANTIGA',116,VD,CR);PERG=placa('QUAL DELES VOCÊ FAZ?',116,(255,214,66));NUMC=placa('COMENTA O NÚMERO',112,VM,CR);MND=placa('MANDA PRA QUEM ACENDE VELA',84,VM,CR);INT=grito('?',330,(255,214,66),(40,30,90)).astype('float32');LISTA=lista()
OURO=(255,211,77,255);BRANCO=(255,250,240,255);COR=dict(M=BRANCO,O=OURO)
# texto*tamanho, na ordem das palavras da fala
LE={(0,0,2):'Acendi*236|a vela.*232',(0,3,6):'Vou ver*232|os fogos!*216',(1,0,0):'Espera.*230',(1,1,5):'Esse é*240|o primeiro erro.*156@3',(2,0,4):'Vela acesa*200|não fica*220|sozinha.*220',(3,0,4):'E o barquinho*168@3|pra Iemanjá?*176',(4,0,0):'Dois:*250',(4,1,3):'plástico*224|no mar.*236',(4,4,7):'Leva só*230|a flor.*240',(5,0,5):'E se eu fizer*170@4|uma promessa?*160',(6,0,0):'Três:*250',(6,1,3):'prometer*216|de novo*230',(6,4,7):'sem cumprir*184|a antiga.*212',(7,0,4):'Então eu vou*174|só pedir.*216',(8,0,0):'Quatro:*236',(8,1,3):'pedir sem*204|agradecer.*200',(8,4,9):'Olha o que*204|você já*228|venceu.*228',(9,0,2):'E o quinto?*182',(10,0,3):'Segue o Meu Congá,*112',(10,4,7):'que eu te conto.*152',(11,0,0):'Cinco:*244',(11,1,6):'só lembrar*200|do Orixá*224|na virada.*208',(12,0,0):'Esse…*244',(12,1,2):'eu faço.*224',(13,0,2):'Então começa*166|hoje.*250',(13,3,8):'Ele te escuta*172|o ano inteiro.*166'}
LEG=[]
for (f,a_,b_),tx in LE.items():
    i_=a_
    for c_ in tx.split('|'):
        c_,_,q_=c_.partition('@');c_,tam=c_.split('*');n_=int(q_) if q_ else len(c_.split());a=W(f,i_)-.03;i_+=n_;z=W(f,i_)-.03 if i_<=b_ else E(f,b_)+.24
        if i_<=b_ and z-E(f,i_-1)>.40:z=E(f,i_-1)+.26
        z=min([z]+[c for c in CORT if E(f,i_-1)-.06<=c<z]);LEG.append((a,z,c_,COR[QUEM[f]],int(tam),1530))
    assert i_==b_+1,(f,i_)
LEG=[(a,min(z,LEG[k+1][0]) if k+1<len(LEG) else z,*r) for k,(a,z,*r) in enumerate(LEG)];LEG[0]=(0.,*LEG[0][1:]);LI=[legenda(x[2],x[3],x[4]) for x in LEG]
for f,F in enumerate(FALAS[:14]):assert sorted(w for (g,a,b) in LE if g==f for w in range(a,b+1))==list(range(len(F))),('legenda',f)
from entrega import arroba
_ar=np.array(arroba(o)).astype('float32')[:260];AR_=(_ar[...,:3]*_ar[...,3:]/255,1-_ar[...,3:]/255)
exec(open(o+'/cenas_e5.py',encoding='utf8').read())
