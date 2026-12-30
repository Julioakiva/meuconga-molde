# ---------- as 18 cenas dos 5 erros, versão séria ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
VX,VY=236,1430 # onde a vela pisa na mesa
def sala_(tl,t,z=1.,cx=540,cy=960,x=540,y=960,luz=1.,sopro=.5,fo=1.,moca_=None,vt=0.): # a sala inteira, com aproximação
    S_=np.zeros_like(tl);quarto(S_,t,luz,fo);L=(luz*1.04,luz*.98,luz*.94);clareia(S_,VX,VY-380,560,(255,178,84),.20*(1+.12*math.sin(t*11)));cortina(S_,t,404,474,330,880,sopro,(206,84,92),L,1.0);cv2.rectangle(S_,(330,452),(800,480),tuple(v*luz for v in(150,104,64)),-1);cv2.rectangle(S_,(330,452),(800,480),TINTA,6,cv2.LINE_AA)
    if moca_:moca_(S_)
    mesa_(S_,1410,tuple(v*luz for v in(250,226,200)));pires(S_,VX,VY+4,1.10);vela_(S_,VX,VY,1.14,t,-7*sopro*math.sin(t*7.3)+3*math.sin(t*12))
    if abs(z-1)<1e-3 and (cx,cy)==(x,y):tl[:]=S_
    else:tl[:]=cv2.warpAffine(S_,np.float32([[z,0,x-z*cx],[0,z,y-z*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
def vela_(tl,x,y,s,t,g=0.,al=1.): # a vela fica em pé e só a chama se inclina com o vento
    im=X['vel1'];h=im.shape[0];cola(tl,im,x,y,s,0,al,ancora=(65,h-6));Y_=y-(h-16)*s;cola(tl,X[f'cha{int(t*11)%6}'],x,Y_,s*(1.08+.10*math.sin(t*17)),g,al,ancora=(42,124));clareia(tl,x,Y_-52*s,230*s,(255,196,96),.36*al)
def cena0(tl,t,i,u=0,b=None): # ela acende a vela e já vai saindo; a cortina chega perto do fogo
    a=W(0,3);v=ss(a+.05,C['espera']+.10,t);z=1.+.16*v;sala_(tl,t,z,VX+60,VY-300,lerp(VX+60,400,v),lerp(VY-300,1080,v),1.,.30+.70*v,1.,lambda S_:mo(S_,'animada',.96,(806+680*v,820-16*abs(math.sin(t*9))*min(1,v*4)*(v<1)),t,i,b,giro=1.2*math.sin(t*2.2)+3*v,luz=(1.02,.96,.94)))
@plano
def abre(tl,t,q,u,i):cena0(tl,t,i,u) # acendi a vela. vou ver os fogos!
@plano
def espera(tl,t,q,u,i): # espera. esse é o primeiro erro.
    a=W(1,1)-.06;v=ss(a-.05,a+.25,t);chao(tl,'azul',t,3-6*u,1.06,540,900,(.86,.90,.98));riscos(tl,t,(540,960),(540,720),76,.017,cor=(16,60,110),forca=.32);ogo(tl,'desafia',BO[i],1.24+.05*u+.05*v,(585,440),(540,930),t,i,0,-2+2*math.sin(t*2.2),jab=.8*pulso(t,W(1)-.08,W(1)+.04,W(1)+.4,W(1)+.7));selo(tl,t,1,W(1,4)-.04,196,470,1.05)
@plano
def sozinha(tl,t,q,u,i): # vela acesa não fica sozinha: a cortina quase encosta; depois a sala vazia
    c=W(2,4)-.10;v=ss(C['sozinha']+.75,c+.10,t);z=lerp(2.05,1.0,v);sala_(tl,t,z,lerp(VX+90,540,v),lerp(VY-330,960,v),540,lerp(900,960,v),lerp(.92,.52,v),1.06,.45)
    p=(1-v)*(.5+.5*math.sin(t*9));tl*=1-.16*p*np.array((0,.6,.8),'float32');tl*=1-(1-VIN)*(.35+.45*v);selo(tl,t,1,-1,176,340,.80);solta(tl,FICA,t,c+.06,540,560,.94,-2,.6,4)
@plano
def barco(tl,t,q,u,i): # e o barquinho pra Iemanjá?
    tl[:]=F1*.98;clareia(tl,540,620,700,(190,214,255),.16);mo(tl,'aflita',1.06+.04*u,(590,880),t,i,giro=1.2*math.sin(t*2.4),luz=(.94,.95,1.04));k=pula(q+.02,.16,.18);cola(tl,X['barco'],300+6*math.sin(t*2.2),1236+260*(1-min(1,k))+8*math.sin(t*3.0),.66*max(.05,k),-3+3*math.sin(t*2.6));poeira(tl,t,4,14,(60,300,1020,1300),(0,-50),(3,7),PRATA,.6)
@plano
def plastico(tl,t,q,u,i): # dois: plástico no mar.
    a=W(4,3)-.02;mar(tl,t,640,.92,1.30,1.25,540,.94);b=math.sin(t*3.0)
    for im,x,y,s,g,f in((X['celofane'],870,900,.50,14,1.4),(X['pente'],190,1010,.42,-12,2.6),(X['barco'],520,960,.98,-4,0.)):boiando(tl,t+f,im,x+20*math.sin(t*.9+f),y+10*math.sin(t*2.2+f),s,g)
    onda_(tl,0,560,1230,1.06,t,1,34);onda_(tl,1,480,1420,1.10,t+1,1,30,.97);selo(tl,t,2,W(4)-.04,190,440,1.02);solta(tl,X['xis'],t,a,520,930,.92,-4,.8,10)
@plano
def flor(tl,t,q,u,i): # leva só a flor: o mar se acalma e Iemanjá aparece
    ceu_ie(tl,t,1010);feixes(tl,t,540,440,16,.46,(78,96,116),seed=.2);z=.64+.04*u;x=ie(t,z,(562,343),(540,440),bracos=.8*ss(.1,.8,q));halo(tl,x,(206,230,255),.95,60);poe(tl,x);y=1290+10*math.sin(t*2.3);k=sai(min(1,max(0,q+.06)/.40));clareia(tl,540,y,430,(255,244,210),.30*k)
    for j in range(3):e=((t*.55+j/3)%1);cv2.ellipse(tl,(540,int(y+58)),(int(150+330*e),int(22+52*e)),0,0,360,tuple(float(v) for v in np.array((226,240,255))*(1-e)+np.array((90,120,160))*e),max(2,int(8*(1-e))),cv2.LINE_AA)
    halo_(tl,X['rosa'],540+8*math.sin(t*1.7),y+330*(1-k),.92,-76+4*math.sin(t*2.0),(255,250,226),1.2,44);[estrela(tl,540+x_,1180+y_,58*abs(math.sin(t*2.8+f)),t*30+f*40) for x_,y_,f in((-330,60,0),(320,20,1.2),(60,-80,2.2))]
@plano
def promessa(tl,t,q,u,i): # e se eu fizer uma promessa?
    chao(tl,'roxo',t,-3+6*u,1.06,540,860);riscos(tl,t,(540,900),(540,720),76,.017,cor=(40,14,80),forca=.28);clareia(tl,560,760,560,(255,226,160),.24);mo(tl,'impressionada',1.14+.05*u,(560,850),t,i,giro=1.0*math.sin(t*2.4))
def folha_(tl,im,x,y,s,g,al=1.):
    h,w=im.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),-g,s);M[0,2]+=x+16-w/2;M[1,2]+=y+22-h/2;m=cv2.warpAffine(im[...,3],M,(LARG//1,ALT),flags=cv2.INTER_LINEAR);m=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(LARG//4,ALT//4)),(0,0),4),(LARG,ALT))[...,None]/255*.42*al;tl*=1-m;cola(tl,im,x,y,s,g,al)
@plano
def antiga(tl,t,q,u,i): # três: prometer de novo sem cumprir a antiga: a nova cobre a velha, e a caixinha da velha está vazia
    a=W(6,1)-.08;c=W(6,4)-.12;d=W(6,6)-.04;n=sai(min(1,max(0,t-a)/.30));o_=ss(c-.02,c+.40,t);chao(tl,'vinho',t,2-4*u,1.06,540,960,(.90,.88,.92));clareia(tl,540,1000,640,(255,206,150),.22);k=pula(q+.03,.16,.16);e=t-d;x0,y0,s0,g0=lerp(600,540,o_),lerp(900,960,o_),.86+.10*o_,lerp(5,-2,o_);folha_(tl,PV,x0,y0,s0*max(.05,k),g0)
    g=math.radians(g0);bx,by=(150-380)*s0,(712-430)*s0;X_,Y_=x0+bx*math.cos(g)-by*math.sin(g),y0+bx*math.sin(g)+by*math.cos(g);cola(tl,QUAD,X_,Y_,.94*s0*max(.05,k),g0)
    if e>0:p=(e*1.7)%1;cv2.circle(tl,(int(X_),int(Y_)),int(74+34*p),(255,96,70),max(2,int(13*(1-p))),cv2.LINE_AA)
    if n>0:folha_(tl,PN,lerp(480,-560,o_*o_),lerp(-620,1010,n)+60*o_,.90,lerp(-14,-4,n)-26*o_)
    selo(tl,t,3,W(6)-.04,176,430,1.0);solta(tl,PAGA,t,E(6)+.04,540,1476,.96,-2,.6,4) if t>E(6)+.02 else None
@plano
def pedir(tl,t,q,u,i): # então eu vou só pedir.
    chao(tl,'mel',t,3-6*u,1.06,540,860);riscos(tl,t,(540,900),(540,720),76,.017,cor=(130,70,10),forca=.26);mo(tl,'animada',1.10+.05*u,(580,900),t,i,giro=1.3*math.sin(t*2.6))
def _falta(): # o "obrigado" que não veio: só o contorno tracejado
    w,h=780,210;im=Image.new('RGBA',(w*2,h*2),(0,0,0,0));d=ImageDraw.Draw(im);x0,y0,x1,y1=40,40,w*2-40,h*2-40;d.rectangle((x0,y0,x1,y1),fill=(10,34,70,120))
    for a in range(x0,x1,72):d.line((a,y0,min(a+42,x1),y0),fill=(255,250,240,255),width=12);d.line((a,y1,min(a+42,x1),y1),fill=(255,250,240,255),width=12)
    for a in range(y0,y1,72):d.line((x0,a,x0,min(a+42,y1)),fill=(255,250,240,255),width=12);d.line((x1,a,x1,min(a+42,y1)),fill=(255,250,240,255),width=12)
    d.text((w,h+6),'E O OBRIGADO?',font=FT('Bangers',214),fill=(255,250,240,225),anchor='mm');z=np.array(im.resize((w,h),Image.LANCZOS)).astype('float32');z[...,:3]*=z[...,3:]/255;return z
FALTA=_falta();PED_=((placa('SAÚDE',92,(255,252,244),(24,60,110)),196,800,-6),(placa('TRABALHO',80,(255,252,244),(24,60,110)),868,720,5),(placa('AMOR',96,(255,252,244),(24,60,110)),888,960,-4))
@plano
def agradecer(tl,t,q,u,i): # quatro: pedir sem agradecer.
    chao(tl,'azul',t,-3+5*u,1.06,540,900,(.84,.90,.98));riscos(tl,t,(540,960),(540,720),76,.017,cor=(16,60,110),forca=.30);ogo(tl,'terno',BO[i],1.16+.06*u,(575,450),(540,1010),t,i,0,3*math.sin(t*1.9));selo(tl,t,4,W(8)-.04,176,420,1.0)
    for k,(im,x,y,g) in enumerate(PED_):solta(tl,im,t,W(8,1)-.04+.17*k,x,y+5*math.sin(t*2+k),.86,g,.55,2) # pede, pede, pede…
    e=t-(W(8,3)-.06)
    if e>0:cola(tl,FALTA,668,430,(.90+.02*math.sin(t*5))*pula(e+.02,.16,.16),-2) # …e o obrigado ficou faltando
LUG=((312,560,-5),(768,850,4),(312,1140,-3))
@plano
def venceu(tl,t,q,u,i): # olha o que você já venceu: a casa, o trabalho, a família, uma luz de cada vez
    chao(tl,'ogac',t,-2+4*u,1.06,540,960,(.62,.54,.56));clareia(tl,540,960,820,(255,196,110),.16+.24*ss(.2,1.6,q));tl*=1-(1-VIN)*.5;poeira(tl,t,6,30,(40,260,1040,1700),(0,-70),(3,9),ORO,.9)
    for n,(x,y,g) in enumerate(LUG):
        a=C['venceu']+.10+.44*n;e=t-a
        if e<=0:continue
        k=pula(e,.18,.14);l=.30*math.exp(-max(0,e-.05)/.35)+.16;clareia(tl,x,y,420,(255,224,150),l);folha_(tl,FOT[n],x,y+8*math.sin(t*1.8+n),.78*max(.05,k)*(1+.02*u),g+1.2*math.sin(t*1.6+n*2));e<.6 and [estrela(tl,x+math.cos(w)*(250+150*e),y+math.sin(w)*(270+150*e),62*(1-e/.6),t*60+w*30) for w in(.5,2.2,3.7,5.3)]
@plano
def quinto(tl,t,q,u,i): # e o quinto?
    chao(tl,'roxo',t,5*t,1.08,540,820);riscos(tl,t,(560,900),(520,680),80,.018,cor=(40,14,80),forca=.34);mo(tl,'desconfiada',1.12+.05*u,(600,880),t,i,giro=-1+2*u);solta(tl,X['e5'],t,C['quinto']+.06,196,560,1.0,-6+3*math.sin(t*4),.6);solta(tl,INT,t,W(9,2)-.04,352,500,.50,12+4*math.sin(t*5),.6)
@plano
def segue(tl,t,q,u,i): # segue o Meu Congá, que eu te conto.
    h=tranco(t,APERTA,8);chao(tl,'mel',t,5-9*u,1.06);riscos(tl,t,(540,1040),(520,680),80,.017,cor=(120,62,30),forca=.34);ogo(tl,'desafia',BO[i],1.10+.04*u,(585,520),(430+h[0],1260+h[1]),t,i,0,2*math.sin(t*3));cartao(tl,t,APERTA,k=pula(q+.05,.12,.14),h=h);dedo(tl,t,APERTA)
def altar(tl,t,luz,z,cx,cy,x=540,y=960,borra=0,v=1.): # o congá, do escuro ao aceso
    foto(tl,_AB if borra else _ALT_,z,cx,cy,x,y,tuple(lerp(a,b,luz) for a,b in zip((.16,.17,.30),(1.,.96,.92))));luz>.02 and velas(tl,t,z,cx,cy,x,y,VA_,150,.26*luz*v)
VIRA=[W(11,1)-.05+(W(11,6)-.10-W(11,1)+.05)*(k/11)**1.15 for k in range(12)] # quando cada mês cai: o último é dezembro, no "virada"
@plano
def lembrar(tl,t,q,u,i): # cinco: só lembrar do Orixá na virada: o ano passa no escuro, a vela só acende no dia 31
    n=max([k for k,a in enumerate(VIRA) if t>=a],default=0);e=t-VIRA[n];dz=ss(VIRA[11]+.02,VIRA[11]+.32,t);altar(tl,t,.05+.80*dz,1.10+.05*u,952,720,540,900,0);tl*=1-(1-VIN)*.45*(1-dz);x,y=540,1130;v=min(1,e/.13)
    if n>0 or t>=VIRA[0]-.3:
        k=pula(q-.02,.16,.16)
        if n>0 and v<1:folha_(tl,FOL_[n-1],x+260*v*v,y-900*v*v,.86,34*v)
        folha_(tl,FOL_[n],x,y,.86*max(.05,k)*(1+(.10*math.exp(-e/.10)*math.cos(e*24) if n==11 else .02*math.exp(-e/.06))),-2+(1.4 if n%2 else -1.0))
    selo(tl,t,5,W(11)-.04,176,430,1.0)
@plano
def eufaco(tl,t,q,u,i): # esse… eu faço. a luz baixa, ela põe a mão no peito
    altar(tl,t,.10,1.35+.05*u,952,1010,540,1176,1);clareia(tl,520,820,560,(255,206,150),.22);v=ss(W(12)-.2,W(12,1)+.2,t);mo(tl,'impressionada',1.22+.10*u,(540,890+18*v),t*.8,i,giro=-1.0*v,cab=-1-5*v+.8*math.sin(t*1.4),luz=(.94,.90,.92));poeira(tl,t,4,14,(60,300,1020,1500),(0,-40),(3,7),ORO,.6);tl*=1-(1-VIN)*.40
@plano
def comeca(tl,t,q,u,i): # então começa hoje: no "hoje", o congá acende
    v=ss(ACENDE,ACENDE+.38,t);altar(tl,t,.14+.80*v,1.32+.05*u,952,1010,540,1176,1,1+.8*math.exp(-max(0,t-ACENDE)/.2)*(t>ACENDE));ogo(tl,'terno',BO[i],1.20+.07*u,(575,450),(540,990),t,i,0,-2+5*u,luz=tuple(lerp(a,b,v) for a,b in zip((.80,.76,.80),(1.04,.98,.93))));poeira(tl,t,5,20,(60,300,1020,1500),(0,-60),(3,8),ORO,.5+.4*v)
L12='JFMAMJJASOND';_LM=[grito(c,100,(255,250,240),(120,60,20)).astype('float32') for c in L12]
@plano
def inteiro(tl,t,q,u,i): # ele te escuta o ano inteiro: doze luzes, uma para cada mês
    z=1.10+.05*u;altar(tl,t,1.,z,952,700,540,820);clareia(tl,540,600,520,(255,244,220),.20+.04*math.sin(t*3));feixes(tl,t*.6,540,520,14,.26,(88,80,62),seed=.3);a=W(13,3)-.05;p=(W(13,8)-a)/12;B=np.clip((yy-1090)/170,0,1)*np.clip((1500-yy)/60,0,1);tl*=1-.66*B[...,None]
    for k in range(12):
        x,y=92+81.5*k,1330-46*math.sin(math.pi*k/11);e=t-(a+p*k);on=ss(-.02,.10,e);cola(tl,_LM[k]*np.array((lerp(.5,1,on),)*3+(1,),'float32'),x,y+70,.64,0,lerp(.55,1,on))
        if on>0:cola(tl,X[f'cha{(int(t*11)+k)%6}'],x,y+14,.80*on*(1+.35*math.exp(-max(0,e)/.10)),3*math.sin(t*6+k),1,ancora=(42,124));clareia(tl,x,y-26,92,(255,200,100),.34*on)
    poeira(tl,t,6,20,(40,260,1040,1200),(0,-60),(3,8),(255,250,230),.7)
@plano
def fim(tl,t,q,u,i): # os cinco na lista, para salvar, e a pergunta
    s=ss(D-.42,D-.08,t);chao(tl,'azul',t,2.4*t,1.06,540,860,(.92,.94,1.0));riscos(tl,t,(540,860),(560,780),66,.015,cor=(16,60,110),forca=.22);k=pula(q+.02,.18,.10);n=int(max(0,q-.45)/.50)%5;cola(tl,LISTA,540,900+700*(1-min(1,k)),1.0*(1+.004*math.sin(t*2.4)),-.8+.4*math.sin(t*1.3))
    if q>.45: # a luz passa pelos cinco números
        y=900-420+56+72+147*n;x=540-480+116;v=(max(0,q-.45)%.50)/.50;cv2.circle(tl,(int(x-3),int(y)),int(66+16*v),(255,190,40),max(2,int(12*(1-v))),cv2.LINE_AA)
    if s>0:S_=np.zeros_like(tl);cena0(S_,t-D,0,0,1 if t>D-.10 else 0);tl*=1-s;tl+=S_*s
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    if n=='abre':cola(tl,TIT,540,318-640*ss(b-.12,b-.01,t),1+.03*math.exp(-t/.09)*math.cos(t*30),-1.6)
    if n=='fim':
        q=t-a;s=ss(D-.40,D-.18,t);g=E(14)+.10-a;solta(tl,PERG,t,a+.14,540,338-800*s,.96*(1+.010*math.sin(t*6)),-1.6,.5,5);h=q-g-1.55
        if q>g:e=q-g;w=ss(-.16,0,h);cola(tl,NUMC,540-1300*w if h<0 else 540+1200*(1-sai(h/.18)),1452+900*s,.94*pula(e+.02,.16,.2)*(1+.010*math.sin(t*7)),1.2) if h<0 else cola(tl,MND,540+1200*(1-sai(h/.18)),1452+900*s,.98,1.2)
        if t>D-.20:cola(tl,TIT,540,318-640*(1-ss(D-.20,D-.03,t)),1,-1.6)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z and n!='fim' and not(n=='antiga' and t>E(6)+.04):carimba(tl,im,t,x,540,y,0,.14 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR_[1]+AR_[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL])
