# som de "Que cor eu uso na virada?" (versão séria): um acorde para cada pedido, o pano que sobe e abre, e o som de cada Orixá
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
_im=open(SC+'banho/som_impossivel.py',encoding='utf8').read();S2=2*math.pi
for _n in('espada_','escudo_'):_traz(_im,_n)
PR['w_tecido']=lambda a=0,d=None,fi=.02,fo=.15:som_('tecido',a,d,fi,fo)
@som
def passaro(k=0):
    c=lambda F,d:glis([q*(1+.06*k) for q in F],d,.03)*np.hanning(n_(d))**.6;return sala(soma((0,c([2600,3500,3100],.09)),(.12,c([3000,3900],.06)),(.21,c([2500,3600,2900],.11))),.45)
@som
def trovao_(d=2.4,k=0): # estalo e o ronco que vai embora
    t=tt(d);r=np.random.default_rng(60+k);y=filtro(ruido(d),55,420)*np.exp(-t/.75)*1.5+filtro(ruido(d),420,1500)*np.exp(-t/.34)*.9;e=np.zeros(n_(d))+.35
    for a in(.0,.09,.21,.40,.66,1.0,1.4):i=n_(a+.03*r.random());e[i:]+=np.exp(-tt(d)[:len(e)-i]/(.10+.10*r.random()))*(.9-.4*a/1.4)
    est=filtro(ruido(.16),900,8000)*np.exp(-tt(.16)/.030)*1.3;return sala(soma((0,y*e*np.minimum(1,t/.004)),(0,est),(.035,est*.6)),.45)
@som
def flecha_(d=.5):t=tt(d);return sala(soma((0,env(glis([240,150],.12),.0008,.05)*1.6),(0,env(filtro(ruido(.04),900,6000),.0005,.010)),(.02,filtro(ruido(d),1800,7000)*np.exp(-t/.13)*np.minimum(1,t/.02)*.7)),.25)
OR_=('oxala','oxum','iemanja','ogum','oxossi','xango');PD_=('paz','amor','colo','coragem','fartura','justica')
D3=[73.4,110,146.8,220,293.7,370,440];SOL=[98,146.8,196,246.9,293.7,392];LA=[55,110,164.8,220,277.2,329.6];SI=[61.7,123.5,185,246.9,293.7,370];MI=[82.4,123.5,164.8,246.9,293.7,392]
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    arp=lambda a,z,F,p,g,d=.8:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(99) if a+p*j<z-.03]
    run=lambda a,F,g,p=.075,d=1.1:[K(a+p*j,f,g-.02*j,d,.35*(-1)**j) for j,f in enumerate(F)]
    pad(0,C['ano']+.06,SOL,1.15);[K(.02+.30*j,f,.66,1.0,.3*(-1)**j) for j,f in enumerate((587.3,784,987.8,1174.7,987.8,1318.5))]
    a=C['ano'];pad(a,C['paz']+.05,SI,1.15);arp(a+.10,C['paz'],(493.9,587.3,740,587.3),.30,.50,1.0)
    AC=((MI,(659.3,784),D3,(293.7,370,440,587.3,740,880,1174.7)),(SOL,(587.3,784),LA,(277.2,440,554.4,659.3,880,1108.7,1318.5)),(MI,(659.3,987.8),SOL,(392,493.9,587.3,784,987.8,1174.7,1568)),(LA,(554.4,880),SI,(246.9,370,493.9,587.3,740,987.8,1174.7)),(SOL,(784,587.3),D3,(293.7,440,587.3,740,880,1174.7,1480)),(LA,(659.3,880),SI,(246.9,370,493.9,740,587.3,987.8,1480)))
    for k,(p_,o_) in enumerate(zip(PD_,OR_)):
        A,F,B_,R_=AC[k];a,b=C[p_],C[o_];z=C[PD_[k+1]] if k<5 else C['preto'];pad(a,b+.05,A,1.05+.05*k);K(a+.08,F[0],.60,1.1);c=W(k+2,3 if k==2 else 1)-.05;K(c,F[1],.62,1.1,.3);K(c+.10,F[1]*1.5,.40,.9,-.3);pad(b,z+.05,B_,1.45+.05*k);run(b+.02,R_,.68,.045);run(E(k+2)+.02,R_[-3:],.46,.09)
    a=C['preto'];pad(a,E(8)+.10,[61.7,92.5,123.5,185],1.0)
    a=C['exu_']+.34;pad(a,C['caminho']+.06,SI,1.75);run(a+.02,(246.9,370,493.9,587.3,740),.66,.11,1.2)
    a=C['caminho'];pad(a,C['casas']+.05,D3,1.75);run(a+.10,(293.7,440,587.3,740,880,1174.7,1480,1760),.66,.11,1.2)
    a=C['casas'];pad(a,C['fe']+.05,SOL,1.30);arp(a+.16,C['fe'],(784,659.3,987.8,784,1174.7),.24,.50,1.1)
    a=C['fe'];pad(a,C['sua']+.05,D3,1.45);run(a+.06,(440,587.3,740,880,1174.7),.58,.12,1.2)
    a=C['sua'];pad(a,C['conto']+.05,SI,1.20);[K(W(11,2)-.10+.17*j,f,.56,.9,.3*(-1)**j) for j,f in enumerate((493.9,587.3,740,880,987.8,1174.7))];arp(W(11,2)+1.05,C['conto'],(987.8,740,587.3,740),.28,.46,.9)
    a=C['conto'];pad(a,C['fim']+.05,SOL,1.25);arp(a+.06,C['fim'],(587.3,784,987.8,784),.28,.52,.9)
    a=C['fim'];h=a+2.4;pad(a,h+.05,D3,1.30);pad(h,P.D-.05,LA,1.20);G_=(587.3,740,880,1174.7,880,740,880,587.3);H_=(554.4,659.3,880,1108.7,880,659.3,880,554.4);[K(t,(G_ if t<h else H_)[j%8],.60 if j%4==0 else .46,.8,.3*(-1)**j) for j,t in enumerate(np.arange(a+.04,P.D-.30,.24))]
    return y
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in [(.02,'TUM',.7),(C['ano']+.02,'TUM',.6)]+[(C[k]+.02,'TUM',.9+.04*j) for j,k in enumerate(OR_)]+[(C[k]+.02,'TUM',.5) for k in PD_]+[(C['exu_']+.36,'TUM',1.2),(C['caminho']+.10,'TUM',1.0),(C['casas']+.02,'TUM',.6),(C['fe']+.02,'TUM',.6),(C['sua']+.02,'TUM',.7),(C['fim']+.04,'TUM',.8)]:golpe(y,t,g,v)
    for j,k in enumerate(OR_):z=C[PD_[j+1]] if j<5 else E(7)+.25;ritmo(y,C[k]+.05,z,.20+.025*j)
    ritmo(y,C['caminho']+.12,C['casas'],.34);ritmo(y,C['sua']+.05,C['fim'],.22);ritmo(y,C['fim'],P.D-.10,.34);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    m(.01,'carimbo',-14);[x(.30*k,'w_tecido',-19,a=.05*k,d=.22,fi=.01,fo=.12) for k in range(1,6)];[x(.30*k,'plim',-21,k=k) for k in range(1,6)]
    m(C['ano']-.02,'zunido',-20,d=.16)
    for k,(p_,o_) in enumerate(zip(PD_,OR_)): # o pedido, o pano que sobe e o pano que abre
        c=W(k+2,3 if k==2 else 1)-.05;x(C[p_]+.03,'pop',-17,k=k%6);x(c-.02,'w_tecido',-13,a=.02,d=.50,fi=.03,fo=.25);m(c,'zunido',-18,d=.24);b=C[o_];x(b-.03,'w_tecido',-11,a=.10,d=.55,fi=.02,fo=.30);m(b-.02,'zunido',-15,d=.30)
    a=C['paz'];[x(a+.02+.14*j,'flape',-19,k=j%3,d=.16) for j in range(4)];a=C['oxala'];x(a+.05,'ceu',-17,d=1.3);x(a+.04,'w_sino',-14,d=1.5,fo=1.0);[x(a+.50+.14*j,'flape',-22,k=j%3,d=.16) for j in range(5)]
    x(C['amor']+.08,'coracao',-13);a=C['oxum'];x(a-.02,'chuveiro_',-17,d=.34);x(a+.28,'chuveiro_',-27,d=C['colo']-a-.25);x(E(3)+.04,'w_brilho',-13,d=.75,fi=.04,fo=.4)
    x(C['colo']+.10,'tlim',-19,k=0);a=C['iemanja'];x(a-.04,'w_mar',-19,a=3.,d=C['coragem']-a+.10,fi=.15,fo=.4);x(E(4)+.02,'ceu',-15,d=.9)
    x(C['coragem']+.03,'escudo_',-19);a=C['ogum']+.10;x(a-.20,'espada_',-11);m(a,'peso',-13)
    [x(C['fartura']+.05+.08*j,'pop',-20,k=(j+2)%6) for j in range(3)];a=C['oxossi'];x(a+.04,'flecha_',-13);x(a+.10,'folhas_',-18);[x(a+q,'passaro',-19,k=j) for j,q in enumerate((.30,1.02))]
    [x(C['justica']+.05+.16*j,'tlim',-20,k=j) for j in range(2)];a=C['xango'];x(a+.14,'trovao_',-15);x(E(7)+.05,'trovao_',-9,k=1)
    x(W(8,1)-.06,'w_tecido',-15,a=.02,d=.4,fi=.03,fo=.2);x(E(8)+.05,'w_tecido',-12,a=.04,d=.50,fi=.03,fo=.25)
    a=C['exu_']+.34;x(a-.04,'w_tecido',-10,a=.10,d=.6,fi=.02,fo=.3);m(a+.02,'peso',-13);x(E(9,3)+.02,'w_sino',-16,d=1.4,fo=1.0);[x(C['exu_']+.45+.74*k,'grilo_',-27) for k in range(2)]
    a=C['caminho'];x(a+.10,'w_brilho',-12,d=1.3,fi=.05,fo=.6);[x(a+.12+.20*k,'tlim',-20,k=k) for k in range(3)];x(a+.10,'ceu',-15,d=1.3)
    a=C['casas'];x(a+.04,'w_sino',-18,d=1.7,fo=1.2);[x(a+.20+.24*k,'plim',-22,k=k) for k in range(5)];x(C['fe']+.06,'ceu',-17,d=1.2)
    a=W(11,2)-.10;[x(a+.17*k,'pop',-17,k=k) for k in range(6)];a=C['conto'];m(a+.02,'zunido',-19,d=.16);[x(a+.12+.04+.055*(k+1),'clique_',-20) for k in range(0,7,2)]
    a=C['fim'];m(a+.02,'carimbo',-14);[x(a+.05+.075*k,'w_tecido',-18,a=.05*(k%4),d=.20,fi=.01,fo=.10) for k in range(7)];[x(a+.09+.075*k,'pop',-19,k=k%6) for k in range(7)];m(a+.72,'carimbo',-14);b=P.D-.50;x(b-.02,'w_tecido',-12,a=.10,d=.48,fi=.02,fo=.15);m(b,'zunido',-17,d=.28)
    return M,X
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((E(7)+.40,C['preto']+.10),(E(8)+.06,C['exu_']+.32)):r=n_(.10);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes do preto e antes de Exu aparecer\n"+_f[_z:]
_f=_f.replace("C['areia']","C['sua']").replace("_g=W(3,3)-.06;","_g=C['exu_']+.34;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-8.0+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.0+rv-act(mu))");exec(_f)
