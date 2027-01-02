# som de "Seu copo amanheceu turvo?": o vidro, a sombra que desce na água, a torneira, a esponja, os dias da semana, o sal e a cantiga de quem ensinou
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_turvo as P');exec(_b)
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
    toca=lambda a,L,p,g,d=1.1:[K(a+p*j,f,g-.015*j,d,.35*(-1)**j) for j,f in enumerate(L)]
    pad(0,C['calma']+.02,[73.4,110,146.8,174.6,220,293.7],1.25);arp(.04,C['calma']-.03,(587.3,698.5,880,1046.5,880,698.5),.225,.52,.8)
    a=C['calma'];pad(a,C['castigo']+.03,[58.3,116.5,174.6,233.1,293.7],1.10);K(a+.10,587.3,.42,1.0)
    a=C['castigo'];pad(a,W(1,2)-.02,[55,110,164.8,207.7],1.15);b=W(1,2)-.03;pad(b,C['sera']+.03,[73.4,146.8,220,293.7,370],1.50);toca(b+.02,(293.7,370,440,587.3,740),.07,.56)
    a=C['sera'];pad(a,C['antigos']+.03,[61.7,123.5,185,246.9],1.0);K(a+.20,740,.42,.9);K(a+.52,659.3,.40,.9)
    a=C['antigos'];pad(a,C['peso']+.03,[55,82.4,110,164.8,220],1.25);[K(a+.10+.30*j,f,.52,1.0,.3*(-1)**j) for j,f in enumerate((659.3,523.3,587.3,440,493.9))]
    a=C['peso'];pad(a,E(3,8)+.12,[55,58.3,82.4,110],1.20);[K(a+.10+.24*j,f,.42,.7,.35*(-1)**j) for j,f in enumerate((622.3,587.3,523.3,466.2,440,415.3))]
    a=W(3,10)-.05;pad(a,C['segue']+.03,[36.7,73.4,110,146.8,220,293.7,370,440],2.0);toca(a+.02,(293.7,370,440,587.3,740,880,1174.7),.08,.62,1.4)
    a=C['segue'];pad(a,C['faco']+.03,[73.4,146.8,220,293.7,370,440],1.40);arp(a+.06,P.APERTA,(587.3,740,880,740),.236,.52,.8);toca(P.APERTA+.02,(587.3,740,880,1174.7),.07,.62,1.0);arp(P.APERTA+.50,C['faco']-.02,(587.3,740,880,740),.236,.46,.8)
    a=C['faco'];pad(a,C['joga']+.03,[61.7,123.5,185,246.9],1.05);[K(a+.14+.34*j,f,.40,.9,.3*(-1)**j) for j,f in enumerate((587.3,740,659.3)) if a+.14+.34*j<C['joga']-.05]
    a=C['joga'];pad(a,C['agradece']+.03,[73.4,146.8,220,293.7,370],1.10);arp(a+.10,C['agradece'],(587.3,740,880,740),.295,.42,.9)
    a=C['agradece'];pad(a,C['lava']+.03,[98,146.8,196,246.9,293.7,392],1.50);arp(a+.10,C['lava'],(784,987.8,1174.7,987.8,1318.5,1174.7),.265,.48,1.1)
    a=C['lava'];pad(a,C['separa']+.03,[73.4,146.8,220,293.7,370],1.10);arp(a+.10,C['separa'],(880,740,587.3,740),.295,.42,.9)
    a=C['separa'];pad(a,C['toda']+.03,[98,196,246.9,293.7,392],1.40);toca(W(8,7)-.04,(587.3,784,987.8,1174.7,1568),.07,.56,1.2)
    a=C['toda'];pad(a,C['semana']+.03,[61.7,123.5,185,246.9],1.0)
    a=C['semana'];pad(a,C['fino']+.03,[73.4,146.8,220,293.7,370],1.40);toca(W(10,1)+.05,(587.3,740,880,1174.7),.08,.56,1.1)
    a=C['fino'];pad(a,C['grosso']+.03,[61.7,123.5,185,246.9],1.05);[K(a+.14+.34*j,f,.40,.9,.3*(-1)**j) for j,f in enumerate((587.3,740,659.3)) if a+.14+.34*j<C['grosso']-.05]
    a=C['grosso'];pad(a,W(12,4)-.05,[55,110,164.8,220],1.15);b=W(12,4)-.06;pad(b,C['quem']-.10,[49,98,146.8,196,246.9,293.7,392],1.85);toca(b+.02,(392,493.9,587.3,784,987.8,1174.7),.07,.60,1.3)
    a=C['quem'];pad(a+.10,C['fim']+.03,[82.4,164.8,246.9,329.6],1.20);[K(a+.20+.30*j,f,.44,1.0,.3*(-1)**j) for j,f in enumerate((659.3,784,740,659.3,587.3,659.3)) if a+.20+.30*j<C['fim']-.05]
    a=C['fim'];pad(a+.06,P.D-.10,[98,146.8,196,246.9,293.7,392],1.25);G_=(392,493.9,587.3,784,659.3,587.3,493.9,587.3);[K(a+.12+.295*j,G_[j%8],.58 if j%4==0 else .46,.9,.3*(-1)**j) for j in range(60) if a+.12+.295*j<P.D-.40]
    return y
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.02,'TUM',.8),(C['calma']+.02,'TUM',.7),(W(1,2)-.10,'TUM',.7),(C['antigos']+.04,'TUM',.7),(W(3,9)-.10,'TUM',.8),(C['segue']+.04,'TUM',.6),(W(6)-.12,'TUM',.6),(W(7)-.12,'TUM',.6),(W(8)-.12,'TUM',.6),(W(10)-.06,'TUM',.8),(W(12,4)-.08,'TUM',.8),(W(13)-.08,'TUM',.7),(C['fim']+.06,'TUM',.7)):golpe(y,t,g,v)
    ritmo(y,.12,C['calma']-.10,.26);ritmo(y,C['segue']+.10,C['faco']-.10,.30);ritmo(y,C['joga']+.10,C['toda']-.10,.26);ritmo(y,C['semana']+.10,C['fino']-.10,.28);ritmo(y,C['fim']+.14,P.D-.10,.34);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k)) if s in PR else print('falta',s)
    m(0,'carimbo',-13);x(.05,'toc',-14);x(.10,'w_bolhas',-20,d=1.5)
    m(C['calma']-.03,'zunido',-21,d=.15)
    c=C['castigo'];m(c+.02,'carimbo',-17);x(c+.02,'vento',-23,d=.5);x(W(1,2)-.10,'risca_',-18);x(E(1,4)+.02,'w_brilho',-18,d=.7,fi=.04,fo=.4)
    c=C['sera'];m(c-.03,'zunido',-21,d=.15);x(c+.12,'pop',-17,k=1)
    c=C['antigos'];x(c+.03,'folha_',-13);x(c+.05,'toc',-20);x(c+.22,'folha_',-13);m(c+.42,'carimbo',-24)
    c=C['peso'];x(c,'vento',-17,d=1.6);x(c+.05,'grilos',-26);x(c+.35,'gota',-17);x(W(3,8)-.30,'w_bolhas',-17,d=.9)
    a=W(3,10)-.05;x(a,'ceu',-15,d=1.6);x(a+.02,'w_brilho',-16,d=1.4,fi=.06,fo=.8)
    m(P.APERTA-.34,'zunido',-19,d=.20);x(P.APERTA-.02,'clique_',-11);x(P.APERTA+.02,'tlim',-13,k=2);[x(P.APERTA+.06+.05*k,'plim',-21,k=k) for k in range(5)]
    c=C['faco'];m(c-.03,'zunido',-21,d=.16);x(c+.04,'toc',-15);x(W(5,4),'pop',-19,k=2)
    c=C['joga'];x(W(6)-.10,'passo_',-19,k=0);x(c,'w_torneira2',-26,d=C['agradece']-c,fi=.05,fo=.12);x(W(6,1)+.25,'derrama_',-15)
    c=C['agradece'];x(W(7)-.10,'passo_',-19,k=1);x(c,'grilos',-22);x(c+.75,'ceu',-17,d=1.2);x(c+1.05,'passaro',-19)
    c=C['lava'];x(W(8)-.10,'passo_',-19,k=2);x(c,'w_torneira2',-26,d=C['separa']-c,fi=.05,fo=.12);[x(W(8,1)+.21*k,'esfrega_',-15,k=k) for k in range(4)];[x(W(8,1)+.10+.17*k,'pop',-24,k=k%4) for k in range(5)]
    c=C['separa'];x(c+.02,'toc',-14);a=W(8,7)-.06;m(a-.02,'zunido',-18,d=.26);x(a+.10,'folha_',-15);x(a+.16,'tlim',-15,k=1);x(a+.12,'w_brilho',-18,d=1.0,fi=.05,fo=.5)
    m(C['toda']-.03,'zunido',-21,d=.16);a=W(9,1)-.10;[x(a+.075*k,'pop',-19,k=k%4) for k in range(7)]
    a=W(10,1)-.05;m(a-.02,'zunido',-18,d=.2);x(a+.02,'risca_',-15);x(E(10,1)+.02,'tlim',-15,k=2);m(W(10,2)-.04,'carimbo',-19)
    c=C['fino'];x(c+.16,'toc',-13);x(c+.24,'chacoalha',-19);x(W(11,2)-.04,'pop',-19,k=1)
    c=C['grosso'];x(c+.02,'grilos',-26);a=W(12,4)-.06;x(a-.75,'sal_',-19,d=1.0,n=46);x(E(12)+.03,'w_brilho',-14,d=1.2,fi=.04,fo=.7);x(E(12)+.05,'w_sino',-18,d=1.3,fo=1.0);m(a,'carimbo',-19)
    m(C['quem']+.04,'zunido',-21,d=.16);m(W(13,2)-.04,'carimbo',-17)
    c=C['fim'];m(c+.02,'zunido',-17,d=.18);m(c+.12,'carimbo',-16);m(E(13,8)+.02,'carimbo',-18);m(E(13)+.03,'carimbo',-17);x(E(13)+.55,'pop',-16,k=1)
    m(P.D-.36,'zunido',-18,d=.28);return M,X
@som
def sal_(d=1.5,n=80): # punhado de sal: grão no vidro e na água
    r=np.random.default_rng(12);L=[]
    for k in range(n):
        a=d*r.random()**.85;s=.35+.65*r.random();L.append((a,env(filtro(ruido(.02),3200,11000),.0004,.004)*s*.9))
        if k%3==0:f=2400+2600*r.random();L.append((a+.02,env(np.sin(2*math.pi*f*tt(.05)),.0005,.012)*s*.45))
    return soma(*L)
@som
def esfrega_(k=0): # esponja molhada no vidro
    d=.17;x_=filtro(ruido(d),900,5200);t=np.linspace(0,1,len(x_));return x_*np.sin(math.pi*t)**1.4*(.8 if k%2 else 1)+.22*np.sin(2*math.pi*(1500+(420 if k%2 else -300)*t)*tt(d)[:len(x_)])*np.sin(math.pi*t)**2
_w['torneira2']=_le('/tmp/claude-0/s/549310663634/scratchpad/copo/efeitos/m/torneira2.wav');PR['w_torneira2']=lambda a=0,d=None,fi=.02,fo=.15:som_('torneira2',a,d,fi,fo)
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((E(1)+.10,C['sera']-.02),(E(3,8)+.14,W(3,9)-.04),(E(12)+.52,W(13)-.10)):r=n_(.10);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio depois de castigo, antes do e-não-em-você e antes da pergunta final\n"+_f[_z:]
_f=_f.replace("C['areia']","C['fim']").replace("_g=W(3,3)-.06;","_g=W(3,10)-.03;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-8.5+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.0+rv-act(mu))")
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import patch_som;_f=patch_som.troca(_f,P,fina=False);exec(_f)
