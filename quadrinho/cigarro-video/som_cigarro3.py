# som de "Cheiro de cigarro, e ninguém fuma!": os comentários que pipocam, a fumaça, Exu e Pomba Gira chegando, a noite guardada, a janela, o coração e a guia
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_cigarro as P');exec(_b)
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
    pad(0,C['quem']+.02,[73.4,110,146.8,174.6,220,293.7],1.30);arp(.04,C['ninguem']-.03,(587.3,698.5,880,698.5,1046.5,880),.245,.50,.8);arp(C['ninguem']+.05,C['quem'],(587.3,698.5,880,698.5),.30,.42,.9)
    a=C['quem'];pad(a,C['terreiro']+.03,[55,110,164.8,207.7],1.05)
    a=C['terreiro'];pad(a,E(2,2)+.10,[58.3,116.5,174.6,233.1,293.7],1.15);[K(a+.12+.26*j,f,.42,1.0,.3*(-1)**j) for j,f in enumerate((587.3,698.5,880,1174.7)) if a+.12+.26*j<E(2,2)]
    a=C['exu'];pad(a,C['gira']+.03,[36.7,73.4,110,146.8,220,293.7,370],1.9);[K(a+.02+.07*j,f,.60-.02*j,1.2,.35*(-1)**j) for j,f in enumerate((293.7,440,587.3,740,880))]
    a=C['gira'];pad(a,C['susto']+.03,[49,98,146.8,196,246.9,293.7,392],1.75);[K(a+.02+.07*j,f,.58-.02*j,1.1,.35*(-1)**j) for j,f in enumerate((392,587.3,784,987.8,1174.7))]
    a=C['susto'];pad(a,E(3)+.16,[55,110,164.8,220],1.15);[K(a+.14+.36*j,f,.40,.9,.3*(-1)**j) for j,f in enumerate((659.3,622.3,659.3,622.3,554.4)) if a+.14+.36*j<E(3)]
    a=W(4,1)-.05;pad(a,C['segue']+.03,[36.7,73.4,110,146.8,220,293.7,370,440],2.0);[K(a+.02+.08*j,f,.64-.015*j,1.4,.35*(-1)**j) for j,f in enumerate((293.7,370,440,587.3,740,880,1174.7))]
    a=C['segue'];pad(a,C['cachimbo']+.03,[73.4,146.8,220,293.7,370,440],1.40);arp(a+.06,P.APERTA,(587.3,740,880,740),.236,.52,.8);[K(P.APERTA+.02+.07*j,f,.62,1.0,.35*(-1)**j) for j,f in enumerate((587.3,740,880,1174.7))];arp(P.APERTA+.50,C['cachimbo']-.02,(587.3,740,880,740),.236,.46,.8)
    a=C['cachimbo'];pad(a,C['charuto']+.03,[98,196,246.9,293.7,392],1.45);[K(a+.04+.12*j,f,.54,1.1,.3*(-1)**j) for j,f in enumerate((392,493.9,587.3,784,987.8))]
    a=C['charuto'];pad(a,C['porque']+.03,[82.4,164.8,246.9,329.6,392],1.40);[K(a+.04+.12*j,f,.54,1.1,.3*(-1)**j) for j,f in enumerate((329.6,493.9,659.3,784,987.8))]
    a=C['porque'];pad(a,C['limpa']+.03,[61.7,123.5,185,246.9],1.05);[K(a+.14+.34*j,f,.40,.9,.3*(-1)**j) for j,f in enumerate((587.3,740,659.3,493.9)) if a+.14+.34*j<C['limpa']-.05]
    a=C['limpa'];pad(a,W(8,4)-.02,[82.4,123.5,164.8,246.9],1.10);a=W(8,4)-.03;pad(a,C['faco']+.03,[98,146.8,196,246.9,293.7,392,493.9],1.8);[K(a+.02+.06*j,f,.58-.015*j,1.3,.35*(-1)**j) for j,f in enumerate((587.3,784,987.8,1174.7,1568,1976))]
    a=C['faco'];pad(a,C['janela']+.03,[55,110,164.8,220,277.2],1.05);[K(a+.14+.30*j,f,.42,.9,.3*(-1)**j) for j,f in enumerate((659.3,740,880)) if a+.14+.30*j<C['janela']-.05]
    a=C['janela'];pad(a,C['agradece']+.03,[73.4,146.8,220,293.7,370],1.10);arp(a+.10,C['agradece'],(587.3,740,880,740),.295,.42,.9)
    a=C['agradece'];pad(a,C['volta']+.03,[98,146.8,196,246.9,293.7,392],1.45);arp(a+.10,C['volta'],(784,987.8,1174.7,987.8),.295,.46,1.0)
    a=C['volta'];pad(a,W(12,4)-.10,[61.7,123.5,185,246.9,293.7],1.05);[K(a+.14+.32*j,f,.40,.9,.3*(-1)**j) for j,f in enumerate((740,587.3,493.9,587.3)) if a+.14+.32*j<W(12,4)-.15];a=W(12,4)-.12;pad(a,C['medico']+.03,[82.4,164.8,196,246.9],1.05)
    a=C['medico'];pad(a,C['fe']+.03,[55,110,164.8,220,277.2,329.6],1.35);[K(a+.04+.11*j,f,.50,1.0,.3*(-1)**j) for j,f in enumerate((440,554.4,659.3,880,1108.7))]
    a=C['fe'];pad(a,C['fim']-.06,[36.7,73.4,110,146.8,220,293.7,370,440],1.6);arp(a+.06,C['fim']-.20,(587.3,740,880,1174.7,1480,1174.7,880,740),.185,.52,1.1)
    a=C['fim'];pad(a+.06,P.D-.10,[98,146.8,196,246.9,293.7,392],1.20);G_=(392,493.9,587.3,784,659.3,784,987.8,784);[K(a+.12+.236*j,G_[j%8],.56 if j%4==0 else .44,.7,.3*(-1)**j) for j in range(60) if a+.12+.236*j<P.D-.40]
    return y
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.02,'TUM',.8),(C['terreiro']+.05,'TUM',.7),(C['exu']-.02,'TUM',.75),(C['gira']+.04,'TUM',.9),(C['susto']+.02,'TUM',.8),(W(4,1)-.05,'TUM',1.0),(C['segue']+.04,'TUM',.6),(C['cachimbo']+.04,'TUM',.8),(C['charuto']+.04,'TUM',.8),(W(8,4)-.03,'TUM',.8),(W(10)-.05,'TUM',.8),(W(11)-.05,'TUM',.8),(W(12)-.05,'TUM',.8),(C['fe']+.04,'TUM',.8),(C['fim']+.10,'TUM',.7)):golpe(y,t,g,v)
    ritmo(y,.12,C['ninguem']-.10,.26);ritmo(y,C['exu']+.16,C['susto']-.10,.32);ritmo(y,C['segue']+.10,C['porque']-.10,.30);ritmo(y,C['limpa']+.10,C['faco']-.10,.28);ritmo(y,C['fim']+.14,P.D-.10,.36);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    m(0,'carimbo',-13);x(.02,'sopro_',-18,d=1.0);[x(v,'pop',-15,k=k%4) for k,v in enumerate((.16,.32,.48,.64))]
    c=C['ninguem'];x(c+.06,'pop',-16,k=1);x(c,'vento',-18,d=1.6);m(c-.03,'zunido',-21,d=.15)
    c=C['quem'];x(c-.02,'sopro_',-15,d=1.0);x(c+.10,'coracao',-15)
    m(C['terreiro']-.03,'zunido',-21,d=.15)
    c=C['exu'];x(c-.26,'sopro_',-15,d=.38);x(E(2,4)+.03,'w_brilho',-17,d=.9,fi=.05,fo=.5);m(E(2,4)+.02,'carimbo',-15)
    c=C['gira'];x(c-.02,'sopro_',-14,d=.9);x(c+.05,'w_tecido',-15,d=.8,fo=.3);m(c+.02,'carimbo',-15);[x(c+.45+.09*k,'plim',-20,k=k) for k in range(4)]
    c=C['susto'];x(c+.02,'coracao',-13);x(E(3)+.05,'coracao',-15)
    a=W(4,1)-.05;x(a,'ceu',-15,d=2.0);x(a+.02,'w_brilho',-15,d=1.8,fi=.08,fo=.8);x(a+.10,'grilos',-22) if 'grilos' in PR else None;x(C['nao']+.05,'vento',-22,d=1.0)
    m(P.APERTA-.34,'zunido',-19,d=.20);x(P.APERTA-.02,'clique_',-11);x(P.APERTA+.02,'tlim',-13,k=2);[x(P.APERTA+.06+.05*k,'plim',-21,k=k) for k in range(5)]
    for n in('cachimbo','charuto'):c=C[n];x(c-.02,'sopro_',-15,d=.9);m(c+.10,'carimbo',-15)
    x(C['charuto']+.10,'folhas_',-17,d=.6);x(C['charuto']+.80,'folhas_',-19,d=.5,k=1)
    m(C['porque']-.03,'zunido',-21,d=.16);x(C['porque']+.05,'sopro_',-19,d=1.2)
    a=W(8,2)-.10;x(a,'sopro_',-11,d=1.3);x(a+.10,'vento',-17,d=1.4);b=W(8,4)-.03;x(b,'w_brilho',-13,d=1.4,fi=.05,fo=.7);x(b+.05,'tlim',-16,k=3);x(b+.10,'ceu',-18,d=1.4)
    m(C['faco']-.03,'zunido',-21,d=.16)
    x(W(10)-.05,'passo_',-13,k=0);x(W(10,1)-.05,'vento',-18,d=2.4);x(W(10,1)+.10,'grilos',-20) if 'grilos' in PR else None;m(W(10,4)-.10,'zunido',-19,d=.24)
    x(W(11)-.05,'passo_',-13,k=1);a=W(11,1)-.10;x(a,'w_brilho',-15,d=1.8,fi=.08,fo=.8);x(a+.05,'ceu',-17,d=1.8)
    x(W(12)-.05,'passo_',-13,k=2);x(W(12,1)-.05,'sopro_',-20,d=1.0);a=W(12,4)-.14;x(a,'folha_',-14);[x(a+.15+.085*k,'pop',-19,k=k%4) for k in range(12)]
    c=C['medico'];m(c-.03,'zunido',-19,d=.18);x(c+.30,'pop',-17,k=2);x(c+.62,'tlim',-15,k=1)
    c=C['fe'];x(c,'w_brilho',-19,d=2.2,fi=.08,fo=.9);h0=W(13)-.12;h1=W(13,3);[x(h0+(h1-h0)*k/9,'plim',-21,k=k%5) for k in range(10)];a=W(13,3)-.10;[x(a+v,'coracao',-16) for v in(.10,.96)];x(a+.12,'w_sino',-20,d=1.6,fo=1.1)
    c=C['fim'];m(c+.02,'zunido',-17,d=.18);m(c+.16,'carimbo',-14);m(c+2.86,'zunido',-19,d=.16);x(c+2.98,'pop',-16,k=1)
    x(P.D-.62,'sopro_',-13,d=.62);m(P.D-.44,'zunido',-17,d=.32);return M,X
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((E(2,2)+.06,C['exu']-.02),(E(3)+.12,W(4,1)-.06),(C['fim']-.12,C['fim']+.05)):r=n_(.10);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes de Exu, no não, e antes da pergunta final\n"+_f[_z:]
_f=_f.replace("C['areia']","C['fim']").replace("_g=W(3,3)-.06;","_g=C['exu']+.02;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-8.5+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.0+rv-act(mu))")
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import patch_som;_f=patch_som.troca(_f,P,fina=False);exec(_f)
