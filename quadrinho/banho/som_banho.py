# som de "Banho da virada": mar, aviso sério, chuveiro, água fervendo, tampa, coador, água no corpo, vento, folhas na terra e a praia da virada
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_banho as P');exec(_b)
_m=open('/tmp/claude-0/s/549310663634/scratchpad/mulambo/som_mulambo.py',encoding='utf8').read()
@som
def ceu(d=2.2,F=(261.6,329.6,392,523.3,659.3)): # coro de luz
    t=tt(d);y=sum(np.sin(2*math.pi*f*(1+k_)*t+p+.9*np.sin(2*math.pi*5.1*t+p))/(1+j*.35) for j,f in enumerate(F) for k_,p in((-.0025,0),(.0025,1.7)));y=y+.10*filtro(ruido(d),2500,9000);return sala(y*np.minimum(1,t/(d*.30))**1.4*np.minimum(1,(d-t)/(d*.34)),.6)
@som
def chuveiro_(d=2.): # água do chuveiro
    t=tt(d);x=filtro(ruido(d),1500,8500)*.55+filtro(ruido(d),420,1500)*.40;x*=.86+.14*np.interp(t,np.linspace(0,d,int(d*22)+2),rg.random(int(d*22)+2));L=[(0,x*np.minimum(1,t/.12)*np.minimum(1,(d-t)/.18))];r=np.random.default_rng(18)
    for _ in range(int(40*d)):L.append((r.random()*(d-.08),env(filtro(ruido(.012),1300+2300*r.random(),7600),.0004,.003)*(.4+1.0*r.random())))
    return sala(soma(*L)[:len(t)],.16)
@som
def ferve_(d=2.5): # água fervendo: bolhas que estouram
    t=tt(d);r=np.random.default_rng(27);L=[(0,(filtro(ruido(d),180,760)*.34+filtro(ruido(d),2600,7500)*.05)*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.25))]
    for _ in range(int(34*d)):a=.035+.03*r.random();f=300+520*r.random();L.append((r.random()*(d-.1),env(glis([f,f*(1.7+.5*r.random())],a),.002,a*.34)*(.35+.85*r.random())))
    return sala(soma(*L)[:len(t)],.14)
@som
def clique_():return soma((0,env(filtro(ruido(.02),1600,7000),.0003,.004)*1.5),(0,env(glis([460,190],.05),.001,.012)),(.055,env(filtro(ruido(.02),900,4600),.0003,.007)*1.1),(.055,env(glis([330,150],.05),.001,.014)*.8)) # botão do fogão
@som
def tampa_(): # tampa na panela
    t=tt(1.2);r=np.random.default_rng(9);y=sum(a*np.sin(2*math.pi*f*t+r.random()*6)*np.exp(-t/q) for f,a,q in((588,.50,.16),(937,.46,.22),(1412,.38,.20),(2130,.28,.15),(3080,.18,.10),(4380,.10,.06)))*np.minimum(1,t/.001)
    return sala(soma((0,y),(0,env(filtro(ruido(.05),500,5200),.0004,.010)*1.6),(0,env(glis([170,70],.2),.001,.05)*1.6),(.075,y[:n_(.5)]*.36),(.125,y[:n_(.4)]*.18)),.18)
@som
def folhas_(d=.36,k=0): # ervas mexendo
    r=np.random.default_rng(50+k);t=tt(d);x=filtro(ruido(d),1500+300*(k%3),8800)*np.interp(t,np.linspace(0,d,int(d*46)+2),r.random(int(d*46)+2)**2.2);return x*np.sin(math.pi*np.minimum(1,t/d))**.6
@som
def broto_(): # a planta nascendo
    t=tt(.6);f=260*2**(1.35*(t/.6)**.7);return sala(soma((0,np.sin(2*math.pi*np.cumsum(f)/SR)*np.sin(math.pi*t/.6)**.8*.5),(.0,PR['folhas_'](.45,3)*.8),(.46,kal(1174.7,.35)*.9),(.54,kal(1568,.4)*.7)),.3)
@som
def passo_(k=0): # número do passo entrando
    f=(587.3,659.3,740,880,987.8)[k];return sala(soma((0,env(filtro(ruido(.03),900,5200),.0004,.007)*1.1),(0,env(glis([240,110],.12),.001,.03)*1.1),(.015,kal(f,.22)),(.085,kal(f*1.5,.34)*.9)),.22)
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');K=lambda t,f,g,d=.8,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    # aviso: nota grave e parada, sem brincadeira
    a=C['nada'];pad(0,a+.10,[73.4,110,146.8,220],.95);[K(.10+.36*j,f,.50,.9,.3*(-1)**j) for j,f in enumerate((587.3,440,587.3,659.3,587.3))]
    pad(a,P.XIS-.10,[58.3,87.3,116.5,174.6],1.15);pad(C['queima'],C['mancha']+.02,[55,82.4,110,164.8,174.6],1.20);pad(C['mancha']+.10,C['ervas']-.02,[49,73.4,98,116.5,174.6],1.30);[K(t,f,.42,1.2,p) for t,f,p in((C['mancha']+.16,233.1,-.3),(W(1,10)+.04,174.6,.3))]
    # a pergunta e as ervas: abre a luz
    a=C['ervas'];pad(a,C['boas']+.10,[98,146.8,196,246.9],.80);[K(a+.16+.30*j,f,.52,.8,.3*(-1)**j) for j,f in enumerate((392,493.9,587.3,740,880))]
    a=C['boas'];pad(a,C['assim']+.10,[65.4,130.8,196,261.6,329.6],1.10);[K(a+.10+.24*j,f,.62,.9,.3*(-1)**j) for j,f in enumerate((523.3,659.3,784,987.8,784,659.3,784,1046.5))]
    # os passos: a mesma levada calma, trocando o acorde
    H=(('assim','um',(98,146.8,196,246.9,293.7),(392,587.3,493.9,784)),('um','dois',(73.4,110,146.8,220,293.7),(440,587.3,740,587.3)),('dois','tampa',(82.4,123.5,164.8,246.9),(493.9,659.3,784,659.3)),('tampa','coa',(65.4,98,130.8,196,329.6),(523.3,659.3,784,987.8)),('coa','joga',(98,146.8,196,246.9),(392,587.3,493.9,784)),('joga','cabeca',(73.4,110,146.8,220,293.7),(440,587.3,740,880)),('quatro','cinco',(82.4,123.5,164.8,246.9),(493.9,659.3,784,987.8)),('cinco','agradece',(65.4,98,130.8,196,329.6),(523.3,659.3,784,659.3)))
    for A_,Z_,F,M_ in H:a,z=C[A_],C[Z_];pad(a,z+.10,list(F),.86);[K(a+.06+.27*j,M_[j%4]*(1 if j%8<4 else (1,1,1.5,1)[j%4] if M_[2]*1.5<1200 else 1),.56 if j%4==0 else .42,.7,.3*(-1)**j) for j in range(40) if a+.06+.27*j<z-.08]
    # cabeça sagrada: tudo para, e volta com luz
    a=C['cabeca'];[K(a+.06+.20*j,f,.46,.5,.3*(-1)**j) for j,f in enumerate((587.3,740,880)) if a+.06+.2*j<W(7,2)-.05]
    a=C['sagrada'];pad(a,C['quatro']+.10,[49,98,146.8,196,246.9,293.7],1.25);[K(a+.14+.30*j,f,.44,1.1,.3*(-1)**j) for j,f in enumerate((587.3,784,987.8,880,784,740,587.3,784,880,987.8)) if a+.14+.3*j<C['quatro']-.1]
    a=C['agradece'];pad(a,C['manda']+.10,[98,146.8,196,246.9,392],1.10);[K(a+.05+.10*j,f,.62,1.1,.35*(-1)**j) for j,f in enumerate((392,493.9,587.3,784,987.8,1174.7))]
    a=C['manda'];pad(a,C['fim']+.10,[73.4,110,146.8,220,293.7,370],1.25);M_=(587.3,740,880,1174.7,1108.7,880,987.8,740,880,587.3);[K(a+.04+.236*j,M_[j%10],.66,.7,.3*(-1)**j) for j in range(40) if a+.04+.236*j<C['fim']-.08]
    a=C['fim'];pad(a-.10,P.D-.30,[98,146.8,196,246.9,293.7,392],1.15);G_=(392,587.3,493.9,784,587.3,987.8,784,587.3);[K(a+.04+.27*j,G_[j%8],.60 if j%4==0 else .46,.8,.3*(-1)**j) for j in range(40) if a+.04+.27*j<P.D-.50]
    return y
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32');golpe(y,0,'TUM',.55);golpe(y,P.XIS-.01,'TUM',1.0);golpe(y,P.XIS+.02,'TA',.45) # o X
    for t in(C['queima']+.02,C['queima']+1.02,C['mancha']+.02,W(1,10)-.02):golpe(y,t,'TUM',.70) # coração batendo grave
    ritmo(y,C['casa']+.02,C['quatro']-.06,.42,cresce=.3);golpe(y,C['casa'],'TUM',.7);ritmo(y,C['manda']+.02,C['fim']-.05,.50);golpe(y,C['fim'],'TUM',.8);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    c=C['nada'];x(0,'w_quebra2',-13,a=.9,d=1.7,fi=.02,fo=.7);x(0,'w_mar',-20,a=2.0,d=c+.2,fi=.1,fo=.3);m(.01,'carimbo',-12)
    m(c-.05,'zunido',-15,d=.18);x(c+.04,'folhas_',-13,d=.40,k=1);t=P.XIS;m(t-.13,'zunido',-13,d=.15);m(t,'peso',-7);m(t+.01,'carimbo',-9);x(t+.02,'risca_',-13,d=.22)
    c=C['queima'];m(c-.03,'zunido',-16,d=.14);a=W(1,2);x(c+.02,'folhas_',-15,d=.5,k=2);x(a-.05,'frita',-15,d=C['mancha']-a+.02);c=C['mancha'];m(c+.02,'peso',-8);x(c+.05,'frita',-20,d=1.7);a=W(1,10)-.04;m(a,'peso',-11);[x(a+.02+.05*k,'pop',-17,k=k) for k in range(3)]
    c=C['ervas'];[x(c+d,'pop',-15,k=k) for k,d in enumerate((.10,.24,.36))]
    for k,t in enumerate((W(3,0)-.05,W(3,2)-.10)):x(t,'folhas_',-9,d=.42,k=3+k);x(t+.05,'plim',-15,k=2*k);x(t+.02,'pop',-15,k=1+k)
    c=C['assim'];m(c-.02,'zunido',-16,d=.14);m(c+.07,'carimbo',-10);[x(c+.12+.075*k,'pop',-20,k=k) for k in range(5)]
    for k,f in enumerate((4,5,6,9,10)):x(W(f)-.02,'passo_',-9,k=k)
    c=C['um'];z=C['dois'];a=W(4,1)-.10;x(a,'chuveiro_',-17,d=z-a+.05);a=W(4,3)-.05;x(a,'pop',-13,k=3);[x(a+.25+.21*k,'pop',-20,k=k%5) for k in range(5) if a+.25+.21*k<z-.05]
    c=C['dois'];a=W(5,1)-.15;x(a,'ferve_',-14,d=P.APAGA-a+.25);x(P.APAGA-.01,'clique_',-6);x(P.APAGA+.04,'vapor_' if 'vapor_' in PR else 'folhas_',-24,**({} if 'vapor_' in PR else dict(d=.5,k=7)))
    c=C['tampa'];x(c+.10,'folhas_',-13,d=.7,k=5);x(c+.44,'w_splash2' if 'w_splash2' in PR else 'splash',-21,**(dict(d=.5) if 'splash' in PR and 'w_splash2' not in PR else dict(a=0,d=.5,fo=.2)));x(P.TAMPA,'tampa_',-6);m(P.TAMPA+.15,'carimbo',-14)
    c=C['coa'];a=W(6,1)-.22;z=W(6,2);x(a,'w_derrama',-12,a=.3,d=max(.5,z-a+.10),fi=.06,fo=.25);x(a+.10,'folhas_',-18,d=.5,k=6);[x(z+.12+.22*k,'gota',-19) for k in range(3)];m(W(6,3)-.04,'carimbo',-15)
    a=W(6,5)-.12;z=C['cabeca'];m(C['joga']-.02,'zunido',-17,d=.14);x(a,'w_derrama',-11,a=.5,d=z-a+.10,fi=.05,fo=.25);x(a+.02,'splash',-13,d=.7);x(a+.1,'chuveiro_',-22,d=z-a);m(W(6,7)-.09,'carimbo',-15)
    x(W(7,2)-.05,'pop',-13,k=2);c=C['sagrada'];x(c-.05,'w_sino',-13,d=2.4,fo=1.3);x(c,'ceu',-14,d=2.0,F=(293.7,392,493.9,587.3,784));x(c+.2,'w_brilho',-18,d=1.4,fi=.05,fo=.7)
    c=C['casa'];t=c+.236
    while t<C['quatro']-.10:x(t,'palma',-17);t+=.472
    c=C['quatro'];a=W(9,4)-.05;[x(c+.25+.24*k,'gota',-19) for k in range(4) if c+.25+.24*k<a-.1];x(a-.10,'vento',-13,d=1.7);m(a,'carimbo',-11);x(a+.02,'risca_',-15,d=.2);m(a+.17,'carimbo',-14)
    c=C['cinco'];m(c+.02,'zunido',-16,d=.2);a=W(10,1)-.05;x(a,'folhas_',-10,d=.9,k=1);x(a+.75,'folhas_',-12,d=.7,k=4);[x(a+.62+.16*k,'castanha' if 'castanha' in PR else 'pop',-21,**(dict(k=k) if 'castanha' in PR else dict(k=0))) for k in range(6)]
    c=C['agradece'];x(c+.04,'broto_',-9);x(c+.30,'w_brilho',-16,d=1.1,fo=.6)
    c=C['manda'];x(c-.05,'w_quebra2',-15,a=.9,d=1.7,fi=.05,fo=.6);x(c,'w_mar',-18,a=2.6,d=C['fim']-c+.3,fi=.2,fo=.4);x(c+.02,'vento',-20,d=1.6);m(c-.02,'zunido',-13,d=.45);t=c+.236
    while t<C['fim']-.10:x(t,'palma',-17);t+=.472
    B=sorted((round(k*pe-fa+.26,3),j) for j,(fa,pe) in enumerate(((.2,1.35),(.8,1.5),(1.2,1.7))) for k in range(60) if c<k*pe-fa+.26<C['fim']-.15)
    for k,(b,j) in enumerate(B):x(b,'fogo_',(-11,-11,-13)[j],k=k,longe=.5)
    c=C['fim'];m(c-.02,'zunido',-14,d=.16);x(c+.02,'folha_' if 'folha_' in PR else 'folhas_',-10,**(dict(k=1) if 'folha_' in PR else dict(d=.25,k=1)));m(c+.11,'carimbo',-10);m(c+.56,'carimbo',-9);x(c+.60,'plim',-14,k=2);x(P.D-.62,'w_mar',-24,a=2.0,d=.60,fi=.4,fo=.04);m(P.D-.44,'zunido',-16,d=.30);return M,X
_wb=open('/tmp/claude-0/s/549310663634/scratchpad/branco/som_branco.py',encoding='utf8').read()
for _n in('fogo_','folha_'):_i=_wb.index('@som\ndef '+_n+'(');exec(_wb[_i:_wb.index('@som',_i+4)])
for _n in('palma',):_i=_m.index('@som\ndef '+_n+'(');exec(_m[_i:_m.index('@som',_i+4)])
_i=_wb.index('def voz():');_f=_wb[_i:]
_a=_f.index("    c=np.ones(n)");_z=_f.index("    mu=mu*c[:,None]")
_f=_f[:_a]+"    c=np.ones(n)\n    for a,b in((P.XIS-.12,C['queima']-.02),(W(7,2)+.30,C['sagrada']-.02)):r=n_(.06);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes da frase forte\n"+_f[_z:]
_f=_f.replace("C['areia']","C['manda']").replace("_g=W(3,3)-.06;","_g=P.XIS-.01;").replace("at=at*10**((-6.0+rv-q)/20)","at=at*10**((-7.0+rv-q)/20)").replace("(-14.5+rv-act(mu))","(-13.5+rv-act(mu))")
exec(_f)
