# faz som_c.py a partir do som do jogo: troca os tempos, a música, as batidas e os efeitos
S='/tmp/claude-0/s/549310663634/scratchpad/';s=open(S+'pipoca/som_pip.py',encoding='utf8').read()
s=s.replace(s[:s.index('import sys,os')],'# som de "Chamaram meu nome!": noite de casa, o nome que chega pelo ar, silêncio antes de "Você respondeu?" e antes de "Ou a mediunidade acordando", e o nome que volta no fim\n',1).replace("'import tempo_pip as P'","'import tempo_c as P'").replace('import tempo_pip as P','import tempo_c as P')
novo_ef='''
@som
def nome_(k=0): # o "Ana…" sussurrado de novo, mais longe a cada vez
    a,b=max(0,P.FALAS[0][0][1]-.05),P.FALAS[0][0][2]+.10;x=VOZ[n_(a):n_(b)].astype('float64').copy();r=n_(.03);x[:r]*=np.linspace(0,1,r);x[-r:]*=np.linspace(1,0,r);return sala(x,(.35,.55,.75)[min(k,2)])
@som
def toque_(k=0): # o telefone: quatro notinhas macias
    y=[];F=(1318.5,1046.5,1318.5,1568.) if k==0 else (1318.5,1046.5,1318.5,1046.5)
    for j,f in enumerate(F):t=tt(.30);y.append((j*.105,(np.sin(2*math.pi*f*t)*np.exp(-t/.075)+.32*np.sin(2*math.pi*f*4*t)*np.exp(-t/.022))*np.minimum(1,t/.002)))
    return sala(soma(*y),.22)
@som
def relogio_(k=0): # o relógio da casa
    f=(2100,1700)[k%2];t=tt(.05);return sala(soma((0,np.sin(2*math.pi*f*t)*np.exp(-t/.004)*.6),(0,env(filtro(ruido(.02),1800,7000),.0002,.0018)*.7)),.25)
'''
i=s.index("if os.environ.get('VER'):");s=s[:i]+novo_ef.strip('\n')+'\n'+s[i:]
i=s.index('def musica():');j=s.index("_i=_wb.index('def voz():')")
meio='''def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    arp=lambda a,z,F,p,g,d=.8:[K(a+p*j,F[j%len(F)],g,d,.3*(-1)**j) for j in range(200) if a+p*j<z-.03];sobe=lambda a,F,g,d=1.2,p=.06:[K(a+p*j,f,g-.02*j,d,.35*(-1)**j) for j,f in enumerate(F)]
    DM,FA,SB,SO_,RE=[73.4,146.8,220,261.6,349.2],[87.3,174.6,220,261.6,349.2,440],[58.3,116.5,174.6,233.1,293.7,349.2],[98,196,233.1,293.7,392],[73.4,146.8,220,293.7,370,440]
    pad(0,C['nao']+.02,DM,1.15);arp(.72,C['nao']-.04,(587.3,880,698.5,880),.36,.36,1.1);a=C['nao'];pad(a,C['quem']+.02,SB,1.10);arp(a+.06,C['quem']-.05,(466.2,698.5,587.3,698.5),.36,.34,1.0)
    a=C['quem'];pad(a,C['respondeu']+.02,SO_,1.20);arp(a+.06,C['respondeu']-.05,(587.3,784,932.3,784),.30,.38,1.0);a=W(4)-.05;pad(a,C['podia']+.02,[55,110,146.8,155.6],.95);a=C['podia'];pad(a,C['nigeria']+.02,DM,1.15);arp(a+.04,C['nigeria']-.05,(587.3,698.5,880,698.5),.24,.42,.8)
    a=C['nigeria'];pad(a,C['primeiro']+.02,FA,1.30);arp(a+.03,C['primeiro']-.04,(349.2,523.3,440,698.5,523.3,880,698.5,523.3),.168,.62,.9);a=C['primeiro'];pad(a,C['depois']+.02,SB,1.25);arp(a+.03,C['depois']-.04,(466.2,587.3,698.5,932.3,698.5,587.3),.168,.58,.9);a=C['depois'];pad(a,C['calma']+.02,FA,1.30);arp(a+.03,C['calma']-.04,(523.3,698.5,880,1046.5,880,698.5),.168,.58,.9)
    a=C['calma'];pad(a,C['sono']+.02,SB,1.35);sobe(a+.03,(466.2,587.3,698.5),.50,1.4,.10);a=C['sono'];pad(a,C['desperta']-.28,DM,1.10);[K(a+.06+.30*j,f,.44-.06*j,1.3,.2*(-1)**j) for j,f in enumerate((880,698.5,587.3,440))]
    a=W(7,7)-.10;pad(a,C['prece']+.04,FA+[523.3],1.95);sobe(a+.02,(349.2,440,523.3,698.5,880,1046.5,1396.9),.64,1.6,.07);arp(a+.62,C['prece']-.05,(698.5,880,1046.5,880),.24,.44,1.0)
    a=C['prece'];pad(a,C['terreiro']+.02,SB,1.45);arp(a+.06,C['terreiro']-.04,(466.2,698.5,587.3,932.3),.30,.42,1.3);a=C['terreiro'];pad(a,C['chamado']+.02,FA,1.45);arp(a+.05,C['chamado']-.05,(523.3,698.5,880,698.5),.24,.44,.9)
    a=C['chamado'];pad(a,P.APERTA,SO_+[466.2],1.15);a=P.APERTA;pad(a,C['voce']+.02,RE,1.65);sobe(a+.02,(587.3,740,880,1174.7),.66,1.1,.07);arp(a+.42,C['voce']-.05,(587.3,740,880,740),.22,.46,.8)
    a=C['voce'];pad(a,C['fim']+.02,DM,1.20);arp(a+.05,C['fim']-.05,(587.3,698.5,880,698.5),.24,.42,.8);a=C['fim'];pad(a,P.D-.06,DM,1.15);arp(E(10)+.10,P.D-.42,(587.3,880,698.5,880),.36,.36,1.1)
    return y
CORTE_=dict(zip(P.NOMES,P.CORT[1:]))
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32')
    for t,g,v in((.0,'TUM',.32),(E(2)+.03,'TUM',.75),(C['quem']+.02,'TUM',.5),(E(4)+.04,'TUM',1.25),(C['nigeria']+.02,'TUM',.85),(E(6,8)+.03,'TUM',.8),(E(6)+.03,'TUM',.9),(E(7,1)+.03,'TUM',.6),(W(7,7)-.12,'TUM',1.0),(E(7)+.02,'TUM',.8),(C['prece']+.02,'TUM',.5),(P.APERTA+.01,'TUM',.8),(C['voce']+.02,'TUM',.8),(E(10)+.04,'TUM',1.15)):golpe(y,t,g,v)
    ritmo(y,C['nigeria']+.10,C['calma']-.06,.30);ritmo(y,C['terreiro']+.02,C['chamado']-.05,.52);ritmo(y,P.APERTA+.16,C['voce']-.05,.36);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    x(0,'grilos',-31,d=P.CORT[6]);[x(.28+.5*j,'relogio_',-27,k=j) for j in range(11) if .28+.5*j<C['respondeu']-.1];x(E(0)+.04,'tlim',-19,k=3);x(E(0)+.02,'w_brilho',-20,d=.34,fi=.02,fo=.2)
    x(C['nao']+.01,'rangido',-25);x(W(2)-.10,'pop',-20,k=1);x(W(2,1)-.11,'pop',-19,k=2);x(E(3,0)+.03,'nome_',-15,k=1)
    c=C['respondeu'];x(c+.02,'coracao',-17);m(C['podia']+.01,'zunido',-20,d=.16)
    c=C['nigeria'];x(c,'grilos',-26,d=C['calma']-c);m(c+.01,'zunido',-17,d=.24);x(c+.12,'tampa_',-17);x(C['calma']+.01,'w_tecido',-23,d=.3)
    c=C['sono'];x(c+.05,'w_surge',-25,d=1.0,fi=.3,fo=.4);a=W(7,7)-.12;x(a,'ceu',-15,d=1.6);x(a+.02,'w_brilho',-16,d=1.2,fi=.04,fo=.6);x(E(7)+.02,'tlim',-17,k=2)
    c=C['prece'];x(c,'chama_',-22,d=C['terreiro']-c);c=C['chamado'];m(c+.01,'zunido',-20,d=.14);x(c+.02,'toque_',-15);x(c+.95,'toque_',-24,k=1);x(c+1.72,'toque_',-22,k=1)
    a=P.APERTA;x(a,'clique_',-9);x(a+.10,'certo',-17);x(E(9)+.02,'w_brilho',-18,d=.5,fi=.02,fo=.3);m(C['voce']+.03,'carimbo',-17);x(C['fim'],'grilos',-31,d=P.D-C['fim']);x(E(10)+.08,'relogio_',-25);x(E(10)+.58,'relogio_',-26,k=1);x(VOLTA,'nome_',-4.0,k=0);return M,X
VOLTA=P.D-.86
'''
s=s[:i]+meio+s[j:]
a=s.index("    for a,b in((C['calou']");b=s.index(":r=n_(.10)",a);s=s[:a]+"    for a,b in((C['respondeu']-.04,W(4)-.05),(C['desperta']-.26,W(7,7)-.11)) if P.D>0 else ()"+s[b:]
s=s.replace("# silêncio antes de Obaluaê e antes da frase do respeito","# silêncio antes de 'Você respondeu?' e antes de 'Ou a mediunidade acordando'").replace("_g=C['rapido']+.06;","_g=C['terreiro']+.06;")
open(S+'chamaram/som_c.py','w',encoding='utf8').write(s);print('ok')
