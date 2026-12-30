# som de "5 erros na virada" (versão séria): fogos lá fora, o vento na cortina, o mar que se acalma, o papel, as lembranças que acendem, o ano que passa e o congá que acende
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_e5 as P');exec(_b)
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
PR['w_tecido']=lambda a=0,d=None,fi=.02,fo=.15:som_('tecido',a,d,fi,fo)
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    arp=lambda a,z,F,p,g,d=.8:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(99) if a+p*j<z-.03]
    pad(0,C['espera']-.02,[73.4,146.8,220,293.7,370],1.20);arp(.04,C['espera']-.1,(587.3,740,880,740,987.8,880),.236,.54,.8)
    a=W(1,1);pad(a,C['sozinha']+.05,[61.7,123.5,185,246.9],1.05);arp(a+.06,C['sozinha'],(493.9,587.3,740,587.3),.30,.42,.9)
    a=C['sozinha'];pad(a,C['barco'],[61.7,92.5,123.5,185],1.30);[K(a+.10+.42*j,f,.40,1.2,.3*(-1)**j) for j,f in enumerate((370,349.2,370,349.2,293.7,246.9)) if a+.10+.42*j<C['barco']-.1]
    a=C['barco'];pad(a,C['plastico']+.04,[82.4,164.8,196,246.9,329.6],1.10);arp(a+.08,C['plastico'],(659.3,784,987.8,784),.30,.42,.9)
    a=C['plastico'];pad(a,C['flor']-.05,[55,110,164.8,196],1.05)
    a=C['flor'];pad(a-.04,C['promessa']+.05,[73.4,110,146.8,220,293.7,370,440],1.75);[K(a+.04+.09*j,f,.62-.02*j,1.2,.35*(-1)**j) for j,f in enumerate((293.7,440,587.3,740,880,1174.7,1480,1174.7,880,740))]
    a=C['promessa'];pad(a,C['antiga']+.04,[98,196,246.9,293.7,392],1.10);arp(a+.08,C['antiga'],(784,987.8,1174.7,987.8),.30,.42,.9)
    a=C['antiga'];pad(a,E(6)+.02,[61.7,123.5,146.8,185],1.15);[K(a+.10+.36*j,f,.42,1.0,.3*(-1)**j) for j,f in enumerate((493.9,440,370,440,493.9,440,370,329.6)) if a+.10+.36*j<E(6)-.05];a=E(6)+.03;pad(a,C['pedir']+.04,[73.4,146.8,220,293.7,370],1.35);[K(a+.02+.09*j,f,.56,.9,.3*(-1)**j) for j,f in enumerate((440,587.3,740,880))]
    a=C['pedir'];pad(a,C['agradecer']+.04,[98,196,246.9,293.7,392],1.10);arp(a+.08,C['agradecer'],(587.3,784,987.8,784),.27,.44,.9)
    a=C['agradecer'];pad(a,W(8,3)-.10,[82.4,123.5,164.8,246.9],1.10)
    a=C['venceu'];pad(a,C['quinto']+.02,[49,98,146.8,196,246.9,293.7,392],2.0);[K(P_+.03+.10*j,f*s,.66-.03*j,1.4,.35*(-1)**j) for k,(P_,s) in enumerate(((a+.10+.44*k,s) for k,s in enumerate((1.,1.125,1.25)))) for j,f in enumerate((392,587.3,784))];arp(a+1.40,C['quinto']-.05,(987.8,1174.7,1480,1174.7),.236,.44,.9)
    a=C['segue'];pad(a,C['lembrar']-.05,[73.4,146.8,220,293.7,370,440],1.35);arp(a+.06,P.APERTA,(587.3,740,880,740),.236,.52,.8);[K(P.APERTA+.02+.07*j,f,.62,1.0,.35*(-1)**j) for j,f in enumerate((587.3,740,880,1174.7))]
    a=C['lembrar'];pad(a+.02,VIRA[11]-.02,[36.7,73.4,87.3,110],1.15);[K(v,f,.50,.5,.3*(-1)**k) for k,(v,f) in enumerate(zip(VIRA[:11],(293.7,329.6,349.2,329.6,293.7,329.6,349.2,392,349.2,392,440))) if k>0];a=VIRA[11];pad(a,C['eufaco']-.02,[73.4,110,146.8,220,293.7],1.55);K(a+.01,587.3,.74,1.6);K(a+.10,880,.60,1.6)
    a=W(12)+.30;pad(a,C['comeca'],[49,98,146.8,185],.95);[K(a+.20+.52*j,f,.34,1.4,.3*(-1)**j) for j,f in enumerate((493.9,440,370)) if a+.20+.52*j<C['comeca']-.1]
    a=P.ACENDE;pad(a,C['fim']+.06,[36.7,73.4,110,146.8,220,293.7,370,440],2.1);[K(a+.02+.075*j,f,.70-.01*j,1.3,.35*(-1)**j) for j,f in enumerate((293.7,370,440,587.3,740,880,1174.7))];q0=W(13,3)-.05;p=(W(13,8)-q0)/12;[K(q0+p*k,f,.46,.9,.35*(-1)**k) for k,f in enumerate((587.3,659.3,740,880,987.8,1174.7,987.8,1174.7,1318.5,1480,1760,1480))]
    a=C['fim'];pad(a,P.D-.10,[98,146.8,196,246.9,293.7,392],1.15);G_=(392,493.9,587.3,784,659.3,784,987.8,784);[K(a+.04+.236*j,G_[j%8],.56 if j%4==0 else .44,.7,.3*(-1)**j) for j in range(60) if a+.04+.236*j<P.D-.40]
    return y
VIRA=[W(11,1)-.05+(W(11,6)-.10-W(11,1)+.05)*(k/11)**1.15 for k in range(12)]
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.02,'TUM',.6),(C['espera']+.02,'TUM',.9),(W(1,4)-.04,'TUM',.8),(C['plastico']+.06,'TUM',.8),(C['flor']+.06,'TUM',.6),(C['antiga']+.06,'TUM',.8),(E(6)+.05,'TUM',.7),(C['agradecer']+.06,'TUM',.8),(C['segue']+.02,'TUM',.6),(C['lembrar']+.12,'TUM',.8),(VIRA[11],'TUM',.8),(P.ACENDE,'TUM',1.0),(C['fim']+.02,'TUM',.7)):golpe(y,t,g,v)
    ritmo(y,.12,C['espera']-.10,.30);ritmo(y,C['segue']+.10,C['lembrar']-.10,.30);ritmo(y,P.ACENDE+.24,C['fim']-.05,.30);ritmo(y,C['fim']+.05,P.D-.10,.36);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    m(0,'carimbo',-13);[x(t,'w_festa',-23,a=a,d=d,fi=.05,fo=.4) for t,a,d in((0,0.,2.4),)] if 'w_festa' in PR else None;x(.05,'fogo_',-24) if False else None;m(W(0,3)-.10,'zunido',-20,d=.22)
    x(W(0,3),'vento',-19,d=3.);x(C['sozinha']-.02,'vento',-15,d=3.);x(C['sozinha']+.05,'w_tecido',-19,d=.5,fo=.2);x(C['sozinha']+1.0,'w_tecido',-20,d=.5,fo=.2)
    m(W(1,4)-.06,'carimbo',-11);m(W(2,4)-.06,'carimbo',-13);x(W(2,4)-.02,'tlim',-18,k=1)
    c=C['barco'];x(c-.05,'w_mar',-19,d=C['flor']-c+.10,fi=.25,fo=.3);x(c+.06,'pop',-18,k=2)
    m(W(4)-.06,'carimbo',-11);c=C['plastico'];x(c+.45,'w_quebra',-22,d=.9,fo=.5);m(W(4,3)-.04,'carimbo',-10)
    c=C['flor'];x(c-.05,'w_mar',-23,a=3.,d=C['promessa']-c+.30,fi=.2,fo=.5);x(c+.02,'w_brilho',-15,d=1.3,fi=.05,fo=.6);x(c+.05,'ceu',-15,d=1.5);x(W(4,7)-.02,'tlim',-18,k=3)
    m(C['promessa']-.03,'zunido',-21,d=.16)
    m(W(6)-.06,'carimbo',-11);x(C['antiga']+.02,'folha_',-15);x(W(6,1)-.06,'folha_',-13);m(W(6,4)-.10,'zunido',-20,d=.26);x(W(6,4)-.05,'folha_',-15);[x(W(6,6)-.02+.58*k,'toc',-20) for k in range(2)];m(E(6)+.02,'carimbo',-13);x(E(6)+.06,'tlim',-17,k=2)
    m(C['pedir']-.03,'zunido',-21,d=.16)
    m(W(8)-.06,'carimbo',-11);[x(W(8,1)-.04+.17*k,'pop',-17,k=k+1) for k in range(3)];x(W(8,3)-.04,'toc',-18)
    c=C['venceu'];x(c,'w_brilho',-17,d=2.2,fi=.10,fo=.8);[(m(c+.08+.44*k,'carimbo',-17),x(c+.10+.44*k,'tlim',-15,k=k+1)) for k in range(3)];x(c+1.0,'w_sino',-19,d=1.6,fo=1.1)
    m(C['quinto']-.03,'zunido',-20,d=.14);x(C['quinto']+.06,'pop',-16,k=2)
    m(P.APERTA-.34,'zunido',-19,d=.20);x(P.APERTA-.02,'clique_',-11);x(P.APERTA+.02,'tlim',-13,k=2);[x(P.APERTA+.06+.05*k,'plim',-21,k=k) for k in range(5)]
    m(W(11)-.06,'carimbo',-11);[x(v-.02,'folha_',-19-(k%2)) for k,v in enumerate(VIRA[1:11])];x(VIRA[11]-.02,'folha_',-15);m(VIRA[11],'carimbo',-13);x(VIRA[11]+.02,'fosforo',-16);x(VIRA[11]+.10,'w_sino',-18,d=1.0,fo=.7)
    x(W(12)-.10,'coracao',-15);x(W(12,1)-.44,'coracao',-15) if W(12,1)-W(12)>1.2 else None
    a=P.ACENDE;x(a-.02,'fosforo',-13);x(a+.02,'w_brilho',-13,d=1.6,fi=.05,fo=.7);x(a+.04,'w_sino',-14,d=1.8,fo=1.2);x(a+.06,'ceu',-15,d=2.0)
    q0=W(13,3)-.05;p=(W(13,8)-q0)/12;[x(q0+p*k,'plim',-22,k=k%5) for k in range(12)]
    c=C['fim'];m(c+.02,'zunido',-17,d=.18);m(c+.14,'carimbo',-14);[x(c+.45+.50*k,'toc',-22) for k in range(9) if c+.45+.50*k<P.D-.5];m(E(14)+.10,'carimbo',-12);x(E(14)+.12,'pop',-16,k=3);m(E(14)+1.50,'zunido',-18,d=.18);x(E(14)+1.72,'pop',-17,k=1)
    m(P.D-.44,'zunido',-16,d=.32);return M,X
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((C['espera']-.12,W(1,1)-.02),(W(8,3)-.10,C['venceu']-.02),(C['quinto']-.10,C['segue']-.02),(E(11)+.18,W(12)+.28)):r=n_(.10);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio no espera, no que faltou agradecer, no quinto e antes de esse… eu faço\n"+_f[_z:]
_f=_f.replace("C['areia']","C['fim']").replace("_g=W(3,3)-.06;","_g=P.ACENDE;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-8.5+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.0+rv-act(mu))");exec(_f)
