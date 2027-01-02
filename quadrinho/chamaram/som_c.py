# som de "Chamaram meu nome!": noite de casa, o nome que chega pelo ar, silêncio antes de "Você respondeu?" e antes de "Ou a mediunidade acordando", e o nome que volta no fim
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_c as P');exec(_b)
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
    pad(0,C['nao']+.02,DM,1.15);arp(.72,C['nao']-.04,(587.3,880,698.5,880),.36,.36,1.1);a=C['nao'];pad(a,C['quem']+.02,SB,1.10);arp(a+.06,C['quem']-.05,(466.2,698.5,587.3,698.5),.36,.34,1.0)
    a=C['quem'];pad(a,C['respondeu']+.02,SO_,1.20);arp(a+.06,C['respondeu']-.05,(587.3,784,932.3,784),.30,.38,1.0);a=W(4)-.05;pad(a,C['podia']+.02,[55,110,146.8,155.6],.95);a=C['podia'];pad(a,C['nigeria']+.02,DM,1.15);arp(a+.04,C['nigeria']-.05,(587.3,698.5,880,698.5),.24,.42,.8)
    a=C['nigeria'];pad(a,C['primeiro']+.02,FA,1.30);arp(a+.03,C['primeiro']-.04,(349.2,523.3,440,698.5,523.3,880,698.5,523.3),.168,.62,.9);a=C['primeiro'];pad(a,C['depois']+.02,SB,1.25);arp(a+.03,C['depois']-.04,(466.2,587.3,698.5,932.3,698.5,587.3),.168,.58,.9);a=C['depois'];pad(a,C['calma']+.02,FA,1.30);arp(a+.03,C['calma']-.04,(523.3,698.5,880,1046.5,880,698.5),.168,.58,.9)
    a=C['calma'];pad(a,C['sono']+.02,SB,1.35);sobe(a+.03,(466.2,587.3,698.5),.50,1.4,.10);a=C['sono'];pad(a,C['desperta']-.28,DM,1.10);[K(a+.06+.30*j,f,.44-.06*j,1.3,.2*(-1)**j) for j,f in enumerate((880,698.5,587.3,440))]
    a=W(7,7)-.10;pad(a,C['prece']+.04,FA+[523.3],1.95);sobe(a+.02,(349.2,440,523.3,698.5,880,1046.5,1396.9),.64,1.6,.07);arp(a+.62,C['prece']-.05,(698.5,880,1046.5,880),.24,.44,1.0)
    a=C['prece'];pad(a,C['terreiro']+.02,SB,1.45);arp(a+.06,C['terreiro']-.04,(466.2,698.5,587.3,932.3),.30,.42,1.3);a=C['terreiro'];pad(a,C['chamado']+.02,FA,1.45);arp(a+.05,C['chamado']-.05,(523.3,698.5,880,698.5),.24,.44,.9)
    a=C['chamado'];pad(a,P.APERTA,SO_+[466.2],1.15);a=P.APERTA;pad(a,C['voce']+.02,RE,1.65);sobe(a+.02,(587.3,740,880,1174.7),.66,1.1,.07);arp(a+.42,C['voce']-.05,(587.3,740,880,740),.22,.46,.8)
    a=C['voce'];pad(a,C['fim']+.02,DM,1.20);arp(a+.05,C['fim']-.05,(587.3,698.5,880,698.5),.24,.42,.8);a=C['fim'];pad(a,P.D-.06,DM,1.15);arp(E(10)+.10,P.D-.42,(587.3,880,698.5,880),.36,.36,1.1)
    return y
CORTE_=dict(zip(P.NOMES,P.CORT[1:]))
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.0,'TUM',.32),(E(2)+.03,'TUM',.75),(C['quem']+.02,'TUM',.5),(E(4)+.04,'TUM',1.25),(C['nigeria']+.02,'TUM',.85),(E(6,8)+.03,'TUM',.8),(E(6)+.03,'TUM',.9),(E(7,1)+.03,'TUM',.6),(W(7,7)-.12,'TUM',1.0),(E(7)+.02,'TUM',.8),(C['prece']+.02,'TUM',.5),(P.APERTA+.01,'TUM',.8),(C['voce']+.02,'TUM',.8),(E(10)+.04,'TUM',1.15)):golpe(y,t,g,v)
    ritmo(y,C['nigeria']+.10,C['calma']-.06,.30);ritmo(y,C['terreiro']+.02,C['chamado']-.05,.52);ritmo(y,P.APERTA+.16,C['voce']-.05,.36);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    x(0,'grilos',-31,d=P.CORT[6]);[x(.28+.5*j,'relogio_',-27,k=j) for j in range(11) if .28+.5*j<C['respondeu']-.1];x(E(0)+.04,'tlim',-19,k=3);x(E(0)+.02,'w_brilho',-20,d=.34,fi=.02,fo=.2)
    x(C['nao']+.01,'rangido',-25);x(W(2)-.10,'pop',-20,k=1);x(W(2,1)-.11,'pop',-19,k=2);x(E(3,0)+.03,'nome_',-15,k=1)
    c=C['respondeu'];x(c+.02,'coracao',-17);m(C['podia']+.01,'zunido',-20,d=.16)
    c=C['nigeria'];x(c,'grilos',-26,d=C['calma']-c);m(c+.01,'zunido',-17,d=.24);x(c+.12,'tampa_',-17);x(C['calma']+.01,'w_tecido',-23,d=.3)
    c=C['sono'];x(c+.05,'w_surge',-25,d=1.0,fi=.3,fo=.4);a=W(7,7)-.12;x(a,'ceu',-15,d=1.6);x(a+.02,'w_brilho',-16,d=1.2,fi=.04,fo=.6);x(E(7)+.02,'tlim',-17,k=2)
    c=C['prece'];x(c,'chama_',-22,d=C['terreiro']-c);c=C['chamado'];m(c+.01,'zunido',-20,d=.14);x(c+.02,'toque_',-15);x(c+.95,'toque_',-24,k=1);x(c+1.72,'toque_',-22,k=1)
    a=P.APERTA;x(a,'clique_',-9);x(a+.10,'certo',-17);x(E(9)+.02,'w_brilho',-18,d=.5,fi=.02,fo=.3);m(C['voce']+.03,'carimbo',-17);x(C['fim'],'grilos',-31,d=P.D-C['fim']);x(E(10)+.08,'relogio_',-25);x(E(10)+.58,'relogio_',-26,k=1);x(VOLTA,'nome_',-4.0,k=0);return M,X
VOLTA=P.D-.86
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((C['respondeu']-.04,W(4)-.05),(C['desperta']-.26,W(7,7)-.11)) if P.D>0 else ():r=n_(.10);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes de 'Você respondeu?' e antes de 'Ou a mediunidade acordando'\n"+_f[_z:]
_f=_f.replace("C['areia']","C['fim']").replace("_g=W(3,3)-.06;","_g=C['terreiro']+.06;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-4.5+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.0+rv-act(mu))")
# som final suave (31/12): voz com compressão lenta e teto que não amassa cada vibração (o ouvinte sentiu a voz do Ogã "estourada")
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import mestre as MS
_f=_f.replace("y=voz();","y,_ap=MS.suave(voz(),SR);print('compressão lenta da voz, até',round(_ap,1),'dB');",1);_a=_f.index("    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav'");_z=_f.index("    passo('final');");_f=_f[:_a]+"    _zz,_qq=MS.mestre(x,SR,grava,o+'/som/tudo-final.wav',y);I,pk=MS.lufs(o+'/som/tudo-final.wav')\n"+_f[_z:]
exec(_f)
