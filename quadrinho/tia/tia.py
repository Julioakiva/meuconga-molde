# "Minha tia fala mal de macumba!": motor (voz, boca, praia da virada, fogos, filme antigo de 1950, braço da tia e letreiros)
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image
o=sys.argv[1];sys.path.insert(0,o)
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_tia as TN
from tempo_tia import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,PULOS,COPIOU,PANO_,APERTA
import flow,gente_i as G,rapaz as RP
SC='/tmp/claude-0/s/549310663634/scratchpad/'
# ---------- voz e boca ----------
_wv=wave.open(TN.AUD+'conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 else float(_rm[min(len(_rm)-1,int(a*100))])
fala_=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-4),d=b-a) for f,F in enumerate(FALAS) if QUEM[f]==q for p,a,b in F],lambda t:fala_(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(len(FALAS))) else 0,N+2)
BR,BO=_bocas('R'),_bocas('O');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N+2)],np.hanning(9)/np.hanning(9).sum(),'same')
BR=[1 if i<5 else b for i,b in enumerate(BR)] # o primeiro quadro já fala
# ---------- efeitos que já existem ----------
def _pega(L,n):
    j=next(j for j,l in enumerate(L) if l.startswith(f'def {n}('));k=j+1
    while k<len(L) and L[k].startswith(' '):k+=1
    return '\n'.join(L[j:k])
_f=open(o+'/dificil.py',encoding='utf8').read().split('\n');_src='\n'.join(_f);_est=estrela;exec('\n'.join(l for l in _f if l.startswith(('amola=','pula=','yy8,'))))
for _n in('estrela','clareia','flash','bate_em','chao','quadrinho','solta','aneis'):exec(_pega(_f,_n))
_ES=estrela;estrela=lambda tl,x,y,r,*a,**k:_ES(tl,x,y,r,*a,**k) if r>15 else None
exec(_src[_src.index('_c=dict(omE=(240,650)'):_src.index('# ---------- mãos no couro')])
_ri=np.load(o+'/oga_ri.npz');_m2=dict(_c,topo=(520,215),testa=(560,300),orelha=(420,390),queixo=(575,550),face=(640,420),gola=(520,610),dedo=(830,700),mao=(830,790),cotD=(875,960));OGA['terno']=flow.Boneco([_ri['me0'],_ri['me1']],1.7,_m2,_CB,(515,590));OGA['ri']=flow.Boneco([_ri['ri0'],_ri['ri1']],1.7,_m2,_CB,(515,590))
_cp=open(SC+'copo/copo.py',encoding='utf8').read().split('\n')
for _n in('poeira','respingo'):exec(_pega(_cp,_n).replace('cor=ORO','cor=(255,226,150)'))
_Z=np.load(o+'/macumba.npz');PE={n:_Z['f_'+n] for n in('azul','mel','ceu','roxo','ouro')}
_Y=np.load(o+'/iemanja.npz');X={k:_Y[k].astype('float32') for k in('onda0','onda1','onda2','resp0','resp1','perola','petala','flor')}
_X=np.load(o+'/tia.npz');X.update({k:_X[k].astype('float32') for k in _X.files if k!='calca'});CAL=_X['calca']
def contorno(im,p=5): # traço de nanquim em volta da peça
    b=int(p*2+4);q=cv2.copyMakeBorder(im,b,b,b,b,cv2.BORDER_CONSTANT);a=cv2.GaussianBlur(cv2.dilate(q[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*p+1,2*p+1))),(0,0),.8);r=np.dstack([np.zeros_like(q[...,:3])+np.array(TINTA,'float32')*(a/255)[...,None],a]);return r*(1-q[...,3:]/255)+q
X['flor']=contorno(X['flor'],4);X['pano']=cv2.blur(X['pano'],(33,1))
PRATA=np.array([214,232,255],'float32');ORO=np.array([255,216,140],'float32')
_ie=open(SC+'iemanja/iemanja.py',encoding='utf8').read();exec(_ie[_ie.index('# ---------- a praia ----------'):_ie.index('# ---------- pessoas ----------')]) # praia, mar, ondas e respingos
_il=_ie.split('\n');_ic=open(SC+'iemanja/cenas.py',encoding='utf8').read().split('\n');_zg=np.load(G.NPZ);BN=dict(ie=flow.Boneco([_zg['ie0']],2,G.P_IE,('topo','testa','queixo','caE','caD'),(562,650)))
for _n in('ie','halo','perolas','petalas_'):exec(_pega(_il,_n))
for _n in('ceu_ie','feixes'):exec(_pega(_ic,_n))
# ---------- fogos ----------
CORF=((255,206,96),(255,104,96),(110,214,255),(206,146,255),(140,240,160),(255,240,214))
def fogo(tl,cx,cy,e,cor,R=330,n=30,seed=0,al=1.,g=64,dur=1.35): # um fogo que abre, cai e apaga
    if not 0<=e<dur or al<=0:return
    B=np.zeros((ALT//2,LARG//2),'uint8');r=np.random.default_rng(seed);f=1-ss(dur*.40,dur,e);q=lambda s:R*(1-np.exp(-3.8*s));s=np.linspace(max(0,e-.15-.05*e),e,7)
    for k in range(n):
        u=r.random(3);a=2*math.pi*(k+.6*u[0])/n;v=(1.0 if k%3 else .60)*(.86+.22*u[1]);P=np.round(np.c_[cx+math.cos(a)*q(s)*v,cy+math.sin(a)*q(s)*v+g*s*s]/2*16).astype('int32');b=int(255*f*(.74+.26*math.sin(e*38+k*2.1)));cv2.polylines(B,[P],False,int(b*.85),3,cv2.LINE_AA,4);cv2.circle(B,(int(P[-1][0]),int(P[-1][1])),int(16*(3.0+2.2*u[2])*(1-.5*e/dur)),b,-1,cv2.LINE_AA,4)
    m=cv2.resize(cv2.addWeighted(B,1.,cv2.GaussianBlur(B,(0,0),7),1.5,0),(LARG,ALT),interpolation=cv2.INTER_LINEAR).astype('float32')[...,None]*(al/255);tl*=1-.75*np.minimum(m,1);tl+=m*np.array(cor,'float32')
    if e<.15:clareia(tl,cx,cy,R*.55,(255,250,236),(1-e/.15)*.42*al)
    clareia(tl,cx,cy,R*1.5,cor,.17*f*al)
def fogos(tl,t,L,al=1.,hz=None): # L = (x,y,raio,fase,período): cada lugar solta um fogo atrás do outro
    for j,(x,y,R_,fa,pe) in enumerate(L):
        k=math.floor((t+fa)/pe);e=(t+fa)-k*pe-.26;h=np.random.default_rng(j*97+k+50).random(3);x_,y_=x+(h[0]-.5)*150,y+(h[1]-.5)*110;c=CORF[(j*2+k*3)%6]
        if e<0:u=(e+.26)/.26;q=lerp(620,0,u);a=np.array([(x_+10*math.sin(v*.03),y_+v) for v in np.linspace(q,q+150*(1-u)+20,6)]);cv2.polylines(tl,[np.round(a*16).astype('int32')],False,(255,236,190),4,cv2.LINE_AA,4)
        else:
            fogo(tl,x_,y_,e,c,R_*(.88+.24*h[2]),30,j*31+k,al)
            if hz and e<1.3:clareia(tl,x_,hz+150,170,c,.24*(1-e/1.3)*al)
FL=((150,430,250,.90,1.55),(930,380,280,.35,1.75),(330,300,200,1.45,1.95)) # atrás de quem fala
def noite(tl,t,luz=1.,u=0,al=.85,L=FL): # a praia desfocada, com os fogos no céu
    tl[:]=F1*luz;fogos(tl,t,L,al)
# ---------- pessoas ----------
NOI=(1.0,.985,.985)
def rap(tl,pose,z,pos,t,i,giro=0,b=None,cab=0,luz=NOI,so=False):
    x=RP.figura(pose,BR[i] if b is None else b,z,pos,giro,t,cab,EN[min(i,N)]);x[...,:3]*=np.array(luz,'float32');x=np.clip(x,0,255)
    if so:return x
    poe(tl,x)
def ogo(tl,q,b,z,foco,pos,t,i,giro=0,cab=0,**k):ogao(tl,q,b,z,foco,pos,t,i,giro,cab,luz=(.99,.97,1.0),**k)
_SP=dict(cE=(255,20),cD=(645,20),mE=(100,640),mD=(800,640),hE=(35,1140),hC=(452,1262),hD=(868,1140),pE=(320,1440),pD=(590,1440));SAIA=flow.Boneco([X['saia'].round().astype('uint8')],1.0,_SP,(),(452,20))
def pernas(tl,t,z,pos,v=0,giro=0,luz=NOI): # da cintura para baixo; v = subindo (1) ou caindo (-1)
    x=SAIA.desenha(0,z,(452,1478),pos,giro,(0,0,0),dict(hE=(34*max(0,-v),30*v+8*math.sin(t*9)),hD=(-34*max(0,-v)*-1,30*v+8*math.sin(t*9+1)),hC=(0,24*v),mE=(-10*max(0,-v),12*v),mD=(10*max(0,-v),12*v),pE=(0,-14*max(0,v)),pD=(0,-10*max(0,v))),0);x[...,:3]*=np.array(luz,'float32');poe(tl,np.clip(x,0,255))
_co=np.load(SC+'trancarua/cache/corrente.npz');POVO={k:_co[k] for k in _co.files};_pa=np.load(o+'/passantes.npz');PASS={k:_pa[k] for k in _pa.files}
def _mip(D_): # tamanhos menores guardados, para não serrilhar
    R_={}
    for k,v in D_.items():h,w=v.shape[:2];R_[k]={1.0:v,.5:cv2.resize(v,(w//2,h//2),interpolation=cv2.INTER_AREA),.25:cv2.resize(v,(w//4,h//4),interpolation=cv2.INTER_AREA)}
    return R_
POVO,PASS=_mip(POVO),_mip(PASS)
def corpo(D_,k,z):n=1.0 if z>.5 else .5 if z>.25 else .25;return D_[k][n],z/n
def gentil(tl,p,x,y,z,t,canta=True,giro=0,esp=False,luz=None): # uma pessoa da corrente andando, batendo palma e cantando; y = pés
    b=int((t*3.4+p*.37)%1>.5);m=int((t*2.9+p*.53)%1>.42) if canta else 1;im,s=corpo(POVO,f'{p}{b}{m}',z);h,w=im.shape[:2]
    if luz is not None:im=np.clip(im.astype('float32')*np.array((*luz,1.),'float32'),0,255)
    a=t*7.2+p*1.7;cola(tl,im.astype('float32'),x+8*z*math.sin(a),y-abs(math.sin(a))*30*z,s,giro+1.5*math.sin(a),1,-1 if esp else 1,1,ancora=(w/2,h))
# ---------- calçadão e filme antigo ----------
def cima(tl,t,z,giro,cx=1200,cy=1200): # calçadão visto de cima
    g=math.radians(giro);c,n=math.cos(g)*z,math.sin(g)*z;tl[:]=cv2.warpAffine(CAL,np.float32([[c,-n,540-c*cx+n*cy],[n,c,960-n*cx-c*cy]]),(LARG,ALT),flags=cv2.INTER_AREA if z<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def piso(tl,hz,anda=0,k=560.,lado=0): # calçadão em perspectiva, do horizonte hz até embaixo
    y0=int(hz)+2;Y=np.arange(y0,ALT,dtype='float32')[:,None];d=k/(Y-hz+22);u=(xx[y0:]-540)*d+1200+lado;v=np.broadcast_to(2600*d/2.2-anda,u.shape);N_=CAL.shape[0];c=cv2.remap(CAL,(u%(N_-1)).astype('float32'),(v%(N_-1)).astype('float32'),cv2.INTER_LINEAR).astype('float32');m=np.clip(1-(d-1.1)/5.5,0,1)[...,None];med=np.array((150,147,140),'float32');tl[y0:]=c*m+med*(1-m);tl[y0:y0+60]*=np.linspace(.55,1,60)[:,None,None]
_fr=np.random.default_rng(77);_GRAO=[cv2.resize(_fr.normal(size=(ALT//3,LARG//3)).astype('float32'),(LARG,ALT),interpolation=cv2.INTER_LINEAR) for _ in range(4)]
def sepia(tl,k=1.):
    if k<=0:return
    l=(tl[...,0]*.35+tl[...,1]*.52+tl[...,2]*.13)[...,None];l=np.clip((l-14)*1.10,0,255);s=l*np.array((1.02,.87,.66),'float32')+np.array((20,12,4),'float32');tl*=1-k;tl+=s*k
def filme(tl,t,k=1.): # riscos, poeira, tremido de luz e cantos escuros
    if k<=0:return
    q=int(t*15);r=np.random.default_rng(q+900);tl*=1+k*.06*(r.random()-.5)*2;tl+=_GRAO[q%4][...,None]*7*k
    for _ in range(3):
        if r.random()<.62:x=int(r.random()*LARG);w=1+int(r.random()*2);tl[:,x:x+w]=tl[:,x:x+w]*(1-.5*k)+(235 if r.random()<.6 else 30)*.5*k
    for _ in range(7):x,y,a=r.random()*LARG,r.random()*ALT,r.random();cv2.circle(tl,(int(x),int(y)),1+int(a*3),(40,26,16) if a<.6 else (240,226,200),-1,cv2.LINE_AA)
    d=np.clip(np.hypot((xx-540)/690,(yy-960)/1180)-.72,0,1);tl*=(1-k*.80*np.clip(d*2.0,0,1)**1.3)[...,None]
def cola4(tl,im,x,y,esc):h,w=im.shape[:2];M=np.float32([[esc,0,x-esc*w/2],[0,esc,y-esc*h/2]]);tl[:]=np.clip(cv2.warpAffine(im,M,(LARG,ALT),flags=cv2.INTER_LINEAR),0,255)
# ---------- a ficha do teste ----------
def cartao(tl,t,a,marcas,x=540,y=404,esc=.86,entra=True,giro=-1.6): # a = quando chega; marcas = quando cada linha ganha o certo
    e=t-a
    if e<0:return
    k=1-sai(e/.18) if entra else 0;y=y-620*k;p=max([math.exp(-(t-m)/.07) for m in marcas if t>=m] or [0]);z=esc*(1+.035*p);g=giro+1.2*p;cola(tl,X['ficha'],x,y,z,g);c,n=math.cos(math.radians(g))*z,math.sin(math.radians(g))*z
    for j,m in enumerate(marcas):
        if t>=m:u,v=108-450+10,208+j*104-260-12;s=1+.9*math.exp(-(t-m)/.05);cola(tl,X['visto'],x+c*u-n*v,y+n*u+c*v,.56*z/.86*s,g-4,min(1,(t-m)/.03+.4))
def tinge(im,cor):q=im.copy();q[...,:3]=q[...,:3]*np.array(cor,'float32')/250;return np.clip(q,0,255)
_v=cv2.resize(X['vestido'],None,fx=.34,fy=.34,interpolation=cv2.INTER_AREA);VES=[tinge(_v,c) for c in((232,62,66),(250,200,60),(74,178,96),(70,130,220),(236,120,190))]
def _vela(x0,x1): # as velas e rosas da praia, recortadas com a beirada macia
    q=P2[2*1560:2*1965,2*x0:2*x1].astype('float32');h,w=q.shape[:2];y,x=np.mgrid[0:h,0:w].astype('float32');b=130.;m=np.clip(np.minimum(np.minimum(y,h-1-y),np.minimum(x,w-1-x))/b,0,1);m=cv2.GaussianBlur(m*m*(3-2*m),(0,0),9)[...,None];return np.dstack([q*m,m*255])
VELE,VELD=_vela(4,300),_vela(826,1120)
NUM=[]
for _k in range(7):_g=Folha(420,460,300+_k,2);_g.letra(str(_k+1),210,240,430,cor=(255,214,66),borda=24,cb=TINTA);_g.letra(str(_k+1),210,240,430,cor=(255,214,66));NUM.append(_g.pronta())
# ---------- cartão do canal ----------
from PIL import ImageDraw
def _cartao(foi): # cartão do canal: foto, nome e o botão
    z=2;w,h=880,452;im=Image.new('RGBA',((w+60)*z,(h+60)*z),(0,0,0,0));d=ImageDraw.Draw(im);R=lambda x0,y0,x1,y1,r,c:d.rounded_rectangle([x0*z,y0*z,x1*z,y1*z],r*z,fill=c)
    R(32,38,w+40,h+46,58,(24,14,10,120));R(18,18,w+22,h+22,58,(24,14,10,255));R(30,30,w+10,h+10,47,(255,250,238,255))
    ic=Image.open('/home/user/meuconga/www/icone_192.png').convert('RGB').crop((8,8,184,184)).resize((216*z,216*z),Image.LANCZOS);m=Image.new('L',(216*z*2,)*2,0);ImageDraw.Draw(m).ellipse([0,0,216*z*2-1,216*z*2-1],fill=255);m=m.resize(ic.size,Image.LANCZOS)
    d.ellipse([46*z,46*z,282*z,282*z],fill=(24,14,10,255));d.ellipse([51*z,51*z,277*z,277*z],fill=(255,203,74,255));im.paste(ic,(56*z,56*z),m)
    d.text((312*z,132*z),'Meu Congá',font=FT('Bangers',126*z),fill=(24,14,10,255),anchor='lm');d.text((314*z,222*z),'Umbanda todo dia',font=FT('Kalam-Bold',58*z),fill=(96,62,40,255),anchor='lm')
    c=(34,140,84,255) if foi else (214,40,46,255);R(54,302,w-14,h-8,38,(24,14,10,255));R(63,311,w-23,h-17,30,c);x0=(54+w-14)/2*z;f=FT('Bangers',104*z);t='SEGUINDO' if foi else 'SEGUIR';L=f.getlength(t);y=(302+h-8)/2*z+3*z
    if foi:x=x0-L/2-46*z;d.text((x,y),t,font=f,fill=(255,250,238,255),anchor='lm');v=x+L+34*z;d.line([(v,y-2*z),(v+22*z,y+24*z),(v+66*z,y-34*z)],fill=(255,250,238,255),width=17*z,joint='curve');[d.ellipse([a-8*z,b-8*z,a+8*z,b+8*z],fill=(255,250,238,255)) for a,b in((v,y-2*z),(v+66*z,y-34*z))]
    else:x=x0-L/2+38*z;d.text((x,y),t,font=f,fill=(255,250,238,255),anchor='lm');v=x-64*z;d.rounded_rectangle([v-32*z,y-10*z,v+32*z,y+8*z],7*z,fill=(255,250,238,255));d.rounded_rectangle([v-9*z,y-33*z,v+9*z,y+31*z],7*z,fill=(255,250,238,255))
    im=im.resize((w+60,h+60),Image.LANCZOS);a=np.array(im).astype('float32');a[...,:3]*=a[...,3:]/255;return a
CART=[_cartao(k) for k in(0,1)]
# ---------- letreiros ----------
TIT=placa('FALA MAL DE MACUMBA...\nE VIRA O ANO DE BRANCO!',104);PERG=placa('TEM UMA TIA ASSIM\nNA SUA FAMÍLIA?',124,(255,250,238));A50=placa('1950',330);ODO=placa('ODOYÁ!',206,(66,140,206),(250,250,246));SAUD=placa('SAUDAÇÃO DE IEMANJÁ',66,(255,250,238))
OURO=(255,211,77,255);BRANCO=(255,250,240,255);LARANJA=(255,190,110,255);COR=dict(R=BRANCO,O=LARANJA,T=OURO)
LE={(0,0,5):'Minha tia*190|fala mal*190|de macumba!*170',(1,0,7):'E ela vira o ano*150|de que cor?*184',(2,0,1):'De branco,*190',(2,2,2):'ué!*230',(3,0,2):'Roupa de terreiro.*150',(4,0,3):'Ela pula*200|sete ondas!*190',(5,0,1):'Pra Iemanjá.*184',(6,0,4):'E joga rosa*180|no mar!*210',(7,0,2):'Isso é oferenda!*160',(8,0,3):'Então ela é*176|umbandista?!*180',(9,0,3):'Uma vez por ano!*156',(17,0,2):'Sabe quem*190|começou?*204',(17,3,6):'Segue o*190|Meu Congá!*194',(10,0,4):'Em 1950,*210*5',(10,5,11):'o povo de terreiro*146|foi de branco*176',(10,12,13):'pra Copacabana.*156',(11,0,3):'Quem passava*170|achou bonito.*174',(11,4,5):'E copiou.*214',(12,0,6):'E antes de pular,*150|fala o quê?*190',(13,0,4):'Saúda*204|a dona do mar:*166',(14,0,1):'Minha tia?*204',(14,2,2):'Nunca!*236',(15,0,2):'Odoyá,*224|minha mãe!*204',(16,0,0):'Tia?!*270'}
SEM={13:(5,)} # Odoyá! já está na placa
LEG=[]
for (f,a_,b_),tx in LE.items():
    i_=a_
    for c_ in tx.split('|'):
        c_,tam,*nn=c_.split('*');n_=int(nn[0]) if nn else len(c_.split());a=W(f,i_)-.03;i_+=n_;z=W(f,i_)-.03 if i_<=b_ else E(f,b_)+.24
        if i_<=b_ and z-E(f,i_-1)>.40:z=E(f,i_-1)+.26
        z=min([z]+[c for c in CORT if E(f,i_-1)-.06<=c<z]);LEG.append((a,z,c_,COR[QUEM[f]],int(tam),1530))
    assert i_==b_+1,(f,i_)
LEG=[(a if k else 0,min(z,LEG[k+1][0]) if k+1<len(LEG) else z,*r) for k,(a,z,*r) in enumerate(LEG)];LI=[legenda(x[2],x[3],x[4]) for x in LEG]
for f,F in enumerate(FALAS):assert sorted([w for (g,a,b) in LE if g==f for w in range(a,b+1)]+list(SEM.get(f,())))==list(range(len(F))),('legenda',f)
from entrega import arroba
_ar=np.array(arroba(o)).astype('float32')[:260];AR=(_ar[...,:3]*_ar[...,3:]/255,1-_ar[...,3:]/255)
exec(open(o+'/cenas.py',encoding='utf8').read())
