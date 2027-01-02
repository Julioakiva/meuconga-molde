# ---------- as 23 cenas de "Não guarda a árvore ainda!" ----------
from pecas_dificil import grito
import fumo_r as FU
X['mao']=GM.MAO
AM,CR,VM,VD,AZ,NT=(255,214,66),(255,250,240),(206,46,42),(34,140,84),(36,92,168),(30,36,84);DOU=(255,222,150)
SC='/tmp/claude-0/s/549310663634/scratchpad/';_mac=open(SC+'macumba/macumba.py',encoding='utf8').read()
_vl=open(SC+'vpv/cenas_v.py',encoding='utf8').read().split('\n');_V=np.load(SC+'vpv/vpv.npz');PV={'ter':_V['ter']}
TER=PV['ter'].astype('float32');TERB=[cv2.GaussianBlur(cv2.resize(PV['ter'],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),(0,0),_s).astype('float32') for _s in(1.6,5.)]
_px=np.arange(LARG//4,dtype='float32')*4+2;_py=(np.arange(ALT//4,dtype='float32')*4+2)[:,None]
for _n in('ter','feixes_','palpebra'):exec(_pega(_vl,_n))
_pp=open(SC+'pipoca/cenas_p.py',encoding='utf8').read().split('\n')
for _n in('folha','brilhos'):exec(_pega(_pp,_n))
_hh=open(SC+'historia/cenas_h.py',encoding='utf8').read().split('\n')
for _n in('lugar','borra'):exec(_pega(_hh,_n))
_hm=open(SC+'historia/historia.py',encoding='utf8').read().split('\n');exec(_mac[_mac.index('def _cartao(foi)'):_mac.index('@plano\ndef segue(')])
for _n in('cartao','dedo'):exec(_pega(_hm,_n))
_ch=open(SC+'cheiro2/cheiro.py',encoding='utf8').read().split('\n');exec(_pega(_ch,'aroma'))
FUM=((196,194,210),(255,252,244),(52,44,62));FOU=((240,206,140),(255,248,220),(110,70,28))
_Z2=np.load(o+'/reis.npz');RS={k:_Z2[k].astype('float32') for k in _Z2.files if k!='vb'};VB=_Z2['vb']
PL=[]
def plano(f):assert f.__name__.rstrip('_')==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
# ---------- os desenhos dele ----------
exec(open(o+'/lugares_r.py',encoding='utf8').read())
_c=np.load(DS+'g-sala.npy');CN={'sala':[(1125,cv2.resize(_c,(1125,2000),interpolation=cv2.INTER_AREA)),(1600,cv2.resize(_c,(1600,2844),interpolation=cv2.INTER_AREA)),(2250,_c)]}
FOLHA=cv2.warpPerspective(_c,cv2.getPerspectiveTransform(FP*np.float32(2250/1080),np.float32([[0,0],[700,0],[700,1900],[0,1900]])),(700,1900),flags=cv2.INTER_CUBIC).astype('float32')
RC_=np.load(DS+'rapaz-caixa.npz');RC=flow.Boneco([RC_['f0'],RC_['f1']],KRC,PRC,CABRC,PIVRC)
TRB=flow.Boneco([np.load(DS+'reis.npy')],2,PTR,(),None);TU=np.load(DS+'turibulo.npy').astype('float32')
_b=np.load(DS+'bolas.npz');BOLA={k:_b[k].astype('float32') for k in _b.files}
POMBA=np.load(DS+'pomba.npy');_hx,_hy=np.meshgrid(np.arange(POMBA.shape[1],dtype='float32'),np.arange(POMBA.shape[0],dtype='float32'));_hd=np.clip((np.abs(_hx-430)-70)/360,0,1)**1.25*np.clip((600-_hy)/130,0,1)
def pomba_(t,amp=95.,v=2.3):return cv2.remap(POMBA,_hx,_hy-amp*_hd*math.sin(2*math.pi*v*t),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)).astype('float32') # as pontas das asas sobem e descem
_q=np.load(o+'/natal.npz');FLOR=[np.load(o+'/macumba.npz')['flor'].astype('float32')]+[_q[f'pet{k}'].astype('float32') for k in(0,1,2)]
def sala(tl,t,z,cx,cy,luz=(1,1,1),b=0,h=(0,0),pisca=1.): # a sala; as luzinhas da árvore piscam
    P=lugar(tl,'sala',z,cx,cy,luz,b,h)
    if pisca:brilhos(tl,[(*P(x,y),(15+4*(j%3))*z,c,pisca*(.18+.62*max(0,math.sin(t*(2.2+.35*(j%5))+j*1.9)))) for j,(x,y,c) in enumerate(LUZES)])
    clareia(tl,*P(*ARV),330*z,(255,206,120),.16*pisca);return P
def rapaz(tl,b,z,x,y,t,giro=0,luz=(1.,.97,.95),f=.55,cor=(255,214,150),bola=1.,cab=None,en=0.): # o rapaz com a caixa; (x,y) = onde fica o meio do rosto
    a=bola*(7*math.sin(t*3.3));m=dict(bola=(a*1.9,0),cord=(a*.9,0),mao=(1.5*math.sin(t*1.9),2*math.sin(t*2.3)),caixa=(0,2.5*math.sin(t*2.2)));q=RC.desenha(b,z,ROSRC,(x,y),giro,(1.2*math.sin(t*1.9) if cab is None else cab,0,-6*en),{k:v for k,v in m.items() if k in PRC},.0030*math.sin(t*2.2));q=np.clip(q*np.append(np.array(luz,'float32'),1),0,255)
    if f:halo(tl,q,cor,f,44)
    poe(tl,q);return lambda a,b_:(x+z*(a-ROSRC[0]),y+z*(b_-ROSRC[1]))
def moco(tl,pose,b,z,x,y,t,giro=0,luz=(1.,.97,.95),f=.5,cor=(255,214,150),**k): # o mesmo rapaz, nas outras poses
    q=RZ.figura(pose,b,z,(x,y),giro,t,**k);q=np.clip(q*np.append(np.array(luz,'float32'),1),0,255)
    if f:halo(tl,q,cor,f,44)
    poe(tl,q)
def apaga(tl,P,z,f): # as luzinhas desenhadas perdem a luz
    if f<=.01:return
    r=15*z
    for x,y,_ in LUZES:
        x,y=P(x,y);x0,x1,y0,y1=int(max(0,x-2*r)),int(min(LARG,x+2*r)),int(max(0,y-2*r)),int(min(ALT,y+2*r))
        if x1>x0 and y1>y0:tl[y0:y1,x0:x1]*=1-(.72*f*np.exp(-((np.arange(x0,x1)-x)[None]**2+(np.arange(y0,y1)-y)[:,None]**2)/(r*r)))[...,None].astype('float32')*np.array((1.,1.,.86),'float32')
# ---------- a porta ----------
def caixa_(x0,y0,x1,y1):m=np.zeros((ALT,LARG),'uint8');cv2.fillPoly(m,[np.round(np.float32([[x0,y0],[x1,y0],[x1,y1],[x0,y1]])*16).astype('int32')],255,cv2.LINE_AA,4);return m.astype('float32')[...,None]/255
def quad_(Q):m=np.zeros((ALT,LARG),'uint8');cv2.fillPoly(m,[np.round(np.float32(Q)*16).astype('int32')],255,cv2.LINE_AA,4);return m.astype('float32')[...,None]/255
PM=(float(FP[:,0].mean()),float(FP[:,1].mean())) # o meio da porta
YH=846. # a linha do horizonte do desenho
def porta_(tl,P,v,fora,luz=1.,bate=0.): # v = quanto ela já abriu para dentro (0 a 1); fora(tela) pinta o que tem do outro lado
    F0=np.float32([P(*p) for p in FP]);X0,X1=float(F0[0,0]),float(F0[1,0]);Y0,Y1=float(F0[1,1]),float(F0[2,1])
    if v>0:m=quad_(F0);L=np.zeros_like(tl);fora(L,X0,Y0,X1,Y1);tl*=1-m;tl+=np.clip(L,0,255)*m;B=np.zeros((ALT,LARG),'uint8');cv2.polylines(B,[np.round(F0*16).astype('int32')],True,255,max(3,int((X1-X0)/60)),cv2.LINE_AA,4);B=B.astype('float32')[...,None]/255*.9;tl*=1-B;tl+=B*np.array(TINTA[:3],'float32')
    if v<=0 and not bate:return X0,Y0,X1,Y1
    a=math.radians(82)*v;g=1+.30*math.sin(a);w=FP[1,0]-FP[0,0];xl=FP[1,0]-w*math.cos(a)*g;n=lambda y:YH+(y-YH)*g;Q=np.float32([P(xl,n(FP[0,1])),P(*FP[1]),P(*FP[2]),P(xl,n(FP[3,1]))])+np.float32([bate,0])*np.float32([[1],[.2],[.2],[1]])
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[700,0],[700,1900],[0,1900]]),Q);F=cv2.warpPerspective(FOLHA,M,(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m=quad_(Q);s=luz*(1-.45*math.sin(a));tl*=1-m;tl+=np.clip(F*s,0,255)*m
    l=np.zeros((ALT,LARG),'uint8');cv2.polylines(l,[np.round(Q*16).astype('int32')],True,255,max(3,int((X1-X0)/90)),cv2.LINE_AA,4);l=l.astype('float32')[...,None]/255*.92;tl*=1-l;tl+=l*np.array(TINTA[:3],'float32');return X0,Y0,X1,Y1
_ny=np.linspace(0,1,ALT,dtype='float32')[:,None,None]
def noite(L,t,x=540,y=300,r=1.,est=1.): # a noite do dia de Reis, com a estrela
    L[:]=np.array((16,22,62),'float32')*(1-_ny)+np.array((126,74,96),'float32')*_ny;k=np.clip((_ny-.62)/.38,0,1);L+=k*np.array((120,86,20),'float32');q=np.random.default_rng(4);brilhos(L,[(q.uniform(0,1080),q.uniform(0,1150),7+5*q.random(),(220,230,255),.35+.5*max(0,math.sin(t*(1.5+q.random()*2)+j))) for j in range(46)])
    if est:guia(L,t,x,y,r*est)
def estrela8(L,x,y,r): # uma estrela só, de oito pontas
    R=(1.,.15,.36,.15,.66,.15,.36,.15);Q=np.float32([(x+r*R[k%8]*math.sin(k*math.pi/8),y-r*R[k%8]*math.cos(k*math.pi/8)) for k in range(16)]);m=np.zeros((ALT,LARG),'uint8');q_=[np.round(Q*16).astype('int32')];cv2.fillPoly(m,q_,255,cv2.LINE_AA,4);c=np.zeros((ALT,LARG),'uint8');cv2.polylines(c,q_,True,255,9,cv2.LINE_AA,4);c=c.astype('float32')[...,None]/255*.85;L*=1-c;L+=c*np.array((96,58,30),'float32');m=m.astype('float32')[...,None]/255;d=np.clip(np.hypot(xx-x,yy-y)/(r*.8),0,1)[...,None].astype('float32');L*=1-m;L+=m*(np.array((255,255,244),'float32')*(1-d)+np.array((255,214,112),'float32')*d)
def guia(L,t,x,y,s=1.): # a estrela dos Reis
    clareia(L,x,y,330*s,(255,226,150),.62);feixes_(L,t*.6,x,y,8,.30,(255,236,180),30*s,620*s);estrela8(L,x,y,212*s*(1+.05*math.sin(t*5)));clareia(L,x,y,70*s,(255,255,240),.8)
def ouro_(L,t,x,y,f=1.,c=.85):L[:]=np.array((255,206,110),'float32')*f;clareia(L,x,y,520,(255,255,235),c);feixes_(L,t,x,y,16,.35*c,(255,250,214),40,1300)
def chao_luz(tl,X0,X1,Y1,f,abre=1.9,cor=(255,212,120)): # a luz da porta deitada no chão
    if f<=0:return
    m=np.zeros((ALT//4,LARG//4),'uint8');c=(X0+X1)/2;w=(X1-X0)/2;cv2.fillPoly(m,[np.round(np.float32([[X0,Y1],[X1,Y1],[c+w*abre*1.5-120,ALT+60],[c-w*abre*1.5-120,ALT+60]])/4*16).astype('int32')],255,cv2.LINE_AA,4);m=cv2.GaussianBlur(m,(0,0),7).astype('float32')/255*np.linspace(1.2,.55,ALT//4,dtype='float32')[:,None];m=cv2.resize(m,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*f;tl[:]=255-(255-np.clip(tl,0,255))*np.exp(-m*np.array(cor,'float32')/255)
def tres(tl,t,z,fx,fy,x,y,luz=(1.,1.,1.),f=.8,cor=(255,214,130),som_=0.): # os três Reis; (fx,fy) do desenho fica em (x,y); som_ = quanto são só sombra
    q=TRB.desenha(0,z,(fx,fy),(x,y),0,(0,0,0),{k:((2.2*math.sin(t*1.5+j*1.9),1.8*math.sin(t*1.9+j*1.3)) if k.startswith('cab') else (0,1.6*math.sin(t*1.9+j))) for j,k in enumerate(PTR) if k.startswith(('cab','pres'))},.0022*math.sin(t*1.8));q=np.clip(q*np.append(np.array(luz,'float32')*(1-som_),1),0,255)
    if f:halo(tl,q,cor,f,40)
    poe(tl,q);return lambda a,b_:(x+z*(a-fx),y+z*(b_-fy))
# ---------- o defumador ----------
def turib(t,x,y,s,amp=9.,w=3.0,fase=0.): # balança preso lá em cima; devolve quem desenha e de onde sai a fumaça
    L_=LTU*s;ang=lambda u:amp*math.sin(u*w+fase);px,py=x,y-L_
    def onde(u,dx=0.,dy=0.):a=math.radians(ang(u));r=L_+dy*s;return px-math.sin(a)*r+math.cos(a)*dx*s,py+math.cos(a)*r+math.sin(a)*dx*s
    def poe_(tl,luz=(1.,1.,1.),f=.5):
        q=folha(TU,*onde(t),s/2,ang(t),1,(CORPO[0]*2,CORPO[1]*2),luz)
        if f:halo(tl,q,(255,196,110),f,44)
        poe(tl,q);bx,by=onde(t,BRASA[0]-CORPO[0],BRASA[1]-CORPO[1]);clareia(tl,bx,by,150*s,(255,140,50),.42*(1+.25*math.sin(t*9.7)+.15*math.sin(t*17)))
    return poe_,lambda u:onde(u,FURO[0]-CORPO[0],FURO[1]-CORPO[1])
def fumega(tl,t,base,al=.62,cor=None,v=-430,forca=1.,fios=((1,58,-60),(2,40,70)),desde=-9.): # a fumaça do defumador: névoa e fios de pincel
    FU.fumaca(tl,FU.sobe(t,base,7,2.4,(0,v),38,170,50,desde=desde),t,cor or FU.CLARA,al*forca)
    for sd,lg,ld in fios:aroma(tl,FU.caminho_de(t,base,1.9,v*1.05,ld,sd),t,FUM if cor is None else FOU,lg,1.,0,20,1.7,.58*forca,sd,5.,ponta=False)
# ---------- o cartão do verso ----------
def santo(tl,t,x,y,s,giro,v,brilho=0.): # v = quanto de cada linha já foi escrito
    c=RS['santo'].copy()
    for k,p in enumerate(v):
        if p<=0:continue
        a=RS[f'v{k}'];x0,_,x1,_=VB[k];m=np.clip((x0-20+(x1-x0+70)*p-np.arange(a.shape[1]))/34,0,1)[None,:,None].astype('float32');q=a*m;c*=1-q[...,3:]/255;c+=q
    cola(tl,c,x,y,s,giro)
ESC=[(W(7,0)-.06,E(7,4)-.10),(W(7,5)-.04,E(7,7)-.06),(W(7,8)-.02,E(7,11)-.10)] # quando cada linha é escrita
def linhas(t):return [min(1,max(0,(t-a)/(b-a))) for a,b in ESC]
TIT=placa('NÃO GUARDA\nA ÁRVORE AINDA!',142,AM);SEIS=placa('6 DE JANEIRO',170,VM,CR);PERG=placa('E A SUA?\nJÁ GUARDOU?',142,AM)
# ---------- 1 e 2: o rapaz guardando os enfeites ----------
def cena0(tl,t,q,i,b=0,perto=0.,placa_=TIT,yp=366,al=1.):
    sala(tl,t,1.42+.10*perto+.02*q,400,870,(.84,.80,.84),1.5);z=ZRC*(1+.16*perto+.018*q);rapaz(tl,b,z,RX+10*perto,RY+24*perto,t,0,en=EN[min(i,N)] if b else 0)
    if placa_ is not None and al>0:cola(tl,placa_,540,yp,1+.010*math.sin(t*3),-2+.5*math.sin(t*2.1),al)
@plano
def para(tl,t,q,u,i): # no "ainda!" a câmera dá um soco para perto dele
    h=tranco(t,W(0,1),9);g=tranco(t,W(0,4),8);e=t-W(0,4)+.03;cena0(tl,t,q,i,0,0.,None);k=1+(.085*sai(min(1,e/.13)) if e>0 else 0)*(1-ss(C['passou']-.20,C['passou']-.02,t)*.55);tl[:]=cv2.warpAffine(tl,np.float32([[k,0,570*(1-k)+h[0]+g[0]],[0,k,604*(1-k)+h[1]+g[1]]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) if k>1.0005 or max(map(abs,h+g))>.3 else tl
    cola(tl,TIT,540,366,1+.010*math.sin(t*3)+(.05*math.exp(-e/.09) if e>0 else 0),-2+.5*math.sin(t*2.1))
@plano
def passou(tl,t,q,u,i):cena0(tl,t,q,i,BR[i],1.,None) # o Natal já passou!
# ---------- falta chegar visita ----------
@plano
def oga(tl,t,q,u,i): # passou.
    sala(tl,t,1.5,560,900,(.74,.70,.78),2.);ogo(tl,'desafia',BO[i],1.16+.04*u,(585,420),(540,760),t,i,0,1.4*math.sin(t*1.6),luz=(.98,.95,.93))
@plano
def falta(tl,t,q,u,i): # mas falta chegar visita
    z=1.44+.10*sai(u);sala(tl,t,1.9+.1*u,720,980,lerp(.62,.46,u)*np.array((1.,.94,1.06)),2.);clareia(tl,540,820,560,(255,200,120),.16);ogo(tl,'psiu',BO[i],z,(585,420),(520,790),t,i,0,1.6*math.sin(t*1.5),luz=(.98,.94,.92))
TOC=[grito('TOC!',s,AM,(40,20,14),990).astype('float32') for s in(200,236,280)]
def frestas(tl,P,f): # a luz do lado de fora aparece embaixo da porta
    (X0,Y2),(X1,Y1)=P(*FP[3]),P(*FP[2]);cv2.line(tl,(int(X0+6),int(Y2-3)),(int(X1-6),int(Y1-3)),(255,236,180),int(7*f)+2,cv2.LINE_AA);clareia(tl,(X0+X1)/2,(Y1+Y2)/2+20,300,(255,200,100),.55*f)
@plano
def bate(tl,t,q,u,i): # toc, toc, toc
    k=sum(t>=a for a in BATE);e=t-BATE[max(0,k-1)];z=(1.55,1.72,1.92,2.14)[k]+.05*sai(min(1,max(0,e)/.1));h=tranco(t,BATE[max(0,k-1)],11) if k else (0,0);P=sala(tl,t,z,PM[0]-24,980,(.56,.52,.66),0,h,.5);porta_(tl,P,0,None,.60,0 if not k else 7*math.exp(-e/.05)*math.sin(e*90));frestas(tl,P,.35+.22*k)
    for j in range(k):
        e=t-BATE[j];x,y=((300,700),(760,520),(470,1180))[j];c=pula(e+.02,.07,.10)
        for m in range(2):aneis(tl,e-.04*m,*P(PM[0],PM[1]-140),(255,236,200),50,1300,.34)
        cola(tl,TOC[j],x,y,c*(1+.03*math.sin(t*30)*math.exp(-e/.1)),(-9,7,-5)[j])
# ---------- os três Reis ----------
def _vao(t): # do outro lado da porta: luz dourada e os três chegando, em contraluz, com névoa nos pés
    def f(L,X0,Y0,X1,Y1):
        c=X0+.385*(X1-X0);h=Y1-Y0;yh=Y0+.4225*h;k=min(1,max(0,(t-ABRE+.05)/1.36))**1.15;e=h/1678;z=lerp(.32,.60,k)*e;yb=yh+955*z;ouro_(L,t,c,yh-20*e,1.,.74);tres(L,t,z,565,185,c-4,yh,(.34,.19,.14),1.,(255,248,214))
        FU.fumaca(L,[(c+(j%7-3)*.17*(X1-X0)+12*math.sin(t*1.3+j),lerp(yb-34*e,Y1,(j//7)/4)+8*math.cos(t*1.1+j*1.7),.085*h,.80) for j in range(35)],t*.6,((236,182,96),(255,224,150),(255,248,222)),.98,.5,1.,rasga=.25)
    return f
@plano
def abre(tl,t,q,u,i): # seis de janeiro: a porta abre
    e=t-ABRE;v=sai(min(1,max(0,e)/.80));z=1.62+.26*ss(.1,1.4,q);P=sala(tl,t,z,PM[0]-20,lerp(1010,1000,u),lerp(.50,.70,v)*np.array((1.,.94,.98)),0,(0,0),.6);X0,Y0,X1,Y1=porta_(tl,P,max(v,.001),_vao(t),lerp(.60,.9,v));chao_luz(tl,X0,X1,Y1,.62*v);clareia(tl,(X0+X1)/2,(Y0+Y1)/2,700,(255,206,118),.24*v);feixes_(tl,t,(X0+X1)/2,Y0+.42*(Y1-Y0),12,.11*v,(255,236,180),330,1500);flash(tl,e-.05,.25,.5,(255,240,200)) if e>.05 else None
    a=W(3)-.02;t>=a and solta(tl,SEIS,t,a,540,352,1.0,-2,.45,5)
@plano
def reis(tl,t,q,u,i): # Dia de Reis
    noite(tl,t,540,372,.86);z=1.16*(1.+.06*sai(u));tres(tl,t,z,565,1140,540,1945,(1.05,1.02,1.0),.9);poeira(tl,t,6,26,(40,300,1040,1500),(0,-50),(3,8),ORO,.8)
COROA=(48,7,42) # onde começa a coroa de cada um
def presente(tl,t,q,u,qual): # de perto, um por um: da coroa até as mãos
    x,y=PRES[qual];noite(tl,t,540,300,1.,0);borra(tl,3.);z=(1092-188)/(y-COROA[qual])/1.055*(1+.055*sai(u*1.1));P=tres(tl,t,z,x,y,540,1092,(1.08,1.04,1.0),.9);clareia(tl,540,1050,400,(255,220,130),.26);return P(*BOCA_[qual])
def perfume(tl,t,q,x,y,lado,desde,cor,fios,sd): # a fumaça sobe pelo lado, sem passar no rosto
    FU.fumaca(tl,FU.sobe(t,lambda u_:(x,y-10),8,1.8,(330*lado,-360),40,120,30,desde=desde),t,cor,.60);k=ss(-.12,.40,q);aroma(tl,[(x,y+12),(x+46*lado,y-64),(x+190*lado,y-120),(x+330*lado,y-240),(x+310*lado,y-400),(x+400*lado,y-560),(x+360*lado,y-740)],t,fios,70,k,0,20,1.7,.84,sd,6.,ponta=False)
@plano
def ouro(tl,t,q,u,i): # ouro: brilha
    x0,y0=presente(tl,t,q,u,0);r=np.random.default_rng(11);clareia(tl,x0,y0+30,210,(255,214,96),.13+.06*math.sin(t*9))
    for j in range(7):x,y,f=r.uniform(-120,120),r.uniform(-16,70),r.random();s=max(0,math.sin((q*1.7+f)*math.pi*1.5));s>.05 and (clareia(tl,x0+x,y0+y,46*s,(255,250,214),.55),estrela(tl,x0+x,y0+y,(26+30*f)*s,20*j))
@plano
def incenso(tl,t,q,u,i): # incenso: a fumaça começa a subir
    perfume(tl,t,q,*presente(tl,t,q,u,1),1,C['incenso']-.9,FU.CLARA,FUM,0)
@plano
def mirra(tl,t,q,u,i): # e mirra
    perfume(tl,t,q,*presente(tl,t,q,u,2),-1,C['mirra']-.9,FU.DOURADA,FOU,1)
# ---------- esse cheiro ----------
@plano
def cheiro(tl,t,q,u,i): # conhece esse cheiro? a fumaça do incenso e da mirra chega no nariz dele
    sala(tl,t,1.5,520,900,(.80,.74,.76),2.);clareia(tl,540,840,620,(255,206,130),.20);z=1.28+.06*u;x,y=560,1010;moco(tl,'confuso',2,z,x,y,t,-1+2*u,(1.,.97,.95),.5,en=-.6*math.sin(math.pi*min(1,q/.8)));nx,ny=x+2*z,y-118*z;K_=[(-120,1660),(70,1480),(20,1300),(150,1160),(270,1150),(390,1030),(470,950),(nx-14,ny+10)];k=ss(-.35,.34,q)
    FU.fumaca(tl,FU.rio(t,K_,30,.55,96,34,40,0.,k,.62),t,FU.CLARA,.62);aroma(tl,K_,t,FUM,64,k,0,16,2.0,.86,0,7.,ponta=False)
@plano
def defuma(tl,t,q,u,i): # é o da defumação!
    sala(tl,t,1.36+.04*u,470,930,(.94,.88,.86),1.6);moco(tl,'animado',BR[i],1.02+.03*u,360,1050,t,1,(1.,.98,.96),.5,en=EN[min(i,N)]);k=sai(min(1,(q+.06)/.34));x,y=800,lerp(560,1220,k);d,f=turib(t,x,y,.90,4.6,3.4,.4);fumega(tl,t,f,.66,forca=k);d(tl)
@plano
def dia(tl,t,q,u,i): # nesse dia
    sala(tl,t,1.3,500,900,(.66,.62,.70),2.4);clareia(tl,540,860,640,(255,214,140),.30);e=q-.16;s=1.06+.03*u;cola(tl,RS['f6'],540,870,s*(1+.05*math.exp(-max(0,e)/.08) if e>0 else s/1.06),-2)
    if e<.34:k=ss(0,.34,e);a=1-ss(.7,1,k);cola(tl,RS['f5'],540+260*k,870-720*k,s,-2+34*k,a)
    if e>.12:
        for j in range(8):w=2*math.pi*j/8+.3;g=min(1,(e-.12)/.5);r=430+150*sai(g);z=math.sin(math.pi*g);z>.05 and estrela(tl,540+r*.95*math.cos(w),870+r*1.1*math.sin(w),56*z,20*j)
@plano
def guarda(tl,t,q,u,i): # guarda a árvore: os enfeites descem para a caixa e as luzes descansam
    off=ss(.45,.95,q);P=sala(tl,t,2.05+.08*u,*CXO,lerp(1.,.72,off)*np.array((1.,.95,.94)),0,(0,0),1-off);apaga(tl,P,2.05+.08*u,off);bx,by=P(*CXO)
    for j,(c,dx,a) in enumerate((('bola_v',-70,-.05),('bola_d',60,.16),('bola_a',-10,.38))):
        e=q-a
        if 0<e<.42:k=(e/.42)**1.5;y=lerp(by-640,by-30,k);al=1-ss(.86,1,k);cola(tl,BOLA[c],bx+dx,y,.52,10*math.sin(e*12),al)
        if .36<e<.9:g=(e-.36)/.5;estrela(tl,bx+dx,by-60,90*math.sin(math.pi*min(1,g)),30*j)
@plano
def casa(tl,t,q,u,i): # defuma a casa: dos fundos até a porta da rua
    sala(tl,t,1.42,lerp(430,690,sai(u)),940,(.90,.85,.86),.5,(0,0),0.);s_=.90;L_=LTU*s_;X_=lambda s:lerp(120,850,min(1.15,max(-.5,(s-C['casa'])/(C['fala']-C['casa']))));A=lambda s:5.5*math.sin((s-C['casa'])*5.2)
    onde=lambda s,dy=0.:(X_(s)-math.sin(math.radians(A(s)))*(L_+dy*s_),1240-L_+math.cos(math.radians(A(s)))*(L_+dy*s_));f=lambda s:onde(s,FURO[1]-CORPO[1]);FU.fumaca(tl,FU.sobe(t,f,12,2.2,(-30,-330),60,240,50,desde=C['casa']-1.5),t,FU.CLARA,.84);aroma(tl,FU.caminho_de(t,f,1.3,-380,-60,2,abre=60),t,FUM,60,1.,0,20,1.5,.62,1,5.,ponta=False)
    q_=folha(TU,*onde(t),s_/2,A(t),1,(CORPO[0]*2,CORPO[1]*2),(1,1,1));halo(tl,q_,(255,196,110),.5,44);poe(tl,q_);clareia(tl,*onde(t,BRASA[1]-CORPO[1]),140,(255,140,50),.40*(1+.25*math.sin(t*9.7)))
@plano
def fala(tl,t,q,u,i): # e fala:
    ter(tl,1.20,756,1230,(.72,.64,.66),2,t);clareia(tl,540,820,620,(255,206,130),.30);FU.fumaca(tl,FU.sobe(t,lambda s:(110,1700),6,2.6,(20,-460),70,210,50)+FU.sobe(t,lambda s:(980,1740),6,2.6,(-20,-460),70,210,50,1),t,FU.CLARA,.55);ogo(tl,'desafia',BO[i],1.42+.05*u,(585,420),(540,800),t,i,0,1.5*math.sin(t*1.7),luz=(1.,.96,.93))
# ---------- o verso ----------
CY=470
@plano
def verso(tl,t,q,u,i): # eu defumo a minha casa
    ter(tl,1.05,756,1330,(.50,.42,.46),2,t);clareia(tl,540,1250,620,(255,180,90),.34);d,f=turib(t,540,1400,1.0,5.,2.8);fumega(tl,t,f,.72,v=-360);d(tl);santo(tl,t,540,CY-620*(1-sai(min(1,(q+.04)/.26))),.985,-1.5+.5*math.sin(t*1.9),linhas(t))
def peso(tl,t,P,e,d=.83): # a fumaça escura atravessa a sala e sai pela porta
    (X0,Y0),(X1,Y1)=P(FP[0,0],FP[1,1]),P(FP[1,0],FP[2,1]);c=(X0+X1)/2;ym=Y0+.66*(Y1-Y0);B=[]
    for j in range(46):
        r=np.random.default_rng(300+j);p=r.random(6);s=(e/d-.34*p[0])/.66+.10;s=min(1,max(0,s));s=s**1.25;x0,y0=lerp(-160,560,p[1]),lerp(980,1760,p[2]);x1,y1=c+(p[3]-.5)*.34*(X1-X0),ym+(p[4]-.5)*.34*(Y1-Y0);B.append((lerp(x0,x1,s),lerp(y0,y1,s**.8)-70*math.sin(math.pi*s)*(p[5]-.2),lerp(165,62,s),.60*(1-ss(.88,1,s))))
    FU.fumaca(tl,B,t*1.7,FU.ESCURA,.95,1.,1.25)
@plano
def mal(tl,t,q,u,i): # pro mal sair
    P=sala(tl,t,1.20,640,1000,(.86,.78,.84),0,(0,0),0.);f=lambda L,a,b,c,d:(noite(L,t,(a+c)/2,b+.2*(d-b),.35),clareia(L,(a+c)/2,(b+d)/2+120,420,(150,160,230),.34));porta_(tl,P,1.,f,.80);peso(tl,t,P,q);santo(tl,t,540,CY,.985,-1.5+.5*math.sin(t*1.9),linhas(t))
@plano
def feliz(tl,t,q,u,i): # e a felicidade entrar: luz dourada, flores e a pomba branca
    k=sai(min(1,q/.5));P=sala(tl,t,1.20+.06*ss(0,1.5,q),lerp(640,650,u),1000,lerp(.72,.86,k)*np.array((1.,.95,.86)),0,(0,0),k);X0,Y0,X1,Y1=porta_(tl,P,1.,lambda L,a,b,c,d:ouro_(L,t,(a+c)/2-30,b+.60*(d-b),.98,.50),.92);c=X0+.385*(X1-X0);yc=Y0+.60*(Y1-Y0);chao_luz(tl,X0,X1,Y1,.60*k,2.2);clareia(tl,c,yc,700,(255,196,96),.20*k);feixes_(tl,t,c,yc,14,.12*k,(255,232,170),240,1700)
    for j in range(34): # flores e estrelas entrando, por trás dele
        r=np.random.default_rng(500+j);p=r.random(6);s=(q*.85-.5*p[0])/.9
        if 0<s<1:x=lerp(c,lerp(120,1180,p[1]),s**1.3);y=lerp(yc+60*(p[2]-.5),lerp(820,1800,p[3]),s**1.3)-90*math.sin(math.pi*s);z=lerp(.10,.40+.24*p[4],s);(cola(tl,FLOR[j%3],x,y,z*(.62 if j%3==0 else 1.),220*s*(p[5]-.5)+40*j,min(1,(1-s)*6)) if j%4 else estrela(tl,x,y,64*z,30*j))
    moco(tl,'animado',0,1.0+.03*u,250,1350,t,1.+.8*math.sin(t*1.7),(1.06,1.0,.92),.8,(255,222,140))
    e=min(1,max(0,(q-.04)/1.15));v=sai(e);h_=folha(pomba_(t),lerp(c,772,v),lerp(yc+20,1075,v)+10*math.sin(t*4),lerp(.10,.60,v),5+3*math.sin(t*3),-1);halo(tl,h_,(255,244,206),1.,44);poe(tl,h_)
    santo(tl,t,540,CY,.985,-1.5+.5*math.sin(t*1.9),linhas(t))
# ---------- salva e segue ----------
SALVA=W(8,3)+.06
@plano
def salva(tl,t,q,u,i): # salva pro dia seis
    chao(tl,'ouro',t,4*t,1.06);clareia(tl,540,820,640,(255,240,190),.30);e=t-SALVA;foi=e>=0;cola(tl,RS['f6'],540,432,.50,-4+1.0*math.sin(t*2.2));santo(tl,t,540,962,.99*(1+.012*math.sin(t*3)),-1.5,(1,1,1));k=1-.10*math.exp(-max(0,e)/.07) if foi else 1+.05*math.sin(t*7);bx,by=842,1276
    if foi:clareia(tl,bx,by,380,(255,240,170),.8*math.exp(-e/.18))
    cola(tl,RS['m1' if foi else 'm0'],bx,by,1.02*k,0)
    if foi:
        for j in range(3):aneis(tl,e-.05*j,bx,by,(255,250,236),60,900,.34)
    dedo(tl,t,SALVA,bx+6,by+44)
@plano
def segue(tl,t,q,u,i): # e segue o Meu Congá!
    ter(tl,1.15,756,1230,(.86,.80,.80),2,t);clareia(tl,540,820,620,(255,214,140),.26);ogo(tl,'desafia',BO[i],1.22+.05*u,(585,420),(540,1010),t,i,0,1.8*math.sin(t*2.0),luz=(1.,.97,.94));k=pula(q+.06,.16,.16);cartao(tl,t,APERTA,540,452,k);dedo(tl,t,APERTA)
# ---------- o fim ----------
@plano
def arvore(tl,t,q,u,i): # e a sua árvore?
    P=sala(tl,t,1.76+.10*sai(u),325,552,(1.,.95,.92),0,(0,0),1.25);clareia(tl,*P(*ESTR),190,(255,226,150),.5+.1*math.sin(t*5));solta(tl,PERG,t,C['arvore']+.04,540,366,1.0,-2,.40,4)
@plano
def guardou(tl,t,q,u,i): # já guardou? a mesma pose do começo
    v=ss(D-.30,D-.01,t);a=ss(D-.27,D-.16,t);b=ss(D-.16,D-.05,t);cena0(tl,t,q*(1-v),i,0,0.,None);a<1 and cola(tl,PERG,540,366,1+.010*math.sin(t*3),-2+.5*math.sin(t*2.1),1,1,max(.02,1-a));b>0 and cola(tl,TIT,540,366,1,-2,1,1,max(.02,b)) # a placa vira e volta para a do começo
EMPURRA={'passou','oga','falta','reis','ouro','incenso','mirra','cheiro','defuma','dia','guarda','casa','fala','mal','feliz','salva','segue','arvore'}
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j,(a,_) in enumerate(PL) if a<=t+1e-6) if t<D else len(PL)-1;a,f=PL[k];b=CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl);q=t-a
    if q<.15 and TN.NOMES[k] in EMPURRA:z=1+.050*(1-q/.15)**2;tl=cv2.warpAffine(tl,np.float32([[z,0,540*(1-z)],[0,z,900*(1-z)]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z:carimba(tl,im,t,x,540,y,0,.16 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(n,round(c,2)) for n,c in zip(TN.NOMES,CORT)])
