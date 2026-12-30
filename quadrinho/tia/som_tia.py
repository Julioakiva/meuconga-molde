# som de "Minha tia fala mal de macumba!": festa na praia, sete pulos que sobem a escala, rádio de 1950, silêncio e a voz da tia
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o
_b=open(o+'/som_macumba.py',encoding='utf8').read();_b=_b[_b.index('import sys'):_b.index('def musica():')].replace('import tempo_macumba as P','import tempo_tia as P').replace("os.path.realpath(o+'/pecas_dificil.py').replace('pecas_dificil.py','som_dificil.py')","'/tmp/claude-0/s/549310663634/scratchpad/dificil/som_dificil.py'").replace("HUU=[_le(o+f'/risos/huu{k}.wav') for k in(1,2)];RIS=_le(RISADA)","HUU=RIS=None");exec(_b)
_w={}
def som_(n,a=0,d=None,fi=.02,fo=.15,tom=1.,longe=0): # pedaço de um som gravado; tom < 1 = mais grave; longe = abafado
    if n not in _w:_w[n]=_le(o+f'/efeitos/m/{n}.wav')
    x=_w[n][n_(a):]
    if tom!=1:x=np.interp(np.arange(int(len(x)/tom)-1)*tom,np.arange(len(x)),x).astype('float32')
    x=x[:n_(d) if d else None].copy()
    if longe:x=sosfilt(butter(2,longe,'low',fs=SR,output='sos'),x).astype('float32')
    i,j=min(len(x),n_(fi)),min(len(x),n_(fo));x[:i]*=np.linspace(0,1,i);x[len(x)-j:]*=np.linspace(1,0,j);return x
for _n in('mar','quebra','quebra2','splash','splash2','surge','gelo','carimbo','vidro','bolhas','brilho','sino','fogo1','fogo2','projetor','pulo','caneta','papel','festa','tecido','bulbo','boing'):PR['w_'+_n]=(lambda n:lambda a=0,d=None,fi=.02,fo=.15,tom=1.,longe=0:som_(n,a,d,fi,fo,tom,longe))(_n)
@som
def palma(k=0): # quatro pessoas batendo palma quase juntas
    r=np.random.default_rng(50+k);return sala(soma(*[(.012*r.random(),env(filtro(ruido(.05),900+300*r.random(),3600+1500*r.random()),.0005,.009+.004*r.random())*(.7+.5*r.random())) for _ in range(4)]),.25)
@som
def certo():return sala(soma((0,kal(784,.14)),(.08,kal(1046.5,.16)),(.16,kal(1318.5,.18)),(.24,kal(1568,.34)*1.1)),.35)
@som
def xiu(d=.34):t=tt(d);return (filtro(ruido(d),2300,5200)+.8*filtro(ruido(d),4200,9000))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.12) # pedindo silêncio
@som
def chiado(d=2.): # disco antigo: chiado e estalinhos
    r=np.random.default_rng(8);n=n_(d);y=filtro(ruido(d),900,5200)*.10;k=r.integers(0,n,int(d*22));y[k]+=r.normal(size=len(k))*1.6;return filtro(y,500,6000)*np.minimum(1,tt(d)[:n]/.05)*np.minimum(1,(d-tt(d)[:n])/.05)
q_=.118;SOL=(392,493.9,587.3,493.9,440,523.3,659.3,523.3,392,493.9,587.3,784,440,523.3,587.3,370);PASSO=(0,3,6,8,11,14) # levada de festa, em sol
LIN=[(392,493.9,587.3,784,587.3,493.9),(440,523.3,659.3,880,659.3,523.3),(392,587.3,784,987.8,784,587.3),(370,440,587.3,740,587.3,440)]
def levada(A,a,z,v=1.,ini=0,ago=1.,tom=1.,seco=False): # um compasso tem 16 passos; ini = passo em que começa
    k=ini;v*=1.7
    while a+(k-ini)*q_<z-.04:
        t=a+(k-ini)*q_;c,p=divmod(k,16)
        if p in PASSO:j=PASSO.index(p);A(t,'pizz',(.72 if p in(0,8) else .52)*v,.3*(-1)**j,f=LIN[c%4][j]*tom*.5,d=.13);seco or A(t,'pizz',.26*v,-.3*(-1)**j,f=LIN[c%4][j]*tom,d=.10)
        if p in(0,8):A(t,'pizz',.60*v,0,f=(98,110,98,73.4)[c%4]*(1 if p==0 else 1.5)*tom,d=.17)
        if ago and p in(0,3,6,10,12):A(t,'agogo',.10*v*ago,.4)
        k+=1
COPIOU=P.COPIOU;SOLTOU=W(6,2)-.02;MEL=(392,440,493.9,523.3,587.3,659.3,740) # os sete pulos sobem a escala; Iemanjá fecha em sol
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32')
    def faz(fn):
        z=np.zeros_like(y);A=lambda t,s,g,p=0,**k:poe_(z,max(0,t),PR[s](**k),g,p);K=lambda t,f,g,d=.55,p=0:poe_(z,max(0,t),sala(kal(f,d),.5),g,p);fn(A,K,z);return z
    def f1(A,K,z): # a festa: a tia que "não é da umbanda"
        levada(A,0,C['branco'],1.,0);levada(A,C['branco'],C['ondas']+.10,1.,0,.8);[K(W(2,2)+.05*j,f,.5,.6,.3*(-1)**j) for j,f in enumerate((784,987.8,1174.7,1568))]
        for k,(a,f) in enumerate(zip(P.PULOS,MEL)):K(a,f,1.15,.45,.3*(-1)**k);A(a,'pizz',.8,-.3*(-1)**k,f=f/2,d=.14)
        a=C['iemanja'];poe_(z,a-.04,colchao([98,196,293.7,392,493.9],C['rosa']-a+.3),1.5);[K(a+.02+.075*j,f,.80-.03*j,.9,.35*(-1)**j) for j,f in enumerate((784,987.8,1174.7,1568,1975.5))]
        levada(A,C['rosa'],SOLTOU-.05,.9,0,.6);[K(SOLTOU+.02+.062*j,f,.44,.35,.3*(-1)**j) for j,f in enumerate((1568,1318.5,1174.7,987.8,784,659.3,587.3))];levada(A,C['oferenda']+.05,C['umband'],.8,0,.5)
        a=C['umband'];[A(a+.02+.118*j,'pizz',.70,.3*(-1)**j,f=f,d=.12) for j,f in enumerate((196,207.7,220,233.1,246.9,261.6,277.2,293.7)) if a+.02+.118*j<W(8,3)-.05];[K(W(8,3)-.03+.05*j,f,.8,.7,.3*(-1)**j) for j,f in enumerate((784,987.8,1174.7))]
        levada(A,C['umavez']+.02,C['ano50']-.10,1.,0,.8);[K(P.APERTA+.05+d,f,.60,.5,.3*(-1)**j) for j,(d,f) in enumerate(((0,784),(.10,987.8),(.20,1174.7),(.32,1568)))]
    def f2(A,K,z): # rádio velho de 1950
        levada(A,C['ano50']+.10,COPIOU-.40,.75,0,1.);[A(C['povo']+q_*8*j,'palma',.55,.2*(-1)**j,k=j) for j in range(40) if C['povo']+q_*8*j<COPIOU-.45];m=(784,0,740,784,880,0,784,659.3,587.3,0,659.3,587.3,493.9,0,587.3,0)
        [K(C['ano50']+.10+q_*2*j,f,.60,.4,0) for j,f in enumerate(m*3) if f and C['ano50']+.10+q_*2*j<COPIOU-.45]
    def f3(A,K,z): # todo mundo de branco: a festa volta inteira. Depois, a pergunta
        a=COPIOU+.04;levada(A,a,C['antes']-.02,.95,0,1.2);[K(a+.055*j,f,.95,.8,.35*(-1)**j) for j,f in enumerate((784,987.8,1174.7,1568,1975.5))];poe_(z,a,colchao([98,196,293.7,392,493.9],C['antes']-a+.2),1.2)
        a=C['antes'];[A(a+.10+q_*2*j,'pizz',.62,.3*(-1)**j,f=f,d=.13) for j,f in enumerate((293.7,220,311.1,220,329.6,220,349.2,370,392,440)) if a+.1+q_*2*j<E(12)+.10]
        a=C['sauda'];[A(a+.05+q_*2*j,'pizz',.40+.05*j,.2*(-1)**j,f=f,d=.13) for j,f in enumerate((146.8,146.8,164.8,164.8,185,185,196,220,246.9)) if a+.05+q_*2*j<E(13,4)-.10]
        a=C['odoya'];poe_(z,a-.02,colchao([98,196,293.7,392,493.9,587.3],C['nunca']-a+.15),1.9);[K(W(13,5)-.04+.06*j,f,1.0-.03*j,1.1,.35*(-1)**j) for j,f in enumerate((587.3,784,987.8,1174.7,1568,1975.5))]
        a=C['nunca'];[A(W(14)-.10+q_*2*j,'pizz',.70,.3*(-1)**j,f=f,d=.13) for j,f in enumerate((196,246.9,293.7,246.9)) if W(14)-.1+q_*2*j<W(14,2)-.08];[A(W(14,2)+.02+.13*j,'pizz',.95,.2*(-1)**j,f=f,d=.18) for j,f in enumerate((293.7,246.9,196))]
    def f4(A,K,z): # a tia: colchão e sininhos. Depois do "Tia?!", a festa volta e encaixa no começo do vídeo
        a=W(15)-.10;poe_(z,a,colchao([98,146.8,196,293.7,392,493.9],C['tiaq']-a),1.8);[K(W(15)+.02+.085*j,f,.80,1.0,.35*(-1)**j) for j,f in enumerate((784,987.8,1174.7,1568))];[K(W(15,2)+.02+.07*j,f,.80,1.0,.35*(-1)**j) for j,f in enumerate((1174.7,1568,1975.5,2349.3))]
        n_p=int((P.D-(P.PERGUNTA+.16))/q_);a=P.D-n_p*q_;levada(A,a,P.D,1.5,(-n_p)%64,.7)
    Z=[faz(f) for f in(f1,f2,f3,f4)];ac=lambda q:db(q[np.abs(q).max(1)>.02*np.abs(q).max()]);r=sosfilt(butter(3,(520,2700),'band',fs=SR,output='sos'),Z[1].mean(1));t=np.arange(len(r))/SR;r=np.interp(np.arange(len(r))+SR*.0011*np.sin(2*math.pi*.9*t)+SR*.00025*np.sin(2*math.pi*6.3*t),np.arange(len(r)),r);Z[1]=np.stack([r,r],1).astype('float32') # mono, abafado e com o balanço do disco
    b=ac(Z[0]);return sum(q*10**((b+d-ac(q))/20) for q,d in zip(Z,(0,-1.0,1.0,.5)))
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32');golpe(y,.0,'TUM',1.0);golpe(y,.02,'PA',.6);ritmo(y,q_*4,C['ondas'],.34,q_,4)
    for a in P.PULOS:golpe(y,a,'TUM',.62);golpe(y,a+.01,'TA',.4)
    golpe(y,C['iemanja']+.02,'TUM',1.0);ritmo(y,C['rosa'],SOLTOU,.34);ritmo(y,C['oferenda']+.05,C['umband'],.32);golpe(y,W(8,3)-.04,'TUM',1.0);golpe(y,W(8,3)-.03,'PA',.6);ritmo(y,C['umavez']+.02,C['ano50']-.12,.38);golpe(y,W(9,1)-.04,'TUM',1.)
    golpe(y,COPIOU+.04,'TUM',1.1);golpe(y,COPIOU+.05,'PA',.8);ritmo(y,COPIOU+.04,C['antes']-.05,.62);k=0
    for t in np.arange(C['sauda']+.1,E(13,4)-.05,.10):golpe(y,t,'ti',.16+.030*k);k+=1 # o couro que cresce antes da saudação
    golpe(y,W(13,5)-.05,'TUM',1.1);golpe(y,W(13,5)-.03,'DUM',.7);golpe(y,W(14,2)-.02,'TUM',.9);golpe(y,W(14,2),'PA',.6);golpe(y,C['tiaq']+.03,'TUM',1.1);golpe(y,C['tiaq']+.04,'PA',.8)
    n_p=int((P.D-(P.PERGUNTA+.16))/q_);ritmo(y,P.D-n_p*q_,P.D-.02,.34,q_,(-n_p)%16);return y
def abertas(L,a,z): # a que horas cada fogo do desenho abre
    S=[]
    for x,y,r_,fa,pe in L:
        k=math.ceil((a+fa-.26)/pe)
        while k*pe+.26-fa<z:S.append(k*pe+.26-fa);k+=1
    return sorted(S)
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    for k in range(6): # o mar o tempo todo (some no trecho de 1950 em que é filme antigo)
        t=6.4*k
        if t<P.D-.3:x(t,'w_mar',-22,a=.2 if k%2 else 2.6,d=min(6.8,P.D-t),fi=.01 if k==0 else .5,fo=.5 if t+6.8<P.D else .01)
    FL=((0,0,0,.90,1.55),(0,0,0,.35,1.75),(0,0,0,1.45,1.95));L0=((0,0,0,.62,1.55),(0,0,0,1.18,1.75),(0,0,0,.10,1.95));j=0
    for n,L,v in(('abre',L0,-17),('quecor',FL,-19),('ondas',((0,0,0,.3,1.4),(0,0,0,1.0,1.6)),-20),('rosa',((0,0,0,.8,1.5),(0,0,0,.1,1.8)),-18),('umband',FL,-20),('umavez',FL,-19),('segue',FL,-21),('antes',FL,-19),('sauda',FL,-23),('nunca',FL,-20),('fim',FL,-20)):
        a=C[n];z=P.CORT[P.NOMES.index(n)+1]-(P.PANO_ if n=='fim' else 0)
        for t in abertas(L,a,z):x(t+.05,'w_fogo2',v,tom=(.82,1.,.70,.92)[j%4],longe=(2600,3800,1900)[j%3],fi=.002);j+=1
    x(.0,'w_fogo1',-13,d=1.6,longe=2600,fi=.002,fo=.9)
    c=C['quecor'];m(c-.05,'zunido',-15,d=.18);[x(c+.08+.13*k,'pop',-10,k=k) for k in range(5)];x(W(1,6)-.03,'plim',-13,k=1)
    c=C['branco'];x(c-.12,'w_tecido',-9,tom=1.1);x(c+.16,'pop',-10,k=3);x(W(2,2)-.03,'w_brilho',-13,d=1.0,fo=.5)
    c=C['roupa'];x(c+.0,'w_papel',-10,fi=.004);x(c+.16,'pop',-9,k=4);m(c+.16,'carimbo',-13);x(W(3,2)-.07,'w_caneta',-6,fi=.002,fo=.02);x(W(3,2)+.10,'plim',-14,k=3)
    x(C['ondas']+.02,'w_splash2',-15,d=.8)
    for k,a in enumerate(P.PULOS):x(a-.01,'w_pulo',-9+.4*k,tom=.86+.055*k,fi=.002)
    c=C['iemanja'];x(c-.04,'w_surge',-8,d=1.5,fi=.02,fo=.8);x(c-.04,'w_quebra2',-14,a=.95,d=1.3,fi=.1,fo=.6);x(c+.05,'w_sino',-13,d=1.4,fo=.8)
    m(SOLTOU-.05,'zunido',-10,d=.26);x(SOLTOU+.49,'w_splash',-8,fi=.002);x(SOLTOU+.52,'w_splash2',-15,d=.7)
    c=C['oferenda'];x(c+.02,'w_papel',-12,fi=.004);x(c+.21,'w_caneta',-7,fi=.002,fo=.02);x(W(7,2)-.05,'w_caneta',-6,fi=.002,fo=.02);x(W(7,2)+.02,'certo',-10);x(c+.05,'w_brilho',-17,d=.9,fo=.4)
    m(C['umband']-.05,'zunido',-13,d=.18);m(W(8,3)-.03,'peso',-8);a=W(9,1)-.04;x(a-.02,'w_carimbo',-6,a=.55,fi=.001,fo=.05);m(a,'carimbo',-9);x(C['umavez']+.04,'pop',-12,k=1)
    c=C['segue'];x(c+.02,'pop',-11,k=1);m(W(17,3)-.12,'zunido',-15,d=.24);a=P.APERTA;x(a-.01,'tapa',-8);m(a,'peso',-13);x(a+.05,'plin2',-10);[x(a+.20+.08*k,'plim',-17,k=k) for k in range(3)];m(a+.42,'zunido',-16,d=.2)
    c=C['ano50'];x(c-.02,'w_bulbo',-7,fi=.001);x(c+.02,'chiado',-19,d=COPIOU-.10-c);t=c+.05
    while t<COPIOU-.35:x(t,'w_projetor',-19,a=.10,d=min(1.9,COPIOU-.12-t),fi=.03,fo=.06);t+=1.84
    m(W(10,1)-.08,'carimbo',-7);m(W(10,1)-.07,'peso',-10);m(W(10,13)-.06,'carimbo',-10);[x(W(11,2)+.10+.22*k,'plim',-17,k=k+1) for k in range(4) if W(11,2)+.1+.22*k<COPIOU-.35]
    a=COPIOU+.02;x(a,'w_fogo1',-9,fi=.002,d=2.2,fo=1.0);x(a+.03,'w_brilho',-11,d=1.3,fo=.6);[x(a+.05+.13*k,'pop',-13,k=k+2) for k in range(3)];x(a+.12,'w_festa',-15,d=1.9,fi=.12,fo=.9);x(a+.30,'w_fogo2',-14,tom=.85,fi=.002);x(a+.72,'w_fogo2',-16,tom=1.05,fi=.002)
    [x(W(12,4)+.10*k,'pop',-11,k=(3,4,1)[k]) for k in range(3)];m(C['antes']-.04,'zunido',-16,d=.16)
    a=W(13,5)-.05;m(a,'carimbo',-8);x(a,'w_surge',-8,d=1.6,fi=.01,fo=.8);x(a-.04,'w_quebra2',-11,a=.95,d=1.5,fi=.05,fo=.7);x(a+.05,'w_sino',-11,d=1.5,fo=.8);x(a+.15,'pop',-15,k=2)
    m(W(14,2)-.03,'peso',-10)
    x(C['tia']+.05,'w_mar',-14,a=7.2,d=W(15)-C['tia']+.6,fi=.25,fo=.7);x(W(15)-.62,'w_splash2',-20,d=.8,fi=.08);x(W(15)-.10,'w_sino',-13,d=1.6,fo=.9);x(W(15)+.05,'w_brilho',-16,d=1.5,fi=.05,fo=.7);[x(W(15,2)+.10+.05*k,'w_fogo2',-14,tom=(.8,.95,.7)[k],longe=5200,fi=.002) for k in range(3)];x(W(15,2)+.10,'w_fogo1',-14,d=1.6,longe=4200,fi=.002,fo=.9)
    a=C['tiaq'];x(a-.08,'arranha',-9,d=.26);m(a+.02,'peso',-6)
    c=C['fim'];m(c+.13,'carimbo',-9);x(c+.40,'pop',-11,k=4);x(c+.46,'plim',-12,k=3);x(c+.12,'w_brilho',-17,d=1.1,fi=.05,fo=.5);[x(c+.64+.16*k,'pop',-12,k=(1,3)[k]) for k in range(2)];x(P.D-P.PANO_-.04,'w_tecido',-8,tom=.95,fi=.05,fo=.10);m(P.D-.62,'pano',-12);return M,X
def voz():
    y=np.zeros(n_(P.D)+SR,'float32')
    for a,b,d in P.PED:
        s=VOZ[n_(max(0,a)):n_(b)].copy();r=n_(.008);s[:r]*=np.linspace(0,1,r);s[-r:]*=np.linspace(1,0,r);i=n_(max(0,a)+d);s=s[max(0,-i):];i=max(0,i);y[i:i+len(s)]+=s[:len(y)-i]
    return y[:n_(P.D)]
if __name__=='__main__':
    import time;t0=time.time();passo=lambda s:print(s,round(time.time()-t0,1),'s',flush=True)
    y=voz();rv=db(VOZ[np.abs(VOZ)>.01]);M,X=lista();e=Efeitos(o).monta(M,P.D,rv);passo('efeitos');n=len(e);y=y[:n];z=np.zeros((n+6*SR,2),'float32')
    for k,(t,s,d,a) in enumerate(X):w=PR[s](**a);w=w*10**((d+rv-nivel(w))/20);poe_(z,t,w,1,0 if s.startswith('w_') or s in('certo','xiu','chiado','arranha') else .3*(-1)**k)
    at=atabaque()[:n];a_=COPIOU+.04;q=nivel(at[n_(a_):n_(a_+.4)].mean(1));at=at*10**((-6.0+rv-q)/20);z=z[:n]+at;passo('sons e atabaque')
    mu=musica()[:n];act=lambda q:db(q[np.abs(q).max(1)>1e-4]);mu=mu*10**((-14.5+rv-act(mu))/20)
    c=np.ones(n);g=np.ones(n)
    for a,b in((COPIOU-.36,COPIOU+.03),(E(13,4)+.06,C['odoya']-.03),(E(14)+.16,W(15)-.11),(C['tiaq']-.02,P.PERGUNTA+.10)):r=n_(.07);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncios antes das falas fortes
    mu=mu*c[:,None];passo('música')
    ev=media(np.abs(y),.12)[:n];ev=np.clip(ev/(.35*10**(rv/20)),0,1);du=1-.36*media(ev,.25)[:n];mus=mu*du[:,None];fx=(e+z)*(1-.34*media(ev,.10)[:n])[:,None];x=y[:n,None]+fx+mus;x[-n_(.006):]*=np.linspace(1,.6,n_(.006))[:,None];pk=np.abs(x).max();grava(o+'/som/tudo.wav',x*.9/pk)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;m=json.loads(r[r.rindex('{'):r.rindex('}')+1]);g=-14-float(m['input_i'])
    for _ in range(4):
        subprocess.run(['ffmpeg','-y','-v','error','-i',f'{o}/som/tudo.wav','-af',f'aresample=192000,volume={g:.2f}dB,alimiter=limit=0.785:attack=4:release=70:level=disabled,aresample=48000',f'{o}/som/tudo-final.wav'],check=True)
        r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo-final.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
        if abs(I+14)<.2:break
        g+=-14-I
    passo('final');print('volume',I,'LUFS, pico',pk);q=lambda s,a,b:round(float(db(s[n_(a):n_(b)])),1);print('duração',round(n/SR,2),'| voz',q(y,0,P.D),'música: festa',q(mus,0,C['ondas']),'1950',q(mus,C['povo'],COPIOU-.5),'todos de branco',q(mus,COPIOU+.1,C['antes']),'tia',q(mus,W(15),C['tiaq']),'fim',q(mus,P.PERGUNTA+.3,P.D),'efeitos',q(fx,0,P.D))
    print('silêncio antes da tia (dB, com o mar):',q(x,E(14)+.25,W(15)-.12),'| voz da tia',q(y,W(15),E(15)))
    print('voz acima do resto, pedaço por pedaço (dB):',[(f'{f}:{a}',round(q(y,W(f,a),E(f,b))-q(fx+mus,W(f,a),E(f,b)))) for f,a,b,_ in P.PEDA])
