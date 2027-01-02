# ---------- as 18 cenas da canela ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
def _borra(fn,s,luz=1.):q=np.zeros((ALT,LARG,3),'float32');fn(q);q=cv2.resize(cv2.GaussianBlur(cv2.resize(q,(LARG//4,ALT//4),interpolation=cv2.INTER_AREA),(0,0),s),(LARG,ALT),interpolation=cv2.INTER_CUBIC);return np.clip(q*np.array(luz,'float32'),0,255)
F1=_borra(lambda q:fora(q,mat(1.5,560,900),1.),2.4);F2=_borra(lambda q:fora(q,mat(2.0,480,760),1.),2.8,(1.02,.98,.92));F3=_borra(lambda q:dentro(q,mat(1.25,540,900),1.,1.,1.,.6),2.6)
_to=np.array(Image.open(o+'/terreiro-orixas.png').convert('RGB')).astype('float32');_k=max(LARG/_to.shape[1],ALT/_to.shape[0])*1.35;F4=_borra(lambda q:q.__setitem__(slice(None),cv2.warpAffine(_to,np.float32([[_k,0,540-_k*_to.shape[1]*.5],[0,_k,900-_k*_to.shape[0]*.40]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)),2.4)
def fundo(tl,F,luz=1.,u=0.): # fundo borrado com um respiro de câmera
    z=1.03+.03*u;tl[:]=cv2.warpAffine(F,np.float32([[z,0,540-z*540],[0,z,960-z*960]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);tl*=np.array(luz,'float32')
def cena0(tl,t,i,u=0,b=None): # hoje é dia de soprar canela? ela mostra a folhinha; a canela já passa para dentro da casa
    M=mat(1.10+.05*u,560,960,560,960);fora(tl,M,1.,(.97,.95,.95));clareia(tl,560,820,620,(255,214,140),.16);corrente_(tl,[(-260,1560),(-20,1300),(200,1080),(380,930),(500,820),(520,740)],t,-1.05,1.75,34,.040,150,34,.95,2,90);graos(tl,t,-.80,[(-160,1560),(90,1240),(300,980),(440,800)],150,2.1,1.,7,esp=150,r=(2,8));ru(tl,'dia',1.02,(626,868+10*math.exp(-t/.12)*math.cos(t*22)),t,i,b,giro=1.0*math.sin(t*2.2),sobe=.6*pulso(t,W(0,4)-.1,W(0,4)+.12,W(0,5)+.1,W(0,5)+.5))
@plano
def abre(tl,t,q,u,i):cena0(tl,t,i,u)
@plano
def todo(tl,t,q,u,i): # é. todo dia primeiro: o mês muda, o número 1 fica
    fundo(tl,F1,(.92,.92,.98),u);clareia(tl,540,560,520,(255,236,190),.18);ogo(tl,'desafia',BO[i],1.02+.03*u,(585,440),(540,1236),t,i,0,-1+2*math.sin(t*2.4));a=W(1,1)-.04;p=(C['assim']-.05-a)/11;n=int(min(11,max(0,(t-a)/p))) if t>a else 0;v=min(1,(t-a-p*n)/(p*.92)) if t>a else 1;k=pula(q+.05,.14,.14);x,y=540,560
    papel_(tl,X[f'm{n}'],x,y,.84*max(.05,k)*(1+.03*math.exp(-max(0,v)/.3)*(t>a)),-1.5+(1.2 if n%2 else -.6))
    if n>0 and v<1:cola(tl,X[f'm{n-1}'],x+60*v*v,y-900*v**1.6,.84,16*v)
@plano
def assim(tl,t,q,u,i): # faz assim.
    chao(tl,'mel',t,4-8*u,1.06,540,860);riscos(tl,t,(540,900),(540,720),76,.017,cor=(130,70,10),forca=.34);ogo(tl,'desafia',BO[i],1.26+.06*u,(585,440),(530,900),t,i,0,-2+3*u,jab=.9*pulso(t,W(1,4)-.06,W(1,4)+.05,W(1,4)+.3,W(1,4)+.6))
MX,MY=603,790;MONTE=np.load(o+'/monte.npy').astype('float32')/255;_yx=np.arange(1800,dtype='float32')[None];_yy=np.arange(560,1010,dtype='float32')[:,None]
def maos_(tl,z,x,y,v,t,luz=1.): # as duas mãos; v = quanto o monte já subiu (a forma cresce de baixo para cima)
    im=MA['vazia'].copy()
    if v>=.999:im=MA['cheia'].copy()
    elif v>0:
        d=int(410*(1-v));m=np.zeros((450,1800),'float32');s_=MONTE[560:1010-d] if d else MONTE[560:1010];m[d:d+s_.shape[0]]=s_;m=np.minimum(m,MONTE[560:1010]);k=m[...,None];im[560:1010]=im[560:1010]*(1-k)+MA['cheia'][560:1010]*k;e=np.clip(cv2.GaussianBlur(m,(0,0),2.4)*4*(1-cv2.GaussianBlur(m,(0,0),2.4)),0,1)**2*np.clip((_yy-560-d)/6,0,1)*np.clip((1000-d*.1-_yy)/60,0,1);e=(e*(MONTE[560:1010]>.5))[...,None]*.75;im[560:1010]=im[560:1010]*(1-e)+np.array((92,44,18,255),'float32')*e
    q=cv2.warpAffine(im,np.float32([[z,0,x-z*MX],[0,z*(1+.004*math.sin(t*2.2)),y-z*MY]]),(LARG,ALT),flags=cv2.INTER_LINEAR);q=np.clip(q*np.append(np.array((luz,)*3 if isinstance(luz,(int,float)) else luz,'float32'),1),0,255);poe(tl,q)
def jorro(tl,t,x,y0,y1,w): # canela caindo do pote
    n=26;P=[];Q=[]
    for k in range(n+1):f=k/n;y=lerp(y0,y1,f);s=(w*(.55+.75*f))*(1+.16*math.sin(f*17-t*26)+.10*math.sin(f*31-t*41));d=7*math.sin(f*6-t*9)*f;P.append((x+d-s/2-26*f*(1-f),y));Q.append((x+d+s/2-26*f*(1-f),y))
    q=np.round(np.array(P+Q[::-1])*16).astype('int32');cv2.fillPoly(tl,[q],(196,116,58),cv2.LINE_AA,4);cv2.polylines(tl,[q],True,(92,44,18),4,cv2.LINE_AA,4);r=np.random.default_rng(6)
    for k in range(70):a,b,c_=r.random(3);f=(a+t*(1.5+.8*b))%1;cv2.circle(tl,(int((x+(c_-.5)*w*2.6*(.4+f))*8),int(lerp(y0,y1,f)*8)),int((2+3*b)*8),((122,62,28),(240,176,110),(186,108,52))[k%3],-1,cv2.LINE_AA,3)
@plano
def um(tl,t,q,u,i): # um: canela em pó na mão
    fundo(tl,F2,(.86,.84,.86),u);a=W(2,1)-.10;b=E(2,5)-.18;v=ss(a+.16,b,t);z=1.20+.05*u;y=990;c=1-ss(b,b+.16,t);k=sai(min(1,max(0,q+.05)/.24));maos_(tl,z,540,y,v,t)
    topo=y+z*(lerp(1000,592,v)-MY);cx,cy=790+420*(1-k),262-60*(1-k)
    if c>0 and t>a:jorro(tl,t,548,404,lerp(404,topo,min(1,(t-a)/.12)),30*c)
    if t>a+.10 and c>.1:graos(tl,t,a+.05,[(548,topo-6),(548,topo-60),(548,topo+20)],60,1.0,1.,4,esp=170,r=(2,5));po(tl,[(548+math.cos(w)*52,topo+6+math.sin(w)*12,26+8*math.sin(t*11+w*3)) for w in np.linspace(0,2*math.pi,7,endpoint=False)],.45*c,t)
    cola(tl,X['pote'],cx,cy,.98,-40+3*math.sin(t*13)*c+34*(1-c));selo(tl,t,1,W(2)-.04,190,470,1.0)
@plano
def dois(tl,t,q,u,i): # dois: na porta, virada pra dentro de casa
    a=W(3,1)-.10;ab=1-(1-min(1,max(0,t-a)/.55))**2.4;v=ss(W(3,3)-.05,C['pensa']+.10,t);v=v*v*(3-2*v)*.5+.5*v;M=mat(lerp(1.0,1.95,v),540,lerp(960,900,v),540,960,.5*math.sin(t*1.2));fora(tl,M,ab,1.);x,y=pt(M,540,900);clareia(tl,x,y,520*M[0,0],(255,220,140),.20*ab);e=t-(W(3,3)-.06)
    if e>0:f=(e*1.25)%1;X_,Y_=pt(M,500,lerp(1400,1120,sai(min(1,e/.7))));s=.62*pula(e+.02,.16,.2);cola(tl,X['seta'],X_,Y_-20*math.sin(t*7),s*(1+.25*v),0,1,ey=.80)
    selo(tl,t,2,W(3)-.04,176,430,1.0)
GR=lambda s,tam:grito(s,tam,(255,232,140),(140,72,14)).astype('float32')
PAL=[GR(s,n) for s,n in(('SAÚDE',132),('TRABALHO',112),('PAZ',150),('AMOR',138))]
@plano
def pensa(tl,t,q,u,i): # três: pensa no que quer que entre: ela fecha os olhos e o pedido sai do papel
    fundo(tl,F3,(.92,.90,.90),u);clareia(tl,600,760,620,(255,226,160),.18+.06*u);x=ru(tl,'olhos',1.10+.05*u,(640,860),t*.8,i,0,cab=-2-2.5*ss(0,1.2,q),so=True);halo(tl,x,(255,224,150),.55*ss(.3,1.4,q),40);poe(tl,x);poeira(tl,t,4,22,(40,260,1040,1500),(0,-60),(3,8),ORO,.8)
    for k,(im,x1,y1) in enumerate(((PAL[0],222,640),(PAL[1],810,452),(PAL[2],196,872))):
        e=t-(W(4,3)-.10+.34*k)
        if e>0:f=sai(min(1,e/.5));X_,Y_=lerp(330,x1,f),lerp(1180+90*k,y1,f)-16*e;clareia(tl,X_,Y_,230,(255,214,120),.28*f);cola(tl,im,X_,Y_+8*math.sin(t*2.4+k),(.30+.86*f),(-5,4,3)[k]*f,min(1,e/.12))
    selo(tl,t,3,W(4)-.04,176,330,.94)
@plano
def sopra(tl,t,q,u,i): # e sopra: a canela vem para dentro da casa, na direção de quem vê
    e=t-SOPRA;dentro(tl,mat(1.22+.04*u,540,900),1.,1.,1.,t);tl*=np.array((.95,.93,.92),'float32');z=1.16+.05*ss(-.4,0,e)-.03*ss(0,.4,e);maos_(tl,z,540,1010+10*ss(-.5,0,e),1-ss(.02,.42,e),t)
    if e>0:
        r=np.random.default_rng(12);B=[];f=[];cx,cy=540,900
        for k in range(46):
            a,b,c_=r.random(3);w=2*math.pi*(k*.382+.1*a);v=(e-.006*k)/(.66+.25*b)
            if v>0:R_=1000*v**1.25*(.10+.95*c_);B.append((cx+R_*math.cos(w),cy+R_*math.sin(w)*1.35-60*v,34+330*v**1.15*(.55+.5*a)))
        po(tl,[(x,y,min(360,k)) for x,y,k in B if -400<x<1480 and -400<y<2320],.96,t);g=np.random.default_rng(3)
        for k in range(150):
            a,b,c_=g.random(3);v=(e-.30*a)/(.55+.3*b);w=2*math.pi*c_
            if 0<v<1.2:R_=1200*v**1.6*(.3+b);cv2.circle(tl,(int((cx+R_*math.cos(w))*8),int((cy+1.4*R_*math.sin(w))*8)),int((2+13*v)*8),((122,62,28),(255,214,140),(186,108,52))[k%3],-1,cv2.LINE_AA,3)
    solta(tl,LONGE,t,C['sopra']+.12,540,330,.98,-2,.5,3)
    w=ss(C['segue']-.24,C['segue']-.02,t);tl*=1-w;tl+=w*np.array((255,226,160),'float32')
@plano
def segue(tl,t,q,u,i): # segue o Meu Congá, que o ano só está começando
    h=tranco(t,APERTA,8);fundo(tl,F2,(1.06,1.0,.90),u);clareia(tl,540,760,760,(255,214,130),.20);poeira(tl,t,9,60,(20,200,1060,1880),(-26,40),(3,9),(255,226,150),.95);graos(tl,t,C['segue']-.6,[(540,500),(420,900),(560,1400),(500,1800)],90,2.6,1.,8,esp=640,r=(2,6));ogo(tl,'desafia',BO[i],1.10+.04*u,(585,520),(430+h[0],1260+h[1]),t,i,0,2*math.sin(t*3));cartao(tl,t,APERTA,k=pula(q+.05,.12,.14),h=h);dedo(tl,t,APERTA);flash(tl,q,.22,.9,(255,226,160))
@plano
def dinheiro(tl,t,q,u,i): # e o dinheiro vem?
    fundo(tl,F1,(.95,.93,.95),u);clareia(tl,620,760,520,(255,230,180),.14);ru(tl,'pedido',1.12+.05*u,(650,850),t,i,giro=1.0*math.sin(t*2.3),sobe=.8*pulso(t,W(6,2)-.1,W(6,2)+.1,W(6,3)+.2,W(6,3)+.6))
@plano
def milagre(tl,t,q,u,i): # canela não faz milagre.
    a=W(7,1);fundo(tl,F1,(.60,.58,.66),u);clareia(tl,540,800,560,(255,206,150),.16);ogo(tl,'terno',BO[i],1.24+.05*u,(575,450),(540,960),t,i,0,5.5*math.sin((t-a)*8.2)*pulso(t,a-.05,a+.08,a+.75,a+1.0)+1.2*math.sin(t*1.8));tl*=1-(1-VIN)*.45
@plano
def lembra(tl,t,q,u,i): # ela te lembra do que você pediu: o pó passa pelo papel e as palavras acendem
    M=mat(1.62+.05*u,470,790,540,900);pinta(tl,CS['pf'],M,(.80,.78,.82));clareia(tl,540,860,620,(255,214,150),.20);x,y,s,g=540,850,.98*pula(q+.06,.16,.12),-2+.8*math.sin(t*1.6);papel_(tl,PAPEL,x,y,s,g);cv2.circle(tl,(int(x+14),int(y-398)),19,TINTA,-1,cv2.LINE_AA);cv2.circle(tl,(int(x+14),int(y-398)),13,(206,46,42),-1,cv2.LINE_AA)
    a=W(7,6)-.10
    for k in range(4): # marca-texto: a linha acende da esquerda para a direita
        e=t-(a+.20*k);yk=y-430*s+(236+k*146)*s;L=(300,366,366,218)[k]*s
        if e>0:
            f=sai(min(1,e/.24));x0=x-300*s;P=np.array([(x0,yk-54),(x0+(L+56)*f,yk-58),(x0+(L+56)*f,yk+50),(x0,yk+54)]);m=np.zeros((ALT,LARG),'uint8');cv2.fillPoly(m,[np.round(P*16).astype('int32')],255,cv2.LINE_AA,4);k_=(m.astype('float32')/255)[...,None];tl*=1-k_*(1-np.array((1.,.86,.34),'float32'));e<.4 and clareia(tl,x0+L*f,yk,150,(255,206,90),.34*(1-e/.4))
    corrente_(tl,[(-160,1500),(120,1240),(420,1010),(760,820),(1240,560)],t,a-.28,1.0,18,.030,14,62,.92,4,60);graos(tl,t,a-.35,[(-80,1420),(300,1130),(700,860),(1200,600)],130,1.3,1.,9,esp=230,r=(2,7))
SX,SY=540,1694 # onde a canela fica na soleira
def soleira(tl,t,z,luz,brilho=0.,dy=0):
    M=mat(z,540,1440,540,960+dy);fora(tl,M,1.,luz);x,y=pt(M,SX,SY);im=X['risco']*np.append(np.array(luz,'float32'),1);clareia(tl,x,y,520,(255,200,90),.62*brilho);cola(tl,np.clip(im,0,255),x,y,.72*z,0,1);brilho>0 and clareia(tl,x,y,260,(255,214,120),.45*brilho);return x,y
LZ=((1.,1.,1.),(1.0,.68,.54),(.26,.32,.62),(.26,.32,.62),(.98,.74,.62),(1.08,.98,.84))
def hora(v):v=min(.9999,max(0,v))*(len(LZ)-1);k=int(v);return tuple(lerp(a,b,v-k) for a,b in zip(LZ[k],LZ[k+1]))
def _chao(tl,t,q,u,i): # o pó fica no chão até amanhã: o dia vira noite, a noite vira dia
    v=ss(W(8,2),W(8,6)+.34,t);v=(t-W(8,2))/(W(8,6)+.40-W(8,2));soleira(tl,t,1.46+.05*u,hora(v))
    for n,(im,c,s) in enumerate(((X['sol'],0.,.30),(X['lua'],.5,.92),(X['sol'],1.,.30))): # o sol desce, a lua passa, o sol volta
        w=(v-c)/.34
        if abs(w)<1:x,y=540+560*w,330+250*w*w;clareia(tl,x,y,230,(255,226,150) if n!=1 else (190,206,255),.34);cola(tl,im,x,y,s,10*w if n!=1 else -8*w)
_chao.__name__='chao';plano(_chao)
_pe=cv2.imread(SC+'quadrinho/moca-anda-descalca.png',cv2.IMREAD_UNCHANGED)[640:1344].astype('float32');PERNA=flow.aumenta(_pe[...,[2,1,0]],_pe[...,3]/255,2.4).astype('float32')
PALP=[GR(s,n) for s,n in(('SAÚDE',118),('PAZ',132),('TRABALHO',104))]
@plano
def passou(tl,t,q,u,i): # passou por ele, lembrou: o pé descalço passa; o pó acende e o pedido volta
    b=ss(W(8,10)-.10,W(8,10)+.25,t);x,y=soleira(tl,t,1.51+.04*u,tuple(lerp(a,c,.55*b) for a,c in zip((1.08,.98,.84),(.72,.66,.66))),b);v=(t-(C['passou']+.02))/(W(8,9)+.16-C['passou'])
    if 0<v<1.25:pas=abs(math.sin(v*math.pi*2.2));X_=lerp(1500,-420,v);m=PERNA.copy();cola(tl,m,X_,y-30-34*pas,1.08,-3*math.sin(v*math.pi*4.4),ancora=(PERNA.shape[1]*.45,PERNA.shape[0]-20))
    if b>0:
        poeira(tl,t,6,40,(120,500,960,1400),(0,-130),(3,8),ORO,.95*b)
        for k,(im,x1,y1) in enumerate(((PALP[0],270,800),(PALP[1],800,660),(PALP[2],560,1000))):
            e=t-(W(8,10)-.06+.13*k)
            if e>0:f=sai(min(1,e/.45));clareia(tl,lerp(x,x1,f),lerp(y,y1,f),220,(255,214,120),.26*f);cola(tl,im,lerp(x,x1,f),lerp(y,y1,f)-26*e,.3+.92*f,(-5,4,-2)[k]*f,min(1,e/.1))
@plano
def umbanda(tl,t,q,u,i): # e isso é da Umbanda?
    fundo(tl,F4,(.86,.82,.84),u);clareia(tl,620,760,520,(255,230,180),.16);ru(tl,'perg',1.12+.05*u,(650,850),t,i,giro=1.0*math.sin(t*2.3),sobe=.8*pulso(t,W(9,4)-.1,W(9,4)+.1,W(9,4)+.4,W(9,4)+.8))
# as seis casas do povo, desenhadas por ele numa folha só, com as portas abertas: a folha de cada porta é tirada do próprio desenho, fecha o vão e gira na dobradiça
# cada linha: canto do quadro na folha; vão da porta (x0,y0,x1,y1); folha aberta como está no desenho (cima da dobradiça, cima da ponta, baixo da ponta, baixo da dobradiça)
CASAS=(((38,40),(223,167,378,557),((226,169),(285,200),(286,519),(226,555))),
       ((592,40),(776,163,928,535),((784,165),(831,203),(831,501),(782,531))),
       ((38,708),(220,830,370,1187),((233,836),(279,865),(279,1158),(229,1183))),
       ((592,708),(771,832,934,1222),((779,834),(835,867),(835,1184),(777,1219))),
       ((38,1376),(224,1539,370,1868),((237,1543),(291,1561),(290,1839),(235,1865))),
       ((592,1376),(774,1500,929,1878),((782,1503),(834,1533),(834,1843),(775,1876))))
def _casinhas():
    F=np.asarray(Image.open('/tmp/claude-0/s/549310663634/scratchpad/casas/abertas-4x.png').convert('RGB')).astype('float32');z=1.0526;R=[]
    for (qx,qy),(x0,y0,x1,y1),L in CASAS:
        ax,ay=qx+4,qy+14;g=lambda x,y:((x-ax)*z,(y-ay)*z);cel=np.clip(cv2.warpAffine(F,np.float32([[z,0,-ax*z],[0,z,-ay*z]]),(540,640),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255)
        X0,Y0=g(x0,y0);X1,Y1=g(x1,y1);L=np.array([g(*p) for p in L],'float32');w,h=int(round(X1-X0)),int(round(Y1-Y0));tex=np.clip(cv2.warpPerspective(cel,cv2.getPerspectiveTransform(L,np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255)
        pf=(L[2][1]-L[1][1])/h;yc=(L[1][1]-Y0*pf)/(1-pf);th=math.acos(min(.98,(L[1][0]-X0)/(w*pf)));R.append(dict(cel=cel,tex=tex,X0=X0,Y0=Y0,Y1=Y1,w=w,h=h,yc=yc,th=th,k=(1/pf-1)/math.sin(th),L=L,luz=((L[1][0]+X1)/2,(Y0+Y1)/2)))
    return R
CAS=_casinhas()
def folha_da_porta(c,v): # os quatro cantos da folha quando ela já girou v (0 = fechada, 1 = como está no desenho)
    def q(a):p=1/(1+c['k']*math.sin(a));x=c['X0']+c['w']*math.cos(a)*p;return np.float32([[c['X0'],c['Y0']],[x,c['yc']+(c['Y0']-c['yc'])*p],[x,c['yc']+(c['Y1']-c['yc'])*p],[c['X0'],c['Y1']]])
    return q(c['th']*v)+(c['L']-q(c['th']))*v
@plano
def povo(tl,t,q,u,i): # é do povo. quem tem fé, faz: seis casas diferentes, uma porta depois da outra
    A=[W(10,1)-.12+.17*k for k in range(3)]+[W(10,3)-.05+.24*k for k in range(3)]
    for k in range(6):
        cx,cy=(k%2)*540,(k//2)*640;c=CAS[k];e=t-A[(0,3,4,1,2,5)[k]];v=sai(min(1,max(0,e)/.42));cel=c['cel'].copy();sem=1.
        if v<1:
            Q=folha_da_porta(c,v);M=cv2.getPerspectiveTransform(np.float32([[0,0],[c['w'],0],[c['w'],c['h']],[0,c['h']]]),Q);m=np.zeros((640,540),'uint8');cv2.fillConvexPoly(m,np.round(Q*16).astype('int32'),255,cv2.LINE_AA,4);m=m.astype('float32')[...,None]/255
            cel=cel*(1-m)+np.clip(cv2.warpPerspective(c['tex'],M,(540,640),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),0,255)*(1.-.10*math.sin(math.pi*v))*m;l=np.zeros((640,540),'uint8');cv2.polylines(l,[np.round(Q*16).astype('int32')],True,255,3,cv2.LINE_AA,4);l=l.astype('float32')[...,None]/255*.9;cel=cel*(1-l)+np.array(TINTA[:3],'float32')*l;sem=1-.92*m # a luz vem de dentro: não clareia a folha
        cel*=np.array(tuple(lerp(a,1.05,v) for a in(.70,.69,.78)),'float32')
        if e>0:lx,ly=c['luz'];g=np.exp(-(((np.arange(540)-lx)[None]/120.)**2+((np.arange(640)-ly)[:,None]/230.)**2)).astype('float32')[...,None];cel=255-(255-np.clip(cel,0,255))*np.exp(-g*sem*np.array((1.,.80,.42),'float32')*(.14+.75*math.exp(-e/.26)+.42*pulso(t,W(10,6)-.02,W(10,6)+.16,W(10,6)+.30,W(10,6)+.95)))
        tl[cy:cy+640,cx:cx+540]=np.clip(cel,0,255)
    for k in range(6):
        c=CAS[k];cx,cy=(k%2)*540+c['luz'][0],(k//2)*640+c['luz'][1];e=t-A[(0,3,4,1,2,5)[k]]
        if 0<e<1.1:corrente_(tl,[(cx-184,cy+246),(cx-94,cy+146),(cx-20,cy+36),(cx-2,cy-80)],t,t-e-.02,.80,11,.035,8,34,.92,k,30);graos(tl,t,t-e-.01,[(cx-184,cy+236),(cx-30,cy+76),(cx-2,cy-110)],26,.7,1.,k,esp=80,r=(1.5,4))
    [cv2.line(tl,a,b,(255,248,232),16) for a,b in(((540,0),(540,1920)),((0,640),(1080,640)),((0,1280),(1080,1280)))];[cv2.line(tl,a,b,TINTA,4) for a,b in(((531,0),(531,1920)),((549,0),(549,1920)),((0,631),(1080,631)),((0,649),(1080,649)),((0,1271),(1080,1271)),((0,1289),(1080,1289)))]
def frestas(tl,M,f): # a luz do lado de fora aparece embaixo da porta e na fechadura
    x0,y=pt(M,PX0+6,PY1-2);x1,_=pt(M,PX1-6,PY1);cv2.line(tl,(int(x0),int(y)),(int(x1),int(y)),(255,232,170),int(9*f)+2,cv2.LINE_AA);clareia(tl,(x0+x1)/2,y+26,330,(255,196,96),.42*f);kx,ky=pt(M,1080-(PX1-88),1106);clareia(tl,kx,ky,70,(255,214,130),.55*f);cv2.circle(tl,(int(kx),int(ky-10)),int(13*M[0,0]),(255,236,180),-1,cv2.LINE_AA)
@plano
def porta(tl,t,q,u,i): # mas porta não é só pra dinheiro: silêncio, a porta fechada, a moeda para de rodar
    M=mat(1.0+.09*u,540,960+30*u);dentro(tl,M,0.,(.62,.58,.68));frestas(tl,M,.55+.45*u);e=t-(W(11,3)-.10);tl*=1-(1-VIN)*.35
    if e>0:
        x,y=pt(M,540,1800);v=min(1,e/.62);X_=lerp(-120,470,sai(v));
        if v<1:cola(tl,X['moeda']*np.array((.92,.86,.86,1),'float32'),X_,y-86,.92,900*sai(v))
        else:w=(e-.62);h=abs(math.cos(w*22))*math.exp(-w/.16);cola(tl,X['moeda']*np.array((.92,.86,.86,1),'float32'),X_,y-86*h-10,.92,900,ey=max(.26,h))
QU=(0,1,4,2,3) # quem aparece: a avó, o rapaz, a criança, a moça, o senhor
def chega(tl,t,ab,z,TT): # a porta aberta e quem a gente quer ver entrar
    M=mat(z,540,960+20*(z-1)/.1);k=max([j for j,a in enumerate(TT) if t>=a],default=-1)
    def gente_(v):
        for j in(k-1,k):
            if j<0:continue
            e=t-TT[j];al=ss(0,.16,e)*(1-ss(0,.16,t-TT[j+1]) if j+1<len(TT) else 1);x,y=pt(M,540,PY1+14);n=QU[j%5];sombra(v,n,x,y,(1090 if n!=4 else 800)*z*(.93+.05*min(1,e/.7)),al,t)
    dentro(tl,M,ab,1.,1.,t,gente_);x,y=pt(M,540,980);clareia(tl,x,y,820,(255,214,130),.09*ab);y2=pt(M,540,1800)[1];clareia(tl,540,y2,520,(255,220,150),.26*ab);poeira(tl,t,7,40,(40,300,1040,1880),(-10,30),(3,8),(255,236,180),.9*ab)
QT=[W(12,0)-.10,W(12,2)+.02,W(12,4)-.02,W(12,6)-.02,W(12,7)+.02];QF=QT+[C['fim']+.22+.52*k for k in range(8)]
@plano
def quem(tl,t,q,u,i): # quem você quer ver entrar por ela este ano? a porta se abre
    v=min(1,max(0,t-ABRE)/.62);ab=1-(1-v)**2.2;chega(tl,t,ab,1.09-.05*ss(0,1.2,q),QF)
    if ab<.02:frestas(tl,mat(1.09,540,978),1.)
@plano
def fim(tl,t,q,u,i): # a porta fica aberta, esperando
    s=ss(D-.42,D-.08,t);chega(tl,t,1.,1.04+.03*u,QF)
    if s>0:S_=np.zeros_like(tl);cena0(S_,t-D,0,0,1 if t>D-.10 else 0);tl*=1-s;tl+=S_*s
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    if n=='abre':cola(tl,TIT,540,330-660*ss(b-.12,b-.01,t),1+.03*math.exp(-t/.09)*math.cos(t*30),-1.6)
    if n=='fim':
        q=t-a;s=ss(D-.40,D-.18,t);solta(tl,PERG,t,a+.12,540,330-800*s,.98*(1+.010*math.sin(t*6)),-1.6,.5,5);e=q-.95
        if e>0:cola(tl,SALVA,540,1500+900*s,.98*pula(e+.02,.16,.2)*(1+.012*math.sin(t*7)),1.2)
        if t>D-.20:cola(tl,TIT,540,330-660*(1-ss(D-.20,D-.03,t)),1,-1.6)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z and n!='fim':carimba(tl,im,t,x,540,y,0,.14 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR_[1]+AR_[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL])
