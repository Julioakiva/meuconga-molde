# dança do Tranca Rua: passos, bengala no chão e giro (uma pose vira a outra em cima do tambor), cambono, charuto e bengala na mão
from pecas_tr import *
C_=lambda P:np.array([complex(*p) for p in P])
NOM=('copa','abaE','abaD','testa','queixo','gola','ombE','ombD','cotE','mao','begM','begP','cotD','peito','cinE','cinD','quad','joeE','joeD','torE','peE','torD','peD','capE','capE2','capD','capD2')
IX={n:i for i,n in enumerate(NOM)}
def _cx(arq,ci): # caixa de cada figura na folha de desenhos
    return {'exu-danca':[(14,430),(248,448),(504,432)],'exu-roda':[(20,55),(352,55),(674,56),(1010,55)],'cambono':[(130,70),(552,70),(960,82)],'exu-charuto':[(58,56)]}[arq][ci]
def _semcana(a,cabo,ponta,o,w=5.6): # apaga a bengala: em cada linha, junta o que está de um lado com o que está do outro
    x=a.copy();x[...,:3]*=x[...,3:]/255;(ax,ay),(bx,by)=[((p[0]-o[0])*4,(p[1]-o[1])*4) for p in(cabo,ponta)];W=w*4;by+=9*4
    for y in range(int(ay),min(int(by),x.shape[0])):
        c=ax+(bx-ax)*(y-ay)/(by-9*4-ay);g=W*(1.25 if y>by-20*4 else 1);l,r=int(c-g),int(c+g)
        if l<8 or r>x.shape[1]-9:l=max(l,8);r=min(r,x.shape[1]-9)
        A=x[y,l-7:l+1].mean(0);B=x[y,r:r+8].mean(0);u=np.linspace(0,1,r-l+1)[:,None];x[y,l:r+1]=A*(1-u)+B*u
    y0,y1=int(ay),min(int(by),x.shape[0]);al=x[...,3:];x[...,:3]=np.where(al>1,x[...,:3]*255/np.maximum(al,1),x[...,:3]);return x
def _cana(): # a bengala de lado, inteira e sem nada atrás
    a=le('exu-roda2');ox,oy=352,55;p=[((x-ox)*4,(y-oy)*4) for x,y in((376,421),(398,674))];L=int(math.hypot(p[1][0]-p[0][0],p[1][1]-p[0][1]));g=math.atan2(p[1][0]-p[0][0],p[1][1]-p[0][1]);c,n=math.cos(g),math.sin(g);x=a.copy();x[...,:3]*=x[...,3:]/255;M=np.float32([[c,n,p[0][0]-c*40-0*n],[-n,c,p[0][1]+n*40-0*c]]);return np.clip(cv2.warpAffine(x,M,(80,L+8),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP),0,255) # 4 pontos por ponto do desenho do giro
CANA=guarda('cana',_cana)
def poe_cana(x,p0,p1,z): # p0 = logo abaixo da mão, p1 = ponta no chão (na tela)
    d=p1-p0;L=abs(d);e=z/4;k=L/(CANA.shape[0]-8);g=d/L;M=np.float32([[-g.imag*-1*e,g.real*k,0],[-g.real*e,g.imag*k,0]]);M[0,2]=p0.real-M[0,0]*40;M[1,2]=p0.imag-M[1,0]*40;r=30;x0,y0=max(0,int(min(p0.real,p1.real))-r),max(0,int(min(p0.imag,p1.imag))-r);x1,y1=min(LARG,int(max(p0.real,p1.real))+r),min(ALT,int(max(p0.imag,p1.imag))+r)
    if x1<=x0 or y1<=y0:return x
    M[0,2]-=x0;M[1,2]-=y0;c=np.clip(cv2.warpAffine(CANA,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if e<.6 else cv2.INTER_LINEAR),0,255);q=x[y0:y1,x0:x1];q*=1-c[...,3:]/255;q+=c;return x
class Pose: # uma pose: desenho, juntas e altura; r = juntas contadas a partir do ponto de apoio no chão
    def __init__(s,arq,ci,H,anc,pts,nomes=NOM,esp=False,mae=None,cabo=None):
        s.im=mae.im if mae else guarda(f'{arq}{ci+1}'+('s' if cabo else ''),lambda:fecha(_semcana(le(f'{arq}{ci+1}'),cabo,pts[IX['begP']],_cx(arq,ci)) if cabo else le(f'{arq}{ci+1}')));s.o=_cx(arq,ci);s.H=H;s.anc=complex(*anc);s.n=list(nomes);P=C_(pts);s.ok=~np.isnan(P.real);s.p=P;s.esp=esp;s.r=P-s.anc
        if esp:s.r=-np.conj(s.r)
        s.cn=None
        if nomes is NOM and cabo:a,b=complex(*cabo),P[IX['begP']];s.cn=(a-s.anc,b-s.anc);s.ok[[IX['begM'],IX['begP']]]=False # a bengala é desenhada à parte, dura
    def desenha(s,r,z,pos,giro=0,alfa=1.7,q=12,cana=True): # r = onde cada junta vai parar (no tamanho do desenho, a partir do apoio)
        gy,gx=np.mgrid[0:ALT+q:q,0:LARG+q:q].astype('float64');V=((gx-pos[0])+1j*(gy-pos[1]))/z*np.exp(-1j*np.radians(giro));P=r
        if s.esp:V=-np.conj(V);P=-np.conj(P)
        S=s.p-s.anc;P=P[s.ok];S=S[s.ok];f=V.ravel();d=np.abs(P[None]-f[:,None])**2+1e-3;W=d**-alfa;Ws=W.sum(1);pc=(W@P)/Ws;qc=(W@S)/Ws;a=(W*np.conj(P[None]-pc[:,None])*(S[None]-qc[:,None])).sum(1);a/=np.abs(a)+1e-9;V=(a*(f-pc)+qc).reshape(V.shape)+s.anc
        M=lambda u:cv2.warpAffine(u.astype('float32'),np.float32([[q,0,0],[0,q,0]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        x=np.clip(cv2.remap(s.im,M((V.real-s.o[0])*KM),M((V.imag-s.o[1])*KM),cv2.INTER_LINEAR if z<=KM else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT).astype('float32'),0,255)
        if s.cn is not None and cana:a,b=(s.cn if not s.esp else tuple(-np.conj(c) for c in s.cn));m=IX['mao'];e=np.exp(1j*np.radians(giro))*z;c=complex(*pos);x=poe_cana(x,c+(a+r[m]-s.r[m])*e,c+r[IX['begP']]*e,z*s.H/638)
        return x
# ---------- as três poses do passo (E = pé esquerdo no ar, K = bengala no chão, D = pé direito no ar) ----------
DA={'E':Pose('exu-danca',0,468,(91,905),[(125,445),(96,483),(163,470),(130,492),(129,530),(134,548),(86,548),(200,540),(68,625),(38,687),(50,790),(58,892),(212,630),(134,590),(102,655),(186,655),(134,712),(85,765),(160,770),(108,838),(97,870),(152,865),(150,900),(22,805),(33,830),(245,815),(208,846)],cabo=(41,704)),
 'K':Pose('exu-danca',1,468,(376,905),[(370,462),(339,497),(410,490),(375,508),(377,548),(380,570),(318,565),(440,555),(312,645),(340,705),(362,815),(373,913),(452,640),(380,608),(342,668),(424,668),(381,728),(322,785),(440,785),(318,865),(303,893),(442,865),(450,891),(257,815),(280,852),(497,815),(472,848)],cabo=(352,728)),
 'D':Pose('exu-danca',2,468,(672,905),[(634,444),(594,472),(664,481),(627,492),(630,533),(629,553),(556,545),(678,545),(545,620),(553,690),(563,800),(571,903),(672,625),(630,595),(578,655),(660,655),(625,712),(607,770),(678,765),(613,865),(613,900),(653,838),(662,870),(512,815),(543,848),(737,803),(720,830)],cabo=(558,712))}
# ---------- o giro: de três quartos, de lado, três quartos de costas, de costas; e os mesmos virados para o outro lado ----------
_R=[((188,700),[(170,68),(130,122),(225,102),(178,135),(183,183),(186,212),(125,215),(270,200),(90,318),(52,400),(66,540),(80,680),(290,325),(185,265),(143,360),(255,360),(190,435),(110,515),(215,530),(150,600),(138,655),(207,660),(207,695),(28,560),(46,597),(337,560),(288,618)]),
 ((505,700),[(497,68),(440,118),(547,125),(470,140),(473,180),(492,212),(455,215),(575,205),(440,320),(380,390),(387,520),(398,668),(590,325),(495,265),(462,360),(555,360),(503,435),(450,520),(545,535),(475,640),(455,668),(545,665),(525,695),(430,560),(426,590),(665,560),(608,622)]),
 ((855,698),[(840,68),(777,108),(879,130),(800,140),(800,178),(845,180),(775,235),(905,205),(762,320),(702,395),(712,530),(724,685),(940,330),(850,260),(785,360),(950,380),(855,440),(815,560),(900,560),(820,665),(812,685),(915,650),(905,675),(764,585),(779,620),(993,560),(958,583)]),
 ((1160,698),[(1160,70),(1116,110),(1207,110),(1160,140),(1160,165),(1160,185),(1090,225),(1235,215),(1278,330),(1298,395),(1290,540),(1272,672),(1050,325),(1160,260),(1080,360),(1240,360),(1160,440),(1125,560),(1215,560),(1130,640),(1135,690),(1205,640),(1215,675),(1018,560),(1058,597),(1262,580),(1250,560)])]
_K=((55,428),(376,424),(701,428),(1294,424));GI={f'{k+1}':Pose('exu-roda',k,638,a,p,cabo=_K[k]) for k,(a,p) in enumerate(_R)};GI.update({f'{k}m':Pose('exu-roda',int(k)-1,638,*_R[int(k)-1],esp=True,mae=GI[k],cabo=_K[int(k)-1]) for k in('1','2','3')});GI['F']=DA['K'] # F = de frente
FAIXA=np.array([1,1,1,1,1,.95,.9,.9,.75,.7,.35,0,.7,.85,.72,.72,.6,.32,.32,.08,0,.08,0,.25,.2,.25,.2]) # quanto cada junta desce quando o corpo abaixa
TOPO=[IX[n] for n in('copa','abaE','abaD','testa','queixo')]
def _capa(r,t,f=1): # capa balançando
    s=lambda k,a:a*f*math.sin(t*3.0+k);r=r.copy();r[IX['capE']]+=complex(s(0,5),s(1,2));r[IX['capE2']]+=complex(s(.5,6),s(1.4,2));r[IX['capD']]+=complex(s(2,5),s(1.4,2));r[IX['capD2']]+=complex(s(2.5,6),s(.3,2));return r
def _cabeca(r,g=0,dx=0,dy=0):
    r=r.copy();c=r[IX['gola']];r[TOPO]=(r[TOPO]-c)*np.exp(1j*math.radians(g))+c+dx+1j*dy;return r
def _chave(t,seq):
    i=max([j for j,(a,_) in enumerate(seq) if a<=t+1e-6],default=0);return i,seq[i][1],max(0,t-seq[i][0])
def danca(t,seq,alt,pos,ant=.21,g=0): # seq = [(segundo, pose)]; devolve (figura, juntas, há quanto tempo a bengala bateu, tamanho)
    i,k,e=_chave(t,seq);A=DA[k];z=alt/A.H;r=A.r.copy();prox=seq[i+1] if i+1<len(seq) else (1e9,k);no_ar=lambda r,q:np.array([c+(-1j*(17+3*math.sin(t*6))*{'begP':1,'begM':.95,'mao':.8,'cotE':.4}.get(n,0)*q) for n,c in zip(NOM,r)])
    bt=lambda r,e:r+1j*FAIXA*9*math.exp(-e/.075)*math.cos(e*17) # o corpo assenta na batida
    respira=lambda r:r+1j*FAIXA*1.6*math.sin(t*5.2)
    base=lambda k_,r,e_:_cabeca(_capa(respira(bt(r,e_) if k_=='K' else no_ar(r,1)),t),g+(2.2*math.exp(-e_/.14) if k_=='K' else (-1.6 if k_=='E' else 1.6)))
    u=(t-(prox[0]-ant))/ant;hit=e if k=='K' else None
    if u<=0:return A.desenha(base(k,r,e),z,pos),base(k,r,e),hit,z
    B=DA[prox[1]];w=u**1.9 if prox[1]=='K' else ss(0,1,u)**.9;ra,rb=base(k,A.r.copy(),e),base(prox[1],B.r.copy(),9);P=ra*(1-w)+rb*w;sob=math.sin(math.pi*min(1,u**.8))*(16 if prox[1]=='K' else 9)
    for n,f in(('begP',1),('begM',.9),('mao',.75),('cotE',.35)):P[IX[n]]-=1j*sob*f
    P=P-1j*FAIXA*5*math.sin(math.pi*u);m=float(w>.5) # no meio do caminho um desenho vira o outro
    x=(1-m)*A.desenha(P,z,pos)+m*B.desenha(P,z,pos) if 0<m<1 else (B if m>=1 else A).desenha(P,z,pos)
    return x,P,hit,z
def gira(t,seq,alt,pos,ant=.17,vira_=1): # giro devagar, um quarto de volta por batida
    i,k,e=_chave(t,seq);A=GI[k];z=alt/A.H;prox=seq[i+1] if i+1<len(seq) else (1e9,k);fim=prox[0]-t;d=e/max(.01,e+fim) if fim<9 else 0
    passo=lambda e_:-1j*FAIXA*7*math.sin(math.pi*min(1,e_/.30))*(e_<.30)
    cx=lambda r,k_,d_:_cabeca(_capa(r+passo(e),t,1.25),0,-vira_*5*(d_-.35)*(1 if k_ not in('4',) else .4),0)
    r=cx(A.r.copy(),k,d);r=(r.real*(1-.05*(d-.4)*vira_**2)+1j*r.imag);u=(t-(prox[0]-ant))/ant
    if u<=0:return A.desenha(r,z,pos),r,e,z
    B=GI[prox[1]];zb=alt/B.H;m=ss(.34,.66,u)
    if {k,prox[1]}<={'1','2','3'} or {k,prox[1]}<={'1m','2m','3m'}: # vistas vizinhas: as juntas caminham de uma para a outra
        w=ss(0,1,u);rb=cx(B.r.copy(),prox[1],0);P=r*(1-w)+rb*w;x=(1-m)*A.desenha(P,z,pos,cana=m<=.5)+m*B.desenha(P,zb,pos,cana=m>.5) if 0<m<1 else (B if m>=1 else A).desenha(P,z,pos)
    else:
        ap=1-.16*math.sin(math.pi*u);ra=r.real*ap+1j*r.imag;rb=cx(B.r.copy(),prox[1],0);rb=rb.real*ap+1j*rb.imag;x=(1-m)*A.desenha(ra,z,pos,cana=m<=.5)+m*B.desenha(rb,zb,pos,cana=m>.5) if 0<m<1 else (A.desenha(ra,z,pos) if m<=0 else B.desenha(rb,zb,pos))
    n=int(46*math.sin(math.pi*u)*alt/1060)|1;x=x if n<5 else .45*x+.55*cv2.blur(x,(n,1));return x,r,e,z
# ---------- cambono ----------
NCA=('topo','testa','queixo','nuca','gola','ombE','ombD','cot','maoA','maoP','peito','hemE','hemD','cint','joeE','joeD','torE','peE','torD','peD','toaE','toaD')
CAM={'A':Pose('cambono',0,609,(270,684),[(265,80),(305,115),(300,177),(235,140),(255,195),(215,220),(300,215),(260,325),(355,285),(410,258),(265,270),(205,400),(318,400),(262,400),(195,540),(320,540),(165,640),(185,675),(340,650),(400,645),(190,310),(325,350)],NCA),
 'B':Pose('cambono',1,609,(675,684),[(672,80),(708,115),(700,177),(640,140),(660,195),(620,220),(703,215),(665,325),(758,285),(812,258),(668,270),(610,400),(712,400),(668,400),(618,540),(705,540),(585,635),(620,665),(715,660),(765,675),(590,310),(725,350)],NCA),
 'C':Pose('cambono',2,609,(1060,684),[(1087,92),(1118,130),(1093,192),(1053,150),(1075,200),(1010,225),(1105,220),(1065,318),(1160,278),(1222,255),(1070,270),(990,398),(1092,398),(1040,400),(1015,540),(1075,540),(1020,655),(1055,675),(1070,640),(1100,650),(975,310),(1105,350)],NCA)}
IC={n:i for i,n in enumerate(NCA)};PALMA={'A':(388,250),'B':(790,250),'C':(1197,248)} # onde o presente descansa
for k in 'ABC':CAM[k+'m']=Pose('cambono','ABC'.index(k),609,(CAM[k].anc.real,CAM[k].anc.imag),[(c.real,c.imag) for c in CAM[k].p],NCA,True,CAM[k])
def cambono(t,k,alt,pos,braco=(0,0),cab=(0,0,0),muda=None,luz=(1.02,.95,.86)): # alt = altura dele na tela; braco = quanto as mãos avançam (para a frente dele, para baixo); muda = (outra pose, quanto já mudou); devolve (figura, ponto das palmas na tela, tamanho)
    def junta(k): # as juntas da pose, já com o balanço
        P=CAM[k];r=P.r.copy();s=-1 if P.esp else 1;b=1j*1.4*math.sin(t*5);r[[IC[n] for n in('peito','gola','ombE','ombD')]]+=b;pa=PALMA[k[0]];q=complex(*pa)-P.anc;q=-np.conj(q) if P.esp else q
        for n,f in(('maoP',1),('maoA',.9),('cot',.35)):r[IC[n]]+=complex(s*braco[0]*f,braco[1]*f+1.2*math.sin(t*5+.6))
        for n in('toaE','toaD'):r[IC[n]]+=complex(3*math.sin(t*4.4+(n=='toaD')),1.5*math.sin(t*3.7))
        c=r[IC['gola']];T=[IC[n] for n in('topo','testa','queixo','nuca')];r[T]=(r[T]-c)*np.exp(1j*math.radians(s*cab[0]))+c+complex(s*cab[1],cab[2]);return r,q+complex(s*braco[0],braco[1]+1.2*math.sin(t*5+.6))
    r,q=junta(k);z=alt/CAM[k].H
    if muda:r2,q2=junta(muda[0]);r=r*(1-muda[1])+r2*muda[1];q=q*(1-muda[1])+q2*muda[1];k=muda[0] if muda[1]>.5 else k
    x=CAM[k].desenha(r,z,pos,q=10);x[...,:3]*=np.array(luz,'float32');return x,(pos[0]+q.real*z,pos[1]+q.imag*z),z
# ---------- presentes ----------
def _charuto(): # charuto apagado, com anel dourado
    f=Folha(760,150,17,2);P=curva([(40,75),(48,48),(74,36),(200,30),(420,28),(640,32),(712,40),(722,75),(712,110),(640,118),(420,122),(200,120),(74,114),(48,102)],True);yy_,xx_=np.mgrid[0:300,0:1520].astype('float32')/2;luz=1.20-.62*np.clip((yy_-34)/84,0,1)**1.15;m=f.forma(P,(156,96,48),8,mancha=.10,luz=luz)
    for x in(150,262,372,486):f.pena(curva([(x,33),(x+34,60),(x+22,92),(x+52,118)]),2.8,cor=(92,52,24))
    for y,a,b in((50,90,300),(64,320,470),(92,120,380),(104,400,520),(82,60,170)):f.pena([(a,y),(b,y+3)],2.0,cor=(110,64,30))
    f.pena([(84,44),(230,38),(420,36)],5,cor=(214,154,92));A=reta([(556,29),(628,31),(628,119),(556,121)]);f.forma(A,(214,166,70),6,mancha=.06,luz=1.25-.60*np.clip((yy_-34)/84,0,1));f.pena([(574,32),(574,118)],3,cor=(120,30,24));f.pena([(610,32),(610,118)],3,cor=(120,30,24));f.forma(bola(592,75,11,17),(150,28,26),3,mancha=.03)
    q=f._m(bola(712,75,13,35));f._poe((196,176,142),q*.92);f.pena(bola(712,75,13,35),5,True);[f.pena(bola(712,75,r,r*2.7),2,True,cor=(110,78,48)) for r in(4,8)];return f.pronta()
CHAR=guarda('charuto',_charuto)
def _bengala(): # a bengala inteira, recortada do desenho dele de pé
    f=Folha(1120,190,23,2);yy_,xx_=np.mgrid[0:380,0:2240].astype('float32')/2;f.forma(reta([(150,70),(1062,82),(1062,104),(150,104)]),(54,48,52),7,mancha=.06,luz=1.5-.95*np.clip((yy_-70)/34,0,1));f.pena([(170,77),(600,82),(1040,88)],3.4,cor=(170,164,168));f.forma(reta([(1056,76),(1094,77),(1096,109),(1056,110)]),(30,26,28),6,mancha=.03)
    f.forma(reta([(118,64),(168,65),(168,109),(118,110)]),(176,172,176),6,mancha=.05,luz=1.3-.6*np.clip((yy_-64)/46,0,1));f.forma(curva([(126,62),(124,100),(112,128),(84,150),(46,152),(26,130),(30,102),(52,96),(66,112),(84,108),(90,86),(88,62),(100,50)],True),(120,116,122),7,mancha=.05,luz=1.35-.7*np.clip((yy_-50)/100,0,1));f.pena(curva([(38,118),(50,136),(76,134),(98,112)]),3.6,cor=(232,228,230));return f.pronta()
BENG=guarda('bengala',_bengala)
def _vela_exu(): # vela preta e vermelha, em pé num pratinho
    f=Folha(200,330,73,2);yy_,xx_=np.mgrid[0:660,0:400].astype('float32')/2;lz=1.22-.62*np.clip((xx_-72)/56,0,1);f.forma(curva([(24,296),(60,284),(140,284),(176,296),(150,318),(50,318)],True),(188,120,74),7,mancha=.06);f.forma(reta([(72,166),(128,166),(129,294),(71,294)]),(48,42,46),7,mancha=.05,luz=lz);f.forma(reta([(72,44),(128,44),(128,168),(72,168)]),(196,34,34),7,mancha=.05,luz=lz)
    f.forma(bola(100,45,28,8),(224,70,58),5,mancha=.03);f.pena([(84,62),(84,150)],4.5,cor=(255,150,130));f.pena([(84,184),(84,270)],4,cor=(130,122,128));f.pena([(100,44),(100,24)],4);return f.pronta()
VEXU=guarda('velaexu',_vela_exu)
# ---------- Exu de pé com o charuto na mão ----------
_CIMA=[(458.6,431.6),(466,430.6),(472,429.6),(478,429),(484,429.8),(489.4,424),(495.6,415.6),(499.6,408.6),(500.2,404),(498.6,399.4),(495.2,396.6),(491,395.4),(487,396.1),(483.5,398.6),(478.4,405),(472.4,412.6),(466.4,420),(461,427)]
_BAIXO=[(445,451.9),(452,451.8),(458,450.3),(464,448.9),(469.5,449.2),(468,452),(462.3,460),(456.5,468),(451.5,475),(448.4,479.6),(446.9,483.8),(443.9,488.4),(439.4,494.9),(436,500.4),(432.4,504),(426.3,503.3),(421.4,500.2),(418.2,495.3),(417.2,490.3),(419.8,486),(423.4,481),(429.4,472.6),(436.4,463),(442.4,454.2)]
_PONTA=[(419.8,489.5),(422.5,487.3),(426,486.8),(430,488),(433,491.5),(434.4,496),(433.6,499.6),(431,501.2),(427,499.8),(423,496.4),(420.4,492.6)]
def _na_mao(vazia): # o desenho com o charuto (a ponta cortada fica marrom, para ninguém ler como cinza de aceso) ou com a mão vazia (o fundo vem do desenho dele de pé, que encaixa por cima)
    a=le('exu-charuto1');h,w=a.shape[:2];M=lambda P,d:_pl([((x-58)*4,(y-56)*4) for x,y in P],w,h,d)
    if vazia:b=le('exu-pe_0_0')[224:224+h,232:232+w];m=np.maximum(M(_CIMA,1.0),M(_BAIXO,1.0));a=a*(1-m)+b*m
    else:m=M(_PONTA,1.6);L=(a[...,:3]@np.array([.30,.59,.11],'float32'))[...,None]*np.array([1.0,.68,.40],'float32');a[...,:3]=a[...,:3]*(1-m)+np.clip(L,0,205)*m
    return fecha(a)
from comum import _pl
PTH=dict(PTE);PTH.update(maoC=(505,455),charA=(487,402),charB=(427,496),punho=(503,512),cotC=(585,545),cinE=(300,640),cinD=(462,640),bar=(432,585),peiD=(415,520));PTH.pop('costD');CH=Boneco([guarda('exucharuto2',lambda:_na_mao(0)),guarda('exumao',lambda:_na_mao(1))],(58,56),PTH)
def exu_charuto(z,pos,t,g=0,dy=0,braco=(0,0),foco=(378,1262),vento=1,vazia=0,gm=0): # braco = quanto a mão do charuto anda; gm = quanto ela gira
    s=lambda k,a=1:a*vento*math.sin(t*2.6+k);m=dict(barE=(7*s(0),2*s(1)),barE2=(9*s(.5),3*s(1)),barD=(7*s(2),2*s(1.4)),barD2=(9*s(2.4),3*s(.3)),peito=(0,-1.6*s(.8)));c=complex(*PTH['maoC']);e=np.exp(1j*math.radians(gm))
    for n in('maoC','charA','charB','punho'):p=complex(*PTH[n]);d=(p-c)*e+c-p;m[n]=(braco[0]+d.real,braco[1]+d.imag)
    m['cotC']=(braco[0]*.30,braco[1]*.30);return CH.desenha(vazia,z,foco,pos,m,cabeca=(g,0,dy),piv=(380,330),grupo=CABX)
