# "Nível impossível", versão séria: o Ogã diz a saudação, o rapaz pensa, responde ou pede para aprender, e a última fica para quem está vendo
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image
o=sys.argv[1];sys.path.insert(0,o);SC='/tmp/claude-0/s/549310663634/scratchpad/'
from comum import *
from nanquim import Folha,curva,reta,caixa,bola,cola,TINTA
import tempo_jogo as TN
from tempo_jogo import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,CHAMA,CONTA,LUZ_
import flow,rapaz as RP,entidades as EN_,olhos_rapaz;olhos_rapaz.poe_nos(RP.B)
from pecas_dificil import grito
# ---------- voz e boca ----------
_wv=wave.open(TN.AUD+'conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 else float(_rm[min(len(_rm)-1,int(a*100))])
fala_=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-4),d=b-a) for f,F in enumerate(FALAS) if QUEM[f]==q for p,a,b in F],lambda t:fala_(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(len(FALAS))) else 0,N+2)
BR,BO=_bocas('R'),_bocas('O');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N+2)],np.hanning(9)/np.hanning(9).sum(),'same')
BO=[1 if i<5 else b for i,b in enumerate(BO)] # o primeiro quadro já fala
# ---------- efeitos que já existem ----------
def _pega(L,n):
    j=next(j for j,l in enumerate(L) if l.startswith(f'def {n}('));k=j+1
    while k<len(L) and L[k].startswith(' '):k+=1
    return '\n'.join(L[j:k])
_f=open(o+'/dificil.py',encoding='utf8').read().split('\n');_src='\n'.join(_f);_est=estrela;exec('\n'.join(l for l in _f if l.startswith(('amola=','pula=','yy8,'))))
for _n in('estrela','clareia','flash','bate_em','chao','quadrinho','solta','aneis','estoura'):exec(_pega(_f,_n))
_ES=estrela;estrela=lambda tl,x,y,r,*a,**k:_ES(tl,x,y,r,*a,**k) if r>15 else None
exec(_src[_src.index('_c=dict(omE=(240,650)'):_src.index('# ---------- mãos no couro')])
_ri=np.load(o+'/oga_ri.npz');_m2=dict(_c,topo=(520,215),testa=(560,300),orelha=(420,390),queixo=(575,550),face=(640,420),gola=(520,610),dedo=(830,700),mao=(830,790),cotD=(875,960));OGA['terno']=flow.Boneco([_ri['me0'],_ri['me1']],1.7,_m2,_CB,(515,590));OGA['ri']=flow.Boneco([_ri['ri0'],_ri['ri1']],1.7,_m2,_CB,(515,590))
_Y=np.load(o+'/impossivel.npz');PE={k[2:]:_Y[k] for k in _Y.files if k.startswith('f_')};PE.update({k:_Y[k] for k in _Y.files if k.startswith('h_')});X={k:_Y[k].astype('float32') for k in _Y.files if not k.startswith(('f_','h_'))}
_b=np.load(o+'/branco.npz');X.update(pomba0=_b['pomba0'].astype('float32'),pomba1=_b['pomba1'].astype('float32'));_i=np.load(o+'/iemanja.npz');X['petala']=_i['petala'].astype('float32');_po=np.load(o+'/poeira.npz');X.update({k:_po[k].astype('float32') for k in _po.files})
_ie=open(SC+'iemanja/iemanja.py',encoding='utf8').read().split('\n')
for _n in('halo','petalas_'):exec(_pega(_ie,_n))
mix=lambda a,b,k:tuple(lerp(x,y,k) for x,y in zip(a,b))
# ---------- o rapaz ----------
def corda(tl,P,e=20,al=1.): # corda de laço
    q=[np.round(np.array(P)*16).astype('int32')];cv2.polylines(tl,q,False,TINTA,int(e+10),cv2.LINE_AA,4);cv2.polylines(tl,q,False,(196,150,88),int(e),cv2.LINE_AA,4);cv2.polylines(tl,[np.round((np.array(P)-(e*.12,e*.2))*16).astype('int32')],False,(236,200,140),max(2,int(e*.35)),cv2.LINE_AA,4)
def rap(tl,pose,z,pos,t,i,giro=0,b=None,cab=0,luz=None,esp=False): # esp = virado para o outro lado
    x=RP.figura(pose,BR[i] if b is None else b,z,(LARG-pos[0],pos[1]) if esp else pos,-giro if esp else giro,t,-cab if esp else cab,EN[min(i,N)] if b is None else 0)
    if esp:x=x[:,::-1]
    if luz:x=x*np.append(np.array(luz,'float32'),1)
    poe(tl,np.clip(x,0,255))
def pelos_lados(tl,q,L,n,seed,esc=(.7,1.2)): # jorro da frente só nas beiradas: quem chega fica inteiro à vista
    for k,x in enumerate((50,1030)):estoura(tl,q-.02,L,x,1880,n,seed+k,2200,2600,esc,.16)
def ogo(tl,q,b,z,foco,pos,t,i,giro=0,cab=0,**k):k.setdefault('luz',(1.0,.97,.96));ogao(tl,q,b,z,foco,pos,t,i,giro,cab,**k)
# ---------- quem é: vulto e revelação ----------
def quem(tl,n,escuro,z,pe,t,vida=1.,giro=0,sombra=True,extra=None,luz=None):
    if n=='ere':
        im=EN_.ERV if escuro else EN_.ERE;y=pe[1]-abs(math.sin(t*5.2))*70*z*2;cola(tl,im,pe[0]+10*math.sin(t*2.6),y-760*z,z,giro+5*math.sin(t*2.6),1);return
    if sombra and not escuro:cv2.ellipse(tl,(int(pe[0]),int(pe[1]-4)),(int(330*z),int(46*z)),0,0,360,tuple(float(v) for v in (tl[min(ALT-1,int(pe[1])),int(pe[0])]*.55)),-1,cv2.LINE_AA)
    x=EN_.figura(n,escuro,z,pe,t,vida,giro,extra)
    if luz:x=x*np.append(np.array(luz,'float32'),1)
    poe(tl,np.clip(x,0,255))
NU={k:grito(k,300,(255,250,240),(150,20,40)).astype('float32') for k in '321'}
def numero(tl,t,n,x,y,esc=1.): # 3, 2, 1: o tempo de quem está vendo
    b=CONTA[n];fim=C[TN.NOMES[TN.NOMES.index(n)+1]];pas=b[1]-b[0]
    for j,a in enumerate(b):
        e=t-a
        if 0<=e<pas+1e-6:
            cv2.circle(tl,(int(x),int(y)),int(118*esc),(24,14,11),-1,cv2.LINE_AA);cv2.circle(tl,(int(x),int(y)),int(106*esc),(120,20,48),-1,cv2.LINE_AA);cv2.ellipse(tl,(int(x),int(y)),(int(95*esc),)*2,-90,0,360*max(0,1-(t-b[0])/(fim-b[0])),(255,206,74),int(15*esc),cv2.LINE_AA);solta(tl,NU['321'[j]],t,a,x,y+3,.46*esc,-4,.7)
def janela(tl,S_,cx,cy,r,e=1.): # janela redonda de gibi
    r=r*pula(e,.16,.35)
    if r<8:return
    m=np.clip(r-np.hypot(xx-cx,yy-cy)+.5,0,1)[...,None];tl*=1-m;tl+=S_*m;cv2.circle(tl,(int(cx),int(cy)),int(r),TINTA,30,cv2.LINE_AA);cv2.circle(tl,(int(cx),int(cy)),int(r),(250,242,226),14,cv2.LINE_AA)
def chuva(tl,t,L,n,vel,seed,esc=(.4,.9),al=1.,giro=80,y0=-160,beira=False): # coisas caindo mansas; beira = só pelos lados
    r=np.random.default_rng(seed)
    for k in range(n):a,b,c,d=r.random(4);a=(a*.16 if k%2 else 1-a*.16) if beira else a;s=lerp(*esc,c);cola(tl,L[k%len(L)],a*1120-20+30*math.sin(t*1.7+k),(b*2240+t*vel*(.7+.6*c))%2240+y0,s,d*360+t*(giro if k%2 else -giro),al)
_rc=np.random.default_rng(12);CONF=[(tuple(int(v) for v in c),*_rc.random(5)) for c in ((238,70,92),(80,176,232),(250,196,60),(120,200,110),(196,120,230),(255,250,240)) for _ in range(16)]
def confete(tl,e,modo='chuva',cx=540,cy=900,f=1.): # papel picado: chuva ou estouro
    if e<0:return
    for c,a,b,s,g,h in CONF[:int(96*f)]:
        if modo=='chuva':x=a*1120-20+34*math.sin(e*3+h*9);y=(b*2100-2100+e*(760+500*s))%2200-120 if e>1.6 else b*2000-2050+e*(1500+700*s)
        else:q=2*math.pi*a;v=(700+1500*b);x=cx+math.cos(q)*v*(1-math.exp(-2.6*e))/2.6*1.9;y=cy+math.sin(q)*v*(1-math.exp(-2.6*e))/2.6*1.9+520*e*e
        if not(-40<x<1120 and -40<y<1960):continue
        w=11+13*s;hh=w*(.3+.7*abs(math.sin(e*(6+5*h)+g*6)));r=math.radians(g*360+e*260*(1 if h>.5 else -1));P=[(x+math.cos(r)*u*w-math.sin(r)*v_*hh,y+math.sin(r)*u*w+math.cos(r)*v_*hh) for u,v_ in((-1,-.6),(1,-.6),(1,.6),(-1,.6))];q_=[np.round(np.array(P)*16).astype('int32')];cv2.fillPoly(tl,q_,c,cv2.LINE_AA,4);cv2.polylines(tl,q_,True,TINTA,3,cv2.LINE_AA,4)
CX=[(-24,1010),(372,962),(404,1404),(-24,1452)]
def cantinho(tl,t,q,i,b=None,qual='terno'): # quadrinho do Ogã falando, no canto
    d=-460*(1-sai(q/.13));S_=np.zeros_like(tl);chao(S_,'oga',t,3*math.sin(t*2),1.1,200,1200);ogo(S_,qual,BO[i] if b is None else b,.98,(585,430),(196+d,1212),t,i,0,-2+3*math.sin(t*4));quadrinho(tl,S_,[(x+d,y) for x,y in CX],.85)
def revela(tl,t,q,u,i,n,z=.70,pe=(650,1764),atras=None,frente=None,extra=None,giro=0):
    p=1+.13*math.exp(-q/.07)*math.cos(q*26);sx,sy=tranco(t,t-q,18);chao(tl,n,t,-4+7*u,1.02+.02*p,620,960);atras and atras();riscos(tl,t,(640,1080),(520,860),70,.016,cor=(255,252,240),forca=.35*(1-ss(.2,.7,q)));quem(tl,n,False,z*p*(1+.03*u),(pe[0]+sx,pe[1]+sy),t,1.4,giro,extra=extra);frente and frente();cantinho(tl,t,q-.02,i);flash(tl,q)
def carrinho(tl,x,y,s,t,anda,giro=0): # x,y = meio do carro no chão
    cola(tl,X['carro'],x,y-252*s+4*math.sin(t*31)*s,s,giro);a=math.radians(giro)
    for dx in(-272,284):cola(tl,X['roda'],x+dx*s*math.cos(a),y-(84-dx*math.sin(a))*s,s*.86,math.degrees(anda/(84*s)))
# ---------- letreiros ----------
AM=(255,214,66);V_=(176,20,26)
G={k:v.astype('float32') for k,v in dict(optcha=grito('OPTCHÁ!',270,(255,226,110),(150,16,80)),cigana=grito('POVO CIGANO!',196,(255,226,150),(140,20,90)),oni=grito('ONI BEIJADA!',200,(255,250,240),(24,96,180)),ere=grito('ERÊS!',300,(255,250,240),(224,70,140)),obax=grito('OBÁ XIRÊ!',240,(255,214,96),(130,20,20)),oba=grito('OBÁ!',320,(255,226,120),(150,40,20)),xetrua=grito('XETRUÁ!',270,(255,240,190),(116,60,16))).items()}
NIVEL=placa('NÍVEL IMPOSSÍVEL.\nACERTA AS 4?',120);QUEM_=placa('DE QUEM É?',150,(206,46,42),(255,246,226))
def _faixa(txt,tam,cor,tinta):
    f=FT('Bangers',tam*2);w=int(f.getlength(txt)/2+tam*1.5);h=int(tam*1.5);im=Image.new('RGBA',((w+40)*2,(h+40)*2),(0,0,0,0));d=ImageDraw.Draw(im);d.polygon([(34,24),(2*w+60,10),(2*w+40,2*h+34),(14,2*h+48)],fill=(*tinta,255));d.text((w+40,h+30),txt,font=f,fill=(*cor,255),anchor='mm');z=np.array(im.resize((w+40,h+40),Image.LANCZOS)).astype('float32');z[...,:3]*=z[...,3:]/255;return z
from PIL import ImageDraw
ESCREVE=_faixa('ESCREVE NOS COMENTÁRIOS',84,(255,250,240),(24,14,11));MANDA=_faixa('MANDA PRA QUEM ACERTA AS 4',80,(255,250,240),(24,14,11))
def balao(txt,tam=130,w=None,ponta=(-.62,.95),seed=1): # balão de fala: a ponta aponta para a boca (em frações da meia largura e meia altura)
    f=FT('Bangers',tam*2);L=txt.split('\n');tw=max(f.getlength(l) for l in L)/2;W_=int(max(w or 0,tw+tam*1.0));H_=int(tam*(1.02*len(L)+.62));M_=70;F_=Folha(W_+2*M_,H_+2*M_+50,700+seed,2);cx,cy=W_/2+M_,H_/2+M_;a=np.linspace(0,2*np.pi,40,endpoint=False);r=1/((np.abs(np.cos(a))**3.2+np.abs(np.sin(a))**3.2)**(1/3.2));P=np.c_[cx+W_/2*r*np.cos(a),cy+H_/2*r*np.sin(a)]
    th=math.atan2(ponta[1],ponta[0]);k=int(np.argmin(np.abs(np.angle(np.exp(1j*(a-th))))));tip=(cx+ponta[0]*W_/2*1.18,cy+ponta[1]*H_/2*1.0+44);Q=[tuple(P[(k+2+j)%40]) for j in range(37)];Q=curva(Q,False,4).tolist()+[tip];F_.forma(reta(Q,True,12),(255,253,246),9,mancha=.012,beira=.06,treme=.4)
    for j,l in enumerate(L):F_.letra(l,cx,cy+(j-(len(L)-1)/2)*tam*1.0+tam*.05,tam,(28,18,18),borda=0) if 'borda' in Folha.letra.__code__.co_varnames else F_.letra(l,cx,cy+(j-(len(L)-1)/2)*tam,tam,(28,18,18))
    return F_.pronta()
# (sem balões: tudo o que ele fala vai na legenda)
def fala_balao(tl,n,t,a,x,y,s=1.): # entra pulando
    e=t-a
    if e>-.02:cola(tl,BL[n],x,y+5*math.sin(t*5),s*pula(e+.03,.13,.32),1.4*math.sin(t*4))
OURO=(255,211,77,255);BRANCO=(255,250,240,255);COR=dict(O=OURO,R=BRANCO)
LE={(0,2,4):'De quem é?*206',(1,0,2):'Do povo*230|Cigano!*230',(2,0,0):'Isso.*250',(2,1,3):'É um viva,*204',(2,4,6):'cheio de alegria.*148',(4,0,2):'É dos Erês?*184',(5,0,0):'É.*270',(5,1,4):'Dizem que*204|quer dizer:*190',(5,5,7):'ele é dois.*196',(5,8,10):'Como os gêmeos.*150',(6,0,3):'Essa quase*192|ninguém sabe:*168',(7,0,3):'Essa eu*232|não sei…*218',(7,4,5):'me ensina?*192',(8,0,2):'É de Obá,*208',(8,3,4):'a guerreira.*174',(9,0,4):'A última*218|é com você:*182',(10,0,3):'Ele vem*232|do sertão,*198',(10,4,7):'de laço*232|na mão.*230',(11,0,1):'Eu sei!*240',(11,2,3):'E você?*236'}
LEG=[]
for (f,a_,b_),tx in LE.items():
    i_=a_
    for c_ in tx.split('|'):
        c_,_,q_=c_.partition('@');c_,tam=c_.split('*');n_=int(q_) if q_ else len(c_.split());a=W(f,i_)-.03;i_+=n_;z=W(f,i_)-.03 if i_<=b_ else E(f,b_)+.24
        if i_<=b_ and z-E(f,i_-1)>.40:z=E(f,i_-1)+.26
        z=min([z]+[c for c in CORT if E(f,i_-1)-.06<=c<z]);LEG.append((a,z,c_,COR[QUEM[f]],int(tam),1546))
    assert i_==b_+1,(f,i_)
LEG=[(a,min(z,LEG[k+1][0]) if k+1<len(LEG) else z,*r) for k,(a,z,*r) in enumerate(LEG)];LI=[legenda(x[2],x[3],x[4]) for x in LEG]
from entrega import arroba
_ar=np.array(arroba(o)).astype('float32')[:260];AR=(_ar[...,:3]*_ar[...,3:]/255,1-_ar[...,3:]/255)
# ---------- moedas: em qual das quatro a gente está ----------
MT=[('cigana',C['ciganos']+.06),('ere',C['eres']+.06),('oba',LUZ_+.42),('q5',1e9)]
def moedas(tl,t,al=1.):
    at=sum(t>=x[1]+.75 for x in MT);volta=t>=D-.44
    for k,(n,r) in enumerate(MT):
        x,y=540+(k-1.5)*168,246;e=t-r;s=.47;im=X['m_q'];ex=1;g=4*math.sin(t*2.2+k)
        if volta:q=ss(D-.44+.03*k,D-.22+.03*k,t);im=(X['m_q5'] if k==3 else X['m_'+n]) if q<.5 else X['m_q'];ex=max(.08,abs(math.cos(q*math.pi)));s*=1+.25*math.sin(math.pi*q)
        elif k==3 and t>=C['ultima']:q=t-C['ultima'];im=X['m_q5'];s*=1+.55*pulso(q,.02,.14,.62,.90)+.06*math.sin(t*9);x+=-22*pulso(q,.02,.14,.62,.90);y+=46*pulso(q,.02,.14,.62,.90)
        elif e>=0:im=X['m_'+n];s*=1+.60*math.exp(-e/.10)*math.cos(e*22);ex=max(.08,abs(math.cos(min(1,e/.22)*math.pi)))
        elif t<C['optcha']:v=t-W(0,1)-.075*k;s*=1+.75*math.exp(-max(0,v)/.11)*math.cos(max(0,v)*20)*(v>0);y+=26*math.exp(-max(0,v)/.10)*(v>0)
        elif k==at:s*=1+.055*math.sin(t*10)
        cola(tl,im,x,y,s,g,al,ex)
        if 0<=e<.42 and k<3:u=e/.42;[estrela(tl,x+math.cos(a)*(54+62*sai(u)),y+math.sin(a)*(54+62*sai(u)),26*math.sin(math.pi*min(1,u*1.05))**.7,a) for a in(.3,1.7,3.0,4.4,5.6) if u>.02]
exec(open(o+'/cenas_j.py',encoding='utf8').read())
