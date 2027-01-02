# som de "Levei pipoca pro Orixá errado!": a tempestade de Xangô, a pipoca estourando no chão, o tique do tempo de responder e o silêncio antes de "o respeito a gente traz de casa"
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_pip as P');exec(_b)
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
if os.environ.get('VER'):
    import inspect
    for k,v in sorted(PR.items()):
        try:print(k,str(inspect.signature(v)))
        except Exception:print(k,'?')
    sys.exit()
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    arp=lambda a,z,F,p,g,d=.8:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(200) if a+p*j<z-.03];sobe=lambda a,F,g,d=1.2,p=.06:[K(a+p*j,f,g-.02*j,d,.35*(-1)**j) for j,f in enumerate(F)]
    DM,FA,SB,SO_,RE=[73.4,146.8,220,261.6,349.2],[87.3,174.6,220,261.6,349.2,440],[58.3,116.5,174.6,233.1,293.7,349.2],[98,196,233.1,293.7,392],[73.4,146.8,220,293.7,370,440]
    pad(0,C['quem']+.02,DM,1.25);arp(.10,C['quem']-.04,(587.3,698.5,880,698.5),.24,.46,.8);a=C['quem'];pad(a,C['xango']+.02,SO_,1.20);arp(a+.04,C['xango']-.05,(587.3,784,932.3,784),.24,.44,.8)
    a=C['xango'];pad(a,W(3,3)-.06,[55,73.4,110,146.8,155.6],1.10);a=W(3,3)-.10;pad(a,C['dequem']+.02,FA+[523.3],1.85);sobe(a+.03,(349.2,440,523.3,698.5,880,1046.5),.62);arp(a+.60,C['dequem']-.04,(698.5,880,1046.5,880),.24,.44,.9)
    a=C['dequem'];pad(a,C['calou']+.04,SO_,1.20);arp(a+.05,C['calou']-.05,(587.3,784,932.3,784),.24,.44,.8)
    a=W(5,1)-.06;pad(a,W(5,3)-.06,SB,1.25);sobe(a+.03,(466.2,587.3,698.5,932.3),.56);a=W(5,3)-.12;pad(a,C['domingo']+.04,FA+[523.3],1.60);sobe(a+.03,(349.2,440,523.3,698.5,880,1046.5),.62,1.4);arp(a+.60,C['domingo']-.04,(698.5,880,1046.5,1396.9),.24,.44,1.0)
    a=C['domingo'];pad(a,C['segue']+.02,SB,1.50);arp(a+.08,C['segue']-.05,(466.2,698.5,587.3,932.3),.30,.46,1.3);a=C['segue'];pad(a,C['rapido']+.02,RE,1.50);arp(a+.06,P.APERTA-.05,(587.3,740,880,740),.24,.48,.8);sobe(P.APERTA+.02,(587.3,740,880,1174.7),.60,1.0,.07)
    a=C['rapido'];pad(a,C['canjica']+.02,DM,1.35);arp(a+.04,C['canjica']-.04,(293.7,440,349.2,440),.12,.42,.4)
    for q_,r_,F,G in(('canjica','oxala',FA,(523.3,698.5,880,1046.5)),('acaraje','iansa',SO_,(587.3,784,932.3,1174.7)),('feijoada','ogum',SB,(698.5,932.3,1174.7,1396.9))):a=C[q_];pad(a,C[r_]+.02,[55,110,164.8,220,277.2],1.15);a=C[r_];z=CORTE_[r_];pad(a,z+.02,F,1.85);sobe(a+.02,G,.64,1.1,.05)
    a=C['errar'];pad(a,C['prato']+.02,DM,1.10);arp(a+.08,C['prato']-.06,(587.3,698.5,880,698.5),.30,.40,.9);a=C['prato'];pad(a,C['respeito']+.02,SB,1.35);arp(a+.06,E(14,4)+.02,(466.2,587.3,698.5,932.3),.24,.44,.9)
    a=C['respeito'];pad(a,C['fim']+.04,FA+[523.3],1.95);sobe(a+.05,(349.2,440,523.3,698.5,880,1046.5),.60,1.6,.08);arp(a+.80,C['fim']-.06,(698.5,880,1046.5,1396.9),.30,.42,1.2)
    a=C['fim'];pad(a,P.D-.10,DM+[440],1.30);G_=(587.3,698.5,880,1046.5,880,698.5,1174.7,1046.5);[K(a+.04+.24*j,G_[j%8],.54 if j%4==0 else .42,.8,.3*(-1)**j) for j in range(80) if a+.04+.24*j<P.D-.40]
    return y
CORTE_=dict(zip(P.NOMES,P.CORT[1:]))
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.02,'TUM',.8),(W(0,4)-.05,'TUM',.7),(C['quem']+.02,'TUM',.5),(C['xango']+.02,'TUM',.95),(E(2)+.03,'TUM',1.1),(W(3,3)-.08,'TUM',1.2),(C['dequem']+.02,'TUM',.6),(W(5,1)-.06,'TUM',.85),(E(5,1)+.02,'TUM',1.0),(W(5,3)-.12,'TUM',.55),(C['domingo']+.02,'TUM',.6),(P.APERTA,'TUM',.6),(C['errar']+.02,'TUM',.6),(C['prato']+.02,'TUM',.8),(C['respeito']+.02,'TUM',1.0),(C['fim']+.02,'TUM',.7)):golpe(y,t,g,v)
    ritmo(y,W(3,3)+.10,C['dequem']-.06,.34);ritmo(y,W(5,3)+.02,C['domingo']-.06,.38);ritmo(y,C['rapido']+.04,C['canjica']-.04,.62)
    for q_,r_,f_ in(('canjica','oxala',8),('acaraje','iansa',10),('feijoada','ogum',12)):a,z=C[r_],CORTE_[r_];golpe(y,C[q_]+.10,'TUM',.8);golpe(y,a-.07,'TUM',.8);golpe(y,E(f_,0)+.04,'TUM',1.3);ritmo(y,E(f_,0)+.16,z-.06,.60)
    ritmo(y,C['fim']+.05,P.D-.10,.34);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    m(0,'carimbo',-13);x(E(0)+.01,'pipocas',-17,d=.5,n=8);m(C['quem']+.01,'zunido',-19,d=.18)
    c=C['xango'];x(c+.01,'trovao_',-14,d=.9);x(E(2)+.03,'trovao_',-11,d=1.3,k=3);x(c+.36,'tampa_',-19);m(C['quiabo']+.10,'zunido',-17,d=.30)
    a=W(3,3)-.10;x(E(3,3)+.02,'tampa_',-13);x(a-.10,'w_surge',-19,d=1.0,fi=.05,fo=.5);x(E(3,3)+.04,'w_brilho',-17,d=.5,fi=.03,fo=.3);x(E(3)+.02,'tlim',-16,k=2);x(E(3)+.02,'w_brilho',-18,d=.6,fi=.03,fo=.4)
    m(C['dequem']+.01,'zunido',-19,d=.18);c=C['calou'];d=C['obaluae']-c;[x(c+.10+.235*j,'tique_',-17,k=j) for j in range(int((d-.12)/.235)+1)];x(c+.06,'coracao',-14)
    a=E(5,1)+.02;x(W(5,1)-.12,'w_surge',-20,d=.4,fi=.02,fo=.25);x(W(5,1)-.05,'pipocas',-21,d=.6,n=9);x(a,'pipocas',-11,d=min(.9,max(.35,W(5,2)-a-.10)),n=20);x(E(5)+.02,'ceu',-17,d=.9);x(E(5)+.02,'w_brilho',-16,d=.9,fi=.03,fo=.5)
    c=C['domingo'];x(c,'grilos',-25,d=max(.6,C['segue']-c));x(c+.02,'w_brilho',-18,d=.5,fi=.02,fo=.3);[x(c+.5+.37*j,'tlim',-25,k=j%4) for j in range(6) if c+.5+.37*j<C['segue']];m(C['segue']+.01,'zunido',-16,d=.36);x(P.APERTA,'clique_',-10);x(P.APERTA+.05,'tlim',-16,k=3)
    c=C['rapido'];m(c+.01,'zunido',-17,d=.20);a=W(7,1)-.06;[x(a+.14*j+.05,'tampa_',-18+j) for j in range(3)];x(E(7,2)+.05,'pop',-16,k=2)
    for n_q,(q_,r_,f) in enumerate((('canjica','oxala',7),('acaraje','iansa',9),('feijoada','ogum',11))):
        c=C[q_];m(c+.01,'zunido',-18,d=.16);x(c+.12,'tampa_',-16);a=E(f)+.03;z=C[r_];p=(.21,.19,.17)[n_q];[x(a+p*j,'tique_',-15+.4*j,k=j) for j in range(20) if a+p*j<z-.06];m(z-.03,'carimbo',-19);e=E(f+1)+.03;x(e,'certo',-15)
        if r_=='oxala':x(e,'w_brilho',-17,d=.7,fi=.03,fo=.4);x(z,'ceu',-20,d=1.0)
        if r_=='iansa':x(z,'vento',-17,d=max(.8,CORTE_[r_]-z));x(E(10)+.03,'trovao_',-15,d=.9,k=5)
        if r_=='ogum':x(e+.06,'bigorna_',-14)
    m(C['errar']+.01,'zunido',-19,d=.18);x(E(13)+.06,'coracao',-15);c=C['prato'];[x(c+.06+.09*j,'folha_',-17,k=j%3) for j in range(5)]
    c=C['respeito'];x(c,'w_surge',-15,d=.9,fi=.10,fo=.5);x(c+.05,'ceu',-19,d=.9);x(E(14)+.02,'w_brilho',-16,d=.8,fi=.03,fo=.5)
    c=C['fim'];x(c+.02,'pipocas',-17,d=.4,n=6);m(c+.10,'carimbo',-17);x(E(15,3)+.04,'pop',-17,k=1);x(E(15)+.03,'tlim',-15,k=2);x(E(15)+.03,'w_brilho',-17,d=1.0,fi=.03,fo=.5);x(E(15)+.30,'pop',-16,k=2);m(P.D-.40,'zunido',-15,d=.32);return M,X
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((C['calou']+.02,W(5,1)-.08),(E(14,4)+.06,C['respeito']-.01)):r=n_(.10);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes de Obaluaê e antes da frase do respeito\n"+_f[_z:]
_f=_f.replace("C['areia']","C['fim']").replace("_g=W(3,3)-.06;","_g=C['rapido']+.06;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-4.5+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.0+rv-act(mu))")
# som final suave (31/12): voz com compressão lenta e teto que não amassa cada vibração (o ouvinte sentiu a voz do Ogã "estourada")
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import mestre as MS
_f=_f.replace("y=voz();","y,_ap=MS.suave(voz(),SR);print('compressão lenta da voz, até',round(_ap,1),'dB');",1);_a=_f.index("    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav'");_z=_f.index("    passo('final');");_f=_f[:_a]+"    _zz,_qq=MS.mestre(x,SR,grava,o+'/som/tudo-final.wav',y);I,pk=MS.lufs(o+'/som/tudo-final.wav')\n"+_f[_z:]
exec(_f)
