# som de "As feridas viraram pipoca": a festa ao longe, o coração, o silêncio de quem ficou sozinho, o sopro de Iansã e a pipoca estourando
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_h as P');exec(_b)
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
BT=.472 # um tempo do atabaque: o mesmo da dança
al=lambda a:math.ceil(a/BT-1e-6)*BT
VIRA_=W(8,11)-.06;SARA=W(11,10)-.05;ULT=W(13,6)-.05
CALA=((W(6,5)-.16,C['iansa']+.04),(E(7,3)+.10,W(7,5)-.05),(VIRA_-.10,VIRA_-.02),(SARA-.12,SARA-.02))
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    arp=lambda a,z,F,p,g,d=.8:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(200) if a+p*j<z-.03];sobe=lambda a,F,g,d=1.2,p=.06:[K(a+p*j,f,g-.02*j,d,.35*(-1)**j) for j,f in enumerate(F)]
    DM,FA,SB,SO_,RE,LA,DO=[73.4,146.8,220,261.6,349.2],[87.3,174.6,220,261.6,349.2,440],[58.3,116.5,174.6,233.1,293.7,349.2],[98,196,233.1,293.7,392],[73.4,146.8,220,293.7,370,440],[55,110,164.8,220,277.2,329.6],[65.4,130.8,196,261.6,329.6,392]
    cai=lambda a,g,p=.46:[K(a+p*j,f,g,1.5,.2*(-1)**j) for j,f in enumerate((587.3,523.3,440))] # a frase da solidão; no fim ela volta subindo
    pad(0,C['comquem']+.04,DM,1.25);cai(.14,.56,.44);a=C['comquem'];pad(a,C['nome']+.04,SO_,1.05);K(a+.10,784,.40);a=C['nome'];pad(a,C['festa']+.06,DM+[440],1.45);sobe(E(2,0)+.03,(293.7,440,587.3,880),.52,1.7,.08)
    a=C['festa'];pad(a,C['porta']+.10,RE,1.55);arp(al(a),C['porta']-.04,(587.3,880,740,1174.7,880,740),BT/2,.46,.6);a=C['porta'];pad(a,C['porque']+.04,DM,1.20);cai(a+.36,.50,.42);a=C['porque'];pad(a,C['vergonha']+.05,SO_,1.10);K(a+.08,587.3,.40);K(a+.62,466.2,.38)
    a=C['vergonha'];pad(a,C['ogum']+.06,[55,73.4,110,146.8,174.6],1.25);[K(W(4,1)-.02+.58*j,f,.42,1.6) for j,f in enumerate((349.2,329.6,293.7,261.6,293.7)) if W(4,1)+.58*j<C['ogum']-.2]
    a=C['ogum'];z=W(5,7)-.10;pad(a,z+.05,SB,1.40);sobe(E(5,1)+.04,(466.2,587.3,698.5),.50,1.3,.09);arp(W(5,2)-.02,z-.05,(466.2,587.3,698.5,932.3),.20,.42,.8);a=z;z=W(5,11)-.05;pad(a,z+.05,DO,1.45);arp(a+.04,z-.10,(523.3,659.3,784,1046.5),.20,.42,.8);a=z;pad(a,C['entrou']+.06,FA+[523.3],1.95);sobe(a+.03,(349.2,440,523.3,698.5,880,1046.5),.64,1.5)
    a=C['entrou'];pad(a,C['longe']+.05,FA,1.65);arp(a+.06,C['longe']-.05,(698.5,880,1046.5,880),.24,.44,.9);a=C['longe'];pad(a,W(6,5)+.3,DM,1.25);K(a+.14,587.3,.48,1.4);K(a+.60,523.3,.46,1.4)
    a=C['iansa'];pad(a,E(7,3)+.24,SO_,1.25);arp(a+.12,E(7,3)+.02,(392,466.2,587.3,784),.24,.40,.9);a=W(7,5)-.05;pad(a,C['palha']+.05,LA,1.55);a=C['palha'];pad(a,VIRA_+.02,LA+[440],1.85);p,q,F,j=a+.06,.25,(277.2,329.6,440,554.4,659.3,880,1108.7),0
    while p<VIRA_-.10:K(p,F[j%7]*(1 if j<14 else 1),.42+.10*min(1,j/12),.6,.3*(-1)**j);p+=q;q=max(.115,q*.955);j+=1
    a=VIRA_;pad(a,C['debaixo']+.05,RE+[587.3],2.15);sobe(a+.02,(293.7,440,587.3,740,880,1174.7,1480),.68,1.7,.055);arp(al(a+.45),C['debaixo']-.05,(1174.7,880,1480,1174.7,740,880),BT/2,.46,.8);a=C['debaixo'];pad(a,C['luz']+.05,SO_,1.15);K(a+.10,784,.44);K(a+.60,932.3,.42)
    a=C['luz'];z=W(10,2)-.14;pad(a,z+.05,RE+[587.3],2.05);sobe(a+.03,(293.7,440,587.3,740,880,1174.7),.66,1.8,.07);a=z;z=W(10,6)-.06;pad(a,z+.05,SB+[466.2],1.80);arp(al(a),z-.03,(932.3,698.5,1174.7,932.3),BT/2,.44,.8);a=z;pad(a,C['dele']+.05,DO+[523.3],1.85);arp(al(a),C['dele']-.04,(1046.5,784,1318.5,1046.5),BT/2,.44,.8)
    a=C['dele'];pad(a,C['sarou']+.05,RE,1.60);[K(a+.06+.44*j,f,.52,1.5,.2*(-1)**j) for j,f in enumerate((440,587.3,740,880))];a=C['sarou'];pad(a,SARA+.02,DM,1.15);a=SARA;pad(a,C['segue']+.05,RE+[587.3],2.05);sobe(a+.02,(293.7,440,587.3,740,880,1174.7),.66,1.6,.06)
    a=C['segue'];pad(a,P.APERTA+.04,SB,1.55);arp(al(a),P.APERTA-.05,(466.2,698.5,587.3,932.3),BT/2,.46,.8);a=P.APERTA;pad(a,C['voce']+.05,RE,1.65);sobe(a+.02,(587.3,740,880,1174.7),.60,1.0,.07);arp(al(a+.35),C['voce']-.05,(587.3,880,740,1174.7,880,740),BT/2,.44,.7)
    a=C['voce'];pad(a,C['fim']+.05,SO_,1.15);K(a+.10,587.3,.44,1.3);K(a+.62,466.2,.42,1.3);a=C['fim'];pad(a,ULT+.04,DM,1.30);cai(a+.10,.46,.44);a=ULT;pad(a,P.D-.10,RE,1.55);[K(a+.05+.40*j,f,.54,1.6,.2*(-1)**j) for j,f in enumerate((440,587.3,740))];G_=(587.3,740,880,1174.7,880,740);[K(a+1.35+.236*j,G_[j%6],.40,.9,.3*(-1)**j) for j in range(40) if a+1.35+.236*j<P.D-.40]
    return y
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32');R=lambda a,z,v,**k:ritmo(y,al(a),z,v,**k)
    for t,g,v in((E(0)+.05,'TUM',.9),(E(2,0)+.05,'TUM',1.15),(C['porta']+.04,'TUM',.8),(E(4,0)+.06,'TUM',.9),(E(5,1)+.05,'TUM',1.15),(E(5,8)+.03,'TUM',.7),(E(5,11)+.03,'TUM',1.35),(W(6,5)-.16,'TUM',.9),(E(7,5)+.03,'TUM',1.35),(E(8,2)+.03,'TUM',1.2),(E(8,11)+.03,'TUM',1.5),(E(10,1)+.03,'TUM',1.2),(E(11,5)+.03,'TUM',.8),(E(11,10)+.03,'TUM',1.4),(P.APERTA,'TUM',.7),(E(13,1)+.05,'TUM',.8)):golpe(y,t,g,v)
    R(0,C['comquem']-.04,.34);R(C['festa']-.12,W(2,1)-.02,.88);R(W(2,1)-.02,C['porta']+.06,.56);R(C['porta']+.10,C['porque']-.10,.20);R(C['entrou']-.05,C['longe']-.02,.58);R(C['longe'],W(6,5)-.24,.34);R(W(8,3)-.10,VIRA_-.14,.52,cresce=.6);R(E(8,11)+.06,C['debaixo']-.05,.95);R(W(10,2)-.10,C['dele']-.05,.58);R(C['dele']+.05,C['sarou']-.06,.28);R(C['segue'],C['voce']-.06,.46);R(ULT+.25,P.D-.10,.28);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    m(0,'carimbo',-15);x(0,'grilos',-27,d=max(.6,C['comquem']));x(E(0)+.05,'coracao',-15);m(C['comquem']+.01,'zunido',-20,d=.18)
    e=E(2,0)+.05;x(e,'ceu',-18,d=.9);x(e,'w_brilho',-16,d=.8,fi=.03,fo=.4);x(e+.10,'w_tecido',-20,d=.6,fi=.05,fo=.3)
    c=C['festa'];m(c+.01,'zunido',-17,d=.30);x(c+.05,'w_brilho',-20,d=.9,fi=.03,fo=.5);x(c+.1,'chama_',-27,d=max(.8,C['porta']-c))
    c=C['porta'];x(c,'w_surge',-15,d=.55,fi=.02,fo=.35);x(c+.45,'grilos',-22,d=max(.5,C['porque']-c-.45));x(c+.30,'vento',-25,d=max(.8,C['porque']-c-.3));m(C['porque']+.01,'zunido',-20,d=.18)
    c=C['vergonha'];x(E(4,0)+.05,'coracao',-13);a,b=W(4,2)-.10,E(4,7)-.05;[x(lerp_(a,b,j/13),'risca_',-27-(j%3)) for j in range(14)];x(E(4)+.05,'coracao',-13);x(c,'vento',-28,d=max(1.,C['ogum']-c))
    e=E(5,1)+.05;x(e,'w_brilho',-17,d=.7,fi=.03,fo=.4);x(W(5,2)-.12,'folhas_',-19,d=max(.6,W(5,7)-W(5,2)));x(W(5,2)-.10,'w_tecido',-19,d=1.2,fi=.10,fo=.4);x(E(5,8)+.03,'w_tecido',-17,d=.45,fi=.01,fo=.3);x(E(5,8)+.03,'terra',-19);e=E(5,11)+.03;x(e,'w_surge',-13,d=.9,fi=.02,fo=.5);x(e,'ceu',-15,d=1.0);x(e,'w_brilho',-16,d=.8,fi=.03,fo=.4)
    c=C['entrou'];[x(c+.18+.36*j,'pe_',-20,k=j%2) for j in range(8) if c+.18+.36*j<C['longe']];a=W(6,5)-.16;x(a,'vento',-22,d=max(.8,C['iansa']-a+.3));x(E(6)+.10,'grilos',-26,d=max(.4,C['iansa']-E(6)))
    c=C['iansa'];x(c,'vento',-21,d=max(1.,W(7,4)-c));x(E(7,3)+.12,'folhas_',-19,d=max(.5,W(7,4)-E(7,3)-.1));x(E(7,3)+.16,'trovao_',-20,d=1.0,k=2);a=E(7,5)+.02;x(a,'vento',-9,d=1.3);x(a,'w_surge',-11,d=1.0,fi=.02,fo=.5);x(a+.03,'trovao_',-13,d=1.2,k=3);x(a,'folhas_',-16,d=1.0)
    e=E(8,2)+.02;x(e,'w_surge',-12,d=.9,fi=.02,fo=.5);x(e,'w_tecido',-13,d=.8,fi=.01,fo=.4);x(e,'ceu',-17,d=1.0);t0,t1=W(8,5)-.06,E(8,8)+.16;[x(lerp_(t0,t1,j/13),'pop',-23+(j%3),k=j%3) for j in range(14)];x(W(8,9)-.10,'w_surge',-22,d=.9,fi=.5,fo=.1)
    x(VIRA_,'pipocas',-21,d=.5,n=10);e=E(8,11)+.02;z=C['debaixo']-e;x(e,'pipocas',-8,d=min(1.0,max(.35,z-.05)),n=30);x(e,'ceu',-14,d=1.2);x(e,'w_brilho',-14,d=1.0,fi=.03,fo=.5);x(E(9)+.02,'pipocas',-22,d=.4,n=5);m(C['debaixo']+.01,'zunido',-20,d=.18)
    c=C['luz'];x(c,'w_surge',-19,d=.20,fi=.02,fo=.1);e=E(10,1)+.03;x(e,'ceu',-12,d=1.5);x(e,'w_brilho',-14,d=1.1,fi=.03,fo=.5);x(E(10)+.03,'pipocas',-17,d=.45,n=8);m(C['dele']+.01,'zunido',-19,d=.18);x(E(11,5)+.03,'tlim',-17,k=2)
    c=C['sarou'];x(c+.04,'coracao',-15);e=E(11,10)+.02;x(e,'pipocas',-12,d=.45,n=12);x(e,'ceu',-15,d=.9);x(e,'w_brilho',-15,d=.8,fi=.03,fo=.4);m(C['segue']+.01,'zunido',-16,d=.30);x(P.APERTA,'clique_',-10);x(P.APERTA+.05,'tlim',-16,k=3);m(C['voce']+.01,'zunido',-20,d=.18)
    c=C['fim'];x(c,'grilos',-26,d=max(1.,P.D-c));e=E(13)+.03;x(ULT,'pipocas',-22,d=.3,n=4);x(e,'pipocas',-14,d=.45,n=10);x(e,'w_brilho',-15,d=1.0,fi=.03,fo=.5);[x(e+.30+.37*j,'tlim',-24,k=j%4) for j in range(7) if e+.30+.37*j<P.D-.45];m(P.D-.36,'zunido',-15,d=.30);return M,X
lerp_=lambda a,b,u:a+(b-a)*u
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in CALA:r=n_(.16);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # os silêncios: ninguém chegou perto; e antes do sopro\n"+_f[_z:]
_f=_f.replace("C['areia']","C['fim']").replace("_g=W(3,3)-.06;","_g=al(C['festa']-.12);").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-4.5+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-12.6+rv-act(mu))")
# som final suave: voz com compressão lenta e teto que não amassa cada vibração
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import mestre as MS
_f=_f.replace("y=voz();","y,_ap=MS.suave(voz(),SR);print('compressão lenta da voz, até',round(_ap,1),'dB');",1);_a=_f.index("    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav'");_z=_f.index("    passo('final');");_f=_f[:_a]+"    _zz,_qq=MS.mestre(x,SR,grava,o+'/som/tudo-final.wav',y);I,pk=MS.lufs(o+'/som/tudo-final.wav')\n"+_f[_z:]
exec(_f)
