# som de "Moro longe do mar." (versão séria): noite em Minas, o copo enchendo, silêncio, a ondinha que sobe, o mar que chega, os alfinetes no mapa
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
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    arp=lambda a,z,F,p,g,d=.8:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(99) if a+p*j<z-.03]
    a=0;pad(a,C['escuta']+.05,[61.7,123.5,185,246.9,293.7],1.15);arp(.02,C['escuta'],(493.9,740,587.3,880),.36,.56,1.1)
    a=C['escuta'];pad(a,E(0)+.12,[49,98,146.8,196,246.9,293.7],1.20);arp(a+.08,E(0)+.05,(587.3,493.9,740,587.3),.36,.52,1.1)
    a=C['longe'];pad(a,C['faco']+.06,[73.4,110,146.8,220,293.7,370,440],1.75);[K(a+.06+.12*j,f,.66-.02*j,1.2,.35*(-1)**j) for j,f in enumerate((293.7,370,440,587.3,740,880,1174.7,1480))];arp(a+1.20,C['faco'],(1174.7,987.8,880,740),.24,.44,.9)
    a=C['faco'];pad(a,C['copo']+.04,[61.7,123.5,185,246.9,293.7],1.05);arp(a+.08,C['copo'],(493.9,587.3,740,587.3),.32,.46,1.0)
    for n_c,(c,z,F,L) in enumerate(((C['copo'],C['flor'],[73.4,146.8,220,293.7,370],(587.3,740,880,740)),(C['flor'],C['conversa'],[82.4,164.8,246.9,329.6,392],(659.3,784,987.8,784)),(C['conversa'],C['coracao'],[98,196,246.9,293.7,392],(784,987.8,1174.7,987.8)))):pad(c,z+.04,F,1.15+.1*n_c);arp(c+.05,z,L,.20,.54,.8)
    a=C['coracao'];pad(a,C['onda']+.05,[73.4,110,146.8,220,293.7,370,440],1.60);arp(a+.06,C['onda'],(587.3,740,880,1174.7,880,740),.20,.54,.9)
    a=C['onda'];pad(a,W(4,8)-.02,[61.7,123.5,185,246.9,293.7],1.2);a=W(4,8)-.02;pad(a,C['odoya']+.10,[49,98,146.8,196,246.9,293.7,392],1.45);[K(a+.06+.10*j,f,.58,1.0,.3*(-1)**j) for j,f in enumerate((587.3,784,987.8,1174.7))]
    a=C['odoya'];pad(a+.02,C['olha']+.10,[49,98,146.8,196,246.9,293.7],1.35);arp(a+.30,C['olha'],(587.3,493.9,392,493.9,587.3,740),.36,.50,1.2)
    a=C['olha'];pad(a,C['sobe'],[61.7,123.5,185,246.9,293.7,370],1.35);[K(a+.10+.12*j,f,.50+.01*j,.9,.3*(-1)**j) for j,f in enumerate((370,493.9,587.3,740,880,987.8,1174.7,1480)) if a+.10+.12*j<C['sobe']-.10]
    a=P.SOBE+.78;pad(a,C['ouviu']+.06,[55,110,164.8,220,277.2,329.6],1.45);[K(a+.06+.09*j,f,.62-.02*j,1.1,.35*(-1)**j) for j,f in enumerate((440,554.4,659.3,880,1108.7,1318.5))];arp(a+.80,C['ouviu'],(1318.5,1108.7,880,1108.7),.20,.42,.9)
    a=C['ouviu'];pad(a,C['voce']+.05,[36.7,73.4,110,146.8,220,293.7,370,440],2.0);[K(a+.04+.10*j,f,.72,1.3,.3*(-1)**j) for j,f in enumerate((293.7,440,587.3,740,880,1174.7,1480,1760,1480,1174.7)) if a+.04+.10*j<C['voce']]
    a=C['voce'];pad(a,P.D-.10,[98,146.8,196,246.9,293.7,392],1.10);G_=(392,493.9,587.3,784,659.3,784,987.8,784);[K(a+.04+.21*j,G_[j%8],.56 if j%4==0 else .44,.7,.3*(-1)**j) for j in range(60) if a+.04+.21*j<P.D-.40]
    return y
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.02,'TUM',.6),(C['longe']+.06,'TUM',.8),(C['copo']+.02,'TUM',.6),(C['flor']+.02,'TUM',.6),(C['conversa']+.02,'TUM',.6),(C['coracao']+.02,'TUM',.6),(W(4,8),'TUM',.7),(P.SOBE+.84,'TUM',.9),(C['ouviu']+.10,'TUM',1.0),(C['voce']+.02,'TUM',.7)):golpe(y,t,g,v)
    ritmo(y,C['voce']+.05,C['fim'],.24);ritmo(y,C['fim'],P.D-.10,.34);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    [x(.05+.74*k,'grilo_',-22) for k in range(2)];[x(C['escuta']+.05+.74*k,'grilo_',-24) for k in range(2)]
    c=C['longe'];x(c-.05,'w_mar',-14,d=C['faco']-c+.2,fi=.25,fo=.5);x(c+.06,'w_brilho',-15,d=1.3,fi=.05,fo=.6);x(c+.10,'ceu',-14,d=1.9);x(c+.66,'w_sino',-18,d=1.2,fo=.9)
    c=C['copo'];x(c-.02,'toc',-13);x(c+.04,'w_derrama',-12,d=1.10,fi=.03,fo=.22);x(c+.08,'plim',-20,k=1)
    c=C['flor'];x(c+.08,'plim',-20,k=2);x(c+.46,'splash',-17);x(c+.52,'plim',-14,k=3)
    c=C['conversa'];x(c+.08,'plim',-20,k=3);x(E(3)-.06,'coracao',-13)
    c=C['coracao'];x(c-.04,'w_mar',-19,a=1.5,d=1.7,fi=.15,fo=.4);x(c+.10,'ceu',-15,d=1.4);x(c+.70,'coracao',-13)
    c=C['onda'];x(c-.10,'w_surge',-14,a=.2,d=1.2,fi=.15,fo=.4);b=W(4,8);x(b+.06,'w_quebra',-15,d=1.4,fi=.08,fo=.8)
    c=C['odoya'];x(c+.1,'w_mar',-23,a=2.,d=C['sobe']-c-.15,fi=.6,fo=.5);x(c+.10,'w_sino',-18,d=2.2,fo=1.6)
    c=C['olha'];[x(c+.05+.74*k,'grilo_',-24) for k in range(2)];x(c+.10,'w_brilho',-16,d=1.3,fi=.10,fo=.5);[x(c+.14+.12*k,'tlim',-22,k=k%3) for k in range(8)]
    s_=P.SOBE;x(C['sobe']+.02,'gota',-9);x(s_-.02,'w_bolhas',-13,a=.5,d=.95,fi=.12,fo=.2);x(s_+.02,'w_surge',-8,d=1.05,fi=.3,fo=.3);x(s_+.80,'w_quebra2',-10,a=.3,d=1.4,fi=.02,fo=.8);x(s_+.86,'w_splash',-12,d=.6,fo=.3);x(s_+.92,'w_brilho',-14,d=1.0,fi=.05,fo=.5)
    c=C['viu'];x(c+.02,'w_mar',-20,a=1.,d=1.3,fi=.3,fo=.4);x(c+.42,'gota',-19)
    c=C['ouviu'];x(c-.10,'w_mar',-14,a=3.,d=1.8,fi=.20,fo=.5);x(c,'ceu',-10,d=1.7);x(c+.06,'w_sino',-14,d=1.6,fo=1.1);x(c+.10,'w_brilho',-15,d=1.2,fi=.05,fo=.6)
    c=C['voce'];m(c-.02,'zunido',-17,d=.16);[x(c+.22+d,'pop',-17,k=k%6) for k,d in enumerate((.0,.14,.24,.34,.44,.54,.64,.74,.84,.94,1.04))];m(C['fim']+.10,'carimbo',-14);m(C['fim']+.68,'carimbo',-16)
    q0=C['fim']+.50
    for n_w in range(5):
        p=('Belo Horizonte','Goiânia','Brasília','Manaus')[n_w%4]
        for k in range(len(p)):
            t=q0+.86*n_w+.02+.036*(k+1)
            if t<P.D-.45 and k%2==0:x(t,'clique_',-21)
    return M,X
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((E(0)+.10,C['longe']+.02),(C['sobe']-.08,P.SOBE+.76)):r=n_(.10);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes de ela aparecer e antes da onda no copo\n"+_f[_z:]
_f=_f.replace("C['areia']","C['voce']").replace("_g=W(3,3)-.06;","_g=C['ouviu']+.10;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-9.0+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-12.5+rv-act(mu))");exec(_f)
