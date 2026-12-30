# som de "Que cor eu uso na virada?": roupa que troca, moedas, cachoeira, criança rindo, silêncio, a rua que acende, a risada do Ogã
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_cor as P');exec(_b)
_bn=open(SC+'banho/som_banho.py',encoding='utf8').read();_wb=open(SC+'branco/som_branco.py',encoding='utf8').read();_cp=open(SC+'copo/som_copo.py',encoding='utf8').read()
def _traz(src,n):i=src.index('@som\ndef '+n+'(');j=src.find('@som',i+4);k=src.find('\ndef ',i+6);k=k if k>0 else len(src);j=j if j>0 else len(src);exec(src[i:min(j,k)],globals())
for _n in('clique_','tampa_','folhas_'):_traz(_bn,_n)
for _n in('folha_','fogo_','fogao_','pipoco_','palmas_'):_traz(_wb,_n)
_traz(_bn,'ceu')
_traz(_cp,'errado')
_mu=open(SC+'mulambo/som_mulambo.py',encoding='utf8').read()
for _n in('moeda_','coracao','flape','mola'):_traz(_mu,_n)
_traz(_bn,'chuveiro_')
def _wav(arq,ganho=1.): # som gravado: mono, sem o começo mudo
    r=subprocess.run(['ffmpeg','-v','error','-i',arq,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout;x=np.frombuffer(r,'<f4').copy();i=int(np.argmax(np.abs(x)>.02*np.abs(x).max()));return x[max(0,i-int(.004*SR)):]*ganho/np.abs(x).max()
BX={k:_wav(f'{o}/sons-baixados/{k}.wav') for k in('galinha','vidro1','vidro2','vidro3','cava','msg','tranca')};RISO=_wav(SC+'vozes/biblioteca/homem-2.wav');BX['crianca']=_wav(SC+'vozes/biblioteca/crianca-2.wav')
@som
def baixado(n,a=0.,d=None,fi=.004,fo=.08):
    x=(RISO if n=='riso' else BX[n])[n_(a):];x=x[:n_(d)].copy() if d else x.copy();i,j=max(1,n_(fi)),max(1,n_(fo));x[:i]*=np.linspace(0,1,i)[:len(x[:i])];x[-j:]*=np.linspace(1,0,j)[-len(x[-j:]):];return x
@som
def lata(): # lata de lixo
    t=tt(1.1);r=np.random.default_rng(14);y=sum(a*np.sin(2*math.pi*f*t+r.random()*6)*np.exp(-t/q) for f,a,q in((262,.60,.12),(417,.50,.16),(698,.42,.14),(1130,.34,.12),(1860,.22,.08),(2950,.12,.05)))*np.minimum(1,t/.001);return sala(soma((0,y),(0,env(filtro(ruido(.06),300,4200),.0004,.012)*1.7),(0,env(glis([140,60],.2),.001,.05)*1.8),(.09,y[:n_(.6)]*.45),(.17,y[:n_(.4)]*.22)),.20)
@som
def xiu(d=.34):t=tt(d);return filtro(ruido(d),2300,8200)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.14)**1.2
@som
def grilo_(d=.62): # grilo: ninguém fala nada
    y=np.zeros(n_(d));r=np.random.default_rng(2)
    for c in np.arange(.02,d-.10,.30):
        for k in range(4):t=tt(.024);p=np.sin(2*math.pi*(4350+60*k)*t)*np.sin(math.pi*np.arange(len(t))/len(t));i=n_(c+.036*k);y[i:i+len(p)]+=p[:len(y)-i]
    return y
@som
def range_(d=1.05): # portão de ferro rangendo
    t=tt(d);f=250+110*t/d+34*np.sin(2*math.pi*1.7*t)+12*np.sin(2*math.pi*9*t);ph=2*math.pi*np.cumsum(f)/SR;y=sum(a*np.sin(ph*k+c) for k,a,c in((1,.50,0),(2.76,.42,1),(4.1,.30,2),(6.8,.18,3)));g=.30+.70*np.clip(np.sin(2*math.pi*np.cumsum(23+15*np.sin(2*math.pi*1.2*t))/SR)*3,0,1);return sala(y*g*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.3),.5)
@som
def poc_(): # a palavra bate no chão
    t=tt(.5);return sala(soma((0,env(glis([210,70],.12),.001,.06)*1.8),(0,env(filtro(ruido(.08),250,2600),.0005,.02)*1.3),(0,sum(a*np.sin(2*math.pi*q*t)*np.exp(-t/e) for q,a,e in((392,.5,.07),(660,.4,.05),(1180,.25,.03))))),.18)
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');y1=np.zeros_like(y);A=lambda t,s,g,p=0,**k:poe_(y1,max(0,t),PR[s](**k),g,p);K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    def fofoca(a,z,base,g=.62,passo=.19,L=(0,3,7,3,1,5,8,5)):
        for j,t in enumerate(np.arange(a+.04,z-.06,passo)):A(t,'pizz',g if j%2==0 else g*.68,.3*(-1)**j,f=base*2**(L[j%8]/12),d=.12)
    AL=(0,4,7,12,7,4,9,7);b=293.7 # passo alegre de quem escolhe roupa
    fofoca(-.04,C['dono']-.02,b,.70,.1285*1.5,AL);pad(0,C['dono'],[73.4,146.8,220,293.7,370],.80);[K(.02+P_*k,f,.42,.5,.3*(-1)**k) for k,(P_,f) in enumerate(zip([.257]*7,(587.3,659.3,740,880,987.8,1174.7,1318.5)))]
    fofoca(C['dono'],C['dourado']-.02,b*2**(-2/12),.60,.19,AL);a=C['dourado'];fofoca(a,C['oxum']-.03,b*2**(2/12),.66,.16,AL)
    a=C['oxum'];pad(a,C['rosa']+.05,[73.4,110,146.8,220,293.7,370,440],1.55);[K(a+.03+.10*j,f,.66-.015*j,1.1,.35*(-1)**j) for j,f in enumerate((293.7,370,440,587.3,740,880,1174.7,1480))];[K(C['ouro']+.10+.16*j,f,.52,.7,.3*(-1)**j) for j,f in enumerate((1174.7,987.8,880,740,880,987.8,1174.7,1480))]
    a=C['rosa'];pad(a,C['eres']+.04,[87.3,130.8,174.6,220,261.6,349.2],1.15);[K(a+.06+.20*j,f,.56,.7,.3*(-1)**j) for j,f in enumerate((523.3,698.5,880,784,698.5,880,1046.5)) if a+.06+.20*j<C['eres']-.03]
    a=C['eres'];pad(a,C['preto']+.02,[98,146.8,196,246.9,293.7,392],.95);N_=(784,987.8,1174.7,987.8,880,1046.5,1318.5,1046.5);[K(a+.02+.105*j,N_[j%8],.52,.4,.35*(-1)**j) for j in range(30) if a+.02+.105*j<C['preto']-.04]
    a=C['preto'];fofoca(a,E(6)+.10,b*2**(1/12),.66,.15);pad(a,E(6)+.12,[55,82.4,110,155.6,207.7],.85)
    a=W(7,3)-.14;pad(a,C['caminho']+.10,[41.2,61.7,82.4,123.5,164.8,196],1.55);[K(a+.05+.17*j,f,.44,1.2,.3*(-1)**j) for j,f in enumerate((329.6,392,493.9))]
    a=C['caminho'];pad(a,C['oncinha']+.06,[65.4,98,130.8,196,261.6,329.6,392],1.60);[K(a+.10+.115*j,f,.62,1.0,.3*(-1)**j) for j,f in enumerate((261.6,329.6,392,523.3,659.3,784,1046.5,1318.5)) if a+.10+.115*j<C['oncinha']]
    a=C['oncinha'];fofoca(a,W(9,4)-.24,b*2**(3/12),.70,.17,AL);a=W(9,4)-.06;pad(a,C['passado'],[98,146.8,196,246.9,293.7,392],1.20);G_=(392,493.9,587.3,784,659.3,784,987.8,784);[K(a+.02+.125*j,G_[j%8]*1.5,.58,.5,.3*(-1)**j) for j in range(18) if a+.02+.125*j<C['passado']-.04]
    fofoca(C['passado'],C['lava']-.03,b*2**(-3/12),.62,.19);a=C['lava'];pad(a,C['etiqueta']+.05,[73.4,146.8,220,293.7,370,440],1.25);[K(a+.05+.19*j,f,.55,.8,.3*(-1)**j) for j,f in enumerate((587.3,740,880,1174.7,987.8,1174.7,1480,1174.7))]
    a=C['etiqueta'];pad(a,C['sua']+.05,[61.7,123.5,185,246.9,293.7],1.0);[K(a+.10+.26*j,f,.46,.7,.3*(-1)**j) for j,f in enumerate((493.9,587.3,740,659.3,587.3,740,987.8)) if a+.10+.26*j<C['sua']]
    a=C['sua'];pad(a,P.D-.30,[98,146.8,196,246.9,293.7,392],1.10);[K(a+.04+.19*j,G_[j%8],.60 if j%4==0 else .46,.6,.3*(-1)**j) for j in range(60) if a+.04+.19*j<P.D-.40]
    ac=lambda q:db(q[np.abs(q).max(1)>.02*np.abs(q).max()]);return y+y1*10**((ac(y)-ac(y1)+1.5)/20)
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.02,'TUM',.8),(C['dono']+.04,'TUM',.9),(W(1,2)-.03,'TA',.8),(C['dourado']+.02,'TUM',.7),(W(2,1)-.05,'TUM',.8),(C['oxum']+.02,'TUM',.9),(C['ouro']+.02,'TUM',.6),(C['rosa']+.02,'TUM',.6),(C['eres']+.02,'TUM',.8),(W(5,5)-.05,'TUM',1.0),(C['preto']+.02,'TUM',.8),(W(6,2)-.05,'TUM',1.0),(W(7,3)-.24,'TUM',1.0),(W(7,5)-.04,'TUM',1.1),(C['oncinha']+.02,'TUM',.7),(W(9,4)-.06,'TUM',1.1),(C['passado']+.02,'TUM',.7),(C['lava']+.02,'TUM',.6),(W(11,4)-.03,'TUM',1.0)):golpe(y,t,g,v)
    ritmo(y,.10,C['dono']-.04,.40);ritmo(y,W(9,4)+.14,C['passado']-.05,.60);ritmo(y,C['sua'],C['fim'],.34);ritmo(y,C['fim'],P.D-.04,.52);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    m(.01,'carimbo',-10);[x(.257*k,'pop',-15,k=k%5) for k in range(1,7)];[x(.257*k+.01,'flape',-21,k=k%3,d=.2) for k in(1,3,5)]
    c=C['dono'];m(c-.02,'zunido',-13,d=.2);[x(c+.08+.07*k,'tlim',-20,k=k%3) for k in range(4)];m(W(1,2)-.03,'carimbo',-13)
    c=C['dourado'];m(c-.02,'zunido',-16,d=.12);a=W(2,1)-.05;[x(a+.04+.11*k,'moeda_',-14 if k%3 else -11,k=k) for k in range(10) if a+.04+.11*k<C['oxum']-.05]
    c=C['oxum'];m(c-.04,'zunido',-11,d=.3);x(c,'chuveiro_',-19,d=C['rosa']-c+.05);x(c+.10,'w_brilho',-12,d=1.4,fi=.04,fo=.7);x(c+.06,'ceu',-14,d=2.0);c=C['ouro'];[x(c+.30+.085*k,'moeda_',-16,k=k+3) for k in range(12) if c+.30+.085*k<C['rosa']]
    c=C['rosa'];m(c-.02,'zunido',-16,d=.12);x(c+.08,'plim',-14,k=2);a=W(4,1)-.05;[x(a+.05+.15*k,'pop',-17,k=(k*2)%5) for k in range(6)];x(E(4)+.02,'coracao',-15)
    c=C['eres'];m(c-.02,'zunido',-11,d=.22);x(c+.16,'plim',-12,k=4);x(c+.22,'w_sino',-18,d=1.0,fo=.6);a=W(5,5)-.05;m(a,'carimbo',-9);[x(a+.02+.05*k,'pop',-14,k=k%5) for k in range(6)];x(E(5)-.10,'baixado',-12,n='crianca',a=.10,d=.62,fo=.2)
    c=C['preto'];m(c-.02,'zunido',-14,d=.12);a=W(6,2)-.05;x(a,'errado',-14);m(a,'peso',-9)
    a=W(7,3)-.14;m(a-.24,'zunido',-15,d=.30);x(a-.10,'flape',-14,d=.24,k=1);m(a-.08,'peso',-10);x(E(7,3)-.04,'w_sino',-14,d=1.6,fo=1.0)
    a=W(7,5)-.04;m(a,'carimbo',-10);x(a+.02,'ceu',-11,d=1.6);x(a+.04,'w_brilho',-12,d=1.1,fi=.04,fo=.5);[x(a+.06+.14*k,'tlim',-15,k=k) for k in range(4)]
    c=C['oncinha'];m(c-.02,'zunido',-13,d=.14);x(c+.06,'pop',-12,k=2);x(E(8)+.02,'plim',-17,k=1)
    c=C['tia'];m(c-.02,'zunido',-17,d=.12);a=W(9,4)-.06;m(a-.04,'zunido',-9,d=.3);m(a,'carimbo',-9);x(a+.10,'w_brilho',-14,d=1.0,fi=.03,fo=.5);x(E(9)+.04,'baixado',-7,n='riso',a=.0,d=.66,fo=.18);[x(a+.30+.21*k,'plim',-19,k=k%5) for k in range(6)]
    c=C['passado'];m(c-.02,'zunido',-14,d=.14);[x(c+.10+.30*k,'folhas_',-24,d=.16,k=k) for k in range(5)];x(W(10,4)-.05,'pop',-13,k=3)
    c=C['lava'];m(c-.02,'zunido',-15,d=.12);[x(c+.10+.17*k,'pop',-20,k=(k*3)%5) for k in range(8)];x(W(11,1)-.02,'w_brilho',-14,d=1.0,fi=.03,fo=.5);x(W(11,1)+.12,'plim',-14,k=3)
    c=C['etiqueta'];m(c-.02,'zunido',-16,d=.14);x(c+.12,'folhas_',-20,d=.2,k=1);a=W(11,4)-.03;m(a,'carimbo',-9);m(a+.02,'zunido',-10,d=.4)
    c=C['sua'];m(c-.02,'zunido',-16,d=.12);x(W(12,4)-.05,'pop',-13,k=4);c=C['conto'];x(c+.04,'pop',-12,k=2);m(C['fim']+.04,'carimbo',-9);m(C['fim']+.40,'carimbo',-12)
    q0=C['conto']+.24
    for n_w in range(6):
        p=('azul','verde','vermelho','branco')[n_w%4]
        for k in range(len(p)):
            t=q0+.80*n_w+.04+.05*(k+1)
            if t<P.D-.45:x(t,'clique_',-21)
    m(P.D-.42,'zunido',-14,d=.30);return M,X
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((E(6)+.10,W(7,3)-.16),(W(9,4)-.26,W(9,4)-.08)):r=n_(.05);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes e depois da frase forte\n"+_f[_z:]
_f=_f.replace("C['areia']","C['sua']").replace("_g=W(3,3)-.06;","_g=W(7,3)-.24;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-7.0+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.5+rv-act(mu))");exec(_f)
