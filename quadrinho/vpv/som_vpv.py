# som de "Você é um Preto-Velho": o vento que leva a família, o coração no escuro, o atabaque da gira, o gemido da chegada, a corrente que se parte
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_vpv as P');exec(_b)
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
HUU=[_wav(SC+f'coluna/risos/huu{k}.wav') for k in(1,2)]
@som
def huu_(k=0,d=1.8): # gemido de boca fechada, o mesmo já aprovado na incorporação
    x=HUU[k][:n_(d)].copy();h=n_(.18);x[-h:]*=np.linspace(1,0,h);return sala(x,.30)
@som
def elo_(k=0): # um elo de ferro batendo no outro
    r=np.random.default_rng(40+k);t=tt(.42);f0=1500*(1+.35*r.random());x=sum(np.sin(2*math.pi*f0*m_*t+r.random()*6)*g*np.exp(-t/d_) for m_,g,d_ in((1,.7,.09),(1.83,.8,.07),(2.71,.6,.05),(3.94,.45,.035),(5.2,.3,.025)));return sala(soma((0,x*.5),(0,env(filtro(ruido(.03),1800,8000),.0004,.006)*.9)),.22)
@som
def ferros_(d=2.,cresce=1.): # a corrente esticada, tremendo cada vez mais
    r=np.random.default_rng(9);L=[];a=.02
    while a<d-.10:u=a/d;L.append((a,PR['elo_'](int(r.integers(0,9)))*(.20+.80*u*cresce)*(.5+.5*r.random())));a+=(.17-.09*u)*(.6+.8*r.random())
    y=soma(*L);return y[:n_(d+.25)]
@som
def parte_(): # e ela se parte: o estalo do ferro, o baque e os elos caindo
    L=[(0,env(filtro(ruido(.10),700,7000),.0005,.018)*1.5),(0,env(glis([210,70],.35),.001,.09)*1.4),(0,PR['elo_'](3)*1.3),(.018,PR['elo_'](6)*1.1)]
    for k,a in enumerate((.16,.27,.35,.46,.60,.71,.86,1.02)):L.append((a,PR['elo_'](k)*(.62-.055*k)))
    return sala(soma(*L),.35)
if os.environ.get('VER'):
    import inspect
    for k,v in sorted(PR.items()):
        try:print(k,str(inspect.signature(v)))
        except Exception:print(k,'?')
    sys.exit()
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    arp=lambda a,z,F,p,g,d=.8:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(200) if a+p*j<z-.03]
    pad(0,C['olhos']+.10,[73.4,146.8,220,261.6,349.2],1.25);arp(.06,C['olhos']-.05,(587.3,698.5,880,698.5),.30,.44,.9)
    a=C['benca'];pad(a-.20,C['segue']+.04,[87.3,174.6,220,261.6,349.2,440],1.45);arp(a+.02,C['segue']-.05,(523.3,698.5,880,1046.5,880,698.5),.24,.42,.9)
    a=C['segue'];pad(a,C['tudo']+.02,[73.4,146.8,220,293.7,370,440],1.45);arp(a+.06,P.APERTA,(587.3,740,880,740),.24,.50,.8);[K(P.APERTA+.02+.07*j,f,.60,1.0,.35*(-1)**j) for j,f in enumerate((587.3,740,880,1174.7))];arp(P.APERTA+.55,C['tudo']-.10,(587.3,740,880,740),.24,.42,.8)
    a=C['tudo'];pad(a,C['terra']+.02,[73.4,110,146.8,174.6,220],1.20);[K(a+.10+.42*j,f,.44,1.4,.3*(-1)**j) for j,f in enumerate((880,698.5,587.3,440,523.3,440)) if a+.10+.42*j<C['terra']-.1]
    a=C['terra'];pad(a,C['familia']+.02,[58.3,116.5,174.6,233.1],1.20);K(a+.06,466.2,.46,1.6);pad(C['familia'],C['nome']+.02,[49,98,146.8,196,233.1],1.20);K(C['familia']+.06,392,.46,1.6);pad(C['nome'],C['fe'],[55,110,138.6,164.8,220],1.10);K(C['nome']+.06,329.6,.46,1.6);K(W(4,12),277.2,.40,1.8)
    a=W(5,3)-.10;pad(a,C['voltou']-.02,[87.3,174.6,261.6,349.2],.95);[K(E(5)+.04+.30*j,f,.40,1.8,.25*(-1)**j) for j,f in enumerate((523.3,698.5,880)) if E(5)+.04+.30*j<C['voltou']-.2]
    a=C['voltou'];pad(a,C['cobrar']+.02,[87.3,174.6,261.6,349.2,440,523.3],1.85);[K(a+.03+.07*j,f,.62-.02*j,1.2,.35*(-1)**j) for j,f in enumerate((349.2,440,523.3,698.5,880,1046.5))];pad(C['cobrar'],C['cuidar']+.02,[73.4,146.8,220,261.6],1.20);K(C['cobrar']+.05,587.3,.42,1.2)
    a=C['cuidar'];pad(a,C['gira']+.02,[58.3,116.5,174.6,233.1,293.7,349.2,466.2],1.70);arp(a+.05,C['gira']-.04,(698.5,932.3,1174.7,1396.9),.165,.44,1.1)
    a=C['gira'];pad(a,C['chega']+.05,[73.4,146.8,220,293.7],1.05);a=C['chega'];pad(a,P.DESCE+.10,[73.4,110,146.8,174.6,220],1.25);pad(P.DESCE,P.PUF,[65.4,130.8,146.8,196,220,293.7],1.70)
    a=P.PUF;pad(a,C['moca']+.04,[87.3,174.6,261.6,349.2,440],1.55);[K(a+.03+.06*j,f,.60-.02*j,1.2,.35*(-1)**j) for j,f in enumerate((349.2,440,523.3,698.5,880))];arp(a+.62,C['moca']-.05,(523.3,698.5,880,698.5),.30,.44,1.0)
    a=C['moca'];pad(a,C['aguento']+.02,[73.4,146.8,220,261.6,349.2],1.15);[K(a+.10+.40*j,f,.40,1.3,.3*(-1)**j) for j,f in enumerate((587.3,523.3,440,523.3,440,349.2)) if a+.10+.40*j<C['aguento']-.1];a=C['aguento'];pad(a,C['milagre']+.02,[58.3,116.5,146.8,174.6,233.1],1.15);[K(a+.20+.50*j,f,.36,1.6,.3*(-1)**j) for j,f in enumerate((466.2,440,349.2,293.7,349.2)) if a+.20+.50*j<C['milagre']-.1]
    a=C['milagre'];pad(a,C['mao']+.02,[73.4,146.8,174.6,220,261.6],1.20);[K(a+.12+.44*j,f,.38,1.4,.3*(-1)**j) for j,f in enumerate((440,523.3,587.3,523.3)) if a+.12+.44*j<C['mao']-.1];a=C['mao'];pad(a,E(11)+.10,[58.3,116.5,174.6,233.1,293.7],1.40);[K(a+.10+.36*j,f,.44,1.5,.3*(-1)**j) for j,f in enumerate((466.2,587.3,698.5,587.3)) if a+.10+.36*j<E(11)-.2]
    pad(C['corrente'],P.QUEBRA-.02,[73.4,110,146.8,155.6],.95)
    a=P.QUEBRA;pad(a,C['terreiro']+.04,[58.3,116.5,174.6,233.1,293.7,349.2,466.2],1.95);[K(a+.02+.06*j,f,.66-.02*j,1.4,.35*(-1)**j) for j,f in enumerate((349.2,466.2,587.3,698.5,932.3,1174.7))];arp(a+.60,C['terreiro']-.04,(698.5,932.3,1174.7,1396.9),.20,.44,1.1)
    a=C['terreiro'];pad(a,C['adorei']+.02,[65.4,130.8,196,261.6,329.6,392],1.60);arp(a+.04,C['adorei']-.04,(523.3,659.3,784,1046.5),.18,.46,.9)
    a=C['adorei'];pad(a,C['fim']+.04,[87.3,174.6,261.6,349.2,440,523.3],1.95);[K(a+.04+.06*j,f,.66-.02*j,1.3,.35*(-1)**j) for j,f in enumerate((349.2,440,523.3,698.5,880,1046.5))];arp(a+.55,C['fim']-.04,(698.5,880,1046.5,880),.24,.46,.9)
    a=C['fim'];pad(a,P.D-.10,[73.4,146.8,220,261.6,349.2,440],1.30);G_=(587.3,698.5,880,1046.5,880,698.5,1174.7,1046.5);[K(a+.04+.30*j,G_[j%8],.54 if j%4==0 else .42,.9,.3*(-1)**j) for j in range(60) if a+.04+.30*j<P.D-.40]
    return y
BATE=[C['atabaque']+.06+.24*k for k in range(12)] # as mesmas batidas que a mão do Ogã dá no desenho
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.02,'TUM',.7),(C['olhos']+.17,'TUM',.8),(C['segue']+.04,'TUM',.6),(C['tudo']+.06,'TUM',.7),(C['terra']+.02,'TUM',.9),(C['familia']+.02,'TUM',.9),(C['nome']+.02,'TUM',.9),(C['voltou']+.02,'TUM',1.1),(C['cuidar']+.02,'TUM',.7),(P.DESCE,'TUM',.9),(P.PUF,'TUM',1.2),(P.PUF+.03,'PA',.6),(P.QUEBRA,'TUM',1.2),(C['fim']+.02,'TUM',.7)):golpe(y,t,g,v)
    ritmo(y,C['benca']+.10,C['vo']+.02,.24);ritmo(y,C['segue']+.10,C['tudo']-.16,.30);ritmo(y,C['gira']+.04,C['atabaque']-.02,.62)
    for k,b in enumerate(BATE):
        if b<C['chega']+.30:golpe(y,b,'TUM' if k%4==0 else('PA' if k%2 else 'TUM'),1.05 if k%4==0 else .72);golpe(y,b+.12,'PA',.24)
    ritmo(y,C['chega']+.34,P.DESCE-.02,.36);ritmo(y,P.DESCE+.10,P.PUF-.14,.95,q=.098,cresce=.45);ritmo(y,C['terreiro']+.04,C['adorei']-.02,.50,cresce=.5);ritmo(y,C['adorei']+.04,C['fim']-.05,.80);ritmo(y,C['fim']+.05,P.D-.10,.34);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    c=C['olhos'];m(0,'carimbo',-13);x(.05,'w_brilho',-21,d=1.1,fi=.05,fo=.5);m(E(0)-.10,'zunido',-15,d=.5);x(c+.02,'coracao',-13);x(c+.24,'w_surge',-16,d=.7,fi=.05,fo=.35);x(c+.34,'w_brilho',-18,d=1.0,fi=.05,fo=.5)
    a=W(1,6)-.30;x(a,'pop',-17,k=2);x(E(1)+.02,'risca_',-14);x(C['vo']+.02,'w_tecido',-20,d=.6);x(E(2)+.02,'w_brilho',-17,d=.9,fi=.05,fo=.5)
    c=C['segue'];m(c+.05,'zunido',-19,d=.18);x(c+.14,'pop',-17,k=1);x(P.APERTA,'clique_',-10);x(P.APERTA+.05,'tlim',-15,k=3)
    a=W(4,2);x(C['tudo']+.05,'passaro',-22) if 'passaro' in PR else None;x(a-.1,'vento',-21,d=C['fe']-a+.2);x(C['terra']+.02,'terra',-16);x(E(4,7)+.05,'w_quebra',-20,d=.5);a=W(4,9)-.24;[x(a+d_,'sopro_',-17-k,d=.55) for k,d_ in enumerate((.02,.19,.38))]
    x(C['nome']+.02,'folha_',-17);a=W(4,10)+.10;[x(a+.095*j,'flape',-22-(j%2)) for j in range(7)] if 'flape' in PR else None
    a=E(5);x(a+.10,'coracao',-11);x(a+.02,'w_brilho',-16,d=1.3,fi=.10,fo=.7);x(a+.62,'coracao',-13)
    c=C['voltou'];m(c-.16,'zunido',-14,d=.22);x(c,'w_surge',-14,d=1.0,fi=.03,fo=.5);x(c+.02,'ceu',-17,d=1.4);x(c+.05,'tlim',-15,k=2);c=C['cuidar'];x(c+.04,'w_brilho',-15,d=1.4,fi=.05,fo=.7);x(c+.06,'tlim',-16,k=1)
    c=C['gira'];q=2*math.pi;[x(b,'palmas_',-19) for b in np.arange(c+.10,C['atabaque']+.0,.48)]
    c=C['chega'];x(c+.05,'w_brilho',-19,d=1.6,fi=.3,fo=.7);x(P.DESCE-.02,'w_surge',-15,d=1.0,fi=.05,fo=.5);x(P.DESCE+.08,'w_tecido',-15,d=.5);x(P.GEME,'huu_',-3.5,k=0,d=min(1.8,P.PUF-P.GEME-.06));m(P.PUF-.24,'zunido',-13,d=.24);x(P.PUF,'ploft',-11);x(P.PUF,'w_brilho',-14,d=1.4,fi=.03,fo=.7);x(P.PUF+.12,'baixo',-17) if 'baixo' in PR else None;x(P.PUF+.20,'toc',-15)
    c=C['cafe'];x(c+.04,'w_derrama',-19,d=.9,fi=.05,fo=.25);x(E(8)+.04,'toc',-17);x(E(8)+.05,'tlim',-20,k=1);c=C['moca'];x(c+.16,'pe_',-19,k=0);x(c+.62,'pe_',-20,k=1);x(W(9,4)+.02,'w_tecido',-17,d=.5);c=C['aguento'];x(c+1.45,'gota',-17);x(c+2.15,'gota',-18)
    c=C['mao'];x(c+.02,'w_tecido',-17,d=.5);x(c+.12,'w_brilho',-18,d=1.2,fi=.08,fo=.6);a=E(11);x(a+.18,'coracao',-12);x(a+.72,'coracao',-14)
    c=C['corrente'];x(c+.04,'ferros_',-24,d=max(.4,P.QUEBRA-c-.10));x(P.QUEBRA,'parte_',-6);x(P.QUEBRA+.04,'w_brilho',-14,d=1.4,fi=.03,fo=.7);x(P.QUEBRA+.08,'ceu',-18,d=1.4)
    c=C['leve'];x(c+.10,'w_tecido',-19,d=.5);x(E(13,3)+.03,'tlim',-17,k=2);a=W(14)-.04;m(a-.14,'zunido',-15,d=.18);m(W(14,2)-.06,'carimbo',-14);[x(b,'palmas_',-17) for b in np.arange(E(14)+.08,C['fim']-.05,.24)];x(E(14)+.04,'w_brilho',-15,d=1.2,fi=.04,fo=.6)
    c=C['fim'];m(c+.02,'zunido',-19,d=.18);m(W(15,1)-.10,'carimbo',-16);x(E(15)+.45,'pop',-15,k=2);m(P.D-.44,'zunido',-16,d=.32);return M,X
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((C['fe']+.02,W(5,3)-.12),(E(11)+.02,C['corrente']-.02),(P.QUEBRA-.16,P.QUEBRA-.01)):r=n_(.10);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio no escuro, antes do conselho e no instante em que a corrente parte\n"+_f[_z:]
_f=_f.replace("C['areia']","C['fim']").replace("_g=W(3,3)-.06;","_g=BATE[0]-.02;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((0.0+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.0+rv-act(mu))")
# som final suave (31/12): voz com compressão lenta e teto que não amassa cada vibração (o ouvinte sentiu a voz do Ogã "estourada")
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import mestre as MS
_f=_f.replace("y=voz();","y,_ap=MS.suave(voz(),SR);print('compressão lenta da voz, até',round(_ap,1),'dB');",1);_a=_f.index("    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav'");_z=_f.index("    passo('final');");_f=_f[:_a]+"    _zz,_qq=MS.mestre(x,SR,grava,o+'/som/tudo-final.wav',y);I,pk=MS.lufs(o+'/som/tudo-final.wav')\n"+_f[_z:]
exec(_f)
