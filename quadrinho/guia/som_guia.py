# som de "É a guia ou é o guia?": as contas da guia entrando uma a uma, as velas do altar, o atabaque do ponto cantado, a pemba no chão, o silêncio antes de Exu
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_guia as P');exec(_b)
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
if os.environ.get('VER'):
    import inspect
    for k,v in sorted(PR.items()):
        try:print(k,str(inspect.signature(v)))
        except Exception:print(k,'?')
    sys.exit()
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    arp=lambda a,z,F,p,g,d=.8:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(200) if a+p*j<z-.03]
    DM,FA,SB,SO_,LA=[73.4,146.8,220,261.6,349.2],[87.3,174.6,220,261.6,349.2,440],[58.3,116.5,174.6,233.1,293.7,349.2],[98,196,233.1,293.7,392],[55,110,138.6,164.8,220]
    pad(0,C['ouo']+.02,DM,1.25);arp(.10,C['ouo']-.04,(587.3,698.5,880,698.5),.24,.46,.8);a=C['ouo'];pad(a,C['dois']+.02,SO_,1.25);arp(a+.04,C['dois']-.05,(587.3,784,932.3,784),.24,.46,.8)
    a=C['dois'];pad(a,C['colar']+.02,FA,1.65);[K(a+.06+.06*j,f,.60-.02*j,1.1,.35*(-1)**j) for j,f in enumerate((349.2,440,523.3,698.5,880))];arp(a+.55,C['colar']-.04,(523.3,698.5,880,698.5),.24,.44,.8)
    a=C['colar'];pad(a,C['caminha']+.02,SB,1.45);[K(a+1.05+.07*j,f,.50,1.1,.3*(-1)**j) for j,f in enumerate((698.5,932.3,1174.7))]
    a=C['caminha'];pad(a,C['nome']+.02,FA,1.60);arp(a+.06,C['nome']-.04,(523.3,698.5,880,1046.5),.30,.46,1.0);a=C['nome'];pad(a,C['conga']+.02,SB,1.50);arp(a+.06,C['conga']-.06,(466.2,587.3,698.5,932.3),.30,.44,1.0)
    a=C['conga'];pad(a,C['altar']+.02,DM,1.20);arp(a+.06,C['altar']-.05,(587.3,698.5,880,698.5),.24,.44,.8)
    a=W(4,3)-.12;pad(a,C['segue']+.04,FA+[523.3],1.90);[K(a+.03+.06*j,f,.62-.02*j,1.4,.35*(-1)**j) for j,f in enumerate((349.2,440,523.3,698.5,880,1046.5))];arp(a+.60,C['segue']-.03,(698.5,880,1046.5,880),.24,.42,.9)
    a=C['segue'];pad(a,C['ponto']+.02,[73.4,146.8,220,293.7,370,440],1.50);arp(a+.10,P.APERTA,(587.3,740,880,740),.24,.50,.8);[K(P.APERTA+.02+.07*j,f,.60,1.0,.35*(-1)**j) for j,f in enumerate((587.3,740,880,1174.7))];arp(P.APERTA+.55,C['ponto']-.05,(587.3,740,880,740),.24,.42,.8)
    a=C['ponto'];pad(a,C['sao2']+.02,SO_,1.20);arp(a+.06,C['sao2']-.05,(587.3,784,932.3,784),.24,.44,.8);a=C['sao2'];pad(a,C['cantado']+.02,DM,1.0);a=C['cantado'];pad(a,C['riscado']+.02,FA,1.20);[K(W(7,5)-.10+.12*j,f,.44,1.0,.3*(-1)**j) for j,f in enumerate((698.5,880,1046.5,1396.9))]
    a=C['riscado'];pad(a,C['exu']+.02,SB,1.30);[K(a+.12+.30*j,f,.40,1.2,.3*(-1)**j) for j,f in enumerate((466.2,587.3,698.5,587.3,698.5,932.3)) if a+.12+.30*j<RT_-.1];[K(RT_+.02+.07*j,f,.56,1.3,.35*(-1)**j) for j,f in enumerate((466.2,698.5,932.3,1174.7))]
    a=C['exu'];pad(a,C['calou']+.10,[73.4,110,146.8,155.6],1.15);[K(a+.10+.36*j,f,.36,1.2,.3*(-1)**j) for j,f in enumerate((440,466.2,440))]
    a=C['exu2'];pad(a,C['orixa']+.02,[73.4,146.8,174.6,220],1.35);a=C['orixa'];pad(a,C['terra']+.04,FA+[523.3],1.90);[K(a+.03+.06*j,f,.60-.02*j,1.3,.35*(-1)**j) for j,f in enumerate((349.2,440,523.3,698.5,880))];arp(a+.60,C['terra']-.05,(698.5,880,1046.5,1396.9),.24,.42,1.0)
    a=C['terra'];pad(a,C['guardiao']-.02,SO_,1.25);[K(a+.12+.42*j,f,.42,1.5,.3*(-1)**j) for j,f in enumerate((784,698.5,587.3,466.2,587.3,698.5,784)) if a+.12+.42*j<C['guardiao']-.12]
    a=C['guardiao'];pad(a,C['fim']+.04,[73.4,146.8,220,293.7,349.2,440],1.90);[K(a+.03+.06*j,f,.60-.02*j,1.2,.35*(-1)**j) for j,f in enumerate((293.7,349.2,440,587.3,698.5,880))]
    a=C['fim'];pad(a,P.D-.10,DM+[440],1.30);G_=(587.3,698.5,880,1046.5,880,698.5,1174.7,1046.5);[K(a+.04+.24*j,G_[j%8],.54 if j%4==0 else .42,.8,.3*(-1)**j) for j in range(80) if a+.04+.24*j<P.D-.40]
    return y
BATE=[C['sao2']+.02+.24*k for k in range(24)];RT_=W(7,12)+.10 # as mesmas batidas da mão dele no desenho; e o instante em que o risco vira luz
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.02,'TUM',.7),(W(1)-.02,'TUM',.8),(W(1,2)-.04,'TUM',1.0),(C['caminha']+.02,'TUM',.6),(W(2,4)+.04,'TUM',.8),(W(4,3)-.12,'TUM',1.0),(C['segue']+.04,'TUM',.6),(RT_,'TUM',.8),(W(9)-.12,'TUM',1.1),(W(9,3)-.06,'TUM',1.2),(C['orixa']+.02,'TUM',.9),(C['terra']+.02,'TUM',.6),(C['guardiao']+.02,'TUM',1.2),(W(11,12)-.06,'TUM',1.1),(C['fim']+.02,'TUM',.7)):golpe(y,t,g,v)
    ritmo(y,C['dois']+.14,C['colar']-.05,.30);ritmo(y,C['segue']+.10,C['ponto']-.10,.30)
    for k,b in enumerate(BATE):
        if b<C['riscado']-.02:golpe(y,b,'TUM' if k%4==0 else('PA' if k%2 else 'TUM'),1.05 if k%4==0 else .72);golpe(y,b+.12,'PA',.24)
    ritmo(y,C['orixa']+.10,C['terra']-.08,.34);ritmo(y,C['guardiao']+.10,C['fim']-.04,.52);ritmo(y,C['fim']+.05,P.D-.10,.34);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    m(0,'carimbo',-13);x(E(0,2)+.02,'pop',-19,k=1);m(C['ouo']+.01,'zunido',-19,d=.18);x(E(0)+.03,'pop',-18,k=2);m(W(1)-.02,'carimbo',-15);m(W(1,2)-.04,'carimbo',-13)
    a=C['colar']+.04;[x(a+.95*j/18,'conta_',-19-(j%2)*1.5,k=j) for j in range(18)];x(a+.97,'conta_',-14,k=19);x(a+1.0,'tlim',-16,k=2);x(a+1.0,'w_brilho',-18,d=.9,fi=.03,fo=.5)
    c=C['caminha'];q=1/1.55;[x(c+.10+q*j,'passo_',-19) for j in range(4) if c+.10+q*j<C['nome']+.1] if 'passo_' in PR else None;x(E(1,7)+.10,'w_surge',-19,d=.8,fi=.10,fo=.4);x(W(1,9)-.05,'w_brilho',-18,d=1.4,fi=.10,fo=.7)
    m(W(2,2)-.10,'zunido',-17,d=.34);x(E(2)+.03,'tlim',-16,k=1);x(E(2)+.02,'w_brilho',-18,d=.8,fi=.03,fo=.5);m(C['conga']+.01,'zunido',-19,d=.18);x(E(3)+.03,'pop',-18,k=2)
    c=C['altar'];x(c+.0,'chama_',-20,d=1.0);[x(c+.05+.055*j,'tlim',-25,k=j%4) for j in range(11)];a=W(4,3)-.12;x(a,'w_surge',-15,d=1.0,fi=.05,fo=.5);x(E(4)+.02,'ceu',-19,d=.9)
    c=C['segue'];m(c+.05,'zunido',-15,d=.42);x(W(5,2)-.04,'pop',-19,k=1);x(P.APERTA,'clique_',-10);x(P.APERTA+.05,'tlim',-15,k=3);m(C['ponto']+.01,'zunido',-19,d=.18);x(E(6)+.03,'pop',-18,k=3)
    c=C['sao2'];m(c,'zunido',-15,d=.26);x(E(7,2)+.02,'pop',-18,k=1);x(W(7,5)-.10,'w_brilho',-18,d=1.2,fi=.10,fo=.6)
    c=C['riscado'];L=[.02,.45,.62,.70,.80,.92];d=RT_-c;[x(c+d*a_,'giz_',-19,d=max(.12,d*(b_-a_)-.03),k=j) for j,(a_,b_) in enumerate(zip((0,.40,.51,.56,.70,.85),(.40,.51,.56,.70,.85,1.)))];x(E(7)+.02,'w_brilho',-15,d=1.0,fi=.03,fo=.6);x(E(7)+.03,'tlim',-16,k=2)
    x(E(8)+.24,'coracao',-13);x(E(8)+.70,'coracao',-15);x(C['calou']+.02,'chama_',-24,d=max(.4,C['exu2']-C['calou']-.1));m(W(9)-.14,'carimbo',-13);x(E(9)+.02,'w_surge',-16,d=.6,fi=.03,fo=.35)
    c=C['orixa'];x(c+.02,'w_brilho',-18,d=1.2,fi=.05,fo=.6);x(E(10,2)+.02,'tlim',-17,k=1);x(E(10)+.02,'ceu',-18,d=.9);x(E(10)+.02,'w_brilho',-16,d=.9,fi=.03,fo=.5)
    c=C['terra'];x(c+.02,'folha_',-15);x(c+.20,'toc',-16);x(C['guardiao']-.48,'w_brilho',-16,d=.7,fi=.08,fo=.2);c=C['guardiao'];x(c,'w_tecido',-13,d=.7);x(c,'w_surge',-15,d=.9,fi=.03,fo=.5);x(E(11)+.02,'w_brilho',-17,d=.7,fi=.03,fo=.4)
    c=C['fim'];[x(c+.05+.11*j,'pop',-18,k=j) for j in range(4)];m(W(12)-.04,'carimbo',-17);[x(E(12)+.10+.42*j,'bip' if 'bip' in PR else 'pop',-23) for j in range(7) if E(12)+.10+.42*j<P.D-.5];x(E(12)+.50,'pop',-16,k=2);m(P.D-.40,'zunido',-15,d=.32);return M,X
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((C['altar']+.02,W(4,3)-.14),(E(8)+.10,C['exu2']-.01)):r=n_(.10);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio no escuro do altar e antes de falar de Exu\n"+_f[_z:]
_f=_f.replace("C['areia']","C['fim']").replace("_g=W(3,3)-.06;","_g=BATE[0]-.02;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-2.5+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.0+rv-act(mu))")
# som final suave (31/12): voz com compressão lenta e teto que não amassa cada vibração (o ouvinte sentiu a voz do Ogã "estourada")
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import mestre as MS
_f=_f.replace("y=voz();","y,_ap=MS.suave(voz(),SR);print('compressão lenta da voz, até',round(_ap,1),'dB');",1);_a=_f.index("    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav'");_z=_f.index("    passo('final');");_f=_f[:_a]+"    _zz,_qq=MS.mestre(x,SR,grava,o+'/som/tudo-final.wav',y);I,pk=MS.lufs(o+'/som/tudo-final.wav')\n"+_f[_z:]
exec(_f)
