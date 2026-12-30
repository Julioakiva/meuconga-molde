# ---------- as 20 cenas das cores ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],(f.__name__,TN.NOMES[len(PL)]);PL.append((CORT[len(PL)],f));return f
def halo_(tl,im,x,y,s,giro,cor=(255,214,110),f=.9,r=26): # peça com luz em volta
    h,w=im.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),-giro,s);M[0,2]+=x-w/2;M[1,2]+=y-h/2;q=cv2.warpAffine(im,M,(LARG,ALT),flags=cv2.INTER_LINEAR);halo(tl,q,cor,f,r);poe(tl,np.clip(q,0,255))
SEQ=('ouro','azul','rosa','verde','onca','vermelho','lilas');PASSO=.257
def troca(tl,q,z,pos,t,i,t0=0.,b=None,**k): # o vestido muda de cor na mão dela
    n=int((t-t0+1e-6)/PASSO);e=(t-t0)-n*PASSO;rv(tl,q,SEQ[n%len(SEQ)],z,pos,t,i,b,**k)
    if e<.10 and n>0:m=rv(tl,q,'mask',z,pos,t,i,0,so=True,**k);a=.85*(1-e/.10);tl*=1-m[...,3:]/255*a;tl+=m[...,:3]*a
    return n,e
def cena0(tl,t,i,u=0,b=None): # ela segura o vestido, que não para de mudar de cor
    chao(tl,'creme',t,5*t,1.06,540,900);riscos(tl,t,(560,960),(540,700),84,.016,cor=(150,120,80),forca=.26);z=1.12+.05*u;n,e=troca(tl,'animada',z,(640,890),t,i,0,b,sobe=.5+.4*math.sin(t*3.4),giro=1.4*math.sin(t*2.6))
    for k,(x,y) in enumerate(((150,1130),(610,1215),(190,1440),(560,1500))):estrela(tl,x+20*math.sin(k+n),y+26*math.cos(n*2+k),70*math.sin(math.pi*min(1,e/.24)),t*2+k)
@plano
def abre(tl,t,q,u,i):cena0(tl,t,i,u)
@plano
def dono(tl,t,q,u,i): # cada cor tem dono: a arara de roupa, com uma etiqueta de "?" em cada vestido
    chao(tl,'vinho',t,-4*t,1.08,540,900,(1.05,.98,1.0));k=sai(q/.22);arara(tl,t,412-520*(1-k),.80,-60,236,0,6,5+16*math.exp(-q/.3));a=W(1,2)-.03;h=tranco(t,a,10);ogo(tl,'desafia',BO[i],1.04+.05*u,(585,440),(540+h[0],1150+h[1]),t,i,0,2.5*math.sin(t*4),jab=.8*ss(a,a+.09,t)*(1-ss(a+.35,a+.55,t)))
@plano
def dourado(tl,t,q,u,i): # dourado! quero dinheiro!
    chao(tl,'azul',t,4*t,1.08,540,900);riscos(tl,t,(560,900),(500,660),84,.018,cor=(8,50,70),forca=.36);k=sai(q/.12);a=W(2,1)-.05
    t>a and chuva(tl,t-a,(X['moeda'],),13,3,1500,.62,1.);rv(tl,'animada','ouro',(1.02+.06*u)*(.90+.10*k),(650,930),t,i,sobe=.6+.4*math.sin(t*5),giro=1.5*math.sin(t*4))
    if t>a:chuva(tl,t-a+.4,(X['moeda'],),6,8,1900,.98,1.)
@plano
def oxum(tl,t,q,u,i): # é de Oxum: o espelho dourado sobe na cachoeira
    k=sai(q/.34);cachoeira(tl,t);halo_(tl,X['abebe'],540,870+900*(1-k),1.02+.05*u,-6+3*math.sin(t*2.2),(255,240,170),1.2,40)
@plano
def ouro(tl,t,q,u,i): # a dona do ouro: as moedas voltam para o espelho
    r=np.random.default_rng(12);cachoeira(tl,t);b_=1+.03*math.sin(t*22);halo_(tl,X['abebe'],540,870,(1.07+.06*u)*b_,-6+3*math.sin(t*2.2),(255,240,170),1.4,40)
    for j in range(26):
        a_,b2,c_=r.random(3);e=(q-.02-1.0*b2*.9)/.42
        if 0<=e<1:w=6.28*a_+2.2*e;R_=lerp(980,20,e**1.5);cola(tl,X['moeda'],540+R_*math.cos(w),700+R_*math.sin(w)*1.1,lerp(.95,.22,e),720*e*(1 if j%2 else -1))
        if 1<=e<1.5:estrela(tl,540+70*math.cos(j),700+70*math.sin(j*2),80*(1.5-e)*2,j*30)
@plano
def rosa(tl,t,q,u,i): # rosa! quero um amor!
    chao(tl,'verde',t,-4*t,1.08,540,900);riscos(tl,t,(560,900),(500,660),84,.016,cor=(20,80,50),forca=.30);k=sai(q/.12);a=W(4,1)-.05;r=np.random.default_rng(5);rv(tl,'animada','rosa',(1.06+.06*u)*(.90+.10*k),(650,920),t,i,sobe=.6+.4*math.sin(t*4),giro=2.5*math.sin(t*3.4))
    for j in range(15):
        a_,b,c,d=r.random(4);v=(t-a)*.95-d*.55
        if 0<v<1:cola(tl,X['coracao'],60+980*a_+34*math.sin(t*4+j),1560-1250*v,(.46+.42*b)*pula(v,.12,.3),16*math.sin(t*3+j),min(1,v*8)*(1-ss(.80,1,v)))
def erez(tl,k,x,y,z,giro=0,f=1.05): # a criança de luz
    halo_(tl,X[k],x,y,z,giro,(255,240,180),f,30)
@plano
def eres(tl,t,q,u,i): # é dos Erês!
    k=sai(q/.26);chao(tl,'rosa',t,6*t,1.08,540,900);clareia(tl,540,900,700,(255,250,220),.35);chuva(tl,t,[X[f'bala{j}'] for j in range(5)],12,4,900,.62);y=950-90*abs(math.sin(min(1,q/.30)*math.pi*.5+max(0,q-.30)*7.5));erez(tl,'luz_pula',540,y+1100*(1-k),1.02+.05*u,5*math.sin(t*9))
@plano
def bagunca(tl,t,q,u,i): # vai ganhar é bagunça!
    chao(tl,'rosa',t,-5*t,1.08,540,900);riscos(tl,t,(620,860),(480,640),84,.018,cor=(190,40,110),forca=.34);a=W(5,5)-.05;h=tranco(t,a,16);rv(tl,'susto','rosa',1.0+.05*u,(690+h[0],900+h[1]),t,i,b=1 if t>a else 0,treme=2+9*math.exp(-max(0,t-a)/.25)*(t>a));B_=[X[f'bala{j}'] for j in range(5)]
    for j,(x,y,g) in enumerate(((610,560,-20),(760,520,24),(560,1080,30),(800,1190,-14),(690,1320,40),(880,1010,10))):solta(tl,B_[j%5],t,a+.03*j,x+h[0],y+h[1],.74,g,.7,8)
    erez(tl,'luz_ri',236,1220-34*abs(math.sin(t*9)),.94,-6+5*math.sin(t*9));t>a-.25 and chuva(tl,t-a+.3,B_,10,9,1700,.86)
@plano
def preto(tl,t,q,u,i): # preto não! dá azar!
    chao(tl,'fogo',t,4*t,1.08,540,900,(1.02,1.0,.96));riscos(tl,t,(560,880),(480,640),90,.02,cor=(120,40,8),forca=.44);a=W(6,2)-.05;h=tranco(t,a,18);k=sai(q/.10);rv(tl,'susto','preto',(1.20+.06*u)*(.92+.08*k),(566+h[0],870+h[1]),t,i,treme=3+8*math.exp(-max(0,t-a)/.25)*(t>a),giro=-1.5+2.5*u,dy=-16*math.exp(-q/.10))
    for j,(x,y) in enumerate(((120,560),(960,600),(110,1120),(980,1080))):t>a and gota(tl,x+20*math.sin(t*9+j),y+160*(t-a),1.5,(-20,20,-14,14)[j],1-ss(.35,.62,t-a))
@plano
def azar(tl,t,q,u,i): # azar? e um silêncio
    chao(tl,'roxo',t,2*t,1.10,540,860,(.94,.90,1.0));clareia(tl,540,820,520,(190,150,255),.12);ogo(tl,'desafia',BO[i],1.42+.16*u,(585,440),(540,900),t*.5,i,0,-3+5*ss(.1,.5,q));tl*=VIN**.6
def pano(tl,v,t): # o preto do vestido enche a tela e se abre no meio
    if v>=1:return
    d=int(sai(v)*600);w=int(16*math.sin(t*9))
    if d<=0:tl[:]=TEC_;return
    if d<540:tl[:,:540-d]=TEC_[:,d:540];tl[:,540+d:]=TEC_[:,540:1080-d]
    for x in(540-d,540+d):0<x<1080 and cv2.line(tl,(x,0),(x,ALT),(255,214,120),9,cv2.LINE_AA)
@plano
def exu_(tl,t,q,u,i): # é de Exu: atrás do pano preto está Seu Tranca Rua
    a=W(7,3)-.14;v=max(0,t-a)/.30;chao(tl,'fogo',t,3*t,1.10,600,820,(.74,.58,.62));clareia(tl,600,760,640,(255,196,96),.30);exu(tl,0,1.54+.06*u,(612,985),max(0,1-ss(.25,1.1,v)),2*math.sin(t*2.4),luz=(1.04,1.0,.98));pano(tl,v if t>=a else 0,t);t<a and clareia(tl,540,900,520,(150,130,200),.16*math.sin(math.pi*min(1,q/.4)));0<=t-a<.4 and flash(tl,t-a,.14,.45,(255,226,150))
def exupe(tl,t,x,y,z,beng=None,luz=(1.02,.98,.98),al=1.1): # Seu Tranca Rua de corpo inteiro, com luz em volta
    B=np.zeros((ALT//4,LARG//4),'uint8');cv2.ellipse(B,(int(x/4),int((y+4)/4)),(int(80*z),int(11*z)),0,0,360,255,-1,cv2.LINE_AA);tl*=1-.5*cv2.resize(cv2.GaussianBlur(B,(0,0),4),(LARG,ALT))[...,None].astype('float32')/255;q=np.clip(G.exu_pe(z,(x,y),t,g=1.6*math.sin(t*2),beng=10*max(0,math.sin(t*4)) if beng is None else beng),0,255);halo(tl,q,(255,196,110),al,40);poe(tl,G.tinge(q,luz))
@plano
def caminho(tl,t,q,u,i): # que abre caminho: a rua escura vai acendendo
    a=W(7,5)-.04;v=ss(0,.62,t-a);h=tranco(t,a,10);rua(tl,t,v,1.0+.05*u,560+h[0],1100+h[1]);exupe(tl,t,318+h[0],1660+h[1],1.0+.03*u,14*math.exp(-max(0,t-a)/.2) if t>a else 0,(lerp(.62,1.05,v),lerp(.60,1.0,v),lerp(.76,.96,v)));flash(tl,t-a,.16,.35,(255,224,150))
    for j in range(7):e=t-a-.05*j;0<e<.5 and estrela(tl,560+46*math.sin(j*2.1)+j*22,1700-92*j,62*math.sin(math.pi*e/.5),30*j+t*60)
@plano
def oncinha(tl,t,q,u,i): # e oncinha?!
    chao(tl,'rosa',t,5*t,1.08,540,900,(1.0,.90,.94));riscos(tl,t,(560,900),(500,660),84,.018,cor=(190,40,110),forca=.40);k=sai(q/.12);rv(tl,'animada','onca',(1.12+.06*u)*(.90+.10*k),(650,900),t,i,sobe=.7+.4*math.sin(t*6),giro=-1+2.5*u)
@plano
def tia(tl,t,q,u,i): # oncinha é da sua… tia!
    a=W(9,4)-.06;e=t-a;h=tranco(t,a,18);chao(tl,'azul' if e<0 else 'ouro',t,4*t,1.08,540,900);riscos(tl,t,(690 if e>0 else 540,860),(460,700),90,.02,cor=(8,50,70) if e<0 else (150,70,6),forca=.40)
    if e<0:ogo(tl,'desafia',BO[i],1.20+.06*u,(585,440),(540,1000),t,i,0,3*math.sin(t*5))
    else:
        k=sai(e/.20);m=int(e>.10 and (e*3.2)%1<.62);x=690+900*(1-k);z=.575*(1+.03*math.sin(t*9));im=X[f'tia{m}'];pes(tl,int(x),1716,300,44,.5);cola(tl,im,x+h[0],1720-14*abs(math.sin(t*8)),z,(1-k)*-16+3.4*math.sin(t*8),1,ancora=(452,2500))
        for j in range(7):w=.5+j*.83;v=(e*1.5+j*.31)%1;estrela(tl,690+(330+80*math.sin(j))*math.cos(w),760+460*math.sin(w),78*math.sin(math.pi*v),t*40+j*20)
        ogo(tl,'ri',1 if e<.30 or (e*4.6)%1<.6 else 0,.82,(585,440),(212,1210+10*math.sin(t*16)),t,i,2.2*math.sin(t*15),3*math.sin(t*15));flash(tl,e,.12,.55)
@plano
def passado(tl,t,q,u,i): # e a roupa do ano passado? remendo, etiqueta de 2026 e uma traça
    chao(tl,'azul',t,-4*t,1.08,540,900);riscos(tl,t,(560,880),(480,640),84,.018,cor=(8,50,70),forca=.34);k=sai(q/.12);rv(tl,'susto','velho',(1.14+.05*u)*(.93+.07*k),(520,860),t,i,treme=1,giro=-2+3*u);a=W(10,4)-.05;solta(tl,X['e2026'],t,a,806,1290,1.02,9+7*math.sin(t*5),.7,8)
    w=t*3.1;f=abs(math.sin(t*26));cola(tl,X['traca'],820+130*math.cos(w),590+90*math.sin(w*1.7),.72,16*math.sin(w),1,.45+.55*f,1)
@plano
def lava(tl,t,q,u,i): # lava e agradece: no varal, brilhando
    a=W(11,1)-.05;v=ss(a,a+.25,t);chao(tl,'ceu',t,2*t,1.10,540,700,(.50,.74,.96));cola(tl,X['sol'],880,470,.92*(1+.03*math.sin(t*6)),t*22);clareia(tl,880,470,420,(255,240,180),.16);g=lambda x:560+70*(1-((x-540)/620)**2);w=lambda k:5*math.sin(t*3.4+k)
    P=[(x,g(x)) for x in range(-40,1130,40)];cv2.polylines(tl,[np.round(np.array(P)*8).astype('int32')],False,TINTA,13,cv2.LINE_AA,3);cv2.polylines(tl,[np.round(np.array(P)*8).astype('int32')],False,(236,226,206),6,cv2.LINE_AA,3)
    cola(tl,X['camisa'],36,g(36)-10,.86,w(1),1,ancora=(210,20));cola(tl,X['calca'],1040,g(1040)-10,.86,w(2),1,ancora=(170,20));cola(tl,X['v_limpo' if v>.5 else 'v_velho'],540,g(540)-14,1.62+.05*u,w(0)*.8,1,ancora=(210,14))
    for x in(410,668):cola(tl,X['pregador'],x,g(x)-10,.86,3*math.sin(t*3+x))
    r=np.random.default_rng(3)
    for j in range(20):b_,c,d,e_=r.random(4);y=(1700-(t*300*(.6+c)+1900*d))%1900-60;cola(tl,X['bolha'],60+960*b_+30*math.sin(t*2+j),y,.5+1.1*e_,0,.92)
    t>a and [estrela(tl,x,y,96*math.sin(math.pi*min(1,max(0,(t-a-.05*j))/.42)),t*50) for j,(x,y) in enumerate(((330,930),(760,1010),(420,1290),(700,760)))];None
@plano
def etiqueta(tl,t,q,u,i): # Orixá não olha etiqueta: a de R$ 999 sai voando
    a=W(11,4)-.03;e=t-a;h=tranco(t,a,14);chao(tl,'creme',t,3*t,1.08,540,900);riscos(tl,t,(540,900),(520,680),84,.016,cor=(150,120,80),forca=.28);k=ss(a+.02,a+.30,t);ogo(tl,'terno' if e>.24 else 'desafia',BO[i],lerp(1.12,1.26,k)+.04*u,(580,440),(540+h[0],lerp(1120,960,k)+h[1]),t,i,0,3*math.sin(t*3),jab=1.0*ss(a-.07,a,t)*(1-ss(a+.12,a+.24,t)))
    if e<0:g=6*math.sin(t*4);cola(tl,X['preco'],540,500-700*(1-sai(q/.18)),1.16,g)
    elif e<.6:cola(tl,X['preco'],540+1500*e,500-900*e+1500*e*e,1.16+.5*e,900*e)
    0<=e<.35 and aneis(tl,e,600,600,(255,240,200),120,1200,.32)
def fila(tl,t,y=404,s=.80,vel=120,luz=None):arara(tl,t,y,s,0,236,vel,8,5)
@plano
def sua(tl,t,q,u,i): # e a sua cor, de quem é?
    a=W(12,2)-.05;chao(tl,'vinho',t,-4*t,1.08,540,900,(1.05,.98,1.0));fila(tl,t);ogo(tl,'desafia',BO[i],1.12+.07*u,(585,440),(530,1140),t,i,0,2.5*math.sin(t*4),jab=.9*ss(a,a+.09,t)*(1-ss(a+.35,a+.55,t)));b_=W(12,4)-.05;t>b_ and solta(tl,INT,t,b_,196,900,.84,-12+6*math.sin(t*6),.7)
def digita(tl,q,y,p0=0,k=1.,x0=140): # o campo de comentário com as cores sendo escritas
    v=max(0,q);n=int(v/.80)%len(PAL);p=PAL[n];m=int(min(len(p),max(0,(v%.80-.04)/.05)));TC=dict(azul=(32,110,190),verde=(24,130,66),vermelho=(200,30,40),branco=(90,86,96))[p];cola(tl,CAMPO,540,y,.96*k,0);w=0
    if m:im=escrito(p[:m],100,TC);cola(tl,im,x0+im.shape[1]*.5,y+10,1.0);w=im.shape[1]-60
    q>0 and k>=.99 and (int(q*4)%2==0 or 0<m<len(p)) and cv2.line(tl,(int(x0+36+w),y-44),(int(x0+36+w),y+44),(206,46,42),9,cv2.LINE_AA);return p,v%.80,m==len(p)
@plano
def conto(tl,t,q,u,i): # comenta, que eu te conto!
    chao(tl,'azul',t,-4*t,1.08,540,900);fila(tl,t);a=W(12,8)-.05;ogo(tl,'terno',BO[i],1.16+.05*u,(580,440),(540,1210),t,i,0,3*math.sin(t*3));k=pula(q-.04,.16,.2);k>0 and digita(tl,q-.24,742,0,k)
@plano
def fim(tl,t,q,u,i): # comenta a sua cor!
    s=ss(D-.42,D-.08,t);chao(tl,'azul',t,-4*t,1.08,540,900);fila(tl,t);ogo(tl,'terno',0,.90,(580,440),(540,1420),t,i,0,3*math.sin(t*2.2));p,e,ok=digita(tl,q+C['fim']-C['conto']-.24,742);g=dict(azul=0,verde=1,vermelho=2,branco=3)[p]
    if s>0:S_=np.zeros_like(tl);cena0(S_,t-D,0,0,1 if t>D-.10 else 0);tl*=1-s;tl+=S_*s
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    if n in('abre','dono') and t<C['dono']+.12:cola(tl,TIT,540,364-720*ss(C['dono']-.02,C['dono']+.10,t),(.95+.05*math.exp(-t/.09)*math.cos(t*30)),-1.6)
    if n=='fim':
        q=t-a;s=ss(D-.40,D-.18,t);solta(tl,PERG,t,a+.40,540,300-700*s,1.0*(1+.010*math.sin(t*7)),1.2,.6,8);solta(tl,COM,t,a+.04,540,1000+1300*s,1.0*(1+.014*math.sin(t*8+1)),-1.6,.6,8);z=ss(a+.9,a+1.2,t)*(1-s);z>0 and cola(tl,CASA,540,1150,1.0,0,z)
        if t>D-.20:cola(tl,TIT,540,364-720*(1-ss(D-.20,D-.03,t)),1.0,-1.6)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z and n!='fim':carimba(tl,im,t,x,540,y,0,.18 if x>.12 else 0)
    if arroba_:tl[:260]=tl[:260]*AR_[1]+AR_[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL])
