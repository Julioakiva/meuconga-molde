# som de "A roupa branca da virada já deu cadeia": grades, apito, foto de preso, calendário que voa, silêncio, gira na praia, fogos e o vestido que abre
import sys,os
o=os.path.realpath(sys.argv[1]);sys.argv[1]=o
_b=open(o+'/som_iemanja.py',encoding='utf8').read();_b=_b[_b.index("_b=open(o+'/som_macumba.py'"):_b.index('FALA_=P.CORT[-1]')].replace('import tempo_iemanja as P','import tempo_branco as P');exec(_b)
@som
def grades_(v=1.): # ferro batendo no chão
    t=tt(1.5);r=np.random.default_rng(5);y=sum(a*np.sin(2*math.pi*f*(1+.002*r.normal())*t+r.random()*6)*np.exp(-t/q) for f,a,q in((212,.55,.20),(347,.60,.30),(523,.50,.34),(811,.46,.30),(1187,.36,.24),(1693,.30,.20),(2411,.22,.15),(3320,.16,.10),(4700,.10,.07)))
    return sala(soma((0,y*np.minimum(1,t/.0012)),(0,env(filtro(ruido(.09),700,6500),.0004,.020)*1.7),(0,env(glis([130,46],.4),.001,.12)*2.0),(.055,y[:n_(.9)]*.34),(.10,y[:n_(.7)]*.18)),.30)
@som
def apito(d=.62): # apito de guarda, com a bolinha
    t=tt(d);b=.5+.5*np.sin(2*math.pi*37*t);f=2480+150*b;x=np.sin(2*math.pi*np.cumsum(f)/SR)+.45*np.sin(2*math.pi*np.cumsum(f*1.27)/SR)+.16*filtro(ruido(d),2200,5200);return sala(x*(.42+.58*b)*np.minimum(1,t/.018)*np.minimum(1,(d-t)/.05),.22)
@som
def porta_(): # porta escancarada
    return sala(soma((0,env(glis([150,48],.36),.001,.10)*2.2),(0,env(filtro(ruido(.16),220,2600),.0005,.035)*1.8),(.05,env(filtro(ruido(.10),900,5200),.0005,.016)),(.16,env(glis([190,80],.2),.001,.05)*.8),(.24,env(filtro(ruido(.08),300,2200),.0005,.02)*.6)),.30)
@som
def foto(): # flash de máquina antiga
    t=tt(.55);z=filtro(ruido(.55),900,9000)*np.exp(-t/.085)*np.minimum(1,t/.0015);w=np.sin(2*math.pi*np.cumsum(2600+2400*t/.55)/SR)*np.exp(-t/.22)*.10*np.minimum(1,t/.05);return sala(soma((0,env(filtro(ruido(.02),1500,8000),.0003,.004)*1.6),(0,z*1.3),(.02,w),(0,env(glis([260,90],.16),.001,.04))),.18)
@som
def folha_(k=0): # folha do calendário virando
    r=np.random.default_rng(40+k);d=.15;t=tt(d);x=filtro(ruido(d),1100+260*(k%3),8200)*(.25+.75*np.interp(t,np.linspace(0,d,7),r.random(7)))*np.sin(math.pi*np.minimum(1,t/d))**.7;return soma((0,x),(.02,env(filtro(ruido(.02),2400,9000),.0004,.004)*.8))
@som
def fogo_(k=0,longe=.6): # fogo de artifício
    r=np.random.default_rng(60+k);t=tt(1.5);b=filtro(ruido(1.5),50,520-120*longe)*np.exp(-t/.17)*np.minimum(1,t/.004)*2.4;L=[(0,b)]
    for _ in range(26):a=.10+1.0*r.random();L.append((a,env(filtro(ruido(.02),1500,6500),.0004,.004)*(.10+.26*r.random())*(1.15-a)))
    return sala(soma(*L),.55)
@som
def fogao_(k=0,sobe=True): # fogo de perto: assobio, estouro que o celular consegue tocar, eco da praia e chuva de estalos
    r=np.random.default_rng(160+k);L=[];a=0.
    if sobe:a=.30;t=tt(a);f=np.linspace(1100+260*r.random(),2900+600*r.random(),len(t));L.append((0,(np.sin(2*math.pi*np.cumsum(f)/SR)*.55+filtro(ruido(a),1500,6000)*.6)*np.minimum(1,t/.10)*np.minimum(1,(a-t)/.02)*.22))
    t=tt(1.2);L+=[(a,env(filtro(ruido(.06),650,7200),.0004,.012)*2.7),(a,filtro(ruido(1.2),170,2100)*np.exp(-t/(.15+.05*r.random()))*np.minimum(1,t/.002)*2.7),(a,env(glis([150,46],.5),.001,.16)*1.7)]
    for e,g in((.18,.46),(.36,.25),(.58,.13)):L.append((a+e,filtro(ruido(.7),160,1100)*np.exp(-tt(.7)/.15)*g*2.2))
    for _ in range(78):q=.10+1.15*r.random()**.85;L.append((a+q,env(filtro(ruido(.018),2200,9500),.0003,.0036)*(.28+.62*r.random())*(1.3-q)))
    return sala(soma(*L),.30)
@som
def pipoco_(d=3.4): # rojões de longe, um atrás do outro, na praia inteira
    r=np.random.default_rng(301);return sala(soma(*[(d*r.random(),filtro(ruido(.30),240,1700)*np.exp(-tt(.30)/(.030+.03*r.random()))*(.25+.75*r.random())) for _ in range(34)]),.60)
@som
def palmas_(): # uma batida de palmas de muita gente
    r=np.random.default_rng(80);return sala(soma(*[(.030*abs(r.normal()),env(filtro(ruido(.05),900+500*r.random(),3400),.0004,.010+.006*r.random())*(.4+.6*r.random())) for _ in range(16)]),.35)
@som
def anda_(): # guarda andando: bota
    return soma((0,env(glis([110,60],.12),.001,.03)*1.3),(0,env(filtro(ruido(.05),400,2600),.0005,.010)))
def musica():
    n=n_(P.D)+4*SR;y=np.zeros((n,2),'float32');A=lambda t,s,g,p=0,**k:poe_(y,max(0,t),PR[s](**k),g,p);K=lambda t,f,g,d=.55,p=0:poe_(y,max(0,t),sala(kal(f,d),.5),g,p);pad=lambda a,z,F,g:z-a>.12 and poe_(y,max(0,a),colchao(F,z-a),g)
    # começo: passo de fofoca, para na grade
    for j,t in enumerate(np.arange(.10,P.GRADE-.12,.205)):A(t,'pizz',.62 if j%2==0 else .42,.3*(-1)**j,f=(293.7,349.2,440,349.2,329.6,392,466.2,392)[j%8],d=.12)
    a=C['minha'];[A(t,'pizz',.60,.3*(-1)**j,f=(440,466.2)[j%2],d=.08) for j,t in enumerate(np.arange(a+.05,E(1)+.04,.118))]
    y1=y;y=np.zeros_like(y1) # daqui para a frente, sério e depois bonito
    a=P.W(2,1)-.05;pad(a,C['atabaque']-.02,[36.7,55,73.4,87.3],1.15);pad(C['levava'],C['atabaque']-.02,[73.4,110,146.8,174.6],.75);[K(C['levava']+.30+.42*j,f,.44,.8,.3*(-1)**j) for j,f in enumerate((349.2,329.6,293.7))]
    a=C['quando'];pad(a,C['anos']+.05,[55,82.4,110],.60);[A(t,'pizz',.50+.05*j,.3*(-1)**j,f=220*2**(j/12),d=.07) for j,t in enumerate(P.VIRA)]
    a=C['escondido'];pad(a,W(6,5)+.05,[61.7,92.5,123.5,146.8],.85);a=W(6,5)-.06;pad(a,C['areia']+.08,[49,98,146.8,196,246.9],1.10);[K(a+.06+.085*j,f,.62-.01*j,1.0,.35*(-1)**j) for j,f in enumerate((196,246.9,293.7,392,493.9,587.3,784))]
    a=C['areia'];pad(a,C['todos']+.06,[73.4,110,146.8,220,293.7,370],1.30);M_=(587.3,740,880,1174.7,1108.7,880,987.8,740,880,587.3);[K(a+.04+.236*j,M_[j%10],.74,.7,.3*(-1)**j) for j in range(int((C['todos']-a-.1)/.236))]
    a=C['todos'];[A(t,'pizz',.55,.3*(-1)**j,f=(293.7,349.2,440,349.2)[j%4],d=.12) for j,t in enumerate(np.arange(a+.06,E(7)+.05,.205))]
    a=C['tanta'];pad(a,W(8,4)-.10,[49,98,146.8,196],.85);[K(a+.10+.20*j,f,.50,.6,.3*(-1)**j) for j,f in enumerate((392,493.9,587.3,740,784,987.8)) if a+.1+.2*j<W(8,4)-.14]
    a=C['copiou'];pad(a,C['ateeu']+.06,[49,98,146.8,246.9,293.7],1.05);[K(a+.26+k*(W(9,4)-.04-a-.20)/12,293.7*2**([0,2,4,5,7,9,11,12,14,16,17,19][k]/12),.66,.6,.3*(-1)**k) for k in range(12)]
    a=C['ateeu'];pad(a,C['filha']+.05,[55,110,164.8,220,277.2],1.0);[K(a+.05+.06*j,f,.76,.8,.3*(-1)**j) for j,f in enumerate((554.4,659.3,880,1108.7,1318.5))]
    a=C['filha'];pad(a,C['sexta']+.06,[73.4,110,146.8,220,370],1.0);[K(a+.12+.27*j,f,.50,.8,.3*(-1)**j) for j,f in enumerate((587.3,740,880,740,659.3,587.3))]
    a=C['sexta'];b=W(11,14)-.14;pad(a,b+.05,[61.7,123.5,185,246.9,293.7],.95);[K(a+.14+.29*j,f,.48,.75,.3*(-1)**j) for j,f in enumerate((493.9,587.3,740,587.3,659.3,740,880,740,659.3)) if a+.14+.29*j<b-.1]
    pad(b,C['orgulho']+.08,[49,98,146.8,196,246.9,392],1.30);[K(b+.03+.07*j,f,.72-.02*j,1.3,.35*(-1)**j) for j,f in enumerate((392,493.9,587.3,784,987.8,1174.7))]
    a=C['orgulho'];pad(a,C['dentro']+.06,[55,110,164.8,220,277.2],.95);[K(a+.12+.30*j,f,.46,.9,.3*(-1)**j) for j,f in enumerate((554.4,659.3,880,659.3))]
    a=C['dentro'];g=W(12,4)-.10;pad(a,g+.05,[61.7,123.5,185,293.7],.85);pad(g,E(12)+.18,[49,98,146.8,196,293.7,370],1.30);[K(g+.02+.09*j,f,.70,1.1,.35*(-1)**j) for j,f in enumerate((293.7,392,493.9,587.3,740,784,987.8,1174.7))];[K(g+.90+.24*j,f,.50,.9,.3*(-1)**j) for j,f in enumerate((987.8,880,740,784)) if g+.9+.24*j<C['fim']]
    a=C['fim'];pad(a-.42,P.D-.42,[73.4,110,146.8,220,293.7,370],1.35);[K(a-.05+.236*j,M_[j%10],.72,.8,.3*(-1)**j) for j in range(40) if a+.236*j<P.D-.55]
    ac=lambda q:db(q[np.abs(q).max(1)>.02*np.abs(q).max()]);return y+y1*10**((ac(y)-ac(y1)+1.0)/20)
def atabaque():
    y=np.zeros((n_(P.D)+3*SR,2),'float32');golpe(y,.0,'TUM',.9);ritmo(y,.236,P.GRADE-.10,.30);ritmo(y,C['policia'],W(2,1)-.08,.62) # a gira em paz, até a porta abrir
    for k in range(4):golpe(y,C['levava']+.12+.52*k,'TUM',.55-.05*k) if C['levava']+.12+.52*k<C['atabaque']-.1 else None
    a=W(3,3)-.06;golpe(y,a+.02,'TUM',1.0);golpe(y,a+.30,'TA',.55);golpe(y,a+.44,'TUM',.75) # ele responde
    for k in range(3):golpe(y,C['anos']+.10+.38*k,'TUM',.42)
    a=W(6,5)-.06;ritmo(y,a+.10,C['areia'],.46,cresce=.6);ritmo(y,C['areia'],C['todos']-.03,.72);ritmo(y,C['tanta'],W(8,4)-.12,.42,cresce=.3);ritmo(y,C['copiou']+.05,C['ateeu'],.48);golpe(y,C['ateeu'],'TUM',.9);golpe(y,C['ateeu']+.02,'PA',.5)
    ritmo(y,C['sexta']+.05,W(11,14)-.20,.24);golpe(y,W(11,14)-.14,'TUM',.8)
    g=W(12,4)-.10;[golpe(y,g+.62*k,'TUM',.55) for k in range(5) if g+.62*k<C['fim']-.35];ritmo(y,C['fim']-.40,C['fim'],.50,cresce=.8);ritmo(y,C['fim'],P.D-.03,.70)
    return y
def lista():
    M,X=[],[];m=lambda t,s,v,**k:M.append([round(float(max(0,t)),3),s,v]+([k] if k else []));x=lambda t,s,v,**k:X.append((float(max(0,t)),s,v,k))
    m(0,'carimbo',-11);x(.02,'pop',-13,k=2);x(P.GRADE-.09,'grades_',-5);m(P.GRADE,'peso',-8);m(P.GRADE-.12,'zunido',-14,d=.14)
    c=C['minha'];m(c-.03,'zunido',-15,d=.16);x(c+.04,'pop',-12,k=3);a=W(1,2)-.04;x(a,'folha_',-10,k=1);x(a+.05,'plim',-14,k=2);x(a+.02,'pop',-13,k=4)
    a=W(2,1)-.05;x(a-.02,'porta_',-5);m(a,'peso',-9);x(a+.10,'apito',-13,d=.66);x(a+.92,'apito',-19,d=.40);[x(a+.45+.23*k,'anda_',-15) for k in range(4)]
    c=C['levava'];x(c+.02,'grades_',-5);m(c+.12,'peso',-9)
    c=C['atabaque'];m(c-.03,'zunido',-17,d=.14);a=W(3,3)-.06;x(a-.01,'foto',-7);x(a+.06,'pop',-12,k=1);x(E(3)-.03,'foto',-11)
    c=C['quando'];m(c-.03,'zunido',-16,d=.14)
    for k,v in enumerate(P.VIRA):x(v-.02,'folha_',-9+.25*k,k=k);m(v,'tique',-13)
    x(P.VIRA[-1]+.02,'plim',-15,k=1);m(C['vinte']+.02,'peso',-15)
    c=C['escondido'];x(W(6,1)-.05,'pop',-13,k=1);x(c+.1,'w_mar',-31,a=.4,d=2.2,fi=.6,fo=.6);a=W(6,5)-.06;x(a-.05,'w_brilho',-13,d=1.4,fi=.05,fo=.7);x(a-.02,'w_sino',-13,d=1.8,fo=.9)
    c=C['areia'];x(c-.10,'w_quebra2',-15,a=.9,d=1.6,fi=.12,fo=.6);x(c,'w_mar',-19,a=2.6,d=C['copiou']-c,fi=.3,fo=.3)
    t=c+.236
    while t<C['todos']-.05:x(t,'palmas_',-16);t+=.472
    c=C['todos'];m(c-.03,'zunido',-15,d=.14);a=W(8,4)-.05;m(a-.16,'zunido',-13,d=.16);x(a,'grades_',-8);m(a,'peso',-8);x(a+.17,'pop',-9,k=2);x(a+.20,'toc',-13)
    c=C['copiou'];m(c-.03,'zunido',-14,d=.16);f=W(9,4)-.04;[x(c+.26+k*(f-c-.20)/12,'pop',-14,k=k%5) for k in range(12)];x(f,'certo',-11);x(f+.02,'w_brilho',-16,d=.9,fo=.4)
    c=C['ateeu'];x(c+.02,'plim',-10,k=3);x(c+.12,'plim',-14,k=4);m(c-.03,'pano',-13);c=C['filha'];x(c+.05,'plim',-20,k=1)
    c=C['sexta'];m(c-.03,'zunido',-17,d=.14);a=W(11,9)-.05;x(a,'folha_',-7,k=2);x(a+.05,'folha_',-10,k=5);x(a+.10,'pop',-14,k=1);s=W(11,13)-.05;x(s,'risca_',-14,d=.30);x(c+.5,'fogo_',-22,k=1,longe=1.);x(c+1.7,'fogo_',-23,k=2,longe=1.)
    b=W(11,14)-.14;x(b-.02,'w_sino',-9,d=2.4,fo=1.3);x(b+.05,'w_brilho',-13,d=1.6,fi=.05,fo=.8);[x(b+.35+.16*k,'pano_' if 'pano_' in PR else 'plim',-22,**({} if 'pano_' in PR else dict(k=k))) for k in range(3)]
    g=W(12,4)-.10;x(g-.04,'w_brilho',-10,d=1.6,fi=.04,fo=.7);x(g,'w_mar',-19,a=2.6,d=P.D-g,fi=.5,fo=.05);x(g+.3,'fogo_',-21,k=3,longe=1.);x(g+1.2,'fogo_',-18,k=4,longe=.8);m(C['fim']-.40,'zunido',-9,d=.42);c=C['fim']
    # cada fogo que abre na tela estoura no som (mesma conta do desenho: lugar j abre em k*período - fase + .26)
    B=sorted((round(k*pe-fa+.26,3),j) for j,(fa,pe) in enumerate(((.2,1.35),(.8,1.5),(1.2,1.7))) for k in range(60) if W(12,8)+.10<k*pe-fa+.26<P.D-.20)
    for k,(b,j) in enumerate(B):x(b-.30,'fogao_',(2,2,-1)[j]-(3 if b<c else 0)-(3 if b>P.D-.6 else 0),k=k)
    x(c-.05,'pipoco_',-5,d=P.D-c-.15);print('fogos no som:',B)
    m(c+.13,'carimbo',-9);t=c+.236
    while t<P.D-.10:x(t,'palmas_',-16);t+=.472
    m(P.D-.48,'zunido',-13,d=.34);return M,X
def voz():
    y=np.zeros(n_(P.D)+SR,'float32')
    for a,b,d in P.PED:
        s=VOZ[n_(max(0,a)):n_(b)].copy();r=n_(.008);s[:r]*=np.linspace(0,1,r);s[-r:]*=np.linspace(1,0,r);i=n_(max(0,a)+d);s=s[max(0,-i):];i=max(0,i);y[i:i+len(s)]+=s[:len(y)-i]
    return y[:n_(P.D)]
if __name__=='__main__':
    import time;t0=time.time();passo=lambda s:print(s,round(time.time()-t0,1),'s',flush=True)
    y=voz();rv=db(VOZ[np.abs(VOZ)>.01]);M,X=lista();e=Efeitos(o).monta(M,P.D,rv);passo('efeitos');n=len(e);y=y[:n];z=np.zeros((n+6*SR,2),'float32')
    for k,(t,s,d,a) in enumerate(X):w=PR[s](**a);w=w*10**((d+rv-nivel(w))/20);poe_(z,t,w,1,0 if s.startswith('w_') or s in('certo','toc','grades_','porta_','foto','palmas_') else .3*(-1)**k)
    at=atabaque()[:n];_g=W(3,3)-.06;q=nivel(at[n_(_g):n_(_g+.4)].mean(1));at=at*10**((-6.0+rv-q)/20);z=z[:n]+at;passo('sons e atabaque')
    mu=musica()[:n];act=lambda q:db(q[np.abs(q).max(1)>1e-4]);mu=mu*10**((-14.5+rv-act(mu))/20)
    c=np.ones(n)
    for a,b in((P.GRADE-.02,C['minha']-.02),(C['atabaque']-.02,C['quando']-.02),(P.VIRA[-1]+.10,C['escondido']-.02),(W(8,4)-.09,C['copiou']-.02)):r=n_(.06);i,j=n_(a),n_(b);c[i:i+r]*=np.linspace(1,0,r)[:len(c[i:i+r])];c[i+r:j]=0 # silêncio antes da batida
    mu=mu*c[:,None];passo('música')
    ev=media(np.abs(y),.12)[:n];ev=np.clip(ev/(.35*10**(rv/20)),0,1);du=1-.36*media(ev,.25)[:n];mus=mu*du[:,None];fx=(e+z)*(1-.34*media(ev,.10)[:n])[:,None];x=y[:n,None]+fx+mus;x[-n_(.010):]*=np.linspace(1,.2,n_(.010))[:,None];pk=np.abs(x).max();grava(o+'/som/tudo.wav',x*.9/pk)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;m=json.loads(r[r.rindex('{'):r.rindex('}')+1]);g=-14-float(m['input_i'])
    for _ in range(4):
        subprocess.run(['ffmpeg','-y','-v','error','-i',f'{o}/som/tudo.wav','-af',f'aresample=192000,volume={g:.2f}dB,alimiter=limit=0.785:attack=4:release=70:level=disabled,aresample=48000',f'{o}/som/tudo-final.wav'],check=True)
        r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{o}/som/tudo-final.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
        if abs(I+14)<.2:break
        g+=-14-I
    passo('final');print('volume',I,'LUFS, pico',pk);q=lambda s,a,b:round(float(db(s[n_(a):n_(b)])),1);print('duração',round(n/SR,2),'| voz',q(y,0,P.D),'música começo',q(mus,0,8),'fim',q(mus,C['areia'],P.D),'efeitos',q(fx,0,P.D))
    print('voz acima do resto, pedaço por pedaço (dB):',[(f'{f}:{a}',round(q(y,W(f,a),E(f,b))-q(fx+mus,W(f,a),E(f,b)))) for f,a,b,_ in P.PEDA])
