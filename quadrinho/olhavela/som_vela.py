# som de "Olha bem pra essa vela": a chama que sobe e desce, a cera, o vento, a janela que bate, o sopro que apaga, o silêncio, o fósforo e a luz que volta
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_vela as P');exec(_b)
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
if os.environ.get('VER'):
    import inspect
    for k,v in sorted(PR.items()):
        try:print(k,str(inspect.signature(v)))
        except Exception:print(k,'?')
    sys.exit()
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    arp=lambda a,z,F,p,g,d=.8:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(99) if a+p*j<z-.03]
    pad(0,C['alta']+.06,[73.4,146.8,220,261.6,349.2],1.20);arp(.10,C['quantas']-.05,(587.3,698.5,880,698.5),.295,.44,.9);arp(C['quantas']+.05,C['alta']-.06,(587.3,698.5,880,1046.5),.236,.50,.8)
    a=C['alta'];pad(a+.18,C['sobe']+.02,[87.3,174.6,220,261.6,349.2,440],1.55);[K(a+.26+.07*j,f,.56-.02*j,1.2,.35*(-1)**j) for j,f in enumerate((440,523.3,698.5,880,1046.5))];arp(C['leem']+.10,C['sobe']-.05,(523.3,698.5,880,698.5),.295,.42,.9)
    a=C['sobe'];pad(a,C['volta']+.02,[73.4,146.8,220,233.1],1.10);[K(v,f,.50,.8,.3*(-1)**j) for j,(v,f) in enumerate(((SO,587.3),(SO+.10,698.5),(SO+.20,880),(DE,698.5),(DE+.10,587.3),(DE+.20,440)))];[K(v+.02,f,.48,.7,.3*(-1)**j) for j,(v,f) in enumerate(zip(BAL,(698.5,932.3,1174.7)))]
    a=W(2,7)-.02;pad(a,C['segue']+.02,[87.3,174.6,261.6,349.2,440],1.40);arp(a+.04,C['segue'],(698.5,880,1046.5,1396.9),.236,.46,1.0)
    a=C['segue'];pad(a,C['chorou']+.02,[73.4,146.8,220,293.7,370,440],1.45);arp(a+.06,P.APERTA,(587.3,740,880,740),.236,.52,.8);[K(P.APERTA+.02+.07*j,f,.62,1.0,.35*(-1)**j) for j,f in enumerate((587.3,740,880,1174.7))];arp(P.APERTA+.55,C['chorou']-.05,(587.3,740,880,740),.236,.44,.8)
    a=C['chorou'];pad(a,C['reza']+.02,[58.3,116.5,174.6,220,293.7],1.20);[K(a+.22+.22*j,f,.46,1.1,.3*(-1)**j) for j,f in enumerate((880,698.5,587.3,466.2,440,349.2,440,466.2)) if a+.22+.22*j<C['reza']-.06]
    a=C['reza'];pad(a,C['dancou']+.02,[87.3,174.6,261.6,349.2,440,523.3],1.50);arp(a+.06,C['dancou']-.04,(523.3,698.5,880,1046.5),.236,.44,1.0)
    a=C['dancou'];pad(a,FE+.02,[73.4,146.8,155.6,220],1.15);[K(a+.14+.15*j,f,.44,.5,.35*(-1)**j) for j,f in enumerate((880,932.3,880,932.3,880,1046.5,932.3,880,932.3,880,932.3)) if a+.14+.15*j<FE-.10]
    a=C['cade'];pad(a+.02,C['apaga'],[73.4,110,146.8,174.6],1.05);[K(a+1.0+.36*j,f,.34,1.2,.3*(-1)**j) for j,f in enumerate((587.3,523.3,440)) if a+1.0+.36*j<C['apaga']-.1]
    a=C['pedido'];pad(a,C['acende']-.02,[58.3,116.5,174.6,233.1,293.7,349.2,466.2],1.80);arp(a+.05,W(7,6)-.08,(698.5,932.3,1174.7,1396.9),.165,.44,1.1);a=W(7,6)-.05;[K(a+.05*j,f,.62-.03*j,1.4,.35*(-1)**j) for j,f in enumerate((466.2,587.3,698.5,932.3,1174.7))]
    a=PE_;pad(a,C['fim']+.04,[87.3,174.6,261.6,349.2,440,523.3],1.85);[K(a+.03+.07*j,f,.62-.02*j,1.2,.35*(-1)**j) for j,f in enumerate((349.2,440,523.3,698.5,880,1046.5))];arp(W(8,3)-.05,C['fim']-.03,(523.3,698.5,880,1046.5),.236,.46,.9)
    a=C['fim'];pad(a,P.D-.10,[73.4,146.8,220,261.6,349.2,440],1.30);G_=(587.3,698.5,880,1046.5,880,698.5,1174.7,1046.5);[K(a+.04+.236*j,G_[j%8],.56 if j%4==0 else .44,.7,.3*(-1)**j) for j in range(60) if a+.04+.236*j<P.D-.40]
    return y
SO,DE=W(2,0)-.10,W(2,1)-.06;BAL=(W(2,3)-.10,W(2,4)-.04,W(2,6)-.08);FE,PU,RI,PE_=P.FECHA,P.PUF,P.RISCA,P.PEGA
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.02,'TUM',.6),(C['alta']+.22,'TUM',.9),(W(1,7)-.06,'TUM',.7),(DE+.10,'TUM',.8),(C['segue']+.04,'TUM',.6),(C['chorou']+.16,'TUM',.8),(W(4,2)-.06,'TUM',.7),(C['dancou']+.08,'TUM',.8),(FE,'TUM',1.0),(PU+.04,'TUM',.9),(W(7,6)-.05,'TUM',1.0),(PE_+.02,'TUM',1.0),(C['fim']+.02,'TUM',.7)):golpe(y,t,g,v)
    ritmo(y,.12,C['alta']-.10,.32);ritmo(y,C['segue']+.10,C['chorou']-.10,.30);ritmo(y,PE_+.60,C['fim']-.05,.28);ritmo(y,C['fim']+.05,P.D-.10,.36);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    m(0,'carimbo',-13);x(.02,'chama_',-21,d=2.6);x(.04,'w_brilho',-20,d=1.1,fi=.05,fo=.5);[x(W(0,5)+.16*k,'pop',-20,k=k) for k in range(4)]
    a=C['alta']+.24;x(a-.05,'w_surge',-15,d=.9,fi=.05,fo=.4);x(a+.02,'w_brilho',-16,d=1.2,fi=.05,fo=.6);x(a+.04,'tlim',-15,k=2);x(C['leem']+.02,'folha_',-17);m(W(1,7)-.06,'carimbo',-11);x(W(1,7)+.02,'certo',-19) if 'certo' in PR else None
    x(SO,'cresce',-15);x(SO+.05,'tlim',-17,k=1);x(DE,'encolhe',-15);[x(v,'pop',-15,k=k) for k,v in enumerate(BAL)];x(BAL[0]+.05,'bip',-20);x(BAL[1]+.06,'toc',-15);x(BAL[1]+.28,'toc',-18);x(BAL[2]+.04,'folha_',-18)
    a=W(2,7)-.02;x(a-.12,'pop',-19,k=3);x(E(2,9)+.02,'w_brilho',-17,d=.9,fi=.06,fo=.5);x(E(2,9)+.02,'tlim',-18,k=2) # nada em cima de "volta pro pedido"
    m(P.APERTA-.34,'zunido',-19,d=.20);x(P.APERTA-.02,'clique_',-11);x(P.APERTA+.02,'tlim',-13,k=2);[x(P.APERTA+.06+.05*k,'plim',-21,k=k) for k in range(5)]
    a=C['chorou']+.18;x(a,'tlim',-16,k=1);[x(a+v,'gota',-13-k) for k,v in enumerate((.04,.34,.72,1.02))];x(C['dificil']+.02,'folha_',-17);m(W(4,2)-.06,'carimbo',-11)
    a=C['reza'];x(a+.10,'ceu',-17,d=1.4);x(a+.20,'w_brilho',-18,d=1.1,fi=.1,fo=.6)
    a=C['dancou'];x(a,'vento',-11,d=FE-a);x(a+.10,'tlim',-17,k=1);x(a+.06,'sopro_',-15,d=.9);[x(a+.25+.22*k,'flape',-21) for k in range(3)] if 'flape' in PR else None;x(FE-.34,'rangido',-15,d=.34);x(FE-.02,'porta',-8);x(FE+.03,'trinco',-12)
    x(FE+.45,'chama_',-25,d=PU-FE-.5);x(PU-.05,'sopro_',-15,d=.42);x(PU+.55,'grilos',-25)
    x(C['cade']+.02,'w_surge',-21,d=.6,fi=.05,fo=.4)
    a=C['pedido'];x(a,'w_surge',-18,d=1.0,fi=.08,fo=.4);x(a+.10,'w_brilho',-19,d=1.2,fi=.06,fo=.5);a=W(7,6)-.05;x(a,'w_sino',-18,d=1.2,fo=.9);x(a,'ceu',-19,d=1.3)
    x(RI-.05,'fosforo',-9);x(PE_,'w_brilho',-13,d=1.5,fi=.05,fo=.7);x(PE_+.02,'tlim',-15,k=3);x(PE_+.05,'chama_',-20,d=1.6)
    c=C['fim'];m(c+.02,'zunido',-19,d=.18);m(PQ_,'carimbo',-14);x(PQ_+.55,'pop',-15,k=2);x(c+.4,'chama_',-24,d=P.D-c-1.0);m(P.D-.44,'zunido',-16,d=.32);return M,X
PQ_=E(9)+.16
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((FE+.30,C['cade']-.02),(C['apaga']+.05,C['pedido']-.02),(C['acende']-.10,PE_-.01)):r=n_(.10);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio com a chama quieta, no escuro e antes do fósforo\n"+_f[_z:]
_f=_f.replace("C['areia']","C['fim']").replace("_g=W(3,3)-.06;","_g=P.PEGA;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-8.5+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.0+rv-act(mu))");
# som final suave (31/12): voz com compressão lenta e teto que não amassa cada vibração (o ouvinte sentiu a voz do Ogã "estourada")
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import mestre as MS
_f=_f.replace("y=voz();","y,_ap=MS.suave(voz(),SR);print('compressão lenta da voz, até',round(_ap,1),'dB');",1);_a=_f.index("    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav'");_z=_f.index("    passo('final');");_f=_f[:_a]+"    _zz,_qq=MS.mestre(x,SR,grava,o+'/som/tudo-final.wav',y);I,pk=MS.lufs(o+'/som/tudo-final.wav')\n"+_f[_z:]
exec(_f)
