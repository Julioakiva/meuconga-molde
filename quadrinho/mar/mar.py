# "Moro longe do mar! E agora, Iemanjá?": o moço pula sete ondas na bacia em Minas, e um copo de água faz onda
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image,ImageDraw
o=sys.argv[1];sys.path.insert(0,o);SC='/tmp/claude-0/s/549310663634/scratchpad/'
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_mar as TN
from tempo_mar import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,SOBE
import flow,gente_m as G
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
_B=np.load(o+'/banho.npz');_M=np.load(o+'/macumba.npz');PE={k[2:]:_B[k] for k in _B.files if k.startswith('f_')};PE.update({k[2:]:_M[k] for k in _M.files if k.startswith('f_')});PE['rosa']=np.load(o+'/ere.npz')['f_rosa']
def _de(arq,ks):z=np.load(f'{o}/{arq}.npz');return {k:z[k].astype('float32') for k in ks}
X=_de('mar',np.load(o+'/mar.npz').files);X.update(_de('mar_morros',('m0','m1','m2','m3')));X.update(_de('copo',('xis','bolha','mesa','copo_vazio','copo_agua','copo_sil','copo_sup','copo_sal')));X.update(_de('iemanja',('onda0','onda1','onda2','rosa','barco','petala','perola')));X.update(_de('mar_agua',('resp0','resp1')));X.update({f'ondc{n}':np.vstack([X[f'onda{n}'][:1088],X[f'onda{n}'][1088:560:-1]]) for n in range(3)});X.update({'bacia':np.load(o+'/macumba.npz')['bacia'].astype('float32')});X.update(_de('branco',('mapa',)));X['mao']=G.MAO
def chao(tl,n,t,giro=0,z=1.0,cx=540,cy=900,luz=1):
    g=math.radians(giro);z*=1.10;c,s=math.cos(g)*z,math.sin(g)*z;tl[:]=cv2.warpAffine(PE[n],np.float32([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if not isinstance(luz,(int,float)) or luz!=1:tl*=np.array(luz,'float32')
_il=open(SC+'iemanja/iemanja.py',encoding='utf8').read().split('\n');exec(_pega(_il,'halo'))
# ---------- cenários ----------
VIN=np.clip(1.08-.62*np.clip(np.hypot((xx-540)/760,(yy-930)/1240)-.35,0,1)**1.3,0,1)[...,None]
# ---------- pessoas ----------
_ca=np.load(o+'/mar_caras.npz');P_MC=dict(topo=(436,70),testa=(436,180),queixo=(435,440),orE=(292,270),orD=(580,270),pesc=(435,520),omE=(190,610),omD=(690,610),cotE=(70,1060),cotD=(800,1060),maoE=(370,820),maoD=(585,850),peito=(440,980),barra=(440,1420),quE=(230,1420),quD=(650,1420),joE=(300,2000),joD=(590,2000),peE=(290,2560),peD=(600,2560))
MC=flow.Boneco([_ca[k] for k in('nor0','nor1','tri0','tri1','sus0','sus1','lad0','lad1','esq0','esq1')],1.0,P_MC,('topo','testa','queixo','orE','orD'),(435,470))
def moco(tl,cara,z,pos,t,i,b=None,foco=(435,290),giro=0,cab=0,dy=0,luz=None,so=False,palma=.35,passo=0.): # o moço da camisa listrada
    s=math.sin;e=EN[min(i,N)] if b is None else 0;b=BM[i] if b is None else b;w=abs(s(t*9))*palma;m=dict(maoE=(18*w,-6*e+3*s(t*2.4)),maoD=(-18*w,-6*e+3*s(t*2.4+.4)),peito=(0,-2*s(t*2.1)),omE=(0,-3*s(t*2.1)),omD=(0,-3*s(t*2.1)))
    if passo:m.update(joE=(0,-46*max(0,passo)),peE=(0,-70*max(0,passo)),joD=(0,-46*max(0,-passo)),peD=(0,-70*max(0,-passo)))
    x=MC.desenha(dict(nor=0,tri=2,sus=4,lad=6,esq=8)[cara]+b,z,foco,pos,giro,(cab+1.1*s(t*2.3)-1.4*e,0,dy-5*e),m,.0035*s(t*2.3))
    if luz is not None:x=np.clip(x*np.append(np.array(luz,'float32'),1),0,255)
    if so:return x
    poe(tl,x)
def ogo(tl,q,b,z,foco,pos,t,i,giro=0,cab=0,**k):k.setdefault('luz',(1.0,.97,.96));ogao(tl,q,b,z,foco,pos,t,i,giro,cab,**k)
def exu(tl,b,z,pos,h=0,g=0,dy=0,giro=0,luz=None,brilho=1.): # Seu Tranca Rua de perto, com um fio de luz em volta
    x=G.exu_perto(b,z,(430,640),pos,h,g,dy,giro);halo(tl,x,(255,196,110),.95*brilho,40);poe(tl,G.tinge(x,luz))
def ampla(p):q=np.zeros((ALT,LARG,3),'float32');return q
# ---------- coisas ----------
exec(_pega(open(SC+'banho/banho.py',encoding='utf8').read().split('\n'),'vapor'))
def piso(tl,y,cor):y=int(y);tl[y:]=np.array(cor,'float32');cv2.line(tl,(0,y),(LARG,y+4),TINTA,11,cv2.LINE_AA)
_FT={}
def escrito(txt,tam,cor,nome='Kalam-Bold',borda=0,corb=(20,12,10)): # texto solto, guardado para não refazer
    k=(txt,tam,cor,nome,borda)
    if k not in _FT:f=FT(nome,tam);w=int(f.getlength(txt or ' '))+60+2*borda;im=Image.new('RGBA',(w,int(tam*1.7)),(0,0,0,0));d=ImageDraw.Draw(im);d.text((30+borda,tam*.85),txt,font=f,fill=(*cor,255),anchor='lm',stroke_width=borda,stroke_fill=(*corb,255));a=np.array(im).astype('float32');a[...,:3]*=a[...,3:]/255;_FT[k]=a
    return _FT[k]
def _campo(): # o campo de comentário
    f=Folha(960,210,77,2);f.forma(caixa(24,24,936,186,70),(255,252,244),13,mancha=.02,beira=.06);return f.pronta().astype('float32')
CAMPO=_campo()
# ---------- o mar de verdade, e Iemanjá ----------
import gente_i as GI
PRATA=np.array([236,246,255],'float32');ORO=np.array([255,222,140],'float32')
_G=G;G=GI;_iq=open(SC+'iemanja/iemanja.py',encoding='utf8').read();exec(_iq[_iq.index('# ---------- a praia ----------'):_iq.index('# ---------- pessoas ----------')]);BN=GI.bonecos();G=_G
for _n in('ie','perolas','petalas_'):exec(_pega(_il,_n))
_cq=open(SC+'iemanja/cenas.py',encoding='utf8').read().split('\n')
for _n in('ceu_ie','feixes'):exec(_pega(_cq,_n))
_co_=open(SC+'copo/copo.py',encoding='utf8').read();_cl=_co_.split('\n');exec(_co_[_co_.index('# ---------- o copo grande, em camadas'):_co_.index('# ---------- fundos ----------')]);exec(_pega(_cl,'mesa'))
for _n in('poeira','jato','respingo'):exec(_pega(_cl,_n))
# ---------- Minas ----------
def _fora(noite,w=1080,h=1920,k=.62,y0=470): # o que se vê pela janela
    q=np.zeros((h,w,3),'float32');v=np.linspace(0,1,h,dtype='float32')[:,None,None];c=((20,26,70),(66,74,140)) if noite else ((104,186,238),(220,240,250));q[:]=np.array(c[0],'float32')*(1-v)+np.array(c[1],'float32')*v;L=(.26,.32,.56,1) if noite else (1,1,1,1)
    if noite:
        r=np.random.default_rng(8)
        for _ in range(90):cv2.circle(q,(int(r.random()*w),int(r.random()*900)),int(2+3*r.random()),(240,244,255),-1,cv2.LINE_AA)
        cv2.circle(q,(196,470),46,(250,248,226),-1,cv2.LINE_AA)
    else:cv2.circle(q,(440,452),52,(255,226,96),-1,cv2.LINE_AA);cv2.circle(q,(440,452),52,TINTA,7,cv2.LINE_AA)
    for n,(x,y) in enumerate(((420,y0+230),(250,y0+300),(420,y0+390))):
        n==2 and cola(q,X['igreja']*np.array(L,'float32'),216,y0+168,.34);cola(q,X[f'm{n}']*np.array(L,'float32'),x,y+90,k)
    return q
_sl=np.load(o+'/mar_sala.npz')['sala'].astype('float32')
def _sala(noite):q=_fora(noite);L=np.array((.38,.42,.66) if noite else (1,1,1),'float32');a=_sl[...,3:]/255;return np.clip(q*(1-a)+_sl[...,:3]*L,0,255)
SALA={0:_sala(0),1:_sala(1)}
def sala(tl,noite=0,z=1.,cx=540,cy=960,x=540,y=960):tl[:]=cv2.warpAffine(SALA[noite],np.float32([[z,0,x-z*cx],[0,z,y-z*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
_ES_=[(a*1080,b*1000,2+3.4*c,d*9) for a,b,c,d in np.random.default_rng(14).random((110,4))]
def morros(tl,t,noite=0,anda=0.,sobe=0.,z=1.): # mar de morros
    v=np.linspace(0,1,ALT,dtype='float32')[:,None,None];c=((16,22,66),(84,92,160)) if noite else ((96,180,236),(232,244,250));tl[:]=np.array(c[0],'float32')*(1-v)+np.array(c[1],'float32')*v
    if noite:
        for x,y,r_,f in _ES_:cv2.circle(tl,(int(x*8),int(y*8)),int(r_*8*(.75+.25*math.sin(t*3+f))),(238,243,255),-1,cv2.LINE_AA,3)
        cv2.circle(tl,(840,420),78,(252,250,230),-1,cv2.LINE_AA);clareia(tl,840,420,330,(190,206,255),.42)
    else:cv2.circle(tl,(850,440),88,TINTA,-1,cv2.LINE_AA);cv2.circle(tl,(850,440),78,(255,224,92),-1,cv2.LINE_AA);clareia(tl,850,440,300,(255,240,180),.30)
    L=((.34,.40,.66,1),(.28,.36,.58,1),(.24,.32,.52,1),(.20,.28,.44,1)) if noite else ((1,1,1,1),)*4
    for n,(y,k,e) in enumerate(((1010,.30,.86),(1180,.55,.92),(1390,.8,1.0),(1660,1.15,1.10))):
        if n==2:cola(tl,X['igreja']*np.array(L[1],'float32'),236+anda*k*.8,1000+sobe*k,.62*z)
        cola(tl,X[f'm{n}']*np.array(L[n],'float32'),540+anda*k*(-1)**n,y+sobe*k+150,e*z)
MI=(42+.7526*925,38+.609*937) # onde fica Minas no desenho do mapa
def pino_(tl,x,y,s,t,t0,al=1.): # alfinete que cai e finca (x,y = a ponta)
    e=t-t0
    if e<0:return
    d=max(0,1-e/.12);cola(tl,X['pino'],x,y-900*d*d,s*(1+.12*math.exp(-max(0,e-.12)/.06)*math.cos(e*40)),6*math.exp(-max(0,e-.12)/.15)*math.sin(e*36),al,ancora=(100,260))
def agua_(tl,y,t,cor=(58,138,196),al=.66,amp=14,passo=230,espuma=1): # água que cobre a tela de y para baixo
    x=np.arange(0,LARG+13,8);P=[(int(a),float(y+amp*math.sin(a/passo*6.28+t*3.1)+.5*amp*math.sin(a/(passo*.61)*6.28-t*2.2))) for a in x];q=np.round(np.array(P+[(LARG+40,ALT+40),(-40,ALT+40)])*16).astype('int32');m=np.zeros((ALT,LARG),'uint8');cv2.fillPoly(m,[q],255,cv2.LINE_AA,4);m=(m.astype('float32')/255*al)[...,None];tl*=1-m;tl+=m*np.array(cor,'float32');l=[np.round(np.array(P)*16).astype('int32')]
    cv2.polylines(tl,l,False,TINTA,20,cv2.LINE_AA,4);cv2.polylines(tl,l,False,(238,248,255),10,cv2.LINE_AA,4)
    for k in range(espuma*9):X_=(k*137+60*t)%1180-50;Y_=y+80+((k*83)%7)*92+8*math.sin(t*2+k);cv2.ellipse(tl,(int(X_),int(Y_)),(56,7),0,200,340,(210,234,250),6,cv2.LINE_AA)
_bx=np.arange(960,dtype='float32');_ba=80+58*np.sqrt(np.clip(1-((_bx-480)/456)**2,0,1));_by=np.arange(430,dtype='float32')[:,None];BFR=X['bacia']*np.clip((_by-_ba[None]+1),0,1)[...,None] # só a parte da frente
def bacia_(tl,x,y,s,giro=0,frente=0):cola(tl,BFR if frente else X['bacia'],x,y,s,giro)
CFL=dict(k=.36,x=640,y=690,g=9) # onde fica a flor dentro do copo (medidas do copo)
def copo_(tl,V,x,y,esc,t,nivel=.62,flor=0.,onda=0.,luz=(1,1,1),fase=0): # copo com água; flor = 0..1 entrando; onda = quanto a ondinha sobe
    G_=V.k*esc
    def rosa_(d,X_,Y_,s):cola(d,X['rosa']*np.append(np.array(luz,'float32'),1),X_,Y_,s,9)
    fx,fy=700,560-1500*(1-flor);k_=1.85
    if flor>0:rosa_(tl,*no_copo(V,x,y,esc,fx,fy),k_*G_)
    def meio(r,m):
        if flor>0:q=r.copy();cola(q,X['rosa'],*V.P(fx,fy),k_*V.k,9);d=V.den[...,None];r*=1-d;r+=q*d*np.array((.90,.97,1.0),'float32')
    def frente(r,m):
        if onda<=0:return
        q=r.copy();yc=1702-1202*nivel;cola(q,X[f'ondc{int(t*5)%3}'],*V.P(680+150*math.sin(t*3.4+fase),yc+60-onda*470),V.k*1.02,3.5*math.sin(t*4),1,1,1,ancora=(750,205));d=V.den[...,None]*min(1,onda*5);r*=1-d;r+=q*d*(.42+.58*V.v/255)
    Q=V.monta(nivel,0,t=t,meio=meio,frente=frente);Q[...,:3]*=np.array(luz,'float32');poe_copo(tl,V,Q,x,y,esc)
# ---------- letreiros ----------
TIT=placa('MORA LONGE DO MAR?\nIEMANJÁ TE ESCUTA!',112,(255,214,66));PERG=placa('DE QUE CIDADE VOCÊ\nFALA COM IEMANJÁ?',112,(255,214,66));COM=placa('COMENTA A SUA!',118,(206,46,42),(255,248,232));INT=grito('?',330,(255,214,66),(40,30,90)).astype('float32');NUM={n:grito(str(n)+'!',330,(255,214,66),(20,60,130)).astype('float32') for n in(5,6,7)};SPL=grito('SPLASH!',190,(230,246,255),(20,70,140)).astype('float32');PMG=placa('MINAS',84,(255,250,240));PAL=('Belo Horizonte','Goiânia','Brasília','Manaus')
OURO=(255,211,77,255);BRANCO=(255,250,240,255);COR=dict(M=BRANCO,O=OURO)
# texto*tamanho, na ordem das palavras da fala
LE={(0,0,4):'Pulei*230|sete ondas*200|na bacia!*214',(1,0,1):'Na bacia?!*196',(2,0,2):'Moro*240|em Minas!*200',(2,3,5):'Cadê o mar?!*176',(3,0,4):'Molhou*226|a sala toda,*180|moço.*240',(4,0,4):'E Iemanjá*200|me escuta daqui?*142',(5,0,3):'Mãe escuta*188|de longe.*212',(6,0,5):'E o que eu faço,*144|então?*236',(7,0,3):'Um copo*220|de água.*222',(7,4,6):'Uma flor*220|branca.*226',(7,7,9):'E uma*240|conversa.*204',(8,0,1):'Só isso?!*208',(9,0,3):'Ela olha*220|o coração,*194',(9,4,8):'não o tamanho*162|da onda.*220',(10,0,2):'Odoyá,*236|minha mãe!*188',(10,3,7):'Olha eu aqui*172|em Minas!*200',(11,0,3):'O copo*232|fez onda!*206',(12,0,1):'Ela ouviu.*194',(12,2,9):'E você,*226|fala com ela*176|de que cidade?*156'}
LEG=[]
for (f,a_,b_),tx in LE.items():
    i_=a_
    for c_ in tx.split('|'):
        c_,_,q_=c_.partition('@');c_,tam=c_.split('*');n_=int(q_) if q_ else len(c_.split());a=W(f,i_)-.03;i_+=n_;z=W(f,i_)-.03 if i_<=b_ else E(f,b_)+.24
        if i_<=b_ and z-E(f,i_-1)>.40:z=E(f,i_-1)+.26
        z=min([z]+[c for c in CORT if E(f,i_-1)-.06<=c<z]);LEG.append((a,z,c_,COR[QUEM[f]],int(tam),1200 if f==0 else 1530))
    assert i_==b_+1,(f,i_)
LEG=[(a,min(z,LEG[k+1][0]) if k+1<len(LEG) else z,*r) for k,(a,z,*r) in enumerate(LEG)];LI=[legenda(x[2],x[3],x[4]) for x in LEG]
for f,F in enumerate(FALAS):assert sorted(w for (g,a,b) in LE if g==f for w in range(a,b+1))==list(range(len(F))),('legenda',f)
from entrega import arroba
_ar=np.array(arroba(o)).astype('float32')[:260];AR_=(_ar[...,:3]*_ar[...,3:]/255,1-_ar[...,3:]/255)
exec(open(o+'/cenas_m.py',encoding='utf8').read())
