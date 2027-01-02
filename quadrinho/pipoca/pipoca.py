# "Levei pipoca pro Orixá errado!": jogo das comidas de Orixá; a moça ruiva erra, o Ogã ensina e quem assiste responde junto
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image
o=sys.argv[1];sys.path.insert(0,o)
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_pip as TN
from tempo_pip import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,APERTA
import flow,moca_nova as MN,vovo as VV,dama as DM
DS=o+'/desenhos/'
# ---------- voz e boca ----------
_wv=wave.open(TN.AUD+'conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 else float(_rm[min(len(_rm)-1,int(a*100))])
fala_=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-4),d=b-a) for f,F in enumerate(FALAS) if QUEM[f]==q for p,a,b in F],lambda t:fala_(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(len(FALAS))) else 0,N+2)
BM,BO=(_bocas(_q) for _q in 'MO');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N+2)],np.hanning(9)/np.hanning(9).sum(),'same')
# ---------- efeitos que já existem ----------
def _pega(L,n):
    j=next(j for j,l in enumerate(L) if l.startswith(f'def {n}('));k=j+1
    while k<len(L) and L[k].startswith(' '):k+=1
    return '\n'.join(L[j:k])
_f=open(o+'/dificil.py',encoding='utf8').read().split('\n');_src='\n'.join(_f);_est=estrela;exec('\n'.join(l for l in _f if l.startswith(('amola=','pula=','yy8,'))))
for _n in('estrela','clareia','flash','bate_em','chao','quadrinho','solta','aneis'):exec(_pega(_f,_n))
exec(_src[_src.index('_c=dict(omE=(240,650)'):_src.index('# ---------- mãos no couro')])
_ri=np.load(o+'/oga_ri.npz');OGA['terno']=flow.Boneco([_ri['me0'],_ri['me1']],1.7,dict(_c,topo=(520,215),testa=(560,300),orelha=(420,390),queixo=(575,550),face=(640,420),gola=(520,610),dedo=(830,700),mao=(830,790),cotD=(875,960)),_CB,(515,590))
_cp=open('/tmp/claude-0/s/549310663634/scratchpad/copo/copo.py',encoding='utf8').read().split('\n')
ORO=np.array([255,216,140],'float32');exec(_pega(_cp,'poeira'));exec('\n'.join(l for l in _cp if l.startswith('def _gran(')));exec('\n'.join(l for l in _cp if l.startswith('_GR=')));exec(_pega(_cp,'fofo'))
_Z=np.load(o+'/macumba.npz');PE={n:_Z['f_'+n] for n in('azul','mel','ceu','roxo','ouro','fogo','vinho')}
_e=np.load(o+'/ere.npz');PE['rosa']=_e['f_rosa'];_p=np.load(o+'/pomba.npz')
_Y=np.load(o+'/cheiro.npz');X={k:_Y[k].astype('float32') for k in _Y.files};X.update({k:_e[k].astype('float32') for k in('luz_ri','luz_pula','hi0','hi1','bala0','bala1','bala2','bala3','bala4')});X.update({k:_p[k].astype('float32') for k in('pet0','pet1','pet2','pet3','pet4')});X.update({k:_Z[k].astype('float32') for k in('fum','puf','fogo0','fogo1','fogo2')})
# ---------- o cheiro: uma fita de fumaça que anda pelo ar até o nariz ----------
CAFE=((236,206,164),(255,246,228),(74,44,26));ROSA=((246,132,164),(255,214,226),(120,20,48));DOCE=((255,176,216),(226,244,255),(128,52,104));MATO=((158,206,118),(232,250,204),(36,72,36));QUEI=((78,70,76),(150,140,146),(16,12,14))
def aroma(tl,P,t,cor,larg=64,h=1.,h0=0.,amp=26,freq=2.6,al=.86,fase=0,v=7.,ponta=True): # P = caminho; h0..h = pedaço que já apareceu. Três fios de pincel e uma névoa por baixo
    if h<=h0+.02 or al<=0:return None
    Q=curva(P,False,18);d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];L_=d[-1];gx_=lambda s:np.interp(s*L_,d,Q[:,0]);gy_=lambda s:np.interp(s*L_,d,Q[:,1]);ret=None
    def fio(fr,off,lw,f0):
        n=max(12,int(L_*(h-h0)*fr/13));s=np.linspace(h0,h0+(h-h0)*fr,n);u=np.linspace(0,1,n);x,y=gx_(s),gy_(s);tx,ty=np.gradient(x),np.gradient(y);m=np.hypot(tx,ty)+1e-6;nx,ny=-ty/m,tx/m;fim_=np.minimum(1,(1-u)*4+.06)
        o_=(off*larg*(.35+.65*np.sin(math.pi*u)**.6)+amp*np.sin(s*freq*2*math.pi-t*v+fase+f0))*fim_;return s,u,x+nx*o_,y+ny*o_,nx,ny,larg*lw*.5*np.sin(math.pi*np.clip(u*.97+.03,0,1))**.62*(1+.16*np.sin(s*21+t*3+f0))
    F=[fio(fr,off,lw,f0) for fr,off,lw,f0 in((.88,-.60,.30,.55),(1.,0,.44,0),(.92,.60,.26,-.5))]
    s,u,cx,cy,*_=F[1];M=np.zeros((ALT//4,LARG//4),'uint8');cv2.polylines(M,[np.round(np.c_[cx,cy]/4*16).astype('int32')],False,255,max(2,int(larg*1.15/4)),cv2.LINE_AA,4);k=cv2.resize(cv2.GaussianBlur(M,(0,0),larg*.16),(LARG,ALT),interpolation=cv2.INTER_LINEAR).astype('float32')[...,None]/255*.46*al;tl*=1-k;tl+=k*np.array(cor[0],'float32')
    M=np.zeros((ALT,LARG),'uint8')
    def faixa(k_,extra,lado=0.):
        M[:]=0
        for _,u_,x,y,nx,ny,w in F:
            w_=np.maximum(.4,w*k_+extra*np.minimum(1,np.minimum(u_,1-u_)*14+.15));a=np.c_[x+nx*(w_+w*lado),y+ny*(w_+w*lado)];b=np.c_[x-nx*(w_-w*lado),y-ny*(w_-w*lado)];cv2.fillPoly(M,[np.round(np.r_[a,b[::-1]]*16).astype('int32')],255,cv2.LINE_AA,4)
        return M.astype('float32')[...,None]/255
    for k_,ex,lado,cor_,f_ in((1.,3.6,0,cor[2],.80),(1.,0,0,cor[0],.94),(.42,0,.30,cor[1],.85)):k=faixa(k_,ex,lado)*al*f_;tl*=1-k;tl+=k*np.array(cor_,'float32')
    return lambda f:(float(np.interp(f,s,cx)),float(np.interp(f,s,cy)))
def carrega(tl,pos,t,ims,n,h,h0=0,esc=.5,seed=1,v=.10,off=46): # coisinhas que andam com a fita
    if pos is None:return
    r=np.random.default_rng(seed)
    for k in range(n):
        a,b,c_=r.random(3);f=(k/n+t*v+a*.05)%1
        if h0+.03<f<h-.02:x,y=pos(f);cola(tl,X[ims[k%len(ims)]],x+(b-.5)*2*off,y+(a-.5)*2*off+7*math.sin(t*3+k),esc*(.75+.5*c_)*min(1,(f-h0-.03)/.06),t*(60 if k%2 else -50)+c_*360,1)
def chove(tl,t,ims,n,seed,esc=.6,v=520,al=1.,vx=0,gira=90,t0=0,livre=None): # coisinhas caindo pela tela; livre = (x,y,raio) onde não passam (o rosto)
    r=np.random.default_rng(seed)
    for k in range(n):a,b,c_,d=r.random(4);y=(b*2200+v*(.6+.8*c_)*(t-t0))%2200-140;x=(a*1240+vx*(.6+.8*d)*(t-t0))%1240-80+30*math.sin(t*2+k);(livre is None or math.hypot(x-livre[0],y-livre[1])>livre[2]) and cola(tl,X[ims[k%len(ims)]],x,y,esc*(.65+.7*d),(k*77+t*gira*(1 if k%2 else -1))%360,al,ex=.45+.55*abs(math.cos(t*2.2+k)))
def estoura(tl,q,cx,cy,ims,n,seed,v=1400,g=1500,esc=(.5,1.1)): # coisinhas que saltam do centro
    r=np.random.default_rng(seed)
    for k in range(n):
        a=r.random()*2*math.pi;vv=v*(.35+.75*r.random());s=lerp(*esc,r.random());h=r.random();e=q-.04*h
        if e>0:d=(1-math.exp(-e*2.2))/2.2;cola(tl,X[ims[k%len(ims)]],cx+math.cos(a)*vv*d,cy+math.sin(a)*vv*d*1.1+.5*g*e*e,s*min(1,e/.06+.3),h*360+e*(360 if k%2 else -320),1,ex=.4+.6*abs(math.cos(e*6+h*6)))
def halo(tl,x,cor,f,b=46): # luz em volta de uma figura
    a=cv2.GaussianBlur(cv2.resize(x[...,3],(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),b/4)/255;a=cv2.resize(a,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*f;tl[:]=255-(255-np.clip(tl,0,255))*np.exp(-1.35*a*np.array(cor,'float32')/255)
_gx,_gy=np.meshgrid(np.arange(LARG,dtype='float32'),np.arange(ALT,dtype='float32'))
def fantasma(x,t,cor,p,centro=(540,860)): # a figura feita de fumaça (p=0) que vira desenho (p=1), a partir do rosto
    if p>=1:return x
    n=.5+.5*np.clip(.62*_GR[0][100:100+ALT//2,100:100+LARG//2]+.4*_GR[1][60:60+ALT//2,40:40+LARG//2],-1,1);n=cv2.resize(n,(LARG,ALT),interpolation=cv2.INTER_LINEAR)
    k=(1-p)**1.5;dx=(k*(18*np.sin(_gy/52+t*5)+8*np.sin(_gy/21-t*7))).astype('float32');y=cv2.remap(x,_gx+dx,_gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);a=y[...,3:]/255;c0,c1=np.array(cor[0],'float32'),np.array(cor[1],'float32');S_=(c0+(c1-c0)*np.clip(n[...,None]*1.1-.05,0,1))*a
    m=np.clip((p*1.9-np.hypot(_gx-centro[0],(_gy-centro[1])*.8)/900)/.55,0,1);m=(m*m*(3-2*m))[...,None];r=np.empty_like(x);r[...,:3]=S_*(1-m)+y[...,:3]*m;r[...,3:]=y[...,3:];return r
# ---------- pessoas ----------
NOI=(.97,.94,.93)
def moca(tl,qual,b,z,pos,t,i,giro=0,luz=NOI,dy=0,**k):
    x=MN.figura(qual,b,z,pos,giro,-9*EN[min(i,N)]*z+dy,t,**k)
    if luz:x[...,:3]*=np.array(luz,'float32')
    x=np.clip(x,0,255);poe(tl,x);return x
def ogo(tl,q,b,z,foco,pos,t,i,giro=0,cab=0,luz=(.96,.93,.92),**k):ogao(tl,q,b,z,foco,pos,t,i,giro,cab,luz=luz,**k)
def velho(qual,b,z,pos,t,giro=0,cab=0,mao=0,luz=(1.02,.98,.94)):return np.clip(VV.figura(qual,b,z,pos,giro,cab,mao,t)*np.append(np.array(luz,'float32'),1),0,255)
def dama(qual,b,z,pos,t,giro=0,cab=0,mao=0,en=0,luz=(1.,1.,1.)):return np.clip(DM.figura(qual,b,z,pos,giro,cab,mao,t,en)*np.append(np.array(luz,'float32'),1),0,255)
ROSTOS=dict(ri=(560,780),pula=(560,770));_g2=np.clip(np.linspace(-.05,1.05,LARG,dtype='float32')[None,:,None]*.7+np.linspace(0,.3,ALT,dtype='float32')[:,None,None],0,1);GRAD=np.array([96,190,255],'float32')*(1-_g2)+np.array([255,120,190],'float32')*_g2
def crianca(tl,n,x,y,s,t,giro=0,al=1,ex=1): # a criança de luz; (x,y) = onde fica o rosto
    if al<=.01 or s<=.01:return
    im=X['luz_'+n];fx,fy=ROSTOS[n][0]*.76,ROSTOS[n][1]*.76;g=math.radians(giro+1.8*math.sin(t*3.1));c,q=math.cos(g)*s,math.sin(g)*s;y=y+7*math.sin(t*3.7);M=np.float32([[c*ex,-q,x-c*ex*fx+q*fy],[q*ex,c,y-q*ex*fx-c*fy]]);S_=cv2.warpAffine(im,M,(LARG,ALT),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_LINEAR)*al
    g=cv2.resize(cv2.GaussianBlur(cv2.resize(S_[...,3],(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),15*max(.5,s)),(LARG,ALT))[...,None]/255;tl[:]=255-(255-np.clip(tl,0,255))*np.exp(-1.25*g*1.3*GRAD/255);poe(tl,np.clip(S_,0,255))
# desenhos novos (cheirando, com a caneca, Caboclo)
import gente_c as G
BN=G.bonecos()
def nova(n,z,foco,pos,t,giro=0,cab=0,mexe=None,resp=None,luz=(1.,.97,.94)): # devolve a figura pronta para colar
    x=BN[n].desenha(0,z,foco,pos,giro,(cab,0,0),mexe or {},.0035*math.sin(t*2.2) if resp is None else resp);return np.clip(x*np.append(np.array(luz,'float32'),1),0,255)
SC='/tmp/claude-0/s/549310663634/scratchpad/'
# ---------- cartão de seguir ----------
_mac=open(SC+'macumba/macumba.py',encoding='utf8').read();exec(_mac[_mac.index('def _cartao(foi)'):_mac.index('@plano\ndef segue(')])
def cartao(tl,t,a,x=540,y=452,k=1.,h=(0,0)): # o cartão do canal: aperta em a e vira SEGUINDO
    e=t-a;foi=e>=0;ap=math.exp(-max(0,e)/.07) if foi else 0;z=(1-.035*ap)*k;foi and clareia(tl,x,y+18,560,(200,255,190),.34*math.exp(-e/.30));z>.02 and cola(tl,CART[int(foi)],x+h[0],y+h[1]*.5,z,-1.5+1.2*math.sin(t*3)+2.2*ap)
    if foi and e<.7:
        for j in range(3):aneis(tl,e-.05*j,x+266,y+128,(255,250,236),60,1500,.34)
        for j in range(10):w=2*math.pi*j/10+.3;r=370+300*sai(e/.55);s=1-ss(.35,.62,e);s>0 and estrela(tl,x+r*1.05*math.cos(w),y+10+r*.66*math.sin(w),50*s,20*j)
def dedo(tl,t,a,x=806,y=578): # o dedo vem da direita, encosta no botão e volta um pouco
    e=t-a;ap=math.exp(-max(0,e)/.07) if e>=0 else 0;G_=-50;S_=1.72;tx=lerp(1400,x,sai((e+.42)/.22));ty=y+40*(1-ss(-.13,-.01,e))-6*ap;tx+=30*(1-ss(-.13,-.01,e))+(46*ss(.16,.40,e) if e>=0 else 0);ty+=46*ss(.16,.40,e) if e>=0 else 0;c,s=math.cos(math.radians(G_)),math.sin(math.radians(G_));vx,vy=18.7*S_,-170*S_
    e>-.44 and cola(tl,X['mao'],tx-(vx*c-vy*s),ty-(vx*s+vy*c),S_,G_,ancora=GM.MAOC)
# ---------- letreiros ----------
OURO=(255,211,77,255);BRANCO=(255,250,240,255);LARANJA=(255,190,110,255);COR=dict(M=BRANCO,O=LARANJA);MUDA={(0,0,4)} # na primeira cena a placa já diz a frase
LE={(0,0,4):'Levei pipoca*150|pro Orixá errado!*134',(1,0,3):'Pra quem*206|você levou?*180',(2,0,1):'Pra Xangô.*206',(3,0,3):'Pra Xangô*190|é quiabo.*220',(3,4,6):'É o amalá.*206',(4,0,5):'E a pipoca*196|é de quem?*206',(5,0,1):'De Obaluaê.*190',(5,2,5):'O senhor*220|da cura.*226',
 (6,0,6):'Domingo eu conto*140|a história*210|da pipoca.*206',(6,7,10):'Segue*236|o Meu Congá!*172',(7,0,2):'Agora responde*150|rápido.*230',(7,3,4):'Canjica branca?*146',(8,0,0):'Oxalá!*240',(9,0,0):'Acarajé?*230',(10,0,0):'Iansã!*240',(11,0,0):'Feijoada?*220',(12,0,0):'Ogum!*240',
 (13,0,5):'E se eu errar*170|de novo?*226',(14,0,4):'O prato*236|a gente aprende.*140',(14,5,11):'O respeito*206|a gente traz*180|de casa.*230',(15,0,3):'E por que*210|pipoca?*226',(15,4,5):'Você sabe?*206'}
LEG=[]
for (f,a_,b_),tx in LE.items():
    i_=a_
    for c_ in tx.split('|'):
        c_,tam=c_.split('*');n_=len(c_.split());a=W(f,i_)-.03;i_+=n_;z=W(f,i_)-.03 if i_<=b_ else E(f,b_)+.24
        if i_<=b_ and z-E(f,i_-1)>.40:z=E(f,i_-1)+.26
        z=min([z]+[c for c in CORT if E(f,i_-1)-.06<=c<z]);(f,a_,b_) not in MUDA and LEG.append((a,z,c_,COR[QUEM[f]],int(tam),1530))
    assert i_==b_+1,(f,i_)
LEG=[(a,min(z,LEG[k+1][0]) if k+1<len(LEG) else z,*r) for k,(a,z,*r) in enumerate(LEG)];LI=[legenda(x[2],x[3],x[4]) for x in LEG]
for f,F in enumerate(FALAS):assert sorted(w for (g,a,b) in LE if g==f for w in range(a,b+1))==list(range(len(F))),('legenda',f)
from entrega import arroba
_ar=np.array(arroba(o)).astype('float32')[:260];AR=(_ar[...,:3]*_ar[...,3:]/255,1-_ar[...,3:]/255)
exec(open(o+'/cenas_p.py',encoding='utf8').read())
