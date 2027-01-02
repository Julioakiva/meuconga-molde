# som de "Cheiro de café e ninguém fez café!": fungada, bule vazio, um som para cada guia, feijão queimando, silêncio e o gole de café
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o
_b=open(o+'/som_macumba.py',encoding='utf8').read();_b=_b[_b.index('import sys'):_b.index('def musica():')].replace('import tempo_macumba as P','import tempo_cheiro as P').replace("os.path.realpath(o+'/pecas_dificil.py').replace('pecas_dificil.py','som_dificil.py')","'/tmp/claude-0/s/549310663634/scratchpad/dificil/som_dificil.py'").replace("HUU=[_le(o+f'/risos/huu{k}.wav') for k in(1,2)];RIS=_le(RISADA)","HUU=RIS=None");exec(_b)
_w={}
def som_(n,a=0,d=None,fi=.02,fo=.15): # pedaço de um som gravado
    if n not in _w:_w[n]=_le(o+f'/efeitos/m/{n}.wav')
    x=_w[n][n_(a):][:n_(d) if d else None].copy();i,j=min(len(x),n_(fi)),min(len(x),n_(fo));x[:i]*=np.linspace(0,1,i);x[len(x)-j:]*=np.linspace(1,0,j);return x
for _n in('fareja','pote','tampa','asas','fritura','gole','gole2','folhas','puf','papel','saia','passaro','corre','grilo','relogio','brilho','sino','carimbo'):PR['w_'+_n]=(lambda n:lambda a=0,d=None,fi=.02,fo=.15:som_(n,a,d,fi,fo))(_n)
RI_P=os.environ.get('RISO_POMBA',o+'/efeitos/m/riso_p.wav');RI_E=o+'/efeitos/m/riso_e.wav' # a da Pomba Gira é provisória até a voz dela ser gravada
RIP,RIE=_le(RI_P),_le(RI_E)
def corta_(x,a=0,d=None,fi=.01,fo=.12):x=x[n_(a):][:n_(d) if d else None].copy();i,j=min(len(x),n_(fi)),min(len(x),n_(fo));x[:i]*=np.linspace(0,1,i);x[len(x)-j:]*=np.linspace(1,0,j);return x
@som
def riso_p(a=0,d=None,fi=.01,fo=.12):return sala(corta_(RIP,a,d,fi,fo),.25)
@som
def riso_e(a=0,d=None,fi=.01,fo=.12):return corta_(RIE,a,d,fi,fo)
@som
def funga(k=0): # duas fungadas curtas
    x=corta_(som_('fareja'),(1.52,1.98,.62)[k%3],.20,.02,.07);y=corta_(som_('fareja'),(1.98,1.52,2.90)[k%3],.17,.02,.06);x,y=filtro(x,700,7000),filtro(y,900,7500);x,y=(z/max(1e-6,np.sqrt((z**2).mean()))*.1 for z in(x,y));return soma((0,x),(.20,y))
@som
def assobio_(): # o assobio do Caboclo, longe, na mata
    y=[]
    for t0,f0,f1,d in((0,1320,1480,.20),(.24,1480,1980,.16),(.40,1980,1720,.52)):
        t=tt(d);f=f0+(f1-f0)*np.minimum(1,t/(d*.45))+18*np.sin(2*math.pi*6.2*t)*np.minimum(1,t/.15);y.append((t0,(np.sin(2*math.pi*np.cumsum(f)/SR)+.10*filtro(ruido(d),1200,4200))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.07)))
    return sala(soma(*y),.55)
@som
def aroma_(d=.8): # o cheiro andando: sopro macio que sobe
    t=tt(d);x=ruido(d);return sala((filtro(x,300,1200)*(1-t/d)+filtro(x,1200,3600)*(t/d)*.8)*np.sin(math.pi*np.minimum(1,t/d))**1.3,.3)
@som
def oco(): # bule vazio
    t=tt(.5);v=sum(a*np.sin(2*math.pi*f*t)*np.exp(-t/q) for f,a,q in((523,.45,.16),(1310,.30,.10),(2470,.18,.06)));return sala(soma((0,env(filtro(ruido(.03),500,5000),.0004,.008)),(.002,v*np.minimum(1,t/.002))),.22)
@som
def castanha(k=0):return sala(env(filtro(ruido(.03),1500+300*(k%2),5200),.0003,.006),.12)
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');A=lambda t,s,g,p=0,**k:poe_(y,max(0,t),PR[s](**k),g,p);K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p)
    def pz(a,L,g=.7,d=.13):[A(a+dt,'pizz',g,.25*(-1)**j,f=f,d=d) for j,(dt,f) in enumerate(L)]
    def anda(a,z,F,g=.60,q=.115):[A(a+q*j,'pizz',g if j%4==0 else g*.68,.3*(-1)**j,f=F[j%len(F)],d=.09) for j in range(max(0,int((z-a)/q)))]
    # mistério na cozinha
    anda(.24,W(0,3)-.05,(293.7,349.2,440,415.3),.62,.205);anda(C['bule']+.20,W(0,5)-.10,(293.7,277.2,261.6,246.9),.60,.17);pz(W(0,5)+.34,((0,329.6),(.17,311.1),(.34,293.7)),.74,.20)
    a=C['veio'];poe_(y,a,colchao([73.4,110,146.8,174.6],C['quem']-a+.05),.85);K(a+.10,293.7,.5,.9);K(W(1,3)-.02,349.2,.5,.9)
    a=C['quem'];poe_(y,a,colchao([110,220,233.1,329.6],C['antigos']-a+.10),.80);[K(a+.06+.09*j,f,.34,.4,.3*(-1)**j) for j,f in enumerate((880,932.3,880,932.3,880,830.6))]
    a=C['antigos'];poe_(y,a,colchao([73.4,110,146.8,220],C['velho']-a+.20),.80);[K(a+.16+.30*j,f,.40,.8,.3*(-1)**j) for j,f in enumerate((293.7,349.2,440))]
    a=C['velho']+.18;poe_(y,a,colchao([98,146.8,196,246.9,293.7],C['rosa']-a+.10),1.25);[K(a+.02+.075*j,f,.80-.02*j,1.0,.35*(-1)**j) for j,f in enumerate((196,246.9,293.7,392,493.9,587.3,784))];[K(W(3,5)+.30+.19*j,f,.42,.7,.3*(-1)**j) for j,f in enumerate((587.3,493.9))]
    # cada cheiro novo: a mesma perguntinha, um tom acima
    for c,F in(('rosa',(329.6,392,493.9)),('doce',(370,440,554.4)),('mato',(293.7,349.2,440))):pz(C[c]+.40,[(.15*j,f) for j,f in enumerate(F)],.62,.10)
    a=C['gira'];poe_(y,a,colchao([55,110,164.8,220,277.2],C['doce']-a+.05),.95);[A(a+.06+.105*j,'pizz',.78 if j%3==0 else .56,.35*(-1)**j,f=f,d=.10) for j,f in enumerate((440,554.4,587.3,659.3,698.5,659.3,587.3,554.4,587.3,554.4,466.2,440,554.4))]
    a=C['ere'];[K(a+.08+.105*j,f,.62 if j%4==0 else .46,.35,.4*(-1)**j) for j,f in enumerate((1046.5,1318.5,1568,1318.5,1760,1568,1318.5,1046.5,1174.7,1396.9,1568,2093))]
    a=C['caboclo'];poe_(y,a,colchao([65.4,98,130.8,196,293.7],C['vazio']-a+.10),1.15);[K(a+.14+.14*j,f,.56,.8,.3*(-1)**j) for j,f in enumerate((261.6,293.7,392,440,523.3,587.3))]
    # silêncio. Depois, ele e o café
    a=P.CANECA+.10;poe_(y,a,colchao([98,146.8,196,246.9,293.7],C['fim']-a+.25),1.15);[K(a+.10+.16*j,f,.62,1.0,.3*(-1)**j) for j,f in enumerate((293.7,392,493.9,587.3,784))]
    a=C['fim'];poe_(y,a,colchao([65.4,98,130.8,196,329.6],P.D-.55-a),1.05);[K(a+.08+.27*j,f,.60,.8,.3*(-1)**j) for j,f in enumerate((523.3,659.3,784,659.3,587.3,523.3,392,440,523.3,587.3,659.3,523.3)) if a+.08+.27*j<P.D-.6]
    return y
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32');golpe(y,.0,'TUM',1.0);golpe(y,.03,'PA',.5);golpe(y,W(1)-.06,'TUM',.55);golpe(y,C['quem']+.02,'TUM',.6);golpe(y,C['velho']+.18,'TUM',1.0);ritmo(y,C['velho']+.36,C['rosa']-.10,.24,q=.16)
    golpe(y,C['gira']+.02,'TUM',1.0);ritmo(y,C['gira']+.14,C['doce']-.05,.52,q=.105);golpe(y,C['ere']+.04,'TA',.8);ritmo(y,C['ere']+.16,C['mato']-.10,.24,q=.13);golpe(y,C['caboclo']+.06,'TUM',1.25);golpe(y,C['caboclo']+.09,'PA',.8);ritmo(y,C['caboclo']+.24,C['vazio']-.42,.46,q=.118)
    golpe(y,P.CANECA+.12,'TUM',.55);ritmo(y,C['fim']+.10,P.D-.62,.24,q=.15);return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    x(0,'aroma_',-10,d=.9);m(0,'peso',-10);x(.02,'pop',-13,k=3)
    c=C['bule'];m(c-.05,'zunido',-13,d=.20);x(c+.10,'w_tampa',-11,d=.45);[x(c+t,'oco',-15) for t in(.40,.53,.66)];a=W(0,5)-.02;x(a,'w_asas',-14,d=.95,fo=.35);x(a+.02,'pop',-15,k=1);x(c+.40,'gota',-20);x(c+.62,'w_pote',-17,d=.4)
    c=C['veio'];m(c-.04,'zunido',-17,d=.16);x(c+.02,'w_relogio',-24,d=2.2)
    c=C['quem'];x(c-.05,'aroma_',-9,d=.95);c=C['antigos'];m(c-.04,'zunido',-19,d=.14);x(c+.3,'aroma_',-20,d=.9)
    c=C['velho'];x(c-.02,'aroma_',-10,d=.8);x(c+.12,'w_brilho',-13,d=1.2,fi=.05,fo=.5);x(W(3,5)-.05,'w_carimbo',-12,fi=.001,fo=.05)
    for k,n in enumerate(('rosa','doce','mato')):c=C[n];x(c+.03,'funga',-7,k=k);m(c-.04,'zunido',-18,d=.12)
    c=C['gira'];m(c-.08,'zunido',-9,d=.40);x(c+.02,'w_saia',-13,a=.5,d=1.1,fi=.05,fo=.3);[x(c+.10+.105*j,'castanha',-15 if j%3==0 else -20,k=j) for j in range(12)];x(E(5)-.04,'riso_p',-4,a=0,d=.84,fo=.30);x(W(5)-.02,'w_carimbo',-14,fi=.001,fo=.05)
    c=C['ere'];x(c+.02,'pop',-9,k=4);[x(c+.10+.07*j,'pop',-18,k=(j*2)%5) for j in range(8)];x(c+.05,'w_papel',-19,a=.6,d=.7);x(E(7)-.05,'riso_e',-6,a=0,d=.72,fo=.22);x(W(7)-.02,'w_carimbo',-15,fi=.001,fo=.05)
    c=C['caboclo'];x(c-.20,'w_folhas',-11,a=.5,d=1.8,fi=.20,fo=.5);m(c-.05,'rajada',-13);x(E(9)-.03,'assobio_',-9);x(W(9)-.02,'w_carimbo',-14,fi=.001,fo=.05);x(c+.55,'w_passaro',-22,d=.8)
    c=C['vazio'];x(c-.02,'w_grilo',-19,a=1.0,d=C['fim']-c+.4,fi=.05,fo=.5);x(c+.35,'w_relogio',-20,d=1.3)
    c=P.CANECA;x(c-.04,'aroma_',-7,d=.85);x(c+.20,'w_puf',-15,a=.2,d=1.0,fi=.05,fo=.6);x(c+.98,'w_gole',-6,a=1.38,d=.72,fi=.03,fo=.2);x(c+.30,'w_brilho',-15,d=1.3,fi=.1,fo=.5)
    c=C['fim'];m(c+.13,'carimbo',-9);[x(c+.62+.14*j,'pop',-13,k=j+1) for j in range(4)];x(P.D-.62,'aroma_',-6,d=.72);x(P.D-.55,'w_puf',-12,a=.2,d=.55,fi=.08,fo=.004);return M,X
def voz():
    y=np.zeros(n_(P.D)+SR,'float32')
    for a,b,d in P.PED:
        s=VOZ[n_(max(0,a)):n_(b)].copy();r=n_(.008);s[:r]*=np.linspace(0,1,r);s[-r:]*=np.linspace(1,0,r);i=n_(max(0,a)+d);s=s[max(0,-i):];i=max(0,i);y[i:i+len(s)]+=s[:len(y)-i]
    return y[:n_(P.D)]
if __name__=='__main__':
    import time;t0=time.time();passo=lambda s:print(s,round(time.time()-t0,1),'s',flush=True)
    y=voz();rv=db(VOZ[np.abs(VOZ)>.01]);M,X=lista();e=Efeitos(o).monta(M,P.D,rv);passo('efeitos');n=len(e);y=y[:n];z=np.zeros((n+6*SR,2),'float32')
    for k,(t,s,d,a) in enumerate(X):w=PR[s](**a);w=w if w.ndim==1 or s!='riso_p' else w;w=w*10**((d+rv-nivel(w))/20);poe_(z,t,w,1,0 if s.startswith('w_') or s in('riso_e','funga','oco','aroma_') else .3*(-1)**k)
    at=atabaque()[:n];q=nivel(at[n_(C['caboclo']+.06):n_(C['caboclo']+.46)].mean(1));at=at*10**((-6.0+rv-q)/20);z=z[:n]+at;passo('sons e atabaque')
    mu=musica()[:n];act=lambda q:db(q[np.abs(q).max(1)>1e-4]);mu=mu*10**((-14.5+rv-act(mu))/20)
    c=np.ones(n)
    for a,b in((C['vazio']-.02,P.CANECA+.06),):r=n_(.06);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes da batida
    mu=mu*c[:,None];passo('música')
    ev=media(np.abs(y),.12)[:n];ev=np.clip(ev/(.35*10**(rv/20)),0,1);du=1-.36*media(ev,.25)[:n];mus=mu*du[:,None];fx=(e+z)*(1-.34*media(ev,.10)[:n])[:,None];x=y[:n,None]+fx+mus;x[-n_(.010):]*=np.linspace(1,.2,n_(.010))[:,None];pk=np.abs(x).max();grava(o+'/som/tudo.wav',x*.9/pk)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;m=json.loads(r[r.rindex('{'):r.rindex('}')+1]);g=-14-float(m['input_i'])
    for _ in range(4):
        subprocess.run(['ffmpeg','-y','-v','error','-i',f'{o}/som/tudo.wav','-af',f'aresample=192000,volume={g:.2f}dB,alimiter=limit=0.785:attack=4:release=70:level=disabled,aresample=48000',f'{o}/som/tudo-final.wav'],check=True)
        r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo-final.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
        if abs(I+14)<.2:break
        g+=-14-I
    passo('final');print('volume',I,'LUFS, pico',pk);q=lambda s,a,b:round(float(db(s[n_(a):n_(b)])),1);print('duração',round(n/SR,2),'| voz',q(y,0,P.D),'música começo',q(mus,0,8),'fim',q(mus,P.CANECA,P.D),'efeitos',q(fx,0,P.D))
    print('voz acima do resto, pedaço por pedaço (dB):',[(f'{f}:{a}',round(q(y,W(f,a),E(f,b))-q(fx+mus,W(f,a),E(f,b)))) for f,a,b,_ in P.PEDA])
