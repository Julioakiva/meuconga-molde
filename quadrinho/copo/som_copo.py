# som de "Por que sal grosso do lado da cama?": noite com grilo, o copo que encosta, a sombra que desce, água, sal, galo, bolha e torneira
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o
_b=open(o+'/som_macumba.py',encoding='utf8').read();_b=_b[_b.index('import sys'):_b.index('def musica():')].replace('import tempo_macumba as P','import tempo_copo as P').replace("os.path.realpath(o+'/pecas_dificil.py').replace('pecas_dificil.py','som_dificil.py')","'/tmp/claude-0/s/549310663634/scratchpad/dificil/som_dificil.py'").replace("HUU=[_le(o+f'/risos/huu{k}.wav') for k in(1,2)];RIS=_le(RISADA)","HUU=RIS=None");exec(_b)
_w={}
def som_(n,a=0,d=None,fi=.02,fo=.15): # pedaço de um som gravado
    if n not in _w:_w[n]=_le(o+f'/efeitos/m/{n}.wav')
    x=_w[n][n_(a):][:n_(d) if d else None].copy();i,j=min(len(x),n_(fi)),min(len(x),n_(fo));x[:i]*=np.linspace(0,1,i);x[len(x)-j:]*=np.linspace(1,0,j);return x
for _n in('agua','agua2','bolhas','brilho','copo','derrama','galo','grilo','passaros','puxa','sino','torneira2'):PR['w_'+_n]=(lambda n:lambda a=0,d=None,fi=.02,fo=.15:som_(n,a,d,fi,fo))(_n)
@som
def toc(): # vidro encostando na madeira
    t=tt(.5);v=sum(a*np.sin(2*math.pi*f*t)*np.exp(-t/q) for f,a,q in((2310,.30,.11),(3870,.18,.07),(5420,.10,.045)));return soma((0,env(glis([330,150],.09),.0006,.030)*1.5),(0,env(filtro(ruido(.03),700,3800),.0004,.007)*1.2),(.004,v*.8))
@som
def tlim(k=0): # vidro batendo no vidro
    f=(1568,1865,2093)[k%3];t=tt(.9);return sala(sum(a*np.sin(2*math.pi*f*m*t)*np.exp(-t/q) for m,a,q in((1,.5,.30),(2.71,.26,.16),(5.1,.12,.07)))*np.minimum(1,t/.002),.3)
@som
def errado(): # não pode
    f=lambda h,d:np.sign(np.sin(2*math.pi*h*tt(d)))*.30+np.sin(2*math.pi*h*tt(d))*.6;return filtro(soma((0,env(f(185,.13),.004,.09)),(.15,env(f(139,.26),.004,.17))),90,2400)
@som
def sal_(d=1.5,n=80): # punhado de sal: grão no vidro e na água
    r=np.random.default_rng(12);L=[]
    for k in range(n):
        a=d*r.random()**.85;s=.35+.65*r.random();L.append((a,env(filtro(ruido(.02),3200,11000),.0004,.004)*s*.9))
        if k%3==0:f=2400+2600*r.random();L.append((a+.02,env(np.sin(2*math.pi*f*tt(.05)),.0005,.012)*s*.45))
        if k%4==0:L.append((a+.06,env(glis([700+500*r.random(),1500+500*r.random()],.05),.002,.018)*s*.35))
    return soma(*L)
@som
def certo():return sala(soma((0,kal(784,.14)),(.08,kal(1046.5,.16)),(.16,kal(1318.5,.18)),(.24,kal(1568,.34)*1.1)),.35)
FALA_=P.CORT[-1]
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');A=lambda t,s,g,p=0,**k:poe_(y,max(0,t),PR[s](**k),g,p);K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p)
    def pz(a,L,g=.7,d=.13):[A(a+dt,'pizz',g,.25*(-1)**j,f=f,d=d) for j,(dt,f) in enumerate(L)]
    # cantiga de ninar da avó
    poe_(y,0,colchao([55,82.4,110,130.8],C['puxa']+.1),.85)
    for j,(d,f) in enumerate(((.42,659.3),(.84,523.3),(1.26,587.3),(1.68,440),(2.10,523.3),(2.52,493.9),(2.94,440),(3.36,329.6),(3.78,392),(4.20,440))):K(d,f,.62 if j%2==0 else .48,.75,.3*(-1)**j)
    # a sombra
    poe_(y,C['puxa'],colchao([55,58.3,82.4],C['segura']-C['puxa']+.75),1.05);[K(C['desce']+.08+.23*j,f,.46,.5,.35*(-1)**j) for j,f in enumerate((622.3,587.3,523.3,466.2,440,415.3))]
    a=W(2,12)-.02;poe_(y,a,colchao([73.4,110,146.8,220],C['dorme']-a+.5),1.1);[K(a+.05*j,f,.95,.8,.3*(-1)**j) for j,f in enumerate((293.7,440,587.3,740,880,1174.7))]
    # dorme, trabalha
    poe_(y,C['dorme'],colchao([55,82.4,110,164.8],C['agua']-C['dorme']+.2),.80);[K(C['dorme']+.10+.42*j,f,.55,.8,.3*(-1)**j) for j,f in enumerate((659.3,523.3,587.3,440,523.3))]
    # receita: passo leve
    q=.21;L=(261.6,329.6,392,329.6,293.7,349.2,440,349.2);[A(t,'pizz',.62 if j%2==0 else .42,.3*(-1)**j,f=L[j%8],d=.12) for j,t in enumerate(np.arange(C['agua']+.02,C['manha']-.12,q))]
    # amanheceu
    c=C['manha'];poe_(y,c,colchao([65.4,98,130.8,196],C['turva']-c+.05),.95);[K(c+.04+.07*j,f,.80,.7,.3*(-1)**j) for j,f in enumerate((392,523.3,659.3,784,1046.5))];[K(C['olha']+.10+.21*j,f,.55,.5,.3*(-1)**j) for j,f in enumerate((784,659.3,784,880))]
    [K(C['clara']+.10+.07*j,f,.80,.5,.3*(-1)**j) for j,f in enumerate((523.3,659.3,784,1046.5))];[A(t,'pizz',.5 if j%2==0 else .34,.3*(-1)**j,f=(523.3,659.3,784,659.3)[j%4],d=.11) for j,t in enumerate(np.arange(C['clara']+.62,C['turva']-.12,q))]
    poe_(y,C['turva'],colchao([55,58.3,82.4],C['bolha']-C['turva']+.05),1.0);[A(C['turva']+.10+.42*j,'pizz',.8,.2*(-1)**j,f=f,d=.22) for j,f in enumerate((130.8,123.5,116.5,110))]
    poe_(y,C['bolha'],colchao([65.4,98,130.8,196],C['fim']-C['bolha']+.05),.80);[A(t,'pizz',.58 if j%2==0 else .40,.3*(-1)**j,f=(523.3,659.3,784,880,784,659.3,587.3,659.3)[j%8],d=.11) for j,t in enumerate(np.arange(C['bolha']+.05,C['joga']-.10,q))]
    [K(C['joga']+.10+.21*j,f,.50,.5,.3*(-1)**j) for j,f in enumerate((659.3,587.3,523.3,587.3,659.3,784))];[K(W(10,4)+.06*j,f,.85,.8,.3*(-1)**j) for j,f in enumerate((523.3,659.3,784,1046.5,1318.5))]
    # pergunta: a cantiga volta e emenda no começo
    poe_(y,C['fim']-.04,colchao([55,82.4,110,130.8],P.D-C['fim']+.02),.95);[K(C['fim']+.12+.42*j,f,.56,.75,.3*(-1)**j) for j,f in enumerate((523.3,659.3,587.3,493.9,523.3,440,493.9,587.3))];return y
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32');golpe(y,W(0,10)-.05,'TUM',.8);golpe(y,W(0,10)-.03,'PA',.5);a=W(2,12)-.02;golpe(y,a,'TUM',1.25);golpe(y,a+.02,'PA',.8)
    ritmo(y,C['agua']+.02,C['manha']-.10,.36,cresce=.3);golpe(y,C['manha']+.02,'TUM',.6);golpe(y,C['clara']+.04,'TUM',.8);golpe(y,C['clara']+.06,'TA',.5);golpe(y,C['turva']+.04,'TUM',.9);golpe(y,W(7,2)-.02,'TUM',1.35);golpe(y,W(7,2),'PA',.7);golpe(y,C['bolha']+.04,'TUM',.8);ritmo(y,C['bolha']+.30,C['minha']-.06,.40);golpe(y,W(9,4)-.03,'TUM',.8)
    for k in range(3):golpe(y,C['fim']+.03+.10*k,('TUM','TA','TUM')[k],.75)
    return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    x(0,'w_grilo',-20,a=.2,d=8.7,fi=.01,fo=.5);x(8.4,'w_grilo',-18,a=.6,d=C['agua']-8.4+.15,fi=.5,fo=.3)
    x(P.POUSA-.01,'toc',-7);x(P.POUSA+.12,'plim',-20,k=2);x(C['cama']+.06,'w_brilho',-16,d=1.3,fi=.1,fo=.5)
    c=C['beber'];m(c-.04,'zunido',-16,d=.18);x(c+.20,'tlim',-15,k=0);x(c+.22,'pop',-16,k=0);a=W(0,10)-.04;m(a,'carimbo',-7);x(a+.03,'errado',-11);m(W(0,13)-.04,'zunido',-11,d=.24)
    c=C['olho'];x(c+.12,'pop',-7,k=5);x(c+.15,'plim',-13,k=3);x(W(1)+.02,'pop',-15,k=2)
    x(C['puxa']-.05,'w_puxa',-10,a=2.96-(W(2,9)-C['puxa']+.05),fi=.3,fo=.10);x(C['desce']+.02,'w_bolhas',-15,a=.1,d=1.45,fi=.1,fo=.3);m(C['desce'],'peso',-17)
    a=W(2,12)-.02;x(a-.02,'w_sino',-9,d=2.0,fo=1.0);m(a,'peso',-8);m(a,'brilho',-12);x(a+.05,'w_brilho',-15,d=1.4,fo=.6);[x(a+.22+.17*k,'plim',-20,k=k) for k in range(4)]
    c=C['dorme'];m(c+.05,'soltaAr',-19,d=.5);[m(t,'tique',-15) for t in np.arange(c+.12,C['agua']-.1,.5)];c=C['trabalha'];m(c-.06,'zunido',-12,d=.22);x(c+.16,'w_sino',-17,d=1.2,fo=.6);[x(c+.24+.2*k,'plim',-20,k=k+1) for k in range(4)]
    c=C['agua'];x(c-.05,'w_agua2',-7,d=W(4,3)+.55-c,fi=.02,fo=.35);x(c,'w_bolhas',-19,a=3.,d=1.3,fo=.4);x(W(4,3)+.26,'plim',-17,k=2)
    c=C['sal'];x(c-.08,'sal_',-8,d=W(4,7)+.35-c,n=110);[x(c+.12+.13*k,'gota',-19) for k in range(9)]
    c=C['manha'];x(c-.02,'w_galo',-10,a=.12,d=1.75,fi=.02,fo=.5);m(c-.05,'rajada',-17);x(c,'w_passaros',-23,a=0,d=min(9.4,C['turva']-c),fi=.4,fo=.25);x(C['bolha'],'w_passaros',-25,a=2.,d=C['fim']-C['bolha'],fi=.3,fo=.4)
    m(C['olha']-.05,'pano',-17);x(C['olha']+.62,'plim',-12,k=3)
    c=C['clara'];m(c-.05,'zunido',-16,d=.16);m(c+.05,'carimbo',-11);x(c+.10,'certo',-10);[x(c+.5+.31*k,'plim',-21,k=k) for k in range(4)]
    c=C['turva'];m(c-.05,'zunido',-16,d=.16);m(c+.05,'carimbo',-11);x(c+.02,'mau',-15,d=1.6);m(W(7,2)-.03,'peso',-5);m(W(7,2)-.02,'trovao',-14,d=.9)
    c=C['bolha'];m(c-.05,'zunido',-16,d=.16);m(c+.05,'carimbo',-11);x(c,'w_bolhas',-9,a=2.6,d=C['minha']-c+.2,fi=.1,fo=.3);[x(c+.35+.19*k,'pop',-18,k=(k*2)%5) for k in range(11)];x(W(8,6)-.02,'certo',-12)
    c=C['minha'];m(c-.04,'pano',-16);x(c,'w_bolhas',-14,a=5.8,d=1.1,fo=.2);[x(c+.10+.13*k,'pop',-17,k=(k*3)%5) for k in range(6)];x(W(9,4)-.03,'pop',-8,k=4)
    c=C['joga'];x(c-.04,'w_torneira2',-13,a=.2,d=C['fim']-c+.08,fi=.05,fo=.16);x(c+.30,'w_derrama',-11,a=2.9,d=1.35,fi=.08,fo=.4);x(W(10,4)-.02,'w_brilho',-13,d=1.3,fo=.5);x(W(10,4),'w_sino',-15,d=1.4,fo=.6)
    c=C['fim'];[x(c+.03+.10*k,'tlim',-9,k=k) for k in range(3)];m(c+.13,'carimbo',-10);x(c+.76,'pop',-13,k=1);[m(t,'tique',-18) for t in np.arange(c+1.1,P.D-.45,.45)];x(P.D-.9,'w_grilo',-22,a=2.,d=.9,fi=.5,fo=.01);m(P.D-.44,'zunido',-18,d=.22);return M,X
def voz():
    y=np.zeros(n_(P.D)+SR,'float32')
    for a,b,d in P.PED:
        s=VOZ[n_(max(0,a)):n_(b)].copy();r=n_(.008);s[:r]*=np.linspace(0,1,r);s[-r:]*=np.linspace(1,0,r);i=n_(max(0,a)+d);s=s[max(0,-i):];i=max(0,i);y[i:i+len(s)]+=s[:len(y)-i]
    return y[:n_(P.D)]
if __name__=='__main__':
    import time;t0=time.time();passo=lambda s:print(s,round(time.time()-t0,1),'s',flush=True)
    y=voz();rv=db(VOZ[np.abs(VOZ)>.01]);M,X=lista();e=Efeitos(o).monta(M,P.D,rv);passo('efeitos');n=len(e);y=y[:n];z=np.zeros((n+6*SR,2),'float32')
    for k,(t,s,d,a) in enumerate(X):w=PR[s](**a);w=w*10**((d+rv-nivel(w))/20);poe_(z,t,w,1,0 if s.startswith('w_') or s in('certo','errado','toc','sal_','mau') else .3*(-1)**k)
    at=atabaque()[:n];q=nivel(at[n_(W(7,2)-.02):n_(W(7,2)+.4)].mean(1));at=at*10**((-2.0+rv-q)/20);z=z[:n]+at;passo('sons e atabaque')
    mu=musica()[:n];act=lambda q:db(q[np.abs(q).max(1)>1e-4]);mu=mu*10**((-14.5+rv-act(mu))/20)
    c=np.ones(n)
    for a,b in((W(2,12)-.20,W(2,12)-.03),(W(7,2)-.10,W(7,2)-.02)):r=n_(.06);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes da batida
    mu=mu*c[:,None];passo('música')
    ev=media(np.abs(y),.12)[:n];ev=np.clip(ev/(.35*10**(rv/20)),0,1);du=1-.36*media(ev,.25)[:n];mus=mu*du[:,None];fx=(e+z)*(1-.34*media(ev,.10)[:n])[:,None];x=y[:n,None]+fx+mus;x[-n_(.010):]*=np.linspace(1,.2,n_(.010))[:,None];pk=np.abs(x).max();grava(o+'/som/tudo.wav',x*.9/pk)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;m=json.loads(r[r.rindex('{'):r.rindex('}')+1]);g=-14-float(m['input_i'])
    for _ in range(4):
        subprocess.run(['ffmpeg','-y','-v','error','-i',f'{o}/som/tudo.wav','-af',f'aresample=192000,volume={g:.2f}dB,alimiter=limit=0.785:attack=4:release=70:level=disabled,aresample=48000',f'{o}/som/tudo-final.wav'],check=True)
        r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo-final.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
        if abs(I+14)<.2:break
        g+=-14-I
    passo('final');print('volume',I,'LUFS, pico',pk);q=lambda s,a,b:round(float(db(s[n_(a):n_(b)])),1);print('duração',round(n/SR,2),'| voz',q(y,0,P.D),'música',q(mus,0,8),'efeitos',q(fx,0,P.D))
    print('voz acima do resto, pedaço por pedaço (dB):',[(f'{f}:{a}',round(q(y,W(f,a),E(f,b))-q(fx+mus,W(f,a),E(f,b)))) for f,a,b,_ in P.PEDA])
