# ---------- as 22 cenas das cores, versão séria ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
def halo_(tl,im,x,y,s,giro,cor=(255,214,110),f=.9,r=26): # peça com luz em volta
    h,w=im.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),-giro,s);M[0,2]+=x-w/2;M[1,2]+=y-h/2;q=cv2.warpAffine(im,M,(LARG,ALT),flags=cv2.INTER_LINEAR);halo(tl,q,cor,f,r);poe(tl,np.clip(q,0,255))
SEQ=('ouro','azul','vermelho','verde','marrom','branco');PASSO=.30
def branca(tl,q,z,pos,t,i,a,**k): # clarão só no vestido, na hora em que ele muda de cor
    if a>.01:m=rv(tl,q,'mask',z,pos,t,i,0,so=True,**k);tl*=1-m[...,3:]/255*a;tl+=m[...,:3]*a
def cena0(tl,t,i,u=0,b=None): # ela segura o vestido, que vai trocando de cor
    chao(tl,'creme',t,3*t,1.06,540,900);clareia(tl,540,860,720,(255,232,170),.30);z=1.12+.05*u;n=int((t+1e-6)/PASSO);e=t-n*PASSO;k=dict(sobe=.5+.4*math.sin(t*2.6),giro=1.0*math.sin(t*2.0));rv(tl,'animada',SEQ[n%len(SEQ)],z,(640,890),t,i,b,**k);n>0 and branca(tl,'animada',z,(640,890),t,i,.85*(1-e/.12) if e<.12 else 0,**k);poeira(tl,t,4,18,(40,360,1040,1500),(0,-70),(3,8),ORO,.8)
@plano
def abre(tl,t,q,u,i):cena0(tl,t,i,u)
_AB=cv2.GaussianBlur(_ALT_,(0,0),7)
def conga(tl,t,z,cx,cy,luz=1.,x=540,y=960):foto(tl,_AB,z,cx,cy,x,y,luz);velas(tl,t,z,cx,cy,x,y,VA_,150,.26) # o altar desfocado, atrás de alguém
@plano
def ano(tl,t,q,u,i): # do que o seu ano precisa? o Ogã, na luz das velas
    conga(tl,t,1.32+.05*u,952,1010,(.80,.74,.72),540,1176);ogo(tl,'terno',BO[i],1.14+.06*u,(585,440),(540,1010),t*.8,i,0,-2+4*u,luz=(1.02,.97,.92));poeira(tl,t,5,18,(60,300,1020,1500),(0,-60),(3,8),ORO,.8)
# ---------- o pedido (o vestido sem cor), a cor (o pano sobe) e o Orixá (o pano abre) ----------
LADO={2:(1,1.04,(690,930)),3:(-1,1.10,(390,900)),4:(1,1.0,(715,960)),5:(-1,1.14,(380,880)),6:(1,1.06,(700,930)),7:(-1,1.08,(385,905))}
COR_P={2:('branco','branco'),3:('ouro','ouro'),4:('azul','azulc'),5:('vermelho','vermelho'),6:('verde','verde'),7:('marrom','marrom')}
FUND={2:('creme',(.80,.80,.86)),3:('creme',(.86,.80,.78)),4:('creme',(.80,.80,.84)),5:('creme',(.86,.82,.76)),6:('creme',(.82,.82,.74)),7:('creme',(.84,.80,.80))}
def moca_(tl,f,t,i,u,cor,dx=0.,cl=0.): # a moça, do lado da vez, com o vestido na cor pedida
    s,z,p=LADO[f];z=z*(1+.035*u);k=dict(sobe=.5+.35*math.sin(t*2.6),giro=1.0*math.sin(t*2.0+f));x=p[0]+dx
    if s<0:x=LARG-x;k['esp']=True
    rv(tl,'animada',cor,z,(x,p[1]),t,i,0,**k);branca(tl,'animada',z,(x,p[1]),t,i,cl,**k)
def pedido(tl,f,t,q,u,i,k_,icone): # 1º o pedido, 2º a cor
    n,(d,p)=FUND[f],COR_P[f];a=W(f,k_)-.05;e=t-a;chao(tl,n[0],t,(2 if f%2 else -2)*t,1.06,540,900,n[1]);s=LADO[f][0];x0=250 if s>0 else 830;clareia(tl,x0,760,420,(255,236,190),.34)
    if e>0:sobe_pano(tl,tecido(p,t,f*.9,.30 if f%2 else -.30),e/.42,t)
    icone(tl,t,q,e,x0);moca_(tl,f,t,i,u,'cru' if e<.04 else d,0,.9*(1-(e-.04)/.16) if .04<=e<.20 else 0)
def revela(tl,f,t,q,u,i,cena,u0=1.,abre_=.46): # o pano abre no meio e mostra o Orixá
    v=max(0.,q)/abre_;cena(tl,t,q,u,i)
    if v<1:
        abre_pano(tl,tecido(COR_P[f][1],t,f*.9,.30 if f%2 else -.30),v,t);d=(1-(1-v)**2.2)*640;s=LADO[f][0]
        if d<620:moca_(tl,f,t,i,1,COR_P[f][0],s*d*1.95)
def pula_(q,a=.0,d=.30):e=q-a;return 0 if e<=0 else pula(e,.14,.22) if e<d+.4 else 1.
def pomba(tl,t,x,y,s,giro=0,vira=1):k=int(t*7)%2;halo_(tl,X[f'pomba{k}'] if vira>0 else X[f'pomba{k}'][:,::-1].copy(),x,y,s,giro,(255,250,226),1.0,34)
@plano
def paz(tl,t,q,u,i): # paz? branco.
    def ic(tl,t,q,e,x):k=sai(q/.55);pomba(tl,t,lerp(-260,x+10,k),lerp(980,700,k)+16*math.sin(t*3),.78,-6+4*math.sin(t*2.2))
    pedido(tl,2,t,q,u,i,1,ic)
def _oxala(tl,t,q,u,i): # Oxalá inteiro, no alto do congá
    z=1.12+.05*u;P=(z,952,700,540,880);foto(tl,_ALT_,*P);velas(tl,t,z,952,700,540,880,VA_,120,.15);clareia(tl,540,640,520,(255,244,220),.20+.04*math.sin(t*3));feixes(tl,t*.6,540,560,14,.30,(88,80,62),seed=.3)
    for j,(x0,y0,s,v) in enumerate(((130,700,.40,1),(950,820,.34,-1))):pomba(tl,t+j*.13,x0+v*70*q,y0-60*q+10*math.sin(t*3+j),s,-5*v,v)
    poeira(tl,t,6,22,(40,260,1040,1400),(0,-60),(3,8),(255,250,230),.8)
@plano
def oxala(tl,t,q,u,i):revela(tl,2,t,q,u,i,_oxala)
@plano
def amor(tl,t,q,u,i): # amor? dourado.
    def ic(tl,t,q,e,x):b=1+.06*math.sin(t*8);halo_(tl,X['coracao'],x,760+8*math.sin(t*2.4),1.42*max(.001,pula_(q+.02))*b,4*math.sin(t*2),(255,214,190),1.1,40)
    pedido(tl,3,t,q,u,i,1,ic)
def _oxum(tl,t,q,u,i): # Oxum: o abebé dourado na cachoeira
    k=sai((q+.12)/.50);cachoeira(tl,t);halo_(tl,X['abebe'],540,900+520*(1-k),1.02+.05*u,-5+3*math.sin(t*2.0),(255,240,170),1.3,44);[estrela(tl,x,y,64*math.sin(math.pi*((t*1.1+j*.31)%1)),t*30+j*25) for j,(x,y) in enumerate(((330,640),(760,560),(800,980),(300,1040)))]
@plano
def oxum(tl,t,q,u,i):revela(tl,3,t,q,u,i,_oxum)
@plano
def colo(tl,t,q,u,i): # colo de mãe? azul-claro.
    def ic(tl,t,q,e,x):halo_(tl,X['colo'],x+22,800+6*math.sin(t*2.0),.80*max(.001,pula_(q+.02)),2.2*math.sin(t*1.8),(255,232,196),1.0,36)
    pedido(tl,4,t,q,u,i,3,ic)
def _iemanja(tl,t,q,u,i): # Iemanjá abre os braços, com a lua atrás
    ceu_ie(tl,t,1120);feixes(tl,t,540,520,16,.58,(84,102,124),seed=.2);z=1.02+.06*u;x=ie(t,z,(562,343),(540,560),bracos=.75*ss(.05,.7,q));halo(tl,x,(206,230,255),.95,70);poe(tl,x);perolas(tl,t,z,(562,343),(540,560),6,.9);poeira(tl,t,7,20,(40,300,1040,1500),(0,-60),(3,8),PRATA,.8)
@plano
def iemanja(tl,t,q,u,i):revela(tl,4,t,q,u,i,_iemanja)
@plano
def coragem(tl,t,q,u,i): # coragem? vermelho.
    def ic(tl,t,q,e,x):halo_(tl,X['escudo'],x,760+6*math.sin(t*2.2),.80*max(.001,pula_(q+.02)),4*math.sin(t*2),(255,226,170),1.0,34)
    pedido(tl,5,t,q,u,i,1,ic)
def cenario(tl,k,z,cx=540,cy=960,x=540,y=960):tl[:]=cv2.warpAffine(CEN[k],np.float32([[z,0,x-z*cx],[0,z,y-z*cy]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
def sombra_(tl,x,y,w,h,f=.5):B=np.zeros((ALT//4,LARG//4),'uint8');cv2.ellipse(B,(int(x/4),int(y/4)),(int(w/4),int(h/4)),0,0,360,255,-1,cv2.LINE_AA);tl*=1-f*cv2.resize(cv2.GaussianBlur(B,(0,0),4),(LARG,ALT))[...,None].astype('float32')/255
def _ogum(tl,t,q,u,i): # Ogum: a espada cravada na estrada, com o sol nascendo atrás
    a=.10;k=ss(-.20,a,q);e=q-a;cenario(tl,'ogum',1.04+.05*u,540,1130,540,1130);clareia(tl,540,1080,520,(255,214,120),.34+.05*math.sin(t*4));s=.86;y1=1380;dx=7*math.exp(-max(0,e)/.10)*math.sin(e*70) if e>0 else 0;sombra_(tl,548,y1+4,150*k,26*k,.55);im=X['espada'][::-1] # ponta para baixo
    H,L_=im.shape[:2];M=np.float32([[s,0,540-s*L_/2],[0,s,y1-s*(H-26)+70-900*(1-k)]]);g=math.radians(dx*.25);w=cv2.warpAffine(im.copy(),M,(LARG,ALT),flags=cv2.INTER_LINEAR);R_=cv2.getRotationMatrix2D((540,y1),dx*.35,1);w=cv2.warpAffine(w,R_,(LARG,ALT));w[y1:]*=np.clip(1-(yy[y1:]-y1)/6,0,1)[...,None];w=np.clip(w,0,255);halo(tl,w,(255,226,150),1.15,44);poe(tl,w)
    if e>0:
        v=(e*.95)%1.25;b=np.clip(1-np.abs((yy-(560+900*v))+(xx-540)*.7)/46,0,1)*(w[...,3]/255);tl+=b[...,None]*np.array((255,250,220),'float32')*.75
        for j in range(16):r=np.random.default_rng(j);p,c,d=r.random(3);A=-math.pi/2+(p-.5)*2.5;v0=520+520*c;x,y=540+math.cos(A)*v0*e,y1+math.sin(A)*v0*e+900*e*e;e<.7 and y<y1+60 and estrela(tl,x,y,(44*d+22)*(1-e/.7),j*40)
        f=e/.35;f<1 and cv2.ellipse(tl,(540,y1+6),(int(60+330*f),int(10+52*f)),0,0,360,(255,226,150),max(2,int(12*(1-f))),cv2.LINE_AA)
    poeira(tl,t,8,22,(40,420,1040,1500),(30,-90),(3,8),(255,210,120),.9)
@plano
def ogum(tl,t,q,u,i):revela(tl,5,t,q,u,i,_ogum)
@plano
def fartura(tl,t,q,u,i): # fartura? verde.
    def ic(tl,t,q,e,x):halo_(tl,X['cesta'],x+20,820+6*math.sin(t*2.2),.80*max(.001,pula_(q+.02)),2.4*math.sin(t*2),(255,232,180),1.0,34)
    pedido(tl,6,t,q,u,i,1,ic)
def _oxossi(tl,t,q,u,i): # Oxóssi: o arco e a flecha no meio da mata
    cenario(tl,'oxossi',1.05+.05*u,540,900,540,900+6*math.sin(t));clareia(tl,560,720,560,(250,255,196),.30+.05*math.sin(t*3));k=sai((q+.10)/.46);halo_(tl,X['arco'],540,820+420*(1-k),(.86+.03*u)*(.8+.2*k),-34+3*math.sin(t*2.0)-20*(1-k),(236,255,190),1.2,44);r=np.random.default_rng(9)
    for j in range(11):a_,b_,c_,d_=r.random(4);v=(t*.24*(.7+.6*c_)+b_)%1;cola(tl,X[f'fol{j%4}'],1080*a_+90*math.sin(t*1.5+j),-90+1800*v,.42+.36*d_,40*math.sin(t*1.8+j)+j*50,.95)
    poeira(tl,t,9,26,(40,300,1040,1500),(0,-50),(3,8),(240,255,190),.9)
@plano
def oxossi(tl,t,q,u,i):revela(tl,6,t,q,u,i,_oxossi)
@plano
def justica(tl,t,q,u,i): # justiça? marrom.
    def ic(tl,t,q,e,x):halo_(tl,X['balanca'],x-10,770+6*math.sin(t*2.2),.74*max(.001,pula_(q+.02)),6*math.sin(t*2.6)*math.exp(-q/1.2),(255,232,180),1.0,34)
    pedido(tl,7,t,q,u,i,1,ic)
_rr=np.random.default_rng(23)
def _galho(x0,y0,x1,y1,n=9,s=46):P=np.stack([np.linspace(x0,x1,n),np.linspace(y0,y1,n)],1);P[1:-1,0]+=_rr.normal(size=n-2)*s;P[1:-1,1]+=_rr.normal(size=n-2)*s*.35;return P
RAIO=[_galho(790,-20,640,1010),_galho(250,-20,150,900,8,40),_galho(735,420,980,760,6,30)]
def relampago(tl,e,k,al=1.): # raio de Xangô
    if not 0<=e<.36:return
    f=al*(1 if int(e*30)%4!=2 else .35)*(1-e/.36)**.5;B=np.zeros((ALT//2,LARG//2),'uint8')
    for P in(RAIO[k],)+((RAIO[2],) if k==0 else ()):cv2.polylines(B,[np.round(P/2*16).astype('int32')],False,255,9 if P is RAIO[k] else 5,cv2.LINE_AA,4)
    g=cv2.resize(cv2.GaussianBlur(B,(0,0),14),(LARG,ALT)).astype('float32')[...,None]/255;m=cv2.resize(B,(LARG,ALT)).astype('float32')[...,None]/255;tl+=g*np.array((255,226,170),'float32')*2.4*f;tl*=1-m*f;tl+=m*f*np.array((255,252,238),'float32')
def _xango(tl,t,q,u,i): # Xangô: o machado de dois lados na pedreira, com o trovão
    a=.16;e=q-a;h=tranco(t,t-e,12) if e>0 else (0,0);k=ss(-.16,a,q);f=max(0,1-abs(e)/.30) if e>0 else 0;cenario(tl,'xango',1.05+.05*u,540,1200,540+h[0],1200+h[1]);tl*=1+.55*f;clareia(tl,540,820,560,(255,214,150),.26);relampago(tl,e,0,.8);relampago(tl,q-(E(7)+.06-C['xango']),1,1.);sombra_(tl,540,1470,230*k,34*k,.5);s=.86+.03*u;w=X['oxe'];H,L_=w.shape[:2];M=np.float32([[s,0,540-s*L_/2+h[0]],[0,s,1480-s*(H-30)-760*(1-k)+h[1]]]);w=np.clip(cv2.warpAffine(w,M,(LARG,ALT),flags=cv2.INTER_LINEAR),0,255);w[1446:]*=np.clip(1-(yy[1446:]-1446)/8,0,1)[...,None];halo(tl,w,(255,232,170),1.15+.5*f,44);poe(tl,w)
    if e>0:
        for j in range(12):r=np.random.default_rng(40+j);p,c,d=r.random(3);A=-math.pi/2+(p-.5)*2.7;v0=420+480*c;x,y=540+math.cos(A)*v0*e,1460+math.sin(A)*v0*e+900*e*e;e<.7 and y<1520 and cv2.circle(tl,(int(x),int(y)),int((7+9*d)*(1-e/.8)),(92,58,38),-1,cv2.LINE_AA)
    poeira(tl,t,10,18,(40,420,1040,1500),(40,-60),(3,8),(255,214,150),.8)
@plano
def xango(tl,t,q,u,i):revela(tl,7,t,q,u,i,_xango)
# ---------- e o preto? ----------
@plano
def preto(tl,t,q,u,i): # e preto, pode? o vestido fica preto e o pano sobe atrás dela
    a=W(8,1)-.06;e=t-a;chao(tl,'creme',t,2*t,1.06,540,900,(.80,.79,.84));clareia(tl,540,760,620,(255,236,200),.30);b=E(8)+.04;v=(t-b)/.40;v>0 and sobe_pano(tl,tecido('preto2',t,1.7,.30),v,t);z=1.22+.06*u;P=(640,905);k=dict(sobe=.5+.35*math.sin(t*2.6),giro=-1.4+1.6*u);rv(tl,'animada','cru' if e<.04 else 'preto',z,P,t,i,**k);.04<=e<.20 and branca(tl,'animada',z,P,t,i,.9*(1-(e-.04)/.16),**k);poeira(tl,t,11,14,(60,320,1020,1500),(0,-50),(3,7),ORO,.7)
@plano
def exu_(tl,t,q,u,i): # preto é de Exu: atrás do pano preto está Seu Tranca Rua
    a=.34;v=max(0,q-a)/.50;rua(tl,t,.16,1.5,560,900);tl*=np.array((.86,.90,1.16),'float32');clareia(tl,600,760,680,(255,206,120),.34);exu(tl,0,1.54+.06*u,(612,985),max(0,1-ss(.25,1.3,v)),1.6*math.sin(t*1.8),luz=(1.04,1.0,.98));poeira(tl,t,12,20,(40,260,1040,1500),(0,-60),(3,8),ORO,.9)
    if v<1:abre_pano(tl,tecido('preto2',t,1.7,.30),v,t);q<a and clareia(tl,540,900,560,(150,140,200),.20*math.sin(math.pi*min(1,q/a)))
def exupe(tl,t,x,y,z,beng=0,luz=(1.02,.98,.98),al=1.1): # Seu Tranca Rua de corpo inteiro, com luz em volta
    sombra_(tl,x,y+4,320*z,44*z,.5);q=np.clip(G.exu_pe(z,(x,y),t,g=1.2*math.sin(t*1.6),beng=beng),0,255);halo(tl,q,(255,196,110),al,40);poe(tl,G.tinge(q,luz))
@plano
def caminho(tl,t,q,u,i): # que abre caminho: a rua escura vai acendendo
    a=W(9,4)-.02;v=ss(0,.80,t-a);rua(tl,t,v,1.0+.05*u,560,1100);exupe(tl,t,318,1660,1.0+.03*u,10*math.exp(-max(0,t-a)/.3) if t>a else 0,(lerp(.62,1.05,v),lerp(.60,1.0,v),lerp(.76,.96,v)))
    for j in range(8):e=t-a-.08*j;0<e<.6 and estrela(tl,560+46*math.sin(j*2.1)+j*22,1700-84*j,62*math.sin(math.pi*e/.6),30*j+t*40)
    poeira(tl,t,13,22,(300,500,1040,1700),(0,-70),(3,8),ORO,.9*v)
# ---------- cada casa tem as suas cores ----------
VO_=((345,1300),(730,1010),(815,1060),(890,810),(1322,810),(1395,1060),(1440,1240),(1850,1300),(768,1240))
IM_=((650,1440),(940,1440),(1105,1130),(1270,1440),(1560,1440)) # Iemanjá, Oxum, Ogum, Xangô e Oxóssi, na mesa
@plano
def casas(tl,t,q,u,i): # o congá com as imagens: aqui Ogum está de azul e Xangô de vermelho
    z=.90+.05*u;P=(z,1100,1600,540,1420);foto(tl,_ORX,*P);velas(tl,t,*P,VO_,130,.24)
    for j,(x,y) in enumerate(IM_):e=q-.16-.24*j;f=math.sin(math.pi*min(1,max(0,e/.62)));f>.01 and clareia(tl,540+z*(x-1100),1420+z*(y-1600),190*z,(255,236,170),.30*f)
    poeira(tl,t,14,22,(40,260,1040,1500),(0,-60),(3,8),ORO,.8);tl*=VIN**.5
@plano
def fe(tl,t,q,u,i): # vai com fé.
    z=1.20+.06*u;conga(tl,t,z,952,780,(.90,.84,.80),540,760);ogo(tl,'terno',BO[i],1.34+.07*u,(585,440),(540,960),t*.8,i,0,-3+5*u,luz=(1.04,.98,.92));clareia(tl,540,560,520,(255,232,176),.10);poeira(tl,t,15,24,(60,300,1020,1500),(0,-70),(3,8),ORO,.9)
# ---------- e você? ----------
PEDS=(('pomba0',.52,220,350),('coracao',1.12,540,330),('colo',.50,860,350),('escudo',.50,210,690),('cesta',.52,540,680),('balanca',.50,870,690))
@plano
def sua(tl,t,q,u,i): # e você, do que precisa em 2027? os seis pedidos aparecem um a um
    fitas(tl,t*.8,.86);clareia(tl,540,900,620,(255,232,190),.16);ogo(tl,'terno',BO[i],1.06+.05*u,(585,440),(540,1130),t*.8,i,0,3*math.sin(t*1.6));a=W(11,2)-.10
    for j,(n,s,dx,dy) in enumerate(PEDS):k=pula_(t-a-.17*j);k>0 and halo_(tl,X[n],dx,dy+7*math.sin(t*2.4+j),s*k,3*math.sin(t*2+j),(255,244,214),1.0,24)
def digita(tl,q,y,k=1.,x0=140): # o campo de comentário com as cores sendo escritas
    v=max(0,q);n=int(v/.95)%len(PAL);p=PAL[n];m=int(min(len(p),max(0,(v%.95-.04)/.055)));TC=dict(azul=(32,110,190),verde=(24,130,66),dourado=(190,120,10))[p];cola(tl,CAMPO,540,y,.96*k,0);w=0
    if m:im=escrito(p[:m],100,TC);cola(tl,im,x0+im.shape[1]*.5,y+10,1.0);w=im.shape[1]-60
    q>0 and k>=.99 and (int(q*4)%2==0 or 0<m<len(p)) and cv2.line(tl,(int(x0+36+w),y-44),(int(x0+36+w),y+44),(206,46,42),9,cv2.LINE_AA)
@plano
def conto(tl,t,q,u,i): # comenta a sua cor.
    fitas(tl,t*.8,.86);clareia(tl,540,900,620,(255,232,190),.16);ogo(tl,'terno',BO[i],1.11+.05*u,(585,440),(540,1200),t*.8,i,0,3*math.sin(t*1.6));k=pula(q-.04,.16,.2);k>0 and digita(tl,q-.12,600,k)
FC=D-.50 # quando os panos se abrem e a moça volta
@plano
def fim(tl,t,q,u,i): # a tabela das cores, para guardar
    fitas(tl,t*.8,.42)
    for j in range(7):
        e=q-.05-.075*j;k=sai(e/.26)
        if k>0:cola(tl,TAB_[j],488-(1-k)*(1100 if j%2 else -1100)+3*math.sin(t*1.7+j),432+140*j,1.0,0)
    if t>FC:P=np.clip(tl,0,255).copy();cena0(tl,t-D,0,0,1 if t>D-.10 else 0);abre_pano(tl,P,(t-FC)/(D-FC-.02),t)
PLACA={k:placa(v,92,c,ti) for k,v,c,ti in(('oxala','BRANCO = PAZ',(246,246,250),(20,12,10)),('oxum','DOURADO = AMOR',(255,206,70),(20,12,10)),('iemanja','AZUL-CLARO = COLO DE MÃE',(172,220,248),(20,12,10)),('ogum','VERMELHO = CORAGEM',(214,36,42),(255,248,232)),('oxossi','VERDE = FARTURA',(40,146,78),(255,248,232)),('xango','MARROM = JUSTIÇA',(150,92,50),(255,248,232)),('caminho','PRETO = CAMINHO ABERTO',(40,36,46),(255,226,150)))}
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    if n in('abre','ano') and t<C['ano']+.14:v=ss(C['ano']-.02,C['ano']+.12,t);cola(tl,TIT,540,364,(.95+.05*math.exp(-t/.09)*math.cos(t*30)),-1.6,1-v)
    if n in PLACA:solta(tl,PLACA[n],t,a+(.40 if n!='caminho' else .16),540,272,1.0,-1.2,.6,0)
    if n=='fim':
        q=t-a;s=1-ss(FC-.16,FC+.02,t);z=ss(a+.9,a+1.2,t)*s
        if s>=1:solta(tl,TAB,t,a+.02,540,262,1.0*(1+.008*math.sin(t*5)),-1.0,.6,0);solta(tl,COM,t,a+.72,540,1452,.92*(1+.014*math.sin(t*6+1)),-1.4,.6,0)
        elif s>0:cola(tl,TAB,540,262,1.0,-1.0,s);cola(tl,COM,540,1452,.92,-1.4,s)
        z>0 and cola(tl,CASA,540,1582,1.0,0,z);v=ss(D-.18,D-.03,t);v>0 and cola(tl,TIT,540,364,1.0,-1.6,v)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z and n!='fim':carimba(tl,im,t,x,540,y,0,.14 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR_[1]+AR_[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL])
