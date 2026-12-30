# som de "5 erros na virada": festa, freio, fofoca que sobe a cada erro, silêncio, chave no cadeado, a risada do Tranca Rua e a lista
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_erros as P');exec(_b)
_bn=open(SC+'banho/som_banho.py',encoding='utf8').read();_wb=open(SC+'branco/som_branco.py',encoding='utf8').read();_cp=open(SC+'copo/som_copo.py',encoding='utf8').read()
def _traz(src,n):i=src.index('@som\ndef '+n+'(');j=src.find('@som',i+4);k=src.find('\ndef ',i+6);k=k if k>0 else len(src);j=j if j>0 else len(src);exec(src[i:min(j,k)],globals())
for _n in('clique_','tampa_','folhas_'):_traz(_bn,_n)
for _n in('folha_','apito'):_traz(_wb,_n)
_traz(_cp,'errado')
def _wav(arq,ganho=1.): # som gravado: mono, sem o começo mudo
    r=subprocess.run(['ffmpeg','-v','error','-i',arq,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout;x=np.frombuffer(r,'<f4').copy();i=int(np.argmax(np.abs(x)>.02*np.abs(x).max()));return x[max(0,i-int(.004*SR)):]*ganho/np.abs(x).max()
BX={k:_wav(f'{o}/sons-baixados/{k}.wav') for k in('galinha','vidro1','vidro2','vidro3','cava','msg','tranca')};RISO=_wav(SC+'vozes/biblioteca/tranca-rua.wav')
@som
def baixado(n,a=0.,d=None,fi=.004,fo=.08):
    x=(RISO if n=='riso' else BX[n])[n_(a):];x=x[:n_(d)].copy() if d else x.copy();i,j=max(1,n_(fi)),max(1,n_(fo));x[:i]*=np.linspace(0,1,i)[:len(x[:i])];x[-j:]*=np.linspace(1,0,j)[-len(x[-j:]):];return x
@som
def lata(): # lata de lixo
    t=tt(1.1);r=np.random.default_rng(14);y=sum(a*np.sin(2*math.pi*f*t+r.random()*6)*np.exp(-t/q) for f,a,q in((262,.60,.12),(417,.50,.16),(698,.42,.14),(1130,.34,.12),(1860,.22,.08),(2950,.12,.05)))*np.minimum(1,t/.001);return sala(soma((0,y),(0,env(filtro(ruido(.06),300,4200),.0004,.012)*1.7),(0,env(glis([140,60],.2),.001,.05)*1.8),(.09,y[:n_(.6)]*.45),(.17,y[:n_(.4)]*.22)),.20)
@som
def xiu(d=.34):t=tt(d);return filtro(ruido(d),2300,8200)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.14)**1.2
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');y1=np.zeros_like(y);A=lambda t,s,g,p=0,**k:poe_(y1,max(0,t),PR[s](**k),g,p);K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    pad(0,C['nada']-.02,[98,146.8,196,246.9,293.7],.95);[K(.06+.18*j,f,.62,.6,.3*(-1)**j) for j,f in enumerate((392,493.9,587.3,784,587.3,784,987.8,1174.7)) if .06+.18*j<C['nada']-.08] # festa
    def fofoca(a,z,base,g=.62,passo=.19): # passinho de fofoca, meio tom acima a cada erro
        for j,t in enumerate(np.arange(a+.04,z-.06,passo)):A(t,'pizz',g if j%2==0 else g*.68,.3*(-1)**j,f=base*2**((0,3,7,3,1,5,8,5)[j%8]/12),d=.12)
    b=293.7;fofoca(C['cinco'],P.W(3,2)-.10,b);fofoca(C['ceia'],P.TROCA-.04,b*2**(1/12));fofoca(C['velas'],W(7,3)-.08,b*2**(2/12));fofoca(C['postei'],W(9)-.02,b*2**(3/12));a=C['conta'];pad(a,C['quinto']+.06,[51.9,103.8,155.6,207.7,246.9],.80);[K(a+.10+.24*j,f,.40,.6,.3*(-1)**j) for j,f in enumerate((622.3,740,830.6,740,622.3))]
    a=C['quinto'];[A(a+.05+.10*j,'pizz',.46+.05*j,.3*(-1)**j,f=293.7*2**(j/12),d=.08) for j in range(8) if a+.05+.1*j<C['segue']-.05]
    a=C['segue'];pad(a,C['todos']+.06,[73.4,110,146.8,220,293.7,370],1.15);M_=(587.3,740,880,1174.7,1108.7,880,987.8,740);[K(a+.04+.19*j,M_[j%8],.62,.6,.3*(-1)**j) for j in range(40) if a+.04+.19*j<C['todos']-.08]
    a=C['todos'];pad(a,C['oi']+.05,[46.2,92.5,138.6,185,220],1.05);[A(a+.10+.40*j,'pizz',.55,0,f=(185,196,185,174.6)[j%4],d=.2) for j in range(4)]
    a=C['oi'];[K(a+.06+.17*j,f,.52,.45,.3*(-1)**j) for j,f in enumerate((784,987.8,880,1174.7,987.8,1318.5,1174.7,1568)) if a+.06+.17*j<C['tranca']-.10] # inocente
    a=C['porta'];pad(a,C['apaguei']-.02,[41.2,61.7,82.4,123.5,164.8],1.35);[K(t,f,.36,1.2,p) for t,f,p in((a+.10,329.6,-.3),(a+.86,311.1,.3),(C['abrir']+.10,246.9,-.2))]
    a=C['apaguei'];fofoca(a,C['manda']-.02,b*2**(5/12),.66,.12);a=C['manda'];pad(a,P.D-.30,[98,146.8,196,246.9,293.7,392],1.10);G_=(392,493.9,587.3,784,659.3,784,987.8,784);[K(a+.04+.19*j,G_[j%8],.60 if j%4==0 else .46,.6,.3*(-1)**j) for j in range(60) if a+.04+.19*j<P.D-.40]
    ac=lambda q:db(q[np.abs(q).max(1)>.02*np.abs(q).max()]);return y+y1*10**((ac(y)-ac(y1)+1.5)/20) # o passinho no mesmo volume do resto
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32');golpe(y,W(1)-.02,'TUM',.8);a=W(1,2)-.04;golpe(y,a,'TUM',1.0);golpe(y,a+.02,'TA',.6)
    for t,g,v in((C['copo']+.05,'TUM',.6),(P.LIXO,'TUM',.8),(C['cisca']+.05,'TUM',.6),(P.TROCA+.2,'TA',.5),(C['janeiro']+.05,'TUM',.6),(W(7,3)-.02,'TUM',.8),(W(9)+.06,'TUM',.95),(C['todos']+.05,'TUM',.9),(C['porta']+.02,'TUM',1.0),(C['porta']+.72,'TUM',.55),(C['abrir']+.05,'TUM',.7),(P.RI-.02,'TUM',.9),(W(17,5)-.05,'TUM',.8)):golpe(y,t,g,v)
    ritmo(y,C['segue']+.02,C['todos']-.05,.34);ritmo(y,C['manda']+.02,C['fim'],.40);ritmo(y,C['fim'],P.D-.04,.55);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    m(.01,'carimbo',-11);x(.10,'tlim',-15,k=1);x(.72,'tlim',-19,k=2);x(W(0,2),'certo',-20)
    a=W(1)-.06;x(a,'risca_',-8,d=.26);m(a,'peso',-12);a=W(1,2)-.04;m(a,'carimbo',-8);m(a,'peso',-9);c=C['cinco'];m(c-.03,'zunido',-14,d=.14);x(c+.02,'pop',-12,k=3)
    c=C['copo'];m(c-.02,'zunido',-16,d=.12);m(c+.05,'carimbo',-11);a=W(3,1)+.06;x(a,'baixado',-11,n='vidro3',d=.34,fo=.16);x(a+.01,'tlim',-15,k=0);a=P.LIXO;m(a-.20,'zunido',-14,d=.2);x(a,'lata',-7);x(a+.01,'baixado',-9,n='vidro2',d=1.0,fo=.4)
    c=C['ceia'];m(c-.02,'zunido',-16,d=.12);x(c+.10,'plim',-14,k=1);x(c+.22,'plim',-16,k=3);x(c+.1,'frita',-27,d=1.1)
    c=C['cisca'];m(c+.05,'carimbo',-11);x(c+.02,'baixado',-10,n='galinha',d=1.15,fo=.2)
    for k in range(6):
        t=W(5,0)-.02+.30*k
        if t<C['troca']+.05:x(t,'baixado',-15,n='cava',d=.24,fo=.12);x(t+.02,'folhas_',-18,d=.2,k=k)
    x(W(5,1)-.02,'pop',-13,k=1);a=P.TROCA;m(a-.05,'zunido',-11,d=.24);x(a+.18,'certo',-14);m(a+.20,'carimbo',-14)
    b=W(6,1)-.06;[x(b+.045*k,'pop',-15+.3*k,k=k%5) for k in range(7)];x(b,'folhas_',-18,d=.5,k=2);m(b+.10,'carimbo',-14)
    c=C['janeiro'];m(c-.02,'zunido',-16,d=.12);m(c+.05,'carimbo',-11);x(c+.03,'folha_',-12,k=1);b=W(7,3)-.02;m(b,'carimbo',-7);m(b,'peso',-10);x(b+.10,'errado',-14)
    c=C['postei'];m(c-.02,'zunido',-16,d=.12);[x(c+.12+.17*k,'pop',-16,k=k%5) for k in range(7) if c+.12+.17*k<C['apaga']-.06];x(c+.08,'baixado',-13,n='msg');c=C['apaga'];m(c+.04,'carimbo',-12);a=W(9)+.06;m(a,'carimbo',-6);m(a,'peso',-8);x(a+.02,'risca_',-14,d=.2)
    x(C['conta']+.0,'xiu',-19,d=.30);c=C['quinto'];m(c+.06,'carimbo',-11);x(W(10,2)-.02,'pop',-13,k=4)
    c=C['segue'];m(c-.02,'zunido',-14,d=.16);a=P.APERTA;x(a-.40,'folhas_',-20,d=.3,k=3);x(a,'clique_',-7);x(a+.05,'certo',-10);x(a+.06,'w_brilho',-15,d=1.0,fi=.03,fo=.5)
    c=C['todos'];m(c+.05,'carimbo',-9);m(c+.05,'peso',-10);c=C['oi'];m(c-.02,'zunido',-16,d=.12);x(W(14,3)-.05,'baixado',-9,n='msg')
    a=C['tranca'];x(a+.02,'folhas_',-22,d=.2,k=1);x(a+.24,'clique_',-8);x(a+.26,'baixado',-9,n='tranca',a=.0,d=.55,fo=.2);x(a+.38,'lata',-15)
    c=C['porta'];m(c,'peso',-7);x(c+.02,'w_sino',-17,d=1.8,fo=1.0);x(c,'vento',-22,d=C['apaguei']-c);x(W(15,6)-.10,'folhas_',-21,d=.4,k=4);x(P.RI-.02,'baixado',-4,n='riso',d=C['apaguei']-P.RI+.16,fo=.30)
    c=C['apaguei'];m(c-.02,'zunido',-13,d=.12);x(c+.06,'pop',-9,k=5);x(c+.07,'folhas_',-13,d=.3,k=5);c=C['manda'];m(c-.02,'zunido',-14,d=.5);m(W(17,5)-.05,'carimbo',-8)
    c=C['fim'];x(c,'folha_',-10,k=2);m(c+.16,'carimbo',-9);m(c+.62,'carimbo',-10);[x(c+.70+.46*k,'pop',-15,k=k%5) for k in range(9) if c+.70+.46*k<P.D-.45];m(P.D-.42,'zunido',-14,d=.30);return M,X
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((W(1)-.08,C['cinco']-.02),(P.LIXO-.10,C['ceia']-.02),(P.TROCA-.10,C['velas']-.02),(W(9)-.02,C['conta']-.02),(C['tranca']-.06,C['porta']-.02)):r=n_(.05);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes e depois da frase forte\n"+_f[_z:]
_f=_f.replace("C['areia']","C['manda']").replace("_g=W(3,3)-.06;","_g=W(1,2)-.04;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-7.0+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.5+rv-act(mu))");exec(_f)
