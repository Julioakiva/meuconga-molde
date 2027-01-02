# som de "Soprar canela na porta": o pó caindo na mão, a porta, o sopro, o papel, a noite que passa, o passo descalço, as portas do povo, a moeda e a porta que se abre
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_canela as P');exec(_b)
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
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    arp=lambda a,z,F,p,g,d=.8:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(99) if a+p*j<z-.03]
    pad(0,C['todo']+.04,[73.4,146.8,220,293.7,370],1.25);arp(.04,C['todo']-.05,(587.3,740,880,740,987.8,880),.236,.54,.8)
    a=C['todo'];pad(a,C['um']+.04,[98,196,246.9,293.7,392],1.10);arp(W(1,1)-.04,C['assim']-.05,(784,880,987.8,1174.7),.165,.36,.6);arp(C['assim']+.05,C['um'],(587.3,784,987.8),.20,.46,.9)
    a=C['um'];pad(a,C['dois']+.04,[73.4,146.8,220,293.7,370],1.10);arp(a+.10,C['dois'],(587.3,740,880,740),.295,.42,.9)
    a=C['dois'];pad(a,C['pensa']+.04,[82.4,164.8,196,246.9,329.6],1.15);arp(a+.10,C['pensa'],(659.3,784,987.8,784),.295,.44,.9)
    a=C['pensa'];pad(a,E(4,6)+.10,[98,196,246.9,293.7,392],1.20);arp(a+.10,E(4,6)+.02,(784,987.8,1174.7,1480),.295,.46,1.1)
    a=P.SOPRA;pad(a,C['segue']+.02,[55,110,164.8,220,277.2,329.6,440],1.9);[K(a+.02+.06*j,f,.58-.015*j,1.3,.35*(-1)**j) for j,f in enumerate((440,554.4,659.3,880,1108.7,1318.5,1760))]
    a=C['segue'];pad(a,C['dinheiro']+.02,[73.4,146.8,220,293.7,370,440],1.45);arp(a+.06,P.APERTA,(587.3,740,880,740),.236,.52,.8);[K(P.APERTA+.02+.07*j,f,.62,1.0,.35*(-1)**j) for j,f in enumerate((587.3,740,880,1174.7))];arp(P.APERTA+.55,C['dinheiro']-.02,(587.3,740,880,740),.236,.46,.8)
    a=C['dinheiro'];pad(a,C['milagre']+.02,[82.4,164.8,246.9,293.7],1.0);[K(a+.12+.30*j,f,.40,.8,.3*(-1)**j) for j,f in enumerate((587.3,659.3,784)) if a+.12+.30*j<C['milagre']-.05]
    a=C['milagre'];pad(a,C['lembra']+.02,[61.7,123.5,185,246.9],1.15)
    a=C['lembra'];pad(a,C['chao']+.04,[98,146.8,196,246.9,293.7,392],1.35);arp(a+.08,C['chao'],(587.3,784,987.8,1174.7),.236,.46,.9)
    a=C['chao'];q=(W(8,6)-.06);pad(a,q+.05,[61.7,123.5,185,246.9,293.7],1.15);[K(a+.10+.32*j,f,.42,1.1,.3*(-1)**j) for j,f in enumerate((740,587.3,493.9,587.3,740)) if a+.10+.32*j<q-.05];pad(q,C['passou']+.04,[98,196,246.9,293.7,392],1.20);arp(q+.02,C['passou'],(784,987.8,1174.7),.20,.44,.9)
    a=C['passou'];pad(a,E(8,9)+.14,[82.4,164.8,196,246.9],1.0);a=W(8,10)-.03;pad(a,C['umbanda']+.04,[73.4,110,146.8,220,293.7,370,440],1.75);[K(a+.02+.075*j,f,.60-.02*j,1.2,.35*(-1)**j) for j,f in enumerate((440,587.3,740,880,1174.7,1480))]
    a=C['umbanda'];pad(a,C['povo']+.02,[61.7,123.5,185,246.9],1.0);[K(a+.12+.30*j,f,.40,.9,.3*(-1)**j) for j,f in enumerate((587.3,740,659.3,493.9)) if a+.12+.30*j<C['povo']-.05]
    a=C['povo'];pad(a,C['porta']-.10,[98,196,246.9,293.7,392,493.9],1.55);[K(v+.02+.05*j,f*s,.62-.06*j,.9,.35*(-1)**k) for k,(v,s) in enumerate(zip(ABRES,(1.,1.125,1.25,1.335,1.5,2.))) for j,f in enumerate((392,587.3))]
    a=P.ABRE;pad(a+.02,C['fim']+.06,[36.7,73.4,110,146.8,220,293.7,370,440],1.7);[K(a+.10+.085*j,f,.52-.012*j,1.4,.35*(-1)**j) for j,f in enumerate((293.7,370,440,587.3,740,880,1174.7))];arp(W(12,2),C['fim']-.02,(587.3,740,880,1174.7,880,740),.236,.46,.9)
    a=C['fim'];pad(a,P.D-.10,[98,146.8,196,246.9,293.7,392],1.25);G_=(392,493.9,587.3,784,659.3,784,987.8,784);[K(a+.04+.236*j,G_[j%8],.56 if j%4==0 else .44,.7,.3*(-1)**j) for j in range(60) if a+.04+.236*j<P.D-.40]
    return y
ABRES=[W(10,1)-.12+.17*k for k in range(3)]+[W(10,3)-.05+.24*k for k in range(3)]
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.02,'TUM',.6),(W(1)-.02,'TUM',.8),(W(1,4)-.04,'TUM',.8),(W(2)-.05,'TUM',.8),(W(3)-.05,'TUM',.8),(W(4)-.05,'TUM',.8),(P.SOPRA+.02,'TUM',1.0),(C['segue']+.04,'TUM',.6),(C['milagre']+.04,'TUM',.8),(C['chao']+.04,'TUM',.6),(W(8,10)-.03,'TUM',.8),(C['povo']+.04,'TUM',.7),(P.ABRE+.34,'TUM',1.0),(C['fim']+.02,'TUM',.7)):golpe(y,t,g,v)
    ritmo(y,.12,C['todo']-.10,.30);ritmo(y,C['segue']+.10,C['dinheiro']-.10,.30);ritmo(y,C['povo']+.10,C['porta']-.20,.32);ritmo(y,P.ABRE+.60,C['fim']-.05,.28);ritmo(y,C['fim']+.05,P.D-.10,.36);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    m(0,'carimbo',-13);x(.02,'sopro_',-17,d=1.0);x(.05,'w_brilho',-20,d=1.2,fi=.05,fo=.5);x(W(0,4)-.30,'folha_',-21)
    m(W(1)-.04,'carimbo',-13);p=(C['assim']-.05-(W(1,1)-.04))/11;[x(W(1,1)-.05+p*k,'folha_',-17-(k%2)) for k in range(11)];m(W(1,4)-.06,'carimbo',-12)
    x(W(2)-.05,'passo_',-13,k=0);x(W(2,1)-.12,'derrama_',-25,d=E(2,5)-.02-W(2,1)+.12);m(E(2,5)+.02,'zunido',-22,d=.16)
    x(W(3)-.05,'passo_',-13,k=1);x(W(3,1)-.14,'trinco',-17);x(W(3,1)-.06,'rangido',-19,d=.55);x(W(3,3)-.08,'pop',-16,k=2);x(W(3,3)+.02,'w_surge',-22,d=.9,fi=.1,fo=.4) if 'w_surge' in PR else None
    x(W(4)-.05,'passo_',-13,k=2);[x(W(4,3)-.10+.34*k,'tlim',-19,k=k+1) for k in range(3)];[x(W(4,3)-.08+.34*k,'plim',-19,k=k+1) for k in range(3)]
    a=P.SOPRA;x(a-.02,'sopro_',-9,d=1.05);x(a+.10,'vento',-17,d=1.6);x(a+.06,'w_brilho',-15,d=1.6,fi=.06,fo=.8);x(a+.10,'ceu',-17,d=1.8);x(C['sopra']+.10,'pop',-19,k=1)
    m(P.APERTA-.34,'zunido',-19,d=.20);x(P.APERTA-.02,'clique_',-11);x(P.APERTA+.02,'tlim',-13,k=2);[x(P.APERTA+.06+.05*k,'plim',-21,k=k) for k in range(5)]
    x(C['dinheiro']+.02,'folha_',-17);x(E(6)+.02,'tlim',-19,k=3)
    m(C['milagre']+.02,'carimbo',-14)
    c=C['lembra'];x(c+.02,'folha_',-15);x(c+.05,'toc',-17);[x(W(7,6)-.10+.20*k,'risca_',-20,d=.17) for k in range(4)];[x(W(7,6)-.04+.20*k,'plim',-19,k=k+1) for k in range(4)];x(W(7,6)-.30,'sopro_',-19,d=.8)
    c=C['chao'];x(W(8,3),'grilos',-19) if 'grilos' in PR else None;x(W(8,6)+.10,'passaro',-17);x(W(8,2),'w_surge',-23,d=.9,fi=.2,fo=.4) if 'w_surge' in PR else None
    c=C['passou'];[x(c+.18+.30*k,'pe_',-13,k=k%2) for k in range(3)];a=W(8,10)-.03;x(a,'w_brilho',-14,d=1.4,fi=.05,fo=.7);x(a+.02,'ceu',-17,d=1.6);[x(a+.06+.13*k,'tlim',-18,k=k+1) for k in range(3)]
    x(C['umbanda']+.02,'folha_',-17)
    [(x(v-.04,'trinco',-17),x(v+.02,'plim',-17,k=k%5)) for k,v in enumerate(ABRES)];x(C['povo']+.05,'vento',-21,d=2.2)
    c=C['porta'];m(c+.02,'carimbo',-14);x(c+.05,'vento',-20,d=ABRE_-c);a=W(11,3)-.10;x(a,'rola_',-21,d=.60);x(a+.62,'deita_',-17)
    a=P.ABRE;x(a-.16,'trinco',-12);x(a-.02,'rangido',-14,d=.75,a=.8,b=.9);x(a+.16,'w_brilho',-16,d=2.2,fi=.10,fo=.9);x(a+.20,'ceu',-18,d=2.4);x(a+.30,'w_sino',-19,d=1.8,fo=1.2);x(a+.9,'passaro',-20)
    c=C['fim'];m(c+.02,'zunido',-17,d=.18);m(c+.14,'carimbo',-14);[x(c+.24+.52*k,'pe_',-20,k=k%2) for k in range(6) if c+.24+.52*k<P.D-.5];m(c+.95,'zunido',-19,d=.16);x(c+1.05,'pop',-16,k=1)
    m(P.D-.44,'zunido',-16,d=.32);return M,X
ABRE_=P.ABRE
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((E(4,6)+.06,P.SOPRA-.02),(E(8,9)+.10,W(8,10)-.05),(C['porta']-.10,P.ABRE+.02)):r=n_(.10);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes do sopro, antes de lembrou e com a porta fechada\n"+_f[_z:]
_f=_f.replace("C['areia']","C['fim']").replace("_g=W(3,3)-.06;","_g=P.SOPRA;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-8.5+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.0+rv-act(mu))")
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import patch_som;_f=patch_som.troca(_f,P,fina=False);exec(_f)
