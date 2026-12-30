# som de "Moro longe do mar!": pulos na bacia, sala alagada, mar de noite, o copo enchendo, silêncio, a ondinha que sobe, os alfinetes no mapa
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_mar as P');exec(_b)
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
QD=(.30,.92,1.54)
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');y1=np.zeros_like(y);A=lambda t,s,g,p=0,**k:poe_(y1,max(0,t),PR[s](**k),g,p);K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    def fofoca(a,z,base,g=.62,passo=.19,L=(0,3,7,3,1,5,8,5)):
        for j,t in enumerate(np.arange(a+.04,z-.06,passo)):A(t,'pizz',g if j%2==0 else g*.68,.3*(-1)**j,f=base*2**(L[j%8]/12),d=.12)
    AL=(0,4,7,12,7,4,9,7);b=293.7;arp=lambda a,z,F,p,g,d=.7:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(99) if a+p*j<z-.03]
    fofoca(-.04,C['bacia']-.02,b,.70,.155,AL);pad(0,C['bacia'],[73.4,146.8,220,293.7,370],.75);[K(t+.04+.07*j,f,.52,.6,.3*(-1)**j) for t in QD for j,f in enumerate((587.3,740,880))]
    [A(C['bacia']+.10+.20*j,'pizz',.60,.2*(-1)**j,f=f,d=.16) for j,f in enumerate((220,207.7,196,185))]
    a=C['minas'];pad(a,C['cade'],[98,146.8,196,246.9,293.7],1.0);V_=(392,493.9,587.3,493.9,784,587.3,493.9,587.3);arp(a+.03,C['cade'],V_,.105,.56,.45) # viola de Minas
    fofoca(C['cade'],E(2)+.02,b*2**(2/12),.62,.15)
    a=C['molhou'];fofoca(a,C['escuta']-.03,b*2**(-3/12),.66,.17,(0,7,3,10,5,12,8,3));pad(a,C['escuta'],[61.7,123.5,185,246.9],.8)
    a=C['escuta'];pad(a,C['longe']+.05,[61.7,123.5,146.8,185,246.9,293.7],1.25);arp(a+.10,C['longe'],(493.9,587.3,740,587.3,880,740),.30,.50,.9)
    a=C['longe'];pad(a,C['faco']+.06,[73.4,110,146.8,220,293.7,370,440],1.70);[K(a+.06+.11*j,f,.66-.02*j,1.2,.35*(-1)**j) for j,f in enumerate((293.7,370,440,587.3,740,880,1174.7,1480))];arp(a+1.05,C['faco'],(1174.7,987.8,880,740),.20,.44,.8)
    fofoca(C['faco'],C['copo']-.03,b*2**(-1/12),.60,.19)
    for n_c,(c,z,F,L) in enumerate(((C['copo'],C['flor'],[73.4,146.8,220,293.7,370],(587.3,740,880,740)),(C['flor'],C['conversa'],[82.4,164.8,246.9,329.6,392],(659.3,784,987.8,784)),(C['conversa'],C['soisso'],[98,196,246.9,293.7,392],(784,987.8,1174.7,987.8)))):pad(c,z+.04,F,1.15+.1*n_c);arp(c+.05,z,L,.16,.56,.7)
    fofoca(C['soisso'],C['coracao']-.04,b*2**(4/12),.72,.13)
    a=C['coracao'];pad(a,C['onda']+.05,[87.3,130.8,174.6,220,261.6,349.2],1.45);arp(a+.06,C['onda'],(523.3,698.5,880,1046.5,880,698.5),.17,.54,.8)
    a=C['onda'];pad(a,W(9,8)-.02,[55,82.4,110,155.6,207.7],1.1);a=W(9,8)-.02;pad(a,C['odoya']+.10,[73.4,110,146.8,220,293.7,370],1.35);[K(a+.06+.10*j,f,.58,1.0,.3*(-1)**j) for j,f in enumerate((587.3,740,880,1174.7))]
    a=C['odoya'];pad(a+.02,C['olha']+.10,[49,98,146.8,196,246.9,293.7],1.35);arp(a+.30,C['olha'],(587.3,493.9,392,493.9,587.3,740),.36,.50,1.2)
    a=C['olha'];pad(a,C['sobe'],[61.7,123.5,185,246.9,293.7,370],1.35);[K(a+.10+.12*j,f,.50+.01*j,.9,.3*(-1)**j) for j,f in enumerate((370,493.9,587.3,740,880,987.8,1174.7,1480)) if a+.10+.12*j<C['sobe']-.10]
    a=P.SOBE+.78;pad(a,C['ouviu']+.06,[73.4,110,146.8,220,293.7,370,440],1.60);[K(a+.06+.075*j,f,.70-.02*j,1.1,.35*(-1)**j) for j,f in enumerate((293.7,370,440,587.3,740,880,1174.7,1480))];arp(a+.90,C['ouviu'],(1174.7,1480,1318.5,1174.7,987.8),.17,.46,.7)
    a=C['ouviu'];pad(a,C['voce']+.05,[49,98,146.8,196,246.9,293.7,392],1.75);[K(a+.05+.10*j,f,.66,1.1,.3*(-1)**j) for j,f in enumerate((392,493.9,587.3,784,987.8,1174.7,1568,1174.7,987.8)) if a+.05+.10*j<C['voce']]
    a=C['voce'];pad(a,P.D-.30,[98,146.8,196,246.9,293.7,392],1.10);G_=(392,493.9,587.3,784,659.3,784,987.8,784);[K(a+.04+.19*j,G_[j%8],.60 if j%4==0 else .46,.6,.3*(-1)**j) for j in range(60) if a+.04+.19*j<P.D-.40]
    ac=lambda q:db(q[np.abs(q).max(1)>.02*np.abs(q).max()]);return y+y1*10**((ac(y)-ac(y1)+1.5)/20)
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.02,'TUM',.8),(QD[0],'TUM',.8),(QD[1],'TUM',.8),(QD[2],'TUM',.9),(C['bacia']+.02,'TA',.7),(C['minas']+.02,'TUM',.8),(W(2,2)-.06,'TUM',1.0),(C['cade']+.02,'TA',.7),(C['molhou']+.02,'TUM',1.0),(W(3,4)-.04,'TA',.9),(C['longe']+.02,'TUM',.8),(C['faco']+.02,'TA',.6),(C['copo']+.02,'TUM',.9),(C['flor']+.02,'TUM',.9),(C['conversa']+.02,'TUM',.9),(W(8)-.05,'TUM',1.2),(C['coracao']+.02,'TUM',.7),(W(9,5)-.06,'TUM',1.1),(P.SOBE+.84,'TUM',1.1),(W(11,2)-.05,'TUM',1.1),(C['ouviu']+.02,'TUM',.8),(C['voce']+.02,'TUM',.9)):golpe(y,t,g,v)
    ritmo(y,.10,C['bacia']-.04,.40);ritmo(y,C['minas']+.05,C['cade']-.05,.36);ritmo(y,C['copo']+.05,C['soisso']-.05,.30);ritmo(y,C['voce'],C['fim'],.36);ritmo(y,C['fim'],P.D-.04,.52);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    x(0,'w_splash',-15,a=.06,d=.42,fo=.25)
    for k,t in enumerate(QD):x(t-.02,'w_splash' if k%2 else 'w_splash2',-13,d=.52,fo=.26);x(t+.04,'pop',-16,k=k+1)
    c=C['bacia'];m(c-.02,'zunido',-13,d=.16);[x(c+.12+.22*k,'gota',-13) for k in range(4)]
    c=C['minas'];m(c-.02,'zunido',-15,d=.12);a=W(2,2)-.06;m(a,'carimbo',-10);x(a+.16,'pop',-13,k=3)
    c=C['cade'];m(c-.02,'zunido',-14,d=.12);[x(c+.10+.10*k,'pop',-16,k=k) for k in range(3)];x(c+.34,'flape',-18,k=1,d=.2)
    c=C['molhou'];x(c-.04,'w_splash2',-11,d=1.0,fo=.5);x(c+.10,'w_bolhas',-17,d=C['escuta']-c-.05,fo=.3);x(c+.34,'splash',-17);x(c+1.08,'w_splash',-15,d=.5,fo=.3);m(W(3,4)-.04,'carimbo',-12)
    c=C['escuta'];[x(c+.06+.72*k,'grilo_',-21) for k in range(3) if c+.06+.72*k<C['longe']-.5]
    c=C['longe'];x(c-.05,'w_mar',-15,d=C['faco']-c+.2,fi=.15,fo=.4);x(c+.06,'w_brilho',-14,d=1.3,fi=.05,fo=.6);x(c+.10,'ceu',-14,d=1.7);x(c+.62,'w_sino',-18,d=1.2,fo=.9)
    c=C['faco'];m(c-.02,'zunido',-14,d=.14);x(W(6,5)-.04,'pop',-15,k=2)
    c=C['copo'];x(c-.02,'toc',-12);x(c+.04,'w_derrama',-13,d=1.02,fi=.03,fo=.22);x(c+.06,'pop',-14,k=1)
    c=C['flor'];x(c+.06,'pop',-13,k=2);x(c+.28,'splash',-16);x(c+.34,'plim',-13,k=2)
    c=C['conversa'];x(c+.06,'pop',-13,k=3);x(c+.20,'flape',-17,k=2,d=.2);x(E(7)-.02,'coracao',-14)
    c=C['soisso'];m(c-.03,'zunido',-11,d=.13);m(E(8)-.04,'carimbo',-14)
    c=C['coracao'];x(c+.05,'plim',-16,k=4);x(c+.62,'coracao',-14)
    c=C['onda'];x(c-.10,'w_surge',-13,a=.2,d=1.1,fi=.12,fo=.35);a=W(9,5)-.06;m(a,'carimbo',-10);b=W(9,8);x(b+.10,'w_quebra',-15,d=1.3,fi=.05,fo=.7)
    c=C['odoya'];x(c+.1,'w_mar',-22,a=2.,d=C['sobe']-c-.15,fi=.6,fo=.5);x(c+.10,'w_sino',-17,d=2.2,fo=1.6)
    c=C['olha'];[x(c+.05+.74*k,'grilo_',-23) for k in range(2)];x(c+.10,'w_brilho',-15,d=1.3,fi=.10,fo=.5);[x(c+.14+.10*k,'tlim',-21,k=k%3) for k in range(8)]
    s=P.SOBE;x(C['sobe']+.02,'gota',-9);x(s-.02,'w_bolhas',-12,a=.5,d=.95,fi=.12,fo=.2);x(s+.02,'w_surge',-8,d=1.05,fi=.3,fo=.3);x(s+.80,'w_quebra2',-9,a=.3,d=1.3,fi=.02,fo=.7);x(s+.86,'w_splash',-10,d=.6,fo=.3);x(s+.92,'w_brilho',-13,d=1.0,fi=.05,fo=.5)
    c=C['fez'];x(c+.62,'w_splash2',-17,d=.5,fo=.3);x(c+1.24,'w_splash',-17,d=.45,fo=.3);m(W(11,2)-.05,'carimbo',-11)
    c=C['ouviu'];x(c-.04,'w_mar',-18,a=3.,d=1.4,fi=.15,fo=.4);x(c,'ceu',-12,d=1.5);x(c+.04,'w_sino',-16,d=1.4,fo=1.0)
    c=C['voce'];m(c-.02,'zunido',-13,d=.16);[x(c+.22+d,'pop',-15,k=k%6) for k,d in enumerate((.0,.14,.24,.34,.44,.54,.64,.74,.84,.94,1.04))];m(C['fim']+.10,'carimbo',-9);m(C['fim']+.68,'carimbo',-12)
    q0=C['fim']+.50
    for n_w in range(5):
        p=('Belo Horizonte','Goiânia','Brasília','Manaus')[n_w%4]
        for k in range(len(p)):
            t=q0+.86*n_w+.02+.036*(k+1)
            if t<P.D-.45 and k%2==0:x(t,'clique_',-20)
    m(P.D-.42,'zunido',-14,d=.30);return M,X
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((E(2)+.04,C['molhou']-.03),(C['sobe']-.08,P.SOBE+.76)):r=n_(.05);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes e depois da frase forte\n"+_f[_z:]
_f=_f.replace("C['areia']","C['voce']").replace("_g=W(3,3)-.06;","_g=W(8)-.05;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-7.0+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.5+rv-act(mu))");exec(_f)
