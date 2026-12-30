# som de "Nível impossível" (versão séria): a mão no couro a cada saudação, o tempo de pensar, a luz em Obá, o vento e o laço no sertão
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_jogo as P');exec(_b)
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
_im=open(SC+'impossivel/som_impossivel.py',encoding='utf8').read();S2=math.pi*2
for _n in('castanhola','rolacast','pandeiro_','espada_','escudo_','laco_','caix'):_traz(_im,_n)
_df=open(o+'/som_dificil.py',encoding='utf8').read();_traz(_df,'passaro')
RODA=(('pensa1','cigano',1.),('pensa2','seraere',9/8),('pensa3','naosei',5/4))
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    arp=lambda a,z,F,p,g,d=.8:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(99) if a+p*j<z-.03]
    pad(0,C['optcha']+.02,[73.4,146.8,220,293.7],1.15);arp(.04,C['optcha']-.05,(440,587.3,659.3,740,880,740,587.3),.236,.52,.9)
    for c,z,s in RODA: # o tempo de pensar: três notas que sobem, uma para cada número
        pad(C[c]+.02,C[z]-.04,[f*s for f in(55,110,164.8,196)],1.0);[K(t+.02,f*s,.72,1.0,.25*(-1)**j) for j,(t,f) in enumerate(zip(P.CONTA[c],(440,493.9,554.4)))]
    a=C['ciganos'];pad(a,C['oni']-.02,[73.4,146.8,220,293.7,370,440],1.50);[K(a+.03+.07*j,f,.72-.02*j,1.0,.35*(-1)**j) for j,f in enumerate((293.7,370,440,587.3,740,880))];arp(a+.60,C['oni']-.1,(880,740,987.8,880,740,587.3),.236,.46,.7)
    a=C['oni'];pad(a+.02,C['pensa2'],[98,196,246.9,293.7,392],1.05)
    a=C['eres'];pad(a,C['dois']+.02,[98,196,246.9,293.7,392,493.9],1.45);[K(a+.03+.07*j,f,.68-.02*j,1.0,.35*(-1)**j) for j,f in enumerate((392,493.9,587.3,784,987.8))]
    a=C['dois'];pad(a,C['quase']-.05,[82.4,164.8,246.9,329.6,392,493.9],1.45);v=W(5,7)-.06;[K(v+.02+.16*j,f*k,.62,1.0,.4*(-1)**i) for j,f in enumerate((587.3,784,987.8,784)) for i,k in enumerate((1.,1.2599)) if v+.02+.16*j<C['quase']-.05]
    a=C['quase'];pad(a+.02,C['obax']-.06,[61.7,92.5,123.5,185],1.10)
    a=C['naosei'];pad(a+.02,P.LUZ_-.02,[49,98,146.8,196],1.0)
    a=P.LUZ_;pad(a,C['ultima']-.03,[73.4,110,146.8,220,293.7,370,440],2.0);[K(a+.02+.065*j,f,.44+.03*j,1.1,.35*(-1)**j) for j,f in enumerate((293.7,370,440,587.3,740,880,1174.7,1480))];arp(a+.90,C['ultima']-.1,(1174.7,880,740,880),.236,.44,.8)
    a=C['ultima'];pad(a+.03,C['xetrua']-.08,[55,82.4,110,164.8],1.10)
    a=C['sertao'];pad(a-.06,C['eusei'],[73.4,110,146.8,220,293.7,370],1.75);M_=(587.3,740,880,1046.5,987.8,880,740,880,659.3,740,587.3,440);[K(a+.06+.236*j,f,.60 if j%4==0 else .48,.95,.3*(-1)**j) for j,f in enumerate(M_) if a+.06+.236*j<C['eusei']-.1]
    a=C['eusei'];pad(a,C['fim'],[82.4,164.8,196,246.9,329.6],1.05)
    a=C['fim'];pad(a-.05,P.D-.10,[73.4,110,146.8,220,293.7,370],1.40);M_=(587.3,740,880,1046.5,987.8,880,740,880);[K(a+.02+.236*j,M_[j%8],.66 if j%4==0 else .50,.8,.3*(-1)**j) for j in range(40) if a+.236*j<P.D-.42]
    [K(P.D-.42+.105*j,f,.40,.5,.3*(-1)**j) for j,f in enumerate((440,554.4,659.3,880))]
    return y
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32');golpe(y,0,'TUM',.75);ritmo(y,.12,C['optcha']-.16,.34)
    for v in P.CHAMA.values():golpe(y,v-.02,'TUM',1.0);golpe(y,v+.17,'TA',.36);golpe(y,v+.29,'TUM',.50) # a mão no couro a cada saudação
    for c,z,s in RODA:[golpe(y,t,'TUM',.30) for t in P.CONTA[c]]
    for c,z,g in(('ciganos','oni',.34),('eres','quase',.26)):golpe(y,C[c]-.01,'TUM',.75);ritmo(y,C[c]+.236,C[z]-.10,g)
    golpe(y,P.LUZ_+.50,'TUM',.9);ritmo(y,P.LUZ_+.74,C['ultima']-.12,.34)
    a=C['ultima'];[golpe(y,a+.10+.40*k,'TUM',.40) for k in range(4) if a+.10+.40*k<C['xetrua']-.30]
    golpe(y,C['sertao']+.02,'TUM',.7);ritmo(y,C['sertao']+.30,C['eusei']-.10,.30);golpe(y,C['fim'],'TUM',.85);ritmo(y,C['fim']+.05,P.D-.05,.46);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k));v=P.CHAMA
    m(0,'carimbo',-12);[x(W(0,2)+.075*k,'plim',-22,k=k) for k in range(4)]
    c=v['optcha'];m(C['optcha']-.05,'zunido',-17,d=.14);x(c+.02,'pandeiro_',-13);x(c+.30,'castanhola',-16,k=1);x(c+.42,'castanhola',-15,k=2);[x(c+.08+.06*k,'plim',-22,k=k%5) for k in range(5)]
    for c,z,s in RODA:m(C[c]-.03,'zunido',-19,d=.14);[x(t,'toc',-14) for t in P.CONTA[c]];x(C[c]+.12,'pop',-20,k=1) if c!='pensa2' else None
    c=C['ciganos'];x(c+.02,'pandeiro_',-13);x(c+.05,'tlim',-15,k=1);[x(c+.236*k,'pandeiro_',-20,d=.2) for k in range(2,9) if c+.236*k<C['oni']-.1];x(W(2,1)-.02,'rolacast',-19,d=.22);x(W(2,4)+.05,'castanhola',-18,k=1)
    c=v['oni'];m(C['oni']-.05,'zunido',-18,d=.14);[x(c+.05+.10*k,'caix',-18,f=f) for k,f in enumerate((1046.5,1318.5,1568,2093))]
    c=C['eres'];x(c+.02,'w_brilho',-16,d=1.,fi=.02,fo=.5);[x(c+.10+.13*k,'caix',-18,f=f) for k,f in enumerate((1568,1318.5,1760,1568,2093,1568)) if c+.1+.13*k<C['dois']-.06];x(c+.04,'tlim',-15,k=2)
    a=W(5,7)-.06;x(a-.01,'pop',-13,k=3);[x(a+.02+.16*k,'caix',-16,f=f) for k,f in enumerate((1568,1568,2093,2093))]
    m(C['quase']-.03,'zunido',-20,d=.16);c=v['obax'];m(C['obax']-.05,'zunido',-18,d=.14);x(c-.02,'escudo_',-13);x(c+.24,'escudo_',-17,k=2)
    c=P.LUZ_;x(c,'w_brilho',-13,d=1.4,fi=.10,fo=.6);x(c+.06,'ceu',-15,d=1.4);x(c+.46-.20,'espada_',-15);x(c+.62,'escudo_',-20,k=1)
    m(C['ultima']-.03,'zunido',-19,d=.16);c=v['xetrua'];m(C['xetrua']-.05,'zunido',-18,d=.12);x(C['xetrua']+.02,'laco_',-15,d=C['sertao']-C['xetrua']+.10,w=1.43*2)
    c=C['sertao'];x(c-.05,'vento',-17,d=3.);x(c+.55,'passaro',-22);x(W(10,4)-.40,'laco_',-15,d=C['eusei']-W(10,4)+.42,w=1.27*2)
    x(C['eusei']+.02,'tlim',-17,k=1);x(W(11,2)-.02,'tlim',-18,k=3)
    c=C['fim'];m(c+.02,'carimbo',-14);m(c+.34,'carimbo',-11);x(c+.36,'pop',-16,k=3);m(c+.82,'zunido',-16,d=.16);x(c+.90,'pop',-17,k=1);m(c+2.20,'zunido',-17,d=.16);x(c+2.28,'pop',-18,k=2);x(c+.02,'laco_',-19,d=P.D-c-.45,w=1.27*2);x(c,'vento',-22,d=3.)
    m(P.D-.46,'zunido',-15,d=.34);[x(P.D-.42+.03*k,'plim',-22,k=4-k) for k in range(5)];return M,X
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((C['optcha']+.02,C['pensa1']),(C['cigano']-.06,C['ciganos']-.02),(C['seraere']-.06,C['eres']-.02),(E(5)+.12,C['quase']),(C['obax']-.10,C['pensa3']),(C['xetrua']-.12,C['sertao']-.06)):r=n_(.08);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio em volta de cada saudação e de cada resposta\n"+_f[_z:]
_f=_f.replace("C['areia']","C['fim']").replace("_g=W(3,3)-.06;","_g=P.CHAMA['optcha'];").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-8.0+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.5+rv-act(mu))");exec(_f)
