# som de "A primeira palavra de 2027": contagem, freio, grilo, portão, silêncio, Laroiê, o cadeado, a festa que volta
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o;SC='/tmp/claude-0/s/549310663634/scratchpad/'
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_primeira as P');exec(_b)
_bn=open(SC+'banho/som_banho.py',encoding='utf8').read();_wb=open(SC+'branco/som_branco.py',encoding='utf8').read();_cp=open(SC+'copo/som_copo.py',encoding='utf8').read()
def _traz(src,n):i=src.index('@som\ndef '+n+'(');j=src.find('@som',i+4);k=src.find('\ndef ',i+6);k=k if k>0 else len(src);j=j if j>0 else len(src);exec(src[i:min(j,k)],globals())
for _n in('clique_','tampa_','folhas_'):_traz(_bn,_n)
for _n in('folha_','fogo_','fogao_','pipoco_','palmas_'):_traz(_wb,_n)
_traz(_bn,'ceu')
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
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');y1=np.zeros_like(y);A=lambda t,s,g,p=0,**k:poe_(y1,max(0,t),PR[s](**k),g,p);K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    def fofoca(a,z,base,g=.62,passo=.19):
        for j,t in enumerate(np.arange(a+.04,z-.06,passo)):A(t,'pizz',g if j%2==0 else g*.68,.3*(-1)**j,f=base*2**((0,3,7,3,1,5,8,5)[j%8]/12),d=.12)
    pad(0,C['espera'],[98,146.8,196,246.9,293.7],1.05);M_=(392,493.9,587.3,784,659.3,784,987.8,1174.7);[K(.05+.125*j,M_[j%8]*(1+.0*j),.50+.02*j,.5,.3*(-1)**j) for j in range(24) if .05+.125*j<C['espera']-.04] # a contagem
    b=293.7;fofoca(C['oque']+.02,C['naoe']-.02,b);a=C['naoe'];pad(a,C['qual'],[55,110,164.8,220,261.6],.80);[K(a+.12+.26*j,f,.40,.6,.3*(-1)**j) for j,f in enumerate((523.3,622.3,587.3,523.3,440,523.3,415.3))];fofoca(C['qual'],C['portao']-.05,b*2**(1/12))
    a=C['portao'];pad(a,C['exu_'],[41.2,61.7,82.4,123.5,164.8,185],1.30);[K(t,f,.42,1.4,p) for t,f,p in((a+.10,329.6,-.3),(a+.70,311.1,.3),(a+1.36,246.9,-.2),(C['quem']+.14,293.7,.2),(C['quem']+.40,415.3,-.2))]
    a=C['exu_'];pad(E(6)-.05,C['mae']-.02,[49,98,146.8,196,233.1],1.25);[K(E(6)+.05+.21*j,f,.44,.7,.3*(-1)**j) for j,f in enumerate((392,466.2,587.3,466.2,392,349.2,392,466.2,587.3,698.5))]
    fofoca(C['mae'],C['uma']-.03,b*2**(2/12),.66,.15);a=C['uma'];pad(a,C['ela'],[55,82.4,110,164.8,207.7],.85);[K(a+.14+.30*j,f,.36,.7,.3*(-1)**j) for j,f in enumerate((415.3,493.9,554.4,493.9))]
    a=C['ela'];pad(a,C['quieto']+.04,[65.4,130.8,196,261.6,329.6,392],1.10);[K(a+.04+.15*j,f,.52,.7,.3*(-1)**j) for j,f in enumerate((523.3,659.3,784,1046.5,987.8,784))] # do lado de lá é festa
    a=C['laroie'];pad(a+.05,P.CLEC-.10,[73.4,110,146.8,220,293.7,349.2],1.25);[K(a+.55+.16*j,f,.30+.04*j,.8,.3*(-1)**j) for j,f in enumerate((293.7,349.2,440,587.3,698.5,880)) if a+.55+.16*j<P.CLEC-.12]
    a=P.ABRE;pad(a,C['passa']+.10,[73.4,110,146.8,220,293.7,370,587.3],1.75);[K(a+.03+.085*j,f,.74,1.2,.3*(-1)**j) for j,f in enumerate((293.7,370,440,587.3,740,880,1174.7,1480,1174.7,1480,1760))] # o portão abre
    a=C['passa'];pad(a,C['mamae']+.05,[98,146.8,196,246.9,293.7,392],1.25);[K(a+.06+.19*j,f,.56,.6,.3*(-1)**j) for j,f in enumerate((587.3,784,740,587.3,659.3,784,987.8,784,740,659.3)) if a+.06+.19*j<C['mamae']-.04]
    a=C['mamae'];pad(a,C['sua']+.05,[73.4,146.8,220,293.7,370,440],1.60);N_=(587.3,740,880,1174.7,1108.7,1174.7,1480,1174.7);[K(a+.02+.125*j,N_[j%8],.70,.6,.3*(-1)**j) for j in range(24) if a+.02+.125*j<C['sua']-.04]
    a=C['sua'];pad(a,P.D-.30,[98,146.8,196,246.9,293.7,392],1.10);G_=(392,493.9,587.3,784,659.3,784,987.8,784);[K(a+.04+.19*j,G_[j%8],.60 if j%4==0 else .46,.6,.3*(-1)**j) for j in range(60) if a+.04+.19*j<P.D-.40]
    ac=lambda q:db(q[np.abs(q).max(1)>.02*np.abs(q).max()]);return y+y1*10**((ac(y)-ac(y1)+1.0)/20)
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32');[(golpe(y,W(0,k)-.02,'TUM',.8+.1*k),golpe(y,W(0,k)+.22,'TA',.4)) for k in(0,1,2)];golpe(y,E(1)+.0,'TUM',.8)
    for t,g,v in((C['meia']+.14,'TUM',.7),(W(3,5)-.04,'TUM',.8),(C['portao']+.02,'TUM',.9),(C['portao']+.80,'TUM',.55),(C['quem']+.02,'TUM',.7),(W(6)-.20,'TUM',.7),(E(6)+.02,'TUM',.8),(C['fala']+.04,'TUM',.9),(C['fala']+.70,'TUM',.5),(C['uma']+.05,'TUM',.6),(E(10)-.02,'TUM',1.1),(P.ABRE,'TUM',1.1)):golpe(y,t,g,v)
    a,z=W(10)+.25,E(10,0)-.02;[golpe(y,t,'TA' if j%2 else 'TUM',.18+.40*(t-a)/(z-a)) for j,t in enumerate(np.arange(a,z,.105))] # o toque que cresce com o Laroiê
    ritmo(y,P.ABRE+.10,C['passa']-.05,.55);ritmo(y,C['passa'],C['mamae']-.05,.36);ritmo(y,C['mamae'],C['sua']-.05,.60);ritmo(y,C['sua'],C['fim'],.34);ritmo(y,C['fim'],P.D-.04,.52);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    m(.01,'carimbo',-12);[(x(W(0,k)-.05,'tlim',-15,k=k),m(W(0,k)-.05,'carimbo',-12)) for k in(1,2)];x(.05,'pipoco_',-20,d=C['espera']-.05);x(.0,'fogao_',-15,k=2,sobe=False)
    c=C['feliz'];m(c,'zunido',-10,d=.4);x(c+.06,'fogao_',-10,k=1,sobe=False);x(c+.30,'fogao_',-12,k=3,sobe=False)
    a=W(1);x(a-.30,'risca_',-9,d=.24);m(E(1)-.02,'peso',-10)
    c=C['para'];m(c+.05,'zunido',-15,d=.25);x(c+.05+.285,'poc_',-7);x(c+.05+.285+.24,'poc_',-17);x(c+.40,'grilo_',-17,d=.60)
    c=C['oque'];m(c-.02,'zunido',-16,d=.12);a=C['meia']+.14;m(C['meia']-.02,'zunido',-16,d=.12);x(a,'tlim',-13,k=0);x(a+.02,'w_sino',-18,d=1.2,fo=.8);m(a,'carimbo',-12)
    c=C['naoe'];m(c-.02,'zunido',-16,d=.12);a=W(3,5)-.04;m(a,'carimbo',-7);m(a,'peso',-10);x(a+.08,'errado',-14);x(C['qual']+.10,'pop',-13,k=4)
    c=C['portao'];m(c-.04,'zunido',-13,d=.3);x(c,'vento',-21,d=C['exu_']-c);x(c+.04,'w_sino',-16,d=1.8,fo=1.0);c=C['quem'];x(c+.02,'baixado',-12,n='tranca',a=.0,d=.40,fo=.2);x(c+.16,'pop',-13,k=2)
    c=C['exu_'];m(c-.02,'zunido',-12,d=.2);m(W(6)-.20,'peso',-12);x(E(6)-.02,'w_brilho',-15,d=.8,fi=.02,fo=.5);c=C['fala'];m(c,'peso',-11);x(c+.10,'folhas_',-20,d=.4,k=4)
    c=C['mae'];m(c-.02,'zunido',-15,d=.12);x(c+.06,'pop',-11,k=1);x(c+.14,'pop',-13,k=3);c=C['uma'];m(c-.02,'zunido',-17,d=.12)
    c=C['ela'];m(c-.02,'zunido',-15,d=.12);x(c+.02,'fogo_',-17,k=1,longe=.8);x(c+.36,'fogo_',-18,k=3,longe=.9);x(c+.10,'plim',-15,k=2);[x(c+.12+.29*k,'palmas_',-19) for k in range(3)]
    c=C['laroie'];x(W(10)+.02,'ceu',-14,d=2.0);x(W(10)+.06,'w_brilho',-15,d=1.2,fi=.05,fo=.6);a=E(10)-.02;m(a,'peso',-7);x(a,'w_sino',-13,d=1.5,fo=.9)
    a=P.CLEC;x(a-.12,'clique_',-10);x(a,'baixado',-6,n='tranca',a=.0,d=.40,fo=.2);x(a+.02,'lata',-14);x(a+.02,'tlim',-14,k=1)
    a=P.ABRE;x(a,'range_',-13);m(a,'peso',-7);m(a-.06,'zunido',-10,d=.5);x(a+.05,'ceu',-9,d=2.2);x(a+.08,'w_brilho',-11,d=1.6,fi=.04,fo=.8);x(a+.20,'fogao_',-9,k=1,sobe=False);x(a+.55,'fogao_',-11,k=4,sobe=False);x(a+.92,'fogao_',-13,k=2,sobe=False)
    c=C['passa'];x(c,'pipoco_',-22,d=C['mamae']-c);a=W(11,2)-.14;m(a-.02,'zunido',-15,d=.14);x(a+.06,'folhas_',-20,d=.35,k=2);x(a+.30,'certo',-17)
    c=C['mamae'];m(c-.02,'zunido',-10,d=.3);x(c+.10,'fogao_',-13,k=3,sobe=False);c=C['novo'];x(c,'pipoco_',-13,d=C['sua']-c);m(c+.16,'carimbo',-9);m(c+.30,'carimbo',-9);[x(c+t,'fogao_',v,k=k,sobe=False) for t,v,k in((.05,-10,1),(.62,-12,2),(1.12,-11,4))];[x(c+.10+.26*k,'palmas_',-17) for k in range(7)]
    c=C['sua'];m(c-.02,'zunido',-16,d=.12);x(W(13,5)-.06,'pop',-13,k=4);c=C['fim'];x(c,'pipoco_',-19,d=P.D-c-.10);m(c+.12,'carimbo',-9);m(c+.80,'carimbo',-10);x(c+.30,'pop',-12,k=2)
    for n_w,p in enumerate(('Axé!','Saúde!','Gratidão!','Laroiê!')):
        for k in range(len(p)):
            t=c+.62+.74*n_w+.04+.05*(k+1)
            if t<P.D-.45:x(t,'clique_',-21)
    m(P.D-.42,'zunido',-14,d=.30);return M,X
_i=_wb.index('def voz():');_f=_wb[_i:];_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((C['espera']-.02,C['oque']-.02),(C['quieto']+.02,C['laroie']-.02),(P.CLEC-.14,P.ABRE-.04)):r=n_(.05);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes e depois da frase forte\n"+_f[_z:]
_f=_f.replace("C['areia']","C['sua']").replace("_g=W(3,3)-.06;","_g=E(1)-.02;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-7.0+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.5+rv-act(mu))");exec(_f)
