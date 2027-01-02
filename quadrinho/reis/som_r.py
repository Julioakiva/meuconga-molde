# som de "Não guarda a árvore ainda!": caixinha de Natal, silêncio, três batidas na porta, viola de Folia de Reis, corrente do defumador e atabaque
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_r as P');exec(_b)
_bn=open(SC+'banho/som_banho.py',encoding='utf8').read();_wb=open(SC+'branco/som_branco.py',encoding='utf8').read();_cp=open(SC+'copo/som_copo.py',encoding='utf8').read()
def _traz(src,n):i=src.index('@som\ndef '+n+'(');j=src.find('@som',i+4);k=src.find('\ndef ',i+6);k=k if k>0 else len(src);j=j if j>0 else len(src);exec(src[i:min(j,k)],globals())
for _n in('clique_','tampa_','folhas_'):_traz(_bn,_n)
for _n in('folha_','fogo_','fogao_','pipoco_','palmas_'):_traz(_wb,_n)
_traz(_bn,'ceu')
_traz(_cp,'errado')
_mu=open(SC+'mulambo/som_mulambo.py',encoding='utf8').read()
for _n in('moeda_','coracao','flape','mola'):_traz(_mu,_n)
_traz(_bn,'chuveiro_');_traz(_bn,'passo_')
_po=open(SC+'porta/som_porta.py',encoding='utf8').read()
for _n in('rangido','trinco'):_traz(_po,_n)
def _wav(arq,ganho=1.): # som gravado: mono, sem o começo mudo
    r=subprocess.run(['ffmpeg','-v','error','-i',arq,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout;x=np.frombuffer(r,'<f4').copy();i=int(np.argmax(np.abs(x)>.02*np.abs(x).max()));return x[max(0,i-int(.004*SR)):]*ganho/np.abs(x).max()
BX={k:_wav(f'{o}/sons-baixados/{k}.wav') for k in('galinha','vidro1','vidro2','vidro3','cava','msg','tranca')};RISO=_wav(SC+'vozes/biblioteca/homem-2.wav');BX['crianca']=_wav(SC+'vozes/biblioteca/crianca-2.wav')
@som
def baixado(n,a=0.,d=None,fi=.004,fo=.08):
    x=(RISO if n=='riso' else BX[n])[n_(a):];x=x[:n_(d)].copy() if d else x.copy();i,j=max(1,n_(fi)),max(1,n_(fo));x[:i]*=np.linspace(0,1,i)[:len(x[:i])];x[-j:]*=np.linspace(1,0,j)[-len(x[-j:]):];return x
PR['w_tecido']=lambda a=0,d=None,fi=.02,fo=.15:som_('tecido',a,d,fi,fo)
@som
def derrama_(d=.8): # canela em pó caindo na mão
    t=tt(d);x=filtro(ruido(d),2600,9000)*(.55+.45*np.interp(t,np.linspace(0,d,int(d*60)+2),np.random.default_rng(9).random(int(d*60)+2)));return x*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.12)
@som
def sopro_(d=.75): # o sopro: ar que sai e vai longe
    t=tt(d);u=t/d;x=filtro(ruido(d),420,1500)*1.0+filtro(ruido(d),1500,5200)*.55*np.exp(-u*2.2);return sala(x*np.minimum(1,t/.05)*(1-u)**1.5,.35)
@som
def pe_(k=0): # passo descalço no ladrilho
    return sala(soma((0,env(filtro(ruido(.06),500+70*k,2600),.0008,.012)*1.2),(0,env(glis([190,90],.12),.001,.03)*1.0)),.18)
@som
def rola_(d=.62): # a moeda rolando no chão
    t=tt(d);x=sum(np.sin(2*math.pi*f*t+k)*g for k,(f,g) in enumerate(((3150,.6),(4720,.45),(6100,.25))));w=.5+.5*np.sin(2*math.pi*np.cumsum(np.interp(t/d,[0,1],[26,13]))/SR);return (x*.35+filtro(ruido(d),2400,7000)*.5)*w*np.minimum(1,t/.05)
@som
def deita_(): # e deitando
    y=[];a=0;p=.085
    for k in range(9):y.append((a,env(sum(np.sin(2*math.pi*f*tt(.16)) for f in(3150,4720,6100))*.33,.0005,.028)*(1-.09*k)));a+=p;p*=.84
    return sala(soma(*y),.25)
_ci=open(SC+'cigarro-video/som_cigarro.py',encoding='utf8').read()
for _n in('fosforo','risca_'):
    if '@som\ndef '+_n+'(' in _ci:_traz(_ci,_n)
@som
def chama_(d=2.): # a chama respirando: ar grave que treme e um estalinho de vez em quando
    t=tt(d);r=np.random.default_rng(12);k=int(d*11)+3;f=np.interp(t,np.linspace(0,d,k),r.random(k));x=filtro(ruido(d),180,950)*(.25+.75*f)**1.6;L=[(0,x)]
    for _ in range(int(d*3)):a=r.random()*max(.1,d-.1);L.append((a,env(filtro(ruido(.03),1800,6500),.0004,.004)*(.25+.5*r.random())))
    y=soma(*L)[:len(t)];return y*np.minimum(1,t[:len(y)]/.15)*np.minimum(1,(d-t[:len(y)])/.2)
@som
def conta_(k=0): # uma conta encostando na outra
    f=1500*2**(k/14);t=tt(.09);return sala(soma((0,np.sin(2*math.pi*f*t)*np.exp(-t/.012)*.8+np.sin(2*math.pi*f*2.37*t)*np.exp(-t/.007)*.4),(0,env(filtro(ruido(.02),2500,9000),.0003,.003)*.5)),.16)
@som
def giz_(d=.4,k=0): # a pemba riscando o chão
    t=tt(d);r=np.random.default_rng(60+k);n=int(d*34)+3;f=np.interp(t,np.linspace(0,d,n),r.random(n));x=filtro(ruido(d),1500,6500)*(.35+.65*f)+filtro(ruido(d),300,900)*.35*f;return sala(x*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.04),.14)
@som
def trovao_(d=1.7,k=0): # o raio estala e o trovão rola longe
    t=tt(d);r=np.random.default_rng(70+k);L=[(0,env(filtro(ruido(.30),900,7000),.0006,.035)*1.3),(.03,env(filtro(ruido(.25),500,3800),.001,.06)*.9),(.09,env(filtro(ruido(.3),300,2400),.002,.08)*.6)];n=int(d*9)+3;f=np.interp(t,np.linspace(0,d,n),.35+.65*r.random(n));x=filtro(ruido(d),34,190)*f*np.exp(-t/(.42*d))*2.6*np.minimum(1,t/.03);return sala(soma((0,x),*L)[:len(t)]*np.minimum(1,(d-t)/.25),.45)
@som
def bigorna_(): # o martelo na bigorna
    t=tt(.9);return sala(soma((0,sum(g*np.sin(2*math.pi*f*t)*np.exp(-t/q) for f,g,q in((523,.5,.20),(1290,.9,.26),(2210,.7,.18),(3470,.45,.12),(5130,.25,.07)))),(0,env(filtro(ruido(.04),1800,9000),.0003,.006)*1.1)),.30)
@som
def tique_(k=0): # o tempo de responder
    f=(1180,940)[k%2];t=tt(.07);return soma((0,np.sin(2*math.pi*f*t)*np.exp(-t/.010)*.8),(0,env(filtro(ruido(.02),1500,6000),.0003,.0025)*.5))
@som
def nome_(k=0): # o "Ana…" sussurrado de novo, mais longe a cada vez
    a,b=max(0,P.FALAS[0][0][1]-.05),P.FALAS[0][0][2]+.10;x=VOZ[n_(a):n_(b)].astype('float64').copy();r=n_(.03);x[:r]*=np.linspace(0,1,r);x[-r:]*=np.linspace(1,0,r);return sala(x,(.35,.55,.75)[min(k,2)])
@som
def toque_(k=0): # o telefone: quatro notinhas macias
    y=[];F=(1318.5,1046.5,1318.5,1568.) if k==0 else (1318.5,1046.5,1318.5,1046.5)
    for j,f in enumerate(F):t=tt(.30);y.append((j*.105,(np.sin(2*math.pi*f*t)*np.exp(-t/.075)+.32*np.sin(2*math.pi*f*4*t)*np.exp(-t/.022))*np.minimum(1,t/.002)))
    return sala(soma(*y),.22)
@som
def relogio_(k=0): # o relógio da casa
    f=(2100,1700)[k%2];t=tt(.05);return sala(soma((0,np.sin(2*math.pi*f*t)*np.exp(-t/.004)*.6),(0,env(filtro(ruido(.02),1800,7000),.0002,.0018)*.7)),.25)
@som
def bate_(k=0): # o nó do dedo na porta de madeira
    g=1+.03*k;t=tt(.34);x=sum(a*np.sin(2*math.pi*f*g*t+j)*np.exp(-t/q) for j,(f,a,q) in enumerate(((118,1.,.060),(186,.9,.050),(297,.75,.034),(468,.45,.022),(760,.28,.012),(1240,.16,.007))));return sala(soma((0,x*np.minimum(1,t/.0009)),(0,env(filtro(ruido(.03),900,5200),.0003,.0035)*.9)),.34)
@som
def corrente_(d=.5,k=0,n=11): # os elos da corrente batendo
    r=np.random.default_rng(90+k);L=[]
    for j in range(n):f=r.uniform(2300,5200);t=tt(.10);L.append((d*((j+r.random())/n)**.9,(np.sin(2*math.pi*f*t)*np.exp(-t/.011)*.6+np.sin(2*math.pi*f*1.53*t)*np.exp(-t/.016)*.5+np.sin(2*math.pi*f*2.31*t)*np.exp(-t/.007)*.3)*(.35+.65*r.random())*np.minimum(1,t/.0006)))
    return sala(soma(*L),.20)
def corda(f,d=1.2,br=.5,seed=0): # uma corda de aço dedilhada
    n=n_(d);p=SR/f;k=int(p);fr=p-k;b=np.zeros(n);r=np.random.default_rng(int(f*10)+seed);e=r.normal(size=k+1);e=np.convolve(e,np.ones(3)/3,'same')*br+e*(1-br);b[:k+1]=e-e.mean();from scipy.signal import lfilter
    g=.9965 if f<300 else .9945 if f<600 else .991;a=np.zeros(k+3);a[0]=1;h=.5;a[k]-=g*(1-h)*(1-fr);a[k+1]-=g*((1-h)*fr+h*(1-fr));a[k+2]-=g*h*fr;y=lfilter([1.],a,b);y=filtro(y,90,7800);return y/np.abs(y).max()*np.minimum(1,np.arange(n)/n_(.0012))*np.minimum(1,(n-np.arange(n))/n_(.05))
@som
def viola(f=392.,d=1.2,k=0): # viola caipira: cada nota são duas cordas, uma delas uma oitava acima nas graves
    o2=2. if f<330 else 1.0;return sala(soma((0,corda(f,d,.5,k)),(.004,corda(f*o2*1.0022,d,.35,k+7)*(.55 if o2==2. else .8))),.22)
@som
def caixa_(k=0): # a caixa da folia: couro grave com um chiado curto
    t=tt(.30);f=(104,150)[k%2];return sala(soma((0,np.sin(2*math.pi*np.cumsum(f*(1+.55*np.exp(-t/.014)))/SR)*np.exp(-t/(.085 if k%2==0 else .045))*1.1),(0,env(filtro(ruido(.16),1400,6500),.0008,.030 if k%2==0 else .042)*(.22 if k%2==0 else .5))),.20)
@som
def asas_(n=5,passo_=.13): # a pomba batendo as asas
    return soma(*[(j*passo_,env(filtro(ruido(.11),300,2200),.018,.026)*(1-.10*j)) for j in range(n)])
@som
def lapis_(d=1.,k=0): # a mão escrevendo no papel
    r=np.random.default_rng(140+k);t=tt(d);n=int(d*16)+3;f=np.interp(t,np.linspace(0,d,n),r.random(n));return filtro(ruido(d),1900,6800)*(.12+.88*f**1.4)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05)
if os.environ.get('VER'):
    import inspect
    for k,v in sorted(PR.items()):
        try:print(k,str(inspect.signature(v)))
        except Exception:print(k,'?')
    sys.exit()
SO,DO,RE,MI,LA=[98,146.8,196,246.9,293.7,392],[65.4,130.8,196,261.6,329.6,392],[73.4,146.8,220,293.7,370,440],[82.4,164.8,196,246.9,329.6],[55,110,164.8,220,261.6,329.6]
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    arp=lambda a,z,F,p,g,d=.8:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(200) if a+p*j<z-.03];sobe=lambda a,F,g,d=1.2,p=.06:[K(a+p*j,f,g-.02*j,d,.35*(-1)**j) for j,f in enumerate(F)]
    V=lambda t,f,g,d=1.1,p=0.,k=0:poe_(y,max(0,t),PR['viola'](f=f,d=d,k=k),g,p);rasga_=lambda t,F,g,d=1.5,p=.016:[V(t+p*j,f,.66*g*(1-.05*j),d,-.25+.10*j,j) for j,f in enumerate(F)]
    def folia(a,z,M,g,p=.190): # a viola da folia: melodia em duas vozes, em terças
        for j in range(200):
            t=a+p*j
            if t>=z-.05:break
            n1=M[j%len(M)]
            if n1:V(t,n1[0],g*.62,.75,-.22,j);V(t+.006,n1[1],g*.45,.75,.22,j+40)
    S,A,B,C_,D_,E_,F_,G_=392.,440.,493.9,523.3,587.3,659.3,740.,784.
    a=0;pad(a,C['oga']+.02,SO,.80);arp(.10,C['oga']-.05,(784,1174.7,987.8,1174.7),.245,.40,1.0) # a caixinha de Natal
    a=C['oga'];pad(a,C['falta']+.02,MI,1.15);a=C['falta'];pad(a,E(2)+.06,LA,1.25);[K(W(2,1)+.10+.42*j,f,.34,1.2,.2*(-1)**j) for j,f in enumerate((659.3,523.3,440))]
    a=ABRE_;pad(a,C['reis']+.02,RE,1.45);sobe(a+.05,(293.7,370,440,587.3,740,880,1174.7),.46,1.5,.085)
    a=C['reis'];pad(a,C['ouro']+.02,SO,1.35);rasga_(a+.01,(196,246.9,293.7,392,493.9),.74);folia(a+.34,C['ouro']-.02,((D_,B),(D_,B),(E_,C_),(D_,B)),.62)
    a=C['ouro'];pad(a,C['incenso']+.02,DO,1.30);rasga_(a+.01,(130.8,196,261.6,329.6,392),.80);folia(a+.19,C['incenso']-.02,((E_,C_),(G_,E_),(E_,C_)),.58)
    a=C['incenso'];pad(a,C['mirra']+.02,SO,1.30);rasga_(a+.01,(196,246.9,293.7,392,493.9),.72);folia(a+.19,C['mirra']-.02,((D_,B),(B,S),(C_,A),(D_,B)),.55)
    a=C['mirra'];pad(a,C['cheiro']+.02,RE,1.30);rasga_(a+.01,(146.8,220,293.7,370,440),.72);folia(a+.19,C['cheiro']-.02,((C_,A),(A,F_/2),(B,S),(A,F_/2)),.55)
    a=C['cheiro'];pad(a,C['defuma']+.02,MI,1.25);[K(a+.06+.28*j,f,.42-.04*j,1.3,.25*(-1)**j) for j,f in enumerate((493.9,659.3,784,987.8))]
    a=C['defuma'];pad(a,C['dia']+.02,SO,1.40);rasga_(a+.02,(196,246.9,293.7,392,493.9),.72);sobe(a+.05,(392,493.9,587.3,784),.44,1.2,.07)
    a=C['dia'];pad(a,C['guarda']+.02,DO,1.25);folia(a+.04,C['guarda']-.02,((E_,C_),(D_,B),(C_,A),(E_,C_)),.50,.21);a=C['guarda'];pad(a,C['casa']+.02,SO,1.20);arp(a+.04,C['casa']-.05,(784,987.8,1174.7,987.8),.21,.40,.9);a=C['casa'];pad(a,C['fala']+.02,DO,1.30);folia(a+.04,C['fala']-.02,((E_,C_),(G_,E_),(E_,C_),(C_,A),(D_,B)),.52,.21)
    a=C['fala'];pad(a,E(6)+.05,RE,1.35)
    a=W(7)-.10;pad(a,C['mal']+.02,SO,1.30);arp(a+.08,C['mal']-.05,(392,587.3,493.9,587.3),.25,.42,1.2);a=C['mal'];pad(a,C['feliz']+.02,MI,1.35);K(a+.05,329.6,.5,1.4);K(a+.42,246.9,.5,1.4)
    a=C['feliz'];pad(a,C['salva']+.03,DO+[523.3],1.25);sobe(a+.03,(261.6,392,523.3,659.3,784,1046.5,1318.5),.42,1.6,.06);rasga_(a+.03,(130.8,196,261.6,329.6,392),.72);folia(a+.52,C['salva']-.04,((E_,C_),(G_,E_),(E_,C_),(D_,B),(E_,C_)),.52,.20)
    a=C['salva'];pad(a,C['segue']+.02,RE,1.30);arp(a+.05,SALVA_-.03,(587.3,740,880,740),.21,.40,.9);sobe(SALVA_+.03,(587.3,740,880,1174.7),.48,1.0,.06)
    a=C['segue'];pad(a,P.APERTA,RE,1.1);a=P.APERTA;pad(a,C['arvore']+.02,SO,1.55);sobe(a+.02,(392,493.9,587.3,784,987.8),.40,1.1,.07);rasga_(a+.03,(196,246.9,293.7,392,493.9),.66);folia(a+.48,C['arvore']-.03,((D_,B),(E_,C_),(D_,B),(B,S)),.50)
    a=C['arvore'];pad(a,C['guardou']+.02,DO,1.10);arp(a+.03,C['guardou']-.03,(659.3,1046.5,784,1046.5),.245,.42,1.0);a=C['guardou'];pad(a,P.D-.04,SO,1.0);arp(a+.03,P.D-.12,(784,1174.7,987.8,1174.7),.245,.42,1.0)
    return y
ABRE_=P.ABRE;SALVA_=W(8,3)+.06
CORTE_=dict(zip(P.NOMES,P.CORT[1:]))
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((E(0)+.03,'TUM',.70),(C['oga']+.02,'TUM',.45),(C['falta']+.02,'TUM',.55),(ABRE_+.02,'TUM',1.0),(C['reis']+.02,'TUM',.72),(C['defuma']+.02,'TUM',.95),(E(5)+.04,'TUM',.8),(C['fala']+.02,'TUM',.7),(E(6)+.04,'TUM',1.0),(C['mal']+.02,'TUM',.45),(C['feliz']+.02,'TUM',.6),(SALVA_+.01,'TUM',.5),(P.APERTA+.01,'TUM',.55),(C['arvore']+.02,'TUM',.55),(E(9)+.05,'TUM',1.0)):golpe(y,t,g,v)
    ritmo(y,C['defuma']+.14,C['dia']-.05,.34);ritmo(y,C['dia']+.02,C['fala']-.05,.50);ritmo(y,C['feliz']+.16,C['salva']-.04,.28);ritmo(y,P.APERTA+.16,C['arvore']-.05,.28)
    for a,z in((C['reis']+.02,C['cheiro']-.06),): # a caixa da folia: tum, tá-tá
        for j in range(200):
            t=a+.190*j
            if t>=z:break
            if j%4 in(0,2,3):poe_(y,t,PR['caixa_'](k=0 if j%4==0 else 1),(.34,0,.17,.22)[j%4],.12)
    return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    x(E(0)+.02,'conta_',-15,k=7);x(E(0)+.10,'conta_',-20,k=10);x(C['passou']+.02,'w_tecido',-25,d=.25);x(C['oga']+.01,'w_tecido',-25,d=.25);x(E(2,0)+.02,'vento',-32,d=C['bate']-E(2,0))
    for k,a in enumerate(P.BATE):x(a,'bate_',(-5.,-4.2,-3.)[k],k=k)
    a=ABRE_;x(a-.07,'trinco',-12);x(a+.03,'rangido',-20,d=.5);x(a+.05,'w_brilho',-16,d=1.0,fi=.06,fo=.5);x(a+.03,'ceu',-18,d=1.5,F=(293.7,370,440,587.3,740))
    c=C['reis'];x(c,'w_brilho',-26,d=.6,fi=.02,fo=.4);c=C['ouro'];[x(c+.06+.13*j,'moeda_',-17-2*j,k=j) for j in range(3)];c=C['incenso'];x(c+.02,'sopro_',-25,d=.7);c=C['mirra'];x(c+.02,'sopro_',-25,d=.65)
    c=C['cheiro'];x(c+.02,'sopro_',-22,d=.9);c=C['defuma'];x(c+.02,'corrente_',-19,d=.55,k=1,n=13);x(c+.80,'corrente_',-22,d=.45,k=2,n=8);x(c+.05,'chama_',-26,d=1.3)
    c=C['dia'];x(c+.03,'folha_',-13);x(c+.20,'tlim',-16,k=1);c=C['guarda'];[x(c+a_,'conta_',v_,k=k_) for a_,v_,k_ in((.34,-13,5),(.55,-14,9),(.77,-13,2))];x(c+.86,'clique_',-16)
    c=C['casa'];x(c-.05,'corrente_',-16,d=.6,k=3,n=14);x(c+.60,'corrente_',-18,d=.5,k=4,n=10);x(c+.02,'vento',-27,d=C['fala']-c)
    c=C['verso'];x(c+.02,'folha_',-18,k=1);x(c+.10,'corrente_',-24,d=.9,k=5,n=9);[x(a_,'lapis_',-22,d=b_-a_,k=j) for j,(a_,b_) in enumerate(ESC_)]
    c=C['mal'];x(c+.02,'vento',-25,d=1.0);x(c+.02,'sopro_',-22,d=.8);c=C['feliz'];x(c+.02,'ceu',-21,d=1.6,F=(261.6,329.6,392,523.3,784));x(c+.04,'w_brilho',-22,d=1.2,fi=.04,fo=.6);x(c+.24,'asas_',-21,n=8,passo_=.125)
    c=C['salva'];m(c+.01,'zunido',-20,d=.14);x(SALVA_,'clique_',-13);x(SALVA_+.07,'certo',-22);a=P.APERTA;x(a,'clique_',-13);x(a+.10,'certo',-22);x(E(8)+.02,'w_brilho',-20,d=.4,fi=.02,fo=.25)
    m(C['arvore']+.03,'carimbo',-18);x(E(9)+.06,'conta_',-17,k=7);return M,X
ESC_=[(W(7,0)-.06,E(7,4)-.10),(W(7,5)-.04,E(7,7)-.06),(W(7,8)-.02,E(7,11)-.10)]
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((E(2)+.05,P.BATE[0]-.01),(E(6)+.03,W(7)-.12)) if P.D>0 else ():r=n_(.10);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes das batidas e antes do verso\n"+_f[_z:]
_f=_f.replace("C['areia']","C['guardou']").replace("_g=W(3,3)-.06;","_g=C['casa']+.06;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-4.5+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.0+rv-act(mu))")
_f=_f.replace('du=1-.36*media','du=1-.50*media').replace('(1-.34*media(ev,.10)','(1-.50*media(ev,.10)') # a música e os efeitos abaixam mais quando alguém fala
# som final suave (31/12): voz com compressão lenta e teto que não amassa cada vibração (o ouvinte sentiu a voz do Ogã "estourada")
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import mestre as MS
_f=_f.replace("y=voz();","y,_ap=MS.suave(voz(),SR);print('compressão lenta da voz, até',round(_ap,1),'dB');",1);_a=_f.index("    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav'");_z=_f.index("    passo('final');");_f=_f[:_a]+"    _zz,_qq=MS.mestre(x,SR,grava,o+'/som/tudo-final.wav',y);I,pk=MS.lufs(o+'/som/tudo-final.wav')\n"+_f[_z:]
exec(_f)
