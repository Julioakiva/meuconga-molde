# som de "Iemanjá devolveu meu presente!": onda que quebra, carimbo, silêncio, Iemanjá que chega e a onda que traz a concha
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o
_b=open(o+'/som_macumba.py',encoding='utf8').read();_b=_b[_b.index('import sys'):_b.index('def musica():')].replace('import tempo_macumba as P','import tempo_iemanja as P').replace("os.path.realpath(o+'/pecas_dificil.py').replace('pecas_dificil.py','som_dificil.py')","'/tmp/claude-0/s/549310663634/scratchpad/dificil/som_dificil.py'").replace("HUU=[_le(o+f'/risos/huu{k}.wav') for k in(1,2)];RIS=_le(RISADA)","HUU=RIS=None");exec(_b)
_w={}
def som_(n,a=0,d=None,fi=.02,fo=.15): # pedaço de um som gravado
    if n not in _w:_w[n]=_le(o+f'/efeitos/m/{n}.wav')
    x=_w[n][n_(a):][:n_(d) if d else None].copy();i,j=min(len(x),n_(fi)),min(len(x),n_(fo));x[:i]*=np.linspace(0,1,i);x[len(x)-j:]*=np.linspace(1,0,j);return x
for _n in('mar','quebra','quebra2','splash','splash2','surge','gelo','carimbo','vidro','bolhas','brilho','sino','derrama'):PR['w_'+_n]=(lambda n:lambda a=0,d=None,fi=.02,fo=.15:som_(n,a,d,fi,fo))(_n)
@som
def toc(): # vidro encostando na madeira
    t=tt(.5);v=sum(a*np.sin(2*math.pi*f*t)*np.exp(-t/q) for f,a,q in((2310,.30,.11),(3870,.18,.07),(5420,.10,.045)));return soma((0,env(glis([330,150],.09),.0006,.030)*1.5),(0,env(filtro(ruido(.03),700,3800),.0004,.007)*1.2),(.004,v*.8))
@som
def tlim(k=0): # vidro batendo no vidro
    f=(1568,1865,2093)[k%3];t=tt(.9);return sala(sum(a*np.sin(2*math.pi*f*m*t)*np.exp(-t/q) for m,a,q in((1,.5,.30),(2.71,.26,.16),(5.1,.12,.07)))*np.minimum(1,t/.002),.3)
@som
def plastico_(d=.42,n=60): # celofane amassando
    r=np.random.default_rng(31);L=[]
    for k in range(n):a=d*r.random();L.append((a,env(filtro(ruido(.03),2600+2400*r.random(),13000),.0004,.003+.006*r.random())*(.3+.9*r.random()**2)))
    return soma(*L)
@som
def isopor_(d=.5): # isopor rangendo
    t=tt(d);f=1500+420*np.sin(2*math.pi*3.1*t)+160*np.sin(2*math.pi*11*t);return filtro(np.sin(2*math.pi*np.cumsum(f)/SR)*(.5+.5*np.sign(np.sin(2*math.pi*46*t)))*np.sin(math.pi*t/d)**.6,900,6500)*.8
@som
def certo():return sala(soma((0,kal(784,.14)),(.08,kal(1046.5,.16)),(.16,kal(1318.5,.18)),(.24,kal(1568,.34)*1.1)),.35)
FALA_=P.CORT[-1]
VOLTAS=[W(3,2)-.08,W(5,1)-.08,W(7,5)-.08]
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');A=lambda t,s,g,p=0,**k:poe_(y,max(0,t),PR[s](**k),g,p);K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p)
    # confusão na praia: passo leve e brincalhão
    q=.205;L=(293.7,349.2,440,349.2,261.6,329.6,392,329.6,233.1,293.7,349.2,293.7,220,277.2,329.6,277.2);fim_=E(8)+.10
    for j,t in enumerate(np.arange(.30,fim_,q)):
        if any(-.26<t-a<.34 for a in VOLTAS):continue # a música para quando a onda devolve
        A(t,'pizz',.66 if j%2==0 else .44,.3*(-1)**j,f=L[j%16],d=.12)
    for a in VOLTAS:[A(a+.36+.07*j,'pizz',.62,.2*(-1)**j,f=f,d=.14) for j,f in enumerate((220,174.6))]
    y1=y;y=np.zeros_like(y1) # silêncio: só o mar. Depois ela chega
    a=P.SOBE;poe_(y,a-.10,colchao([73.4,146.8,220,293.7,370],C['pedido']-a+.4),1.25);[K(a+.16+.085*j,f,.80-.02*j,1.0,.35*(-1)**j) for j,f in enumerate((293.7,370,440,587.3,740,880,1174.7))];[K(C['rosa']+.12+.24*j,f,.55,.8,.3*(-1)**j) for j,f in enumerate((587.3,740,659.3,880))]
    a=C['pedido'];poe_(y,a,colchao([61.7,123.5,185,246.9,293.7],C['mae']-a+.25),1.0);[K(a+.06+.12*j,f,.52,.8,.3*(-1)**j) for j,f in enumerate((493.9,587.3,740,880,987.8,1174.7,1480,1760))];[K(C['soisso']+.12+.24*j,f,.46,.7,.3*(-1)**j) for j,f in enumerate((740,587.3,659.3))]
    a=C['mae'];poe_(y,a,colchao([49,98,146.8,196,246.9],C['bem']-a+.2),1.0);[K(a+.10+.26*j,f,.48,.75,.3*(-1)**j) for j,f in enumerate((587.3,493.9,392,493.9,587.3,740,659.3,587.3))]
    a=C['bem'];poe_(y,a-.05,colchao([73.4,110,146.8,220,293.7,370],C['olha']-a+.3),1.2);[K(a+.04+.065*j,f,.86-.02*j,1.1,.35*(-1)**j) for j,f in enumerate((293.7,370,440,587.3,740,880,1174.7,1480))]
    [K(C['traz']+.05+.09*j,f,.46+.03*j,.7,.3*(-1)**j) for j,f in enumerate((587.3,659.3,740,880,987.8,1174.7,1318.5))]
    a=C['olha'];poe_(y,a+.05,colchao([49,98,146.8,246.9,293.7],C['dela']-a+.1),1.15);[K(W(12)-.02+.06*j,f,.88,1.0,.3*(-1)**j) for j,f in enumerate((587.3,740,880,1174.7,1480))];[K(W(12,1)+.08+.22*j,f,.52,.7,.3*(-1)**j) for j,f in enumerate((987.8,880,740))]
    a=C['dela'];poe_(y,a,colchao([55,110,164.8,220,277.2],C['fim']-a+.1),1.05);[K(a+.10+.2*j,f,.56,.8,.3*(-1)**j) for j,f in enumerate((880,1108.7,1318.5,1108.7,880,987.8))]
    # pergunta: cantiga do mar, e a onda leva para o começo
    a=C['fim'];poe_(y,a,colchao([73.4,110,146.8,220,370],P.D-.55-a),1.15);[K(a+.10+.29*j,f,.62,.8,.3*(-1)**j) for j,f in enumerate((587.3,740,880,740,659.3,587.3,440,587.3,740,659.3)) if a+.1+.29*j<P.D-.6]
    ac=lambda q:db(q[np.abs(q).max(1)>.02*np.abs(q).max()]);return y+y1*10**((ac(y)-ac(y1)+1.5)/20)
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32');golpe(y,.0,'TUM',1.0);golpe(y,.03,'PA',.6);ritmo(y,C['oga'],C['plastico']-.05,.40);ritmo(y,C['barquinho'],W(5)-.05,.36);ritmo(y,C['perfume'],W(7)-.05,.36)
    for a in VOLTAS:golpe(y,a,'TUM',1.0);golpe(y,a+.02,'PA',.6)
    golpe(y,W(7,2)-.02,'TUM',.8);golpe(y,W(7,2),'TA',.5);ritmo(y,C['quer'],E(8)+.02,.46,cresce=.4);golpe(y,P.SOBE+.02,'TUM',.8);ritmo(y,C['mae'],C['bem']-.10,.20);golpe(y,C['bem'],'TUM',.7);ritmo(y,C['olha']+.2,C['dela'],.20);ritmo(y,C['fim']+.10,P.D-.60,.26)
    return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    for k in range(5): # o mar o tempo todo
        t=6.4*k
        if t<P.D-.3:x(t,'w_mar',-21,a=.2 if k%2 else 2.6,d=min(6.8,P.D-t),fi=.01 if k==0 else .5,fo=.5 if t+6.8<P.D else .01)
    x(0,'w_quebra',-7,a=1.18,d=2.3,fi=.004,fo=.9);x(0,'w_splash',-8,fi=.002);m(0,'peso',-9);[x(.30+.17*k,'gota',-17) for k in range(5)]
    c=C['oga'];m(c-.05,'zunido',-15,d=.18);c=C['pente'];m(c-.04,'zunido',-17,d=.14);x(W(2,1)-.03,'plim',-9,k=3);x(W(2,1)-.02,'pop',-12,k=2)
    c=C['plastico'];x(c+.04,'w_splash2',-15,d=.8);x(W(3,1)-.05,'pop',-11,k=1)
    c=C['barquinho'];x(c+.03,'w_splash2',-15,a=.3,d=.7);m(c+.02,'pano',-15);x(c+.05,'pop',-12,k=3)
    c=C['isopor'];x(c+.02,'isopor_',-14);x(W(5)-.05,'pop',-11,k=2);[x(c+.12+.09*k,'pop',-21,k=(k*2)%5) for k in range(6)]
    for j,a in enumerate(VOLTAS):x(a-.24,'w_quebra2',-15,a=1.0,d=1.15,fi=.05,fo=.4);x(a-.05,'w_splash',-11,fi=.002);x(a,'w_carimbo',-6,fi=.001,fo=.05);m(a,'carimbo',-11);m(a,'peso',-10);m(a+.05,'zunido',-15,d=.30)
    x(VOLTAS[2]-.12,'w_vidro',-10,fi=.001);x(VOLTAS[2]+.34,'tlim',-14,k=2)
    c=C['perfume'];m(c-.05,'zunido',-12,d=.20);x(c+.15,'w_vidro',-10,fi=.001);x(c+.24,'plim',-13,k=2)
    c=C['derrama'];x(c+.24,'w_derrama',-15,a=2.95,d=C['vidro']-c-.18,fi=.05,fo=.15);a=W(7,2)-.02;x(a,'w_carimbo',-12,fi=.001,fo=.05);x(a+.03,'certo',-13);x(c+.45,'w_brilho',-19,d=.8,fo=.3);c=C['vidro'];x(c+.03,'w_splash2',-19,d=.8);x(c+.02,'tlim',-18,k=0);x(W(7,4)-.06,'pop',-15,k=1)
    c=C['quer'];m(c-.04,'zunido',-13,d=.16);x(c+.05,'pop',-10,k=4);[x(W(8)+.12+.16*k,'pop',-13,k=k+1) for k in range(3)];m(W(8,4)-.03,'peso',-12)
    c=C['calma'];x(c+.02,'w_mar',-13,a=7.2,d=1.5,fi=.25,fo=.6);x(c+.10,'plim',-21,k=4)
    c=P.SOBE;x(c-.02,'w_surge',-7,d=2.2,fi=.02,fo=1.0);x(c-.02,'w_splash2',-9,fi=.01);x(c-.10,'w_quebra2',-13,a=.9,d=1.5,fi=.2,fo=.6);x(c+.40,'w_brilho',-13,d=1.4,fo=.6);[x(c+.7+.13*k,'plim',-20,k=k) for k in range(5)]
    c=C['rosa'];x(c+.03,'plastico_',-17);a=W(9,3)-.05;x(a-.04,'plastico_',-10,d=.34,n=110);m(a,'zunido',-9,d=.26);x(a+.10,'certo',-13)
    c=C['pedido'];[x(c+.16+.085*k,'plim',-17,k=k%5) for k in range(10)];x(c+.1,'w_brilho',-16,d=1.1,fi=.1,fo=.4);x(C['soisso']+.04,'pop',-17,k=1)
    c=C['bem'];x(c-.03,'w_sino',-11,d=2.0,fo=1.0);m(c,'brilho',-14);c=C['traz'];x(c-.05,'w_quebra2',-10,a=1.0,d=1.3,fi=.12,fo=.5);x(c+.10,'w_gelo',-13,d=1.1,fi=.08,fo=.5)
    a=W(12)-.03;x(a,'w_sino',-11,d=1.8,fo=.9);x(a,'plim',-12,k=3);[x(a+.35+.2*k,'plim',-20,k=k) for k in range(4)];c=C['dela'];m(c-.04,'zunido',-19,d=.16);x(c+.10,'w_brilho',-13,d=1.6,fi=.05,fo=.7)
    c=C['fim'];m(c+.13,'carimbo',-9);x(c+.72,'pop',-13,k=1);[m(c+1.02+.72*k+.45*j/5,'tique',-15) for k in range(3) for j in range(5) if c+1.02+.72*k+.09*j<P.D-.55];x(P.D-1.18,'w_quebra',-6,a=0.0,d=1.18,fi=.10,fo=.004);x(P.D-.42,'w_splash2',-10,d=.42,fi=.1,fo=.004);return M,X
def voz():
    y=np.zeros(n_(P.D)+SR,'float32')
    for a,b,d in P.PED:
        s=VOZ[n_(max(0,a)):n_(b)].copy();r=n_(.008);s[:r]*=np.linspace(0,1,r);s[-r:]*=np.linspace(1,0,r);i=n_(max(0,a)+d);s=s[max(0,-i):];i=max(0,i);y[i:i+len(s)]+=s[:len(y)-i]
    return y[:n_(P.D)]
if __name__=='__main__':
    import time;t0=time.time();passo=lambda s:print(s,round(time.time()-t0,1),'s',flush=True)
    y=voz();rv=db(VOZ[np.abs(VOZ)>.01]);M,X=lista();e=Efeitos(o).monta(M,P.D,rv);passo('efeitos');n=len(e);y=y[:n];z=np.zeros((n+6*SR,2),'float32')
    for k,(t,s,d,a) in enumerate(X):w=PR[s](**a);w=w*10**((d+rv-nivel(w))/20);poe_(z,t,w,1,0 if s.startswith('w_') or s in('certo','toc','isopor_','plastico_') else .3*(-1)**k)
    at=atabaque()[:n];q=nivel(at[n_(VOLTAS[0]):n_(VOLTAS[0]+.4)].mean(1));at=at*10**((-6.0+rv-q)/20);z=z[:n]+at;passo('sons e atabaque')
    mu=musica()[:n];act=lambda q:db(q[np.abs(q).max(1)>1e-4]);mu=mu*10**((-14.5+rv-act(mu))/20)
    c=np.ones(n)
    for a,b in((E(8)+.14,P.SOBE-.10),):r=n_(.06);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes da batida
    mu=mu*c[:,None];passo('música')
    ev=media(np.abs(y),.12)[:n];ev=np.clip(ev/(.35*10**(rv/20)),0,1);du=1-.36*media(ev,.25)[:n];mus=mu*du[:,None];fx=(e+z)*(1-.34*media(ev,.10)[:n])[:,None];x=y[:n,None]+fx+mus;x[-n_(.010):]*=np.linspace(1,.2,n_(.010))[:,None];pk=np.abs(x).max();grava(o+'/som/tudo.wav',x*.9/pk)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;m=json.loads(r[r.rindex('{'):r.rindex('}')+1]);g=-14-float(m['input_i'])
    for _ in range(4):
        subprocess.run(['ffmpeg','-y','-v','error','-i',f'{o}/som/tudo.wav','-af',f'aresample=192000,volume={g:.2f}dB,alimiter=limit=0.785:attack=4:release=70:level=disabled,aresample=48000',f'{o}/som/tudo-final.wav'],check=True)
        r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo-final.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
        if abs(I+14)<.2:break
        g+=-14-I
    passo('final');print('volume',I,'LUFS, pico',pk);q=lambda s,a,b:round(float(db(s[n_(a):n_(b)])),1);print('duração',round(n/SR,2),'| voz',q(y,0,P.D),'música começo',q(mus,0,8),'fim',q(mus,P.SOBE,P.D),'efeitos',q(fx,0,P.D))
    print('voz acima do resto, pedaço por pedaço (dB):',[(f'{f}:{a}',round(q(y,W(f,a),E(f,b))-q(fx+mus,W(f,a),E(f,b)))) for f,a,b,_ in P.PEDA])
