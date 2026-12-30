# "Fizeram macumba pra mim!": a moça procura quem fez; quem mais joga feitiço nela é ela mesma
import sys,json,math,os,wave,numpy as np,cv2
from PIL import Image,ImageDraw
o=sys.argv[1];sys.path.insert(0,o)
from comum import *
from comum import Meio,KM
from comum import chao as poca,raios as feixes
from nanquim import curva,reta,caixa,bola,cola,TINTA
import pecas_macumba as PP
import tempo_macumba as TN
from tempo_macumba import FALAS,QUEM,PED,T,au,W,E,N,D,CORT,C,GOLPES,BATE,RASP,DOTS,TR,CAI,BATEU,PUF,PLIC,VE,POPS,GRUDA,TOMBA,APERTA
import flow,moca_nova as MN,gente_m as G
PE={k[2:]:v for k,v in PP.PC.items() if k.startswith('f_')}
_wv=wave.open(TN.AUD+'conversa.wav');SR=_wv.getframerate();VOZ=np.frombuffer(_wv.readframes(_wv.getnframes()),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 else float(_rm[min(len(_rm)-1,int(a*100))])
fala_=lambda t:.1 if max(som(t-.01),som(t+.01))>.030 else 0
def _bocas(q):return boca([dict(w=p,s=T(a+1e-4),d=b-a) for f,F in enumerate(FALAS) if QUEM[f]==q for p,a,b in F],lambda t:fala_(t) if any(QUEM[f]==q and W(f,0)-.05<=t<=E(f)+.10 for f in range(len(FALAS))) else 0,N+2)
BM,BO,BE=_bocas('M'),_bocas('O'),_bocas('E');EN=np.convolve([min(1,som(i/FPS)/.22) for i in range(N+2)],np.hanning(9)/np.hanning(9).sum(),'same')
def _pega(L,n):
    j=next(j for j,l in enumerate(L) if l.startswith(f'def {n}('));k=j+1
    while k<len(L) and L[k].startswith(' '):k+=1
    return '\n'.join(L[j:k])
_f=open(o+'/dificil.py',encoding='utf8').read().split('\n');_src='\n'.join(_f);_col=open('/tmp/claude-0/s/549310663634/scratchpad/coluna/coluna.py',encoding='utf8').read().split('\n');_ere=open('/tmp/claude-0/s/549310663634/scratchpad/ere/ere.py',encoding='utf8').read().split('\n');_por=open('/tmp/claude-0/s/549310663634/scratchpad/porta/porta.py',encoding='utf8').read().split('\n')
_est=estrela;exec('\n'.join(l for l in _f if l.startswith(('amola=','pula=','yy8,'))))
for _n in('estrela','clareia','flash','bate_em','chao','quadrinho','solta','estoura','aneis'):exec(_pega(_f,_n))
exec(_src[_src.index('_c=dict(omE=(240,650)'):_src.index('# ---------- mãos no couro')])
OUROL=np.array([255,186,84],'float32')
for _n in('moca','pisca','sala','zoom','brilha','piso','huu','puf'):exec(_pega(_col,_n).replace('z+9)','z+min(9,.4*z))').replace('z>5 and','z>18 and'))
for _n in('papel','_caneta'):exec(_pega(_ere,_n).replace('int(38*s)','max(22,int(38*s))').replace('int(25*s)','max(13,int(25*s))'))
X={k:v.astype('float32') for k,v in PP.PC.items() if v.ndim==3 and v.shape[-1]==4 and k not in('pf','fora')};X['mao']=G.MAO;X['maoE']=G.MAO[:,::-1].copy()
PX0,PY0,PX1,PY1=190,300,890,1660;PO=dict(pf=PP.PC['pf'],pa=PP.PC['fora']);FOLHA=PO['pf'][PY0:PY1,PX0:PX1].astype('float32');FH,FW=FOLHA.shape[:2];exec(next(l for l in _por if l.startswith('def cam(')));exec(_pega(_por,'porta').replace('def porta(','def _porta('))
OURO=(255,211,77,255);BRANCO=(255,250,240,255);LARANJA=(255,190,110,255);COR=dict(M=BRANCO,O=LARANJA,E=OURO);PIN=[X[f'pingo{k}'] for k in range(3)]
def nuvem_c(tl,L,cor,clara=None): # bolas juntas viram uma nuvem de gibi
    clara=clara or tuple(min(255,int(c*1.22+14)) for c in cor)
    for f in(0,1,2):
        for x,y,z in L:
            if z>2:cv2.circle(tl,(int((x-(z*.10 if f==2 else 0))*8),int((y-(z*.13 if f==2 else 0))*8)),int((z+8 if f==0 else z if f==1 else z*.80)*8),TINTA if f==0 else cor if f==1 else clara,-1,cv2.LINE_AA,3)
def tufos(tl,q,P,n,seed,cor=(222,196,164),v=170,tam=(40,90),dur=.62): # poeira que sai da pancada
    if not 0<=q<dur:return
    r=np.random.default_rng(seed);u=sai(q/dur*1.4);L=[]
    for k in range(n):(x,y,dx,dy)=P[k%len(P)];a=r.normal()*.5;w=v*(.4+r.random());L.append((x+(r.random()-.5)*90+(dx*math.cos(a)-dy*math.sin(a))*w*u,y+(r.random()-.5)*90+(dy*math.cos(a)+dx*math.sin(a))*w*u-24*u,(tam[0]+(tam[1]-tam[0])*r.random())*ss(-.03,.05,q)*(1-ss(dur*.45,dur*.98,q))))
    nuvem_c(tl,L,cor)
def espirro(tl,cx,base,larg,alt,u,seed=3,cor=(74,166,214),clara=(150,214,240)): # coroa de água
    if u<=.03:return
    r=np.random.default_rng(seed);n=9;P=[];B=[]
    for k in range(n):
        x=(k/(n-1)-.5)*2;e=max(.20,1-abs(x)**2.2);h=alt*u*((.72+.28*r.random()) if k%2 else .50)*e;P.append((cx+x*larg*(.74+.26*u)+(14*r.normal() if k%2 else 0),base-h))
        if k%2:B.append((P[-1][0]+x*26,P[-1][1]-18-26*u,alt*.050*(.8+.5*r.random())*u))
    nuvem_c(tl,[(a_,b_,max(3,c_)) for a_,b_,c_ in B],cor,clara)
    Q=curva(P,n=9)
    for f,c in((0,TINTA),(1,cor),(2,clara)):
        R_=np.vstack([Q,[(cx+larg,base+60),(cx-larg,base+60)]])
        if f==2:R_=np.stack([cx+(R_[:,0]-cx)*.80,base+60+(R_[:,1]-base-60)*.70],1)
        I=[np.round(R_*16).astype('int32')];f==0 and cv2.polylines(tl,I,True,c,20,cv2.LINE_AA,4);cv2.fillPoly(tl,I,c,cv2.LINE_AA,4)
def exu_(tl,b,z,foco,pos,h=0,g=0,dy=0,giro=0,luz=None,halo=.0,cor=(255,176,84)):
    x=G.exu_perto(b,z,foco,pos,h,g,dy,giro)
    if halo>0:brilha(tl,G.brilho_volta(x,58)[...,None],halo,cor)
    poe(tl,G.tinge(x,luz))
def noite(tl,t,z,foco,pos,l=.60,tinta=(.96,.84,1.06)):sala(tl,t,z,foco,pos,l,tinta,False);tl*=VIN**.7 # o terreiro atrás do Exu, à luz de vela
def canto(tl,t,q,i,P=((-30,1118),(366,1090),(392,1640),(-30,1664)),b=None): # Seu Tranca Rua falando no quadrinho do canto
    d=-460*(1-sai(q/.13)) if q<.2 else 0;S_=np.zeros_like(tl);noite(S_,t,2.2,(300,640),(180,1300),.72);exu_(S_,BE[i] if b is None else b,.70,(430,640),(184+d,1452),0,2*math.sin(t*2)-2*EN[i],-6*EN[i],halo=.35);quadrinho(tl,S_,[(x+d,y) for x,y in P],.85)
# ---------- letreiros ----------
TIT=placa('FIZERAM MACUMBA\nPRA MIM!',124);PERG=placa('UMA QUALIDADE SUA,\nEM UMA PALAVRA',108,(206,46,42),(255,246,226));NUM=[placa(f'{n} ANOS' if n>1 else '1 ANO',150) for n in range(1,21)];ZERO=placa('MACUMBAS QUE GANHEI: 0',88,(206,46,42),(255,246,226));NOME_=placa('MACUMBA',112)
CX=[placa('O ÔNIBUS NÃO PAROU,',60),placa('O ARROZ QUEIMOU,',60),placa('O CELULAR CAIU NO VASO!',56)]
LE={(1,0,1):'Pra você?!*176',(2,0,0):'Sorte?!*190',(3,0,3):'Toco há*150|vinte anos*168',(3,4,7):'e nunca*150|ganhei uma!*156',(4,0,2):'Macumba é isto:*132',(4,3,4):'instrumento antigo.*112',(22,0,5):'Segue o Meu Congá*116|e aprende!*164',(5,0,1):'Não essa!*168',(5,2,4):'A da maldade!*138',(6,0,2):'Como você sabe?*122',(8,0,4):'Isso não é*146|macumba, moça.*126',(9,0,0):'Ufa!*196',(9,1,3):'Ninguém mandou*124|nada.*184',(10,0,0):'Mandaram,*168',(10,1,1):'sim.*204',(11,0,2):'Seu Tranca Rua!*128',(11,3,4):'Quem foi?!*170',(12,0,1):'Uma moça.*160',(12,2,2):'Trança,*180',(12,3,5):'brinco de argola,*120',(12,6,7):'blusa verde.*150',(13,0,2):'Cadê essa*146|invejosa?!*166',(14,0,2):'Olha na água.*140',(15,0,0):'Mas…*186',(15,1,2):'sou eu.*186',(16,0,2):'Quantas vezes*136|hoje*190',(16,3,7):'você disse*146|que não presta?*122',(17,0,0):'Hoje?*186',(17,1,2):'Umas doze.*158',(18,3,7):'E o que*156|mais pega*166',(18,8,15):'é o que a gente*122|joga na gente.*130',(19,0,2):'E como desfaz?*130',(20,0,5):'Fala uma*156|coisa boa*166|de você.*166',(21,0,0):'Próximo!*180'}
LEG=[]
for (f,a_,b_),tx in LE.items():
    i_=a_
    for c_ in tx.split('|'):
        c_,tam=c_.split('*');n_=len(c_.split());a=W(f,i_)-.03;i_+=n_;z=W(f,i_)-.03 if i_<=b_ else E(f,b_)+.24
        if i_<=b_ and z-E(f,i_-1)>.40:z=E(f,i_-1)+.26
        z=min([z]+[c for c in CORT if E(f,i_-1)-.06<=c<z]);LEG.append((a,z,c_,COR[QUEM[f]],int(tam),1530))
    assert i_==b_+1,(f,i_)
LEG=[(a,min(z,LEG[k+1][0]) if k+1<len(LEG) else z,*r) for k,(a,z,*r) in enumerate(LEG)];LI=[legenda(x[2],x[3],x[4]) for x in LEG]
from entrega import arroba
_ar=np.array(arroba(o)).astype('float32')[:260];AR=(_ar[...,:3]*_ar[...,3:]/255,1-_ar[...,3:]/255)
# ---------- cenas ----------
PL=[]
def plano(f):assert f.__name__==TN.NOMES[len(PL)],f.__name__;PL.append((CORT[len(PL)],f));return f
def entrada(tl,t,e,i,b): # a porta arrebenta e ela entra; e = segundos desde a pancada. O último quadro encosta no primeiro
    a=0 if e<0 else min(1,sai(e/.075))*(1+.05*math.exp(-e/.16)*math.cos(e*30));k=26*math.exp(-max(0,e)/.15) if e>=0 else 5;h=(k*math.sin(t*73),.8*k*math.sin(t*91+1));z=1.05+.045*min(1.8,max(0,e));M=cam(z,(540,960),(540+h[0],985+h[1]));_porta(tl,a,M)
    if e<0:g=ss(-.45,0,e);A_,B2=(M@np.array([192,304,1]))[:2],(M@np.array([888,1656,1]))[:2];cv2.rectangle(tl,(int(A_[0]),int(A_[1])),(int(B2[0]),int(B2[1])),(255,236,170),int(5+14*g),cv2.LINE_AA);clareia(tl,540,980,520,(255,220,140),.18+.35*g);tufos(tl,(e+.45)%.23,[(200,700,-1,0),(880,700,1,0)],6,5,v=60,tam=(10,26),dur=.23);return
    clareia(tl,540+h[0],760+h[1],700,(255,244,200),.10+.30*math.exp(-e/.2));u=min(1,max(0,e-.03)/1.7);riscos(tl,t,(540,1060),(440,660),92,.022,cor=(96,30,12),forca=.55*(1-ss(.9,1.7,e)))
    tufos(tl,e,[(210,520,-1,-.3),(870,520,1,-.3),(200,1000,-1,0),(880,1000,1,0),(230,1500,-1,.3),(860,1500,1,.3),(540,320,0,-1)],24,3);zm=.86+.34*sai(u);moca(tl,'aflita',b,zm,(560+h[0]*.4,1052+70*u+h[1]*.4),t,i,3*math.sin(t*9)*(1-u),dy=0)
    s=1+.5*math.exp(-e/.05);al=1-ss(.80,1.0,e);al>0 and cola(tl,X['blam'],262+h[0],780+h[1],.70*s,-13+3*math.sin(t*40)*math.exp(-e/.3),al)
@plano
def porta(tl,t,q,u,i):entrada(tl,t,t+.10,i,1 if t<.20 else BM[i])
@plano
def sorte(tl,t,q,u,i): # que sorte!
    a=W(1,2);k=ss(a-.06,a+.08,t);h=tranco(t,a,22);chao(tl,'ogab' if t<a-.03 else 'ouro',t,-5+9*u,1.06+.05*k);riscos(tl,t,(540,980),(480,660),88,.020,cor=(110,40,10),forca=.4);ogao(tl,'desafia' if t<a-.05 else 'grita',BO[i],1.36+.05*u+.10*k,(585,445) if t<a-.05 else (570,430),(520+h[0],880+h[1]),t,i,0,-3+6*k+2*math.sin(t*9)*k,jab=.9*pulso(t,W(1)-.02,W(1)+.10,a-.2,a-.05));papel(tl,t-a,540,820,110,8,1.5);solta(tl,X['sorte'],t,a-.02,540,1476+h[1],.84,-4,.5,8);flash(tl,t-a,.10,.5)
@plano
def que(tl,t,q,u,i): # sorte?!
    chao(tl,'azul',t,-6+14*u,1.06);riscos(tl,t,(540,960),(430,600),90,.020,cor=(6,50,80),forca=.42);moca(tl,'desconfiada',BM[i],1.34+.18*sai(u*1.6),(550,900),t,i,-4+7*math.sin(t*9));solta(tl,X['int2'],t,C['que']+.10,880,420,.62,12,.6,8)
@plano
def vinte(tl,t,q,u,i): # vinte anos de atabaque e nenhuma
    a,b=W(3,0),W(3,4);n=int(round(lerp(1,20,ss(a-.05,E(3,3)-.10,t))));v=t>b-.04;h=tranco(t,b,16);chao(tl,'oga',t,4-9*u,1.05);riscos(tl,t,(540,1080),(520,700),80,.018,cor=(90,34,8),forca=.35);ogao(tl,'desafia',BO[i],1.16+.05*u+.06*v,(585,520),(520+h[0],1010+h[1]),t,i,0,(-4 if v else 2)+2*math.sin(t*6),jab=.8*pulso(t,b-.05,b+.1,b+.5,b+.8),toca=False)
    if not v:cola(tl,NUM[n-1],540,372,1+.05*math.sin(t*46),-2+1.5*math.sin(t*31))
    else:solta(tl,ZERO,t,b-.04,540,372,1,-2,.6,8)
IC,IG,IE=(560,1150),-11,1.14 # centro, giro e tamanho do instrumento na raspada
def _no(lx,ly,C_=IC,g=IG,e=IE):a=math.radians(g);x,y=(lx-650)*e,(ly-180)*e;return C_[0]+x*math.cos(a)-y*math.sin(a),C_[1]+x*math.sin(a)+y*math.cos(a)
@plano
def raspa(tl,t,q,u,i): # rrréc! rrréc!
    (a,da),(b,db)=RASP;s=ss(a,a+da,t) if t<b else 1-ss(b,b+db,t);anda=(a<t<a+da) or (b<t<b+db);r=math.sin(s*23*2*math.pi)*(1 if anda else 0);h=(5*math.sin(t*97)*anda,5*r*anda);chao(tl,'mel',t,-7+12*u,1.08);x,y=_no(300+735*s,176);x+=h[0];y+=h[1]-6*abs(r)
    for k,t0 in enumerate([a+.09*j for j in range(5)]+[b+.09*j for j in range(6)]):aneis(tl,t-t0,x,y,(255,250,236),70,1700,.34)
    riscos(tl,t,(540,1060),(520,620),84,.018,cor=(120,62,30),forca=.45);cola(tl,X['instr'],IC[0]+h[0],IC[1]+h[1],IE,IG);p=_no(168,196);cola(tl,X['maoE'],p[0]+h[0],p[1]+h[1]+30,1.95,16,ancora=(G.MAO.shape[1]-G.MAOC[0],G.MAOC[1]));vg=58+8*s;cola(tl,X['vareta'],x,y,1.22,vg,ancora=(28,45));w=math.radians(vg);cola(tl,X['mao'],x+590*math.cos(w),y+590*math.sin(w),1.95,-8,ancora=G.MAOC)
    for j,(t0,d) in enumerate(RASP):e=t-t0;solta(tl,X[f'rrec{j}'],t,t0+.02,(420,650)[j]+6*math.sin(t*83)*anda,(610,430)[j],(.90,1.04)[j],(-10,7)[j],.5,12,1-ss(d+.10,d+.26,e) if j==0 else 1)
def segura(tl,b,z,foco,pos,t,i,esc,giro,cab=0,desl=(0,0),**k): # o Ogã com o instrumento na mão
    ogao(tl,'grita',b,z,foco,pos,t,i,0,cab,**k);x=pos[0]+(822+2*math.sin(t*5.1)-foco[0])*z;y=pos[1]+(790+3*math.sin(t*6.3)-foco[1])*z;cola(tl,X['instr'],x+desl[0],y+desl[1],esc,giro);cola(tl,X['mao'],x,y,z/1.7,0,ancora=G.MAOC);return x,y
def seta(tl,A,B_,v,cor=(206,40,42),esp=20): # seta riscada à mão
    if v<=0:return
    P=curva([A,((A[0]+B_[0])/2+46,(A[1]+B_[1])/2-10),B_]);n=max(2,int(len(P)*min(1,v)));I=[np.round(P[:n]*16).astype('int32')];L=[I]
    if v>=1:d=P[-1]-P[-5];g=math.atan2(d[1],d[0]);L.append([np.round(np.array([P[-1]+58*np.array([math.cos(g+s*2.55),math.sin(g+s*2.55)]) if s else P[-1] for s in(-1,0,1)])*16).astype('int32')])
    for c,w in((TINTA,esp+14),(cor,esp)):
        for J in L:cv2.polylines(tl,J,False,c,w,cv2.LINE_AA,4)
@plano
def isto(tl,t,q,u,i): # macumba é isto
    a=W(4,0);h=tranco(t,C['isto'],14);chao(tl,'ogab',t,-3+8*u,1.05);riscos(tl,t,(430,1000),(560,700),80,.018,cor=(90,34,8),forca=.35);z=1.20+.05*u;x,y=segura(tl,BO[i],z,(570,560),(385+h[0],930+h[1]),t,i,.60,-68,2*math.sin(t*5),(26,-66));clareia(tl,x+20,y-60,330,(255,220,140),.30);solta(tl,NOME_,t,a+.02,770,455,1,3,.5,8);seta(tl,(840,545),(x+86,y-330),(t-a-.12)/.16)
@plano
def antigo(tl,t,q,u,i): # retrato velho do instrumento
    chao(tl,'ogac',t,3*u,1.06,luz=.80);S_=np.zeros_like(tl);chao(S_,'mel',0,0,1.0,540,900);clareia(S_,540,900,420,(255,250,230),.25);cola(S_,X['vareta'],600,1080,.92,-24);cola(S_,X['instr'],540,850,.62,-14);L=S_@np.array([.30,.59,.11],'float32');L=np.clip((L-110)*1.10+118,0,255);S_=L[...,None]*np.array([1.04,.89,.66],'float32')+6;r=np.random.default_rng(int(t*9));[cv2.line(S_,(int(x),300),(int(x+r.normal()*9),1500),(236,214,170),2,cv2.LINE_AA) for x in r.random(3)*1080];[cv2.circle(S_,(int(r.random()*1080),int(300+r.random()*1200)),int(2+4*r.random()),(80,60,40),-1,cv2.LINE_AA) for _ in range(9)]
    z=1+.04*u;g=math.radians(-3.5+7*math.exp(-q/.10)*math.cos(q*24));R_=np.array([[math.cos(g),-math.sin(g)],[math.sin(g),math.cos(g)]]);Q=lambda w,hh,dx=0,dy=0:[tuple(np.array([540,900])+R_@(np.array([sx*w+dx,sy*hh+dy])*z)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))];F=lambda P,c:cv2.fillPoly(tl,[np.round(np.array(P)*16).astype('int32')],c,cv2.LINE_AA,4)
    F(Q(446,476,16,20),(30,16,10));F(Q(446,476),TINTA);F(Q(434,464),(244,230,200));m=np.zeros((ALT,LARG),'uint8');cv2.fillPoly(m,[np.round(np.array(Q(386,376,0,-44))*16).astype('int32')],255,cv2.LINE_AA,4);m=(m/255.).astype('float32')[...,None];M=np.float32([[z*R_[0,0],z*R_[0,1],540-z*(R_[0,0]*540+R_[0,1]*900)],[z*R_[1,0],z*R_[1,1],900-44-z*(R_[1,0]*540+R_[1,1]*900)]]);tl[:]=tl*(1-m)+cv2.warpAffine(S_,M,(LARG,ALT))*m;cola(tl,ROTULO,*(np.array([540,900])+R_@np.array([0,396*z])),z,math.degrees(g));flash(tl,q,.16,.95)
def _rot(txt,tam,cor=(60,34,20,255)):
    f=FT('Kalam-Bold',tam);w=int(f.getlength(txt))+30;im=Image.new('RGBA',(w,int(tam*1.7)),(0,0,0,0));ImageDraw.Draw(im).text((w/2,tam*.85),txt,font=f,fill=cor,anchor='mm');z=np.array(im).astype('float32');z[...,:3]*=z[...,3:]/255;return z
ROTULO=_rot('macumba',118)
def _cartao(foi): # cartão do canal: foto, nome e o botão
    z=2;w,h=880,452;im=Image.new('RGBA',((w+60)*z,(h+60)*z),(0,0,0,0));d=ImageDraw.Draw(im);R=lambda x0,y0,x1,y1,r,c:d.rounded_rectangle([x0*z,y0*z,x1*z,y1*z],r*z,fill=c)
    R(32,38,w+40,h+46,58,(24,14,10,120));R(18,18,w+22,h+22,58,(24,14,10,255));R(30,30,w+10,h+10,47,(255,250,238,255))
    ic=Image.open('/home/user/meuconga/www/icone_192.png').convert('RGB').crop((8,8,184,184)).resize((216*z,216*z),Image.LANCZOS);m=Image.new('L',(216*z*2,)*2,0);ImageDraw.Draw(m).ellipse([0,0,216*z*2-1,216*z*2-1],fill=255);m=m.resize(ic.size,Image.LANCZOS)
    d.ellipse([46*z,46*z,282*z,282*z],fill=(24,14,10,255));d.ellipse([51*z,51*z,277*z,277*z],fill=(255,203,74,255));im.paste(ic,(56*z,56*z),m)
    d.text((312*z,132*z),'Meu Congá',font=FT('Bangers',126*z),fill=(24,14,10,255),anchor='lm');d.text((314*z,222*z),'Umbanda todo dia',font=FT('Kalam-Bold',58*z),fill=(96,62,40,255),anchor='lm')
    c=(34,140,84,255) if foi else (214,40,46,255);R(54,302,w-14,h-8,38,(24,14,10,255));R(63,311,w-23,h-17,30,c);x0=(54+w-14)/2*z;f=FT('Bangers',104*z);t='SEGUINDO' if foi else 'SEGUIR';L=f.getlength(t);y=(302+h-8)/2*z+3*z
    if foi:x=x0-L/2-46*z;d.text((x,y),t,font=f,fill=(255,250,238,255),anchor='lm');v=x+L+34*z;d.line([(v,y-2*z),(v+22*z,y+24*z),(v+66*z,y-34*z)],fill=(255,250,238,255),width=17*z,joint='curve');[d.ellipse([a-8*z,b-8*z,a+8*z,b+8*z],fill=(255,250,238,255)) for a,b in((v,y-2*z),(v+66*z,y-34*z))]
    else:x=x0-L/2+38*z;d.text((x,y),t,font=f,fill=(255,250,238,255),anchor='lm');v=x-64*z;d.rounded_rectangle([v-32*z,y-10*z,v+32*z,y+8*z],7*z,fill=(255,250,238,255));d.rounded_rectangle([v-9*z,y-33*z,v+9*z,y+31*z],7*z,fill=(255,250,238,255))
    im=im.resize((w+60,h+60),Image.LANCZOS);a=np.array(im).astype('float32');a[...,:3]*=a[...,3:]/255;return a
CART=[_cartao(k) for k in(0,1)]
@plano
def segue(tl,t,q,u,i): # segue o Meu Congá e aprende!
    a=APERTA;e=t-a;h=tranco(t,a,12);chao(tl,'mel',t,5-9*u,1.06);riscos(tl,t,(540,1040),(500,660),84,.018,cor=(120,62,30),forca=.42);ogao(tl,'desafia',BO[i],1.12+.04*u,(585,520),(430+h[0],1250+h[1]),t,i,0,2.5*math.sin(t*5)-3*ss(a-.1,a+.1,t),jab=.7*pulso(t,W(22,4)-.05,W(22,4)+.06,W(22,4)+.35,W(22,4)+.6),toca=False)
    k=pula(q+.05,.12,.14);ap=math.exp(-max(0,e)/.07) if e>=0 else 0;x,y,z=540+h[0],452+h[1]*.5,(1-.035*ap)*k;g=-1.5+1.2*math.sin(t*3)+2.2*ap;foi=e>=0
    foi and clareia(tl,540,470,560,(200,255,190),.34*math.exp(-e/.30));z>.02 and cola(tl,CART[int(foi)],x,y,z,g)
    if foi:
        for j in range(3):aneis(tl,e-.05*j,806,580,(255,250,236),60,1500,.34)
        for j in range(10):
            w=2*math.pi*j/10+.3;r=370+300*sai(e/.55);s=(1-ss(.35,.62,e));s>0 and estrela(tl,540+r*1.05*math.cos(w),462+r*.66*math.sin(w),50*s,20*j)
    # o dedo vem da direita, encosta no botão e volta um pouco
    G_=-50;S_=1.72;tx=lerp(1400,806,sai((t-a+.42)/.22));ty=578+40*(1-ss(a-.13,a-.01,t))-6*ap;tx+=30*(1-ss(a-.13,a-.01,t))+(46*ss(.16,.40,e) if foi else 0);ty+=46*ss(.16,.40,e) if foi else 0;c,s=math.cos(math.radians(G_)),math.sin(math.radians(G_));vx,vy=18.7*S_,-170*S_
    t>a-.44 and cola(tl,X['mao'],tx-(vx*c-vy*s),ty-(vx*s+vy*c),S_,G_,ancora=G.MAOC)
@plano
def essa(tl,t,q,u,i): # não essa!
    chao(tl,'moca',t,5-10*u,1.05);riscos(tl,t,(540,960),(430,600),92,.022,cor=(6,70,80),forca=.45);moca(tl,'impressionada',BM[i],1.40+.12*u,(545,900),t,i,7*math.sin(t*20))
@plano
def maldade(tl,t,q,u,i): # a da maldade: uma nuvenzinha em cima dela
    a=W(5,4);k=ss(-.02,.16,q);chao(tl,'roxo',t,3*math.sin(t*2),1.05,luz=.92);(t*7)%3<.35 and flash(tl,.02,.13,.35,(226,206,255));riscos(tl,t,(540,1100),(460,560),86,.020,cor=(40,14,70),forca=.45);moca(tl,'aflita',BM[i],1.04+.04*u,(540,1120),t,i,3*math.sin(t*15));L=[(540+x*k,452+y*k+5*math.sin(t*5+j),r*k*(1+.03*math.sin(t*6+j*2))) for j,(x,y,r) in enumerate(((-330,20,112),(330,16,116),(-190,-66,128),(0,-92,140),(190,-64,128),(-170,72,120),(20,86,128),(200,70,118)))];nuvem_c(tl,L,(92,58,138),(122,84,172));solta(tl,X['mald'],t,C['maldade']+.10,540+5*math.sin(t*61),456+4*math.sin(t*53),.80,-3,.5,8)
    for j,(x,g) in enumerate(((210,14),(880,-12))):
        if (t*6+j)%2<1:P=np.array([(-10,-60),(26,-60),(6,-14),(34,-14),(-18,62),(-4,6),(-32,6)],float)*1.6+np.array([x,640]);I=[np.round(P*16).astype('int32')];cv2.polylines(tl,I,True,TINTA,18,cv2.LINE_AA,4);cv2.fillPoly(tl,I,(255,224,90),cv2.LINE_AA,4)
def medio(tl,t,z,pos,f,luz=(.94,.88,.86)): # o médium balançando lá atrás: ninguém repara
    b=math.sin(t*3.1);x=G.inteiro(G.MA,z,pos,t,dict(topo=(26*b*f,6*f),testa=(24*b*f,5*f),queixo=(20*b*f,3*f),gola=(12*b*f,0),ombE=(11*b*f,0),ombD=(11*b*f,0),peito=(6*b*f,0)),giro=2.2*b*f);pes(tl,pos[0],pos[1]+4,170*z,30*z,.45);poe(tl,G.tinge(x,luz))
@plano
def como(tl,t,q,u,i): # como você sabe?
    sala(tl,t,1.86+.05*u,(330,680),(540,1010),.86,(1.08,.94,.82));tl*=VIN**.4;medio(tl,t,.92,(236,1490),.55+.3*u);ogao(tl,'desafia',BO[i],1.20+.05*u,(585,460),(700,900),t,i,0,-4+3*math.sin(t*2),luz=(1.04,.98,.90))
# ---------- três desgraças numa página só ----------
P3=([(-40,-40),(1120,-40),(1120,640),(-40,680)],[(-40,680),(1120,640),(1120,1226),(-40,1196)],[(-40,1196),(1120,1226),(1120,1960),(-40,1960)]);T3=(C['onibus'],C['arroz'],C['vaso'])
Q3={k:PP.PC[k] for k in('q_rua','q_coz','q_ban')}
def _fundo(S_,k,dy,dx=0,z=1.0):S_[:]=cv2.warpAffine(Q3[k],np.float32([[z,0,540-540*z+dx],[0,z,dy+380-380*z]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
TCH=W(7,10)+.06-C['vaso'] # quando o celular bate na água
def rua(S_,t,e,i): # o ônibus passa e ainda molha
    _fundo(S_,'q_rua',-34,0,1.02);p=.46;x=1700-3100*(e-.06);molha=e>p+.02;bx=x+14*math.sin(t*50)
    if -700<x<1800:
        for k in range(5):yy_=250+80*k;cv2.line(S_,(int(x+520+40*(k%2)),yy_),(int(x+900+90*(k%3)),yy_),(255,255,255),10,cv2.LINE_AA)
        cola(S_,X['onibus'],bx,392+5*math.sin(t*60),.94,1.2*math.sin(t*33))
    if not molha:moca(S_,'animada',0,.40,(250,352+8*math.sin(t*12)),t,i,4*math.sin(t*10))
    else:
        w=e-p;moca(S_,'aflita',1 if (w*6)%1<.5 and w<.5 else 0,.37,(250,372),t,i,2*math.sin(t*30)*math.exp(-w/.4),luz=(.84,.93,1.06));espirro(S_,250,650,270,560,sai(w/.12)*(1-ss(.14,.40,w)),4);estoura(S_,w,PIN,250,520,22,5,900,2600,(.35,.7))
        for k in range(5):e_=(w*1.1+k*.21)%.62;gota(S_,150+48*k+(k%2)*20,330+60*(k%3)+430*e_,.26,0,(1-ss(.4,.6,e_))*(w>.3))
def fogao(S_,t,e,i): # o arroz virou carvão
    _fundo(S_,'q_coz',540,0,1.03);j=6*math.sin(t*47);cola(S_,X[f'fogo{int(t*12)%3}'],540,1088,1.12);cola(S_,X['panela'],540+.5*j,936-abs(5*math.sin(t*29)),.80,1.6*math.sin(t*37));r=np.random.default_rng(7);L=[]
    for k in range(15):u=((t*1.25)+k/15)%1;L.append((540+(r.random()-.5)*230+70*math.sin(u*5+k),840-330*u,(24+62*u)*(1-ss(.8,1,u))*min(1,e*4+.2)))
    nuvem_c(S_,sorted(L,key=lambda v:-v[1]),(66,58,64),(98,90,96));solta(S_,X['fum'],t,T3[1]+.20,838,1010,.62,-8,.5,10)
def banheiro_(S_,t,e,i): # e o celular…
    _fundo(S_,'q_ban',1180,0,1.02);vx,vy,z=745,1226+330*.76,.76;c=TCH;cola(S_,X['vaso'],vx,vy,z);v=min(1,max(0,e-c+.36)/.36);cx_,cy_=vx,1236+330*z+10
    if e<c+.12:
        y=lerp(1252,cy_-60,v**1.7)+(170*ss(c,c+.12,e));S2=S_.copy();cola(S2,X['celular'],cx_-70*(1-v)+6*math.sin(t*37)*(v==0),y,.92,-24+430*v+9*math.sin(t*29)*(v==0));f=np.zeros((ALT,LARG,1),'float32')+1
        if e>c-.05:yy_,xx_=np.mgrid[0:ALT,0:LARG].astype('float32');f[...,0]=((yy_<cy_)|(((xx_-cx_)/(140*z))**2+((yy_-cy_-6)/(54*z))**2<1)).astype('float32')
        S_[:]=S_*(1-f)+S2*f
    if e>c:w=e-c;u=sai(w/.12)*(1-ss(.12,.34,w));espirro(S_,cx_,cy_+6,128,250,u,6);estoura(S_,w,PIN,cx_,cy_-10,20,9,1000,2700,(.4,.8));solta(S_,X['tchi'],t,T3[2]+c+.03,300,1462,.66,-9,.6,14);S_[:]=zoom(S_,1,540,960,*tranco(t,T3[2]+c,16))
def pagina(tl,t,n,i):
    chao(tl,'fogo',t,8*math.sin(t*.8),1.10,540,1300);m_=sai((t-T3[1]+.02)/.14) if n>1 else 0;riscos(tl,t,(540,1300),(430,560),84,.020,cor=(120,26,6),forca=.4);moca(tl,'aflita',BM[i],lerp(1.0,.70,m_),(540,lerp(1300,1610,m_)),t,i,4*math.sin(t*9)) if n<3 or t<T3[2]+.2 else None
    for k,f in enumerate((rua,fogao,banheiro_)[:n]):
        e=t-T3[k];S_=np.zeros_like(tl);f(S_,t,e,i);k<n-1 and S_.__imul__(.90);d=(1-sai(e/.12))*(-1)**k*1100 if e<.2 else 0;quadrinho(tl,S_,[(x+d,y) for x,y in P3[k]],.9)
        a=(W(7,0),W(7,4),W(7,7))[k]-.03;solta(tl,CX[k],t,a,((690,560),(300,770),(330,1296))[k][0],((690,262),(300,770),(330,1296))[k][1],1,-1.2,.45,4)
@plano
def onibus(tl,t,q,u,i):pagina(tl,t,1,i)
@plano
def arroz(tl,t,q,u,i):pagina(tl,t,2,i)
@plano
def vaso(tl,t,q,u,i):pagina(tl,t,3,i)
@plano
def grilo(tl,t,q,u,i): # silêncio
    sala(tl,t,1.86,(330,680),(540,1010),.74,(1.04,.92,.84));tl*=VIN**.6;medio(tl,t,.92,(486,1470),1.0);b=1 if (t*3.2)%1<.45 else 0;moca(tl,'aflita',b,.86,(262,1010+10*math.sin(t*20)),t,i,-2);ogao(tl,'desafia',0,1.02,(585,460),(852,960),t,i,0,3+1.5*math.sin(t*1.5),luz=(1.03,.98,.9));(lambda k_:k_>0 and cola(tl,X['balao'],822,500,.74*k_,2*math.sin(t*2),1,-1))(pula(t-DOTS[0]+.10,.12,.3))
    for k,d in enumerate(DOTS):s=pula(t-d,.10,.5);s>0 and cv2.circle(tl,(int((822+(k-1)*98)*8),int(474*8)),int(27*s*8),TINTA,-1,cv2.LINE_AA,3)
@plano
def calmo(tl,t,q,u,i): # isso não é macumba, moça
    a=W(8,4);sala(tl,t,2.45+.10*u,(300,620),(540,860),.70,(1.06,.92,.80),False);tl*=VIN**.6;ogao(tl,'desafia',BO[i],1.52+.10*u,(590,440),(535,880),t,i,0,-2+4*ss(a-.1,a+.15,t)+2*math.sin(t*3),jab=.7*pulso(t,W(8,3)-.05,W(8,3)+.10,a,a+.3),luz=(1.03,.96,.86))
@plano
def folha(tl,t,q,u,i): # é segunda-feira
    a=C['folha']+.07;h=tranco(t,a,26);sala(tl,t,2.2+.04*u,(300,560),(540,900),.62,(1.08,.92,.78),False);riscos(tl,t,(540,900),(560,640),90,.020,cor=(110,24,10),forca=.55);v=min(1,q/.07);e=t-a;y=lerp(-500,880,v**1.4)+h[1];g=5.5*math.exp(-max(0,e)/.35)*math.sin(max(0,e)*15);cola(tl,X['folhinha'],540+h[0],y-430,1.03,g-2,ancora=(430,20));tufos(tl,e,[(140,560,-1,0),(940,560,1,0),(140,1200,-1,.2),(940,1200,1,.2)],16,9,(236,214,180))
    x=lerp(1300,850,sai((q-.26)/.20))+7*math.sin(t*9);q>.26 and cola(tl,X['mao'],x,1392+7*math.sin(t*9),1.62,-16,ancora=G.MAOC)
@plano
def ufa(tl,t,q,u,i): # atrás dela o médium agacha
    a=W(9,1);p=ss(.20,.60,q);sala(tl,t,1.86+.05*u,(330,680),(540,1010),.84-.16*p,(1.08,.93,.84));tl*=VIN**.4;clareia(tl,250,1180,330,(150,70,190),.20*p)
    if q<.30:medio(tl,t,.92,(250,1490),1.25)
    else:G.agacha(tl,0 if q<.48 else 1,.90,(250,1500),t,.7+.7*u,(.98,.92,.90));huu(tl,t,q-.42,30,742,.66,9,1,True,6,8)
    moca(tl,'animada',BM[i],1.14+.05*u,(706,1000),t,i,2-4*ss(a-.08,a+.10,t)+1.5*math.sin(t*4));q<.55 and [gota(tl,900+60*q+30*k,560+80*k+300*q,.42,-40,1-ss(.3,.5,q)) for k in range(2)]
@plano
def treme(tl,t,q,u,i): # a força chega nele
    sx,sy=3.4*math.sin(t*71)*(1+u),3*math.sin(t*63+1)*(1+u);tr=.8+.9*u;z=2.10+.28*u;x1=math.sin(t*88)*5.4*tr+math.sin(t*131+1)*2.8*tr;b=math.sin(t*97+.6)*4*tr;sala(tl,t,3.9,(176,640),(540+sx*.5,860+sy*.5),.50+.18*u,(1.0,.80,1.0),False);tl*=VIN**.8;feixes(tl,540,1900,.35+.5*u,t);riscos(tl,t,(540,930),(490,720),92,.020,cor=(255,196,120),forca=.30+.40*u)
    m=dict(topo=(x1*1.3,b),testa=(x1,b*.8),queixo=(x1*.6,b*.5),gola=(x1*.3,0),ombE=(x1*.5-7*u,-16*u+b),ombD=(x1*.5+7*u,-16*u-b),cotE=(-9*tr*abs(math.sin(t*44)),0),cotD=(9*tr*abs(math.sin(t*44+.5)),0),peito=(0,-5*math.sin(t*9)),joeE=(-5*tr*math.sin(t*76),0),joeD=(5*tr*math.sin(t*76+1),0));x=G.AGP.desenha(0,z,(380,612),(540+sx,1010+sy),m);brilha(tl,G.brilho_volta(x,58)[...,None],.45+.8*u,(255,150,84));x[...,:3]*=np.array([.94,.80,.76],'float32')*(1-.6*u)+np.array([1.08,.94,.82],'float32')*.6*u;poe(tl,np.clip(x,0,255));poeira(tl,t,540,1900,.6+.9*u,larg=520,alto=1700);huu(tl,t,q-.06,196,470,1.18,9,1,True);flash(tl,q,.16,.7)
PT=(540,1660);HAT=(380,96) # onde pisa e onde a cartola encosta
@plano
def cai(tl,t,q,u,i): # a cartola vem do alto
    v=min(1,q/(BATEU-C['cai']));z=1.0;ca=math.exp(-max(0,t-BATEU)/.05) if v>=1 else 0;sala(tl,t,1.82,(378,672),(540,709),.62,(1.02,.86,.94));tl*=VIN**.6;feixes(tl,540,1720,.9,t);piso(tl,540,1690,430,105,.8,(255,150,90));riscos(tl,t,(540,980),(470,760),92,.020,cor=(255,206,130),forca=.45);w=math.sin(t*90)*3;x=G.inteiro(G.MB,z,(PT[0]+w,PT[1]),t,dict(topo=(w,4),testa=(w,3),manE=(-5,w),manD=(5,-w)));brilha(tl,G.brilho_volta(x,50)[...,None],.9,(255,150,84));pes(tl,*PT,230,34,.34);poe(tl,G.tinge(x,(1.06,.97,.88)))
    hx,hy=PT[0]+(HAT[0]-378)*z,PT[1]+(HAT[1]-1262)*z;y=lerp(-260,hy-34,v**1.45);cola(tl,X['cartola'],hx+150*(1-v)*math.sin(q*8),y+12*ca,.262+.16*(1-v),(1-v)*(330*(1-v)+30),1,1+.10*ca,1-.18*ca);t>PUF and puf(tl,t-PUF+.08,540,930,34,4,1.05);poeira(tl,t,540,1700,1.0,larg=430,alto=1400)
@plano
def chegou(tl,t,q,u,i): # Seu Tranca Rua abre a capa
    e=t-PUF;a=.12+.88*sai((q-.16)/.34)+.05*amola(q-.44,16,.2);sala(tl,t,1.82+.05*u,(378,377),(540,172),.80,(1.02,.88,.94));tl*=VIN**.5;riscos(tl,t,(540,980),(520,800),92,.022,cor=(255,206,120),forca=.55*(1-ss(.5,.9,q)));piso(tl,540,1690,460,110,.75,(255,150,90));p=(540,1700);pes(tl,*p,300,40,.42);z=1.10+.03*u;x=G.exu_capa(z,p,t,a,-2+2*math.sin(t*2),0);brilha(tl,G.brilho_volta(x,60)[...,None],.55+.5*(1-ss(0,.6,q)),(255,150,84));poe(tl,np.clip(x,0,255));puf(tl,e+.08,540,930,34,4,1.05);tufos(tl,q-.20,[(150,1640,-1,-.1),(930,1640,1,-.1)],14,6,(220,190,176),260,(26,64),.7);poeira(tl,t,540,1850,.8,larg=520,alto=1500);k=(q-.62)/.40
    if 0<k<1:estrela(tl,612,420,110*math.sin(math.pi*k)**.7,-.2+.5*k)
    flash(tl,q,.10,.75)
@plano
def sim(tl,t,q,u,i): # mandaram, sim
    a=W(10,1);h=1-sai((t-a+.12)/.26) if t>a-.12 else 1;k=ss(a-.1,a+.1,t);v=tranco(t,a,10);noite(tl,t,2.6+.1*u,(300,640),(540,880),.62);feixes(tl,540,1900,.22,t);exu_(tl,BE[i],1.52+.06*u+.08*k,(430,650),(586+v[0],930+v[1]),h,-3+5*k,-8*EN[i],halo=.8);e=t-a-.16
    if 0<e<.42:estrela(tl,776,630,96*math.sin(math.pi*e/.42)**.7,.3*e)
@plano
def seu(tl,t,q,u,i): # Seu Tranca Rua!
    h=tranco(t,C['seu'],20);chao(tl,'sei',t,-6+10*u,1.06);riscos(tl,t,(540,960),(430,600),92,.022,cor=(20,40,90),forca=.45);moca(tl,'impressionada',BM[i],1.30+.10*u,(545+h[0],930+h[1]),t,i,-3+3*math.sin(t*12))
@plano
def foi(tl,t,q,u,i): # quem foi?!
    chao(tl,'fogo',t,8*u,1.06);riscos(tl,t,(540,980),(430,600),92,.022,cor=(120,26,6),forca=.45);moca(tl,'aflita',BM[i],1.44+.14*u,(540,960),t,i,4*math.sin(t*11));solta(tl,X['int2'],t,W(11,3),900,430,.60,12,.6,8)
def cartaz(tl,t,x,y,e,g,F): # F = quanto cada pedaço já apareceu
    cola(tl,X['papel'],x,y,e,g);a=math.radians(g);R_=lambda lx,ly:(x+e*((lx-430)*math.cos(a)-(ly-590)*math.sin(a)),y+e*((lx-430)*math.sin(a)+(ly-590)*math.cos(a)));c=R_(418,668);z=.655*e;cola(tl,X['r_sil'],*c,z,g)
    for n,k in zip(('r_tranca','r_argola','r_blusa','r_resto'),F):
        if k>0:cola(tl,X[n],*c,z*(1+.16*math.exp(-k/.06)*(n!='r_resto')),g,min(1,k/.05))
    P=lambda px,py:(c[0]+z*((px-180)*1.3-500.5)*math.cos(a)-z*((py-120)*1.3-695.5)*math.sin(a),c[1]+z*((px-180)*1.3-500.5)*math.sin(a)+z*((py-120)*1.3-695.5)*math.cos(a));return P
INTE=_rot('?',330,(255,250,240,255))
@plano
def retrato(tl,t,q,u,i): # a descrição é a dela
    K_=[W(12,2),W(12,3),W(12,6)];h=[tranco(t,k,14) for k in K_];sx,sy=sum(v[0] for v in h),sum(v[1] for v in h);sala(tl,t,2.2+.05*u,(300,560),(540,900),.58,(1.02,.88,.94),False);tl*=VIN**.6;v=sai(q/.16);x,y=560+sx,lerp(-600,812,v)+sy;P=cartaz(tl,t,x,y,.98+.02*u,-1.6+4*math.exp(-q/.2)*math.cos(q*16),[t-k for k in K_]+[t-E(12)-.10]);f=P(566,600);cola(tl,INTE,f[0],f[1]+8,.80*(1+.05*math.sin(t*6)),4*math.sin(t*3))
    p=K_[1]
    for j,ex in enumerate(((400,662),(727,657))):r=P(*ex);_caneta(tl,r[0],r[1],.17,(t-p-.05-.10*j)/.18)
    for k in K_:flash(tl,t-k,.08,.35)
    canto(tl,t,q-.10,i)
@plano
def cade(tl,t,q,u,i): # cadê essa invejosa?!
    z=1.02+.04*u;px,py=596,800;chao(tl,'fogo',t,-5+9*u,1.05);riscos(tl,t,(540,980),(480,640),90,.020,cor=(120,26,6),forca=.42);g=2.5*math.sin(t*13);moca(tl,'aflita',BM[i],z,(px,py),t,i,g);s=lambda x,y:(px+(x-566)*z,py+(y-600)*z)
    for k,(p,e) in enumerate((((292,800),.34),((400,662),.20),((566,1130),.56))):_caneta(tl,*s(*p),e,(q-.42-.20*k)/.20)
    d=sai((q-.18)/.14);q>.18 and cartaz(tl,t,lerp(-260,196,d),470,.34,-7+2*math.sin(t*5),(9,9,9,9)) and cola(tl,INTE,lerp(-260,196,d)-10,474,.27,-5)
@plano
def olha(tl,t,q,u,i): # olha na água
    noite(tl,t,2.4+.08*u,(300,640),(540,860),.60);w=.5+.5*math.sin(t*5);exu_(tl,BE[i],1.56+.05*u,(430,640),(588,880),.10,3+2*u,10*u-6*EN[i],halo=.6);clareia(tl,540,1340,430,(90,190,240),.30+.10*w);cola(tl,X['bacia'],540,1452+6*math.sin(t*2),1.06,.6*math.sin(t*3));[clareia(tl,540+x,1358+y,46,(200,240,255),.5*max(0,math.sin(t*6+k*2.1))) for k,(x,y) in enumerate(((-230,-6),(40,-30),(250,12)))]
Yg,Xg=np.mgrid[0:ALT,0:LARG].astype('float32')
@plano
def agua(tl,t,q,u,i): # a bacia vista de cima: quem aparece é ela
    z=1.05+.05*u;R_=441*z;c=(540,930);sala(tl,t,4.2,(300,1180),(540,900),.46,(1.0,.88,.86),False);tl*=VIN;S_=np.zeros_like(tl);d=np.hypot(Xg-c[0],Yg-c[1]);w=np.sin(Xg*.021+t*1.7+2*np.sin(Yg*.013-t))*np.sin(Yg*.024-t*1.3+2*np.sin(Xg*.011+t*.8));S_[:]=np.array([46,128,182],'float32')*(1.12-.42*(d/R_).clip(0,1.2)[...,None])+18*w[...,None];v=ss(VE-.10,VE+.55,t);e=t-PLIC;A=0
    if e>0:A=np.sin((d-620*e)*.060)*np.exp(-((d-620*e*.62)/(150+260*e))**2)*(26*math.exp(-e/.75))
    A=A+(6*math.exp(-max(0,t-VE)/.8)+2.2)*np.sin(d*.045-t*7);ux,uy=(Xg-c[0])/np.maximum(d,1),(Yg-c[1])/np.maximum(d,1)
    if v>0:F_=np.zeros_like(tl);F_[:]=(58,140,190);moca(F_,'aflita',BM[i],1.06+.05*u,(545,930),t,i,1.5*math.sin(t*2));F_=F_*np.array([.62,.84,1.0],'float32')+np.array([4,20,34],'float32');S_[:]=S_*(1-.90*v)+F_*.90*v
    S_=cv2.remap(S_,(Xg+A*ux).astype('float32'),(Yg+A*uy).astype('float32'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);S_+=np.clip(A,0,30)[...,None]*np.array([2.4,3.0,3.2],'float32');m=np.clip(R_+3-d,0,1)[...,None];s=np.exp(-((R_-d).clip(0,None)/46))[...,None]*.45;tl*=1-m;tl+=S_*m*(1-s)
    for k in range(5):a=k*1.31+.12*t;r=R_-(74 if k%2 else 96);cola(tl,X['flor'],c[0]+r*math.cos(a)+4*math.sin(t*2+k),c[1]+r*math.sin(a)+4*math.cos(t*2.3+k),(.62,.46,.54,.42,.58)[k]*z,40*k+14*t)
    cola(tl,X['topo'],*c,z,0)
    if -.22<e<0:k=-e/.22;cola(tl,X['pingo1'],c[0],c[1]-240*k,.55+1.6*k,0)
    if 0<e<.4:estoura(tl,e,PIN,c[0],c[1],10,3,520,2000,(.25,.5))
@plano
def quantas(tl,t,q,u,i): # quantas vezes hoje
    a=W(16,2);noite(tl,t,2.6+.12*u,(300,640),(540,880),.60);exu_(tl,BE[i],1.52+.13*u,(430,650),(586,930),.16*(1-ss(a-.1,a+.2,t)),-4+5*u,-7*EN[i],halo=.75)
@plano
def presta(tl,t,q,u,i): # você disse que não presta?
    a=W(16,6);h=tranco(t,a,16);z=1.0+.05*u;chao(tl,'vinho',t,-3+6*u,1.05,luz=.92);riscos(tl,t,(600,980),(500,660),84,.018,cor=(50,10,30),forca=.4);moca(tl,'aflita',0,z,(620+h[0],880+h[1]),t,i,-3*ss(a-.05,a+.15,t),dy=10*ss(a,a+.2,t));solta(tl,X['pal0'],t,a-.02,690+h[0],1300+h[1],1.0,-6,.7,6);canto(tl,t,q-.02,i)
# ---------- as palavras ----------
ONDE=((540,1052),(262,1098),(806,1092),(420,1164),(700,1176),(232,1236),(560,1262),(850,1262),(392,1342),(716,1352),(250,1424),(584,1430)) # onde cada uma gruda, com ela em (540,700) e tamanho .92
GI=(-4,8,-9,5,-6,-12,3,10,-5,7,9,-4)
@plano
def doze(tl,t,q,u,i): # umas doze
    n=sum(t>p for p in POPS);j=.10*math.exp(-(t-POPS[max(0,n-1)])/.05) if n else 0;chao(tl,'azul',t,-4+6*u,1.05);riscos(tl,t,(540,1000),(480,640),84,.018,cor=(6,50,80),forca=.35);moca(tl,'desconfiada',BM[i],1.02+.03*u+.05*j,(545,960),t,i,3*math.sin(t*7),dy=6*min(1,n/6));L=((250,262),(800,250),(236,392),(850,388),(206,524),(880,520),(170,1330),(890,1316),(300,1430),(790,1424),(540,330),(540,1240))
    for k,p in enumerate(POPS):solta(tl,X[f'pal{k}'],t,p,*L[k],(.66,.66,.62,.62,.50,.50,.52,.52,.58,.54,.60,.56)[k],GI[k]*.8,.6,6)
@plano
def feitico(tl,t,q,u,i): # palavra é feitiço
    a,b=W(18,0),W(18,1);h=tranco(t,b,18);chao(tl,'roxo',t,-4+8*u,1.06,luz=.86);riscos(tl,t,(540,960),(500,700),88,.020,cor=(40,14,70),forca=.45);exu_(tl,BE[i],1.50+.06*u,(430,650),(588+h[0],850+h[1]),0,-3+4*u,-7*EN[i],halo=.8,cor=(255,200,110));solta(tl,X['pal_'],t,a-.02,540,1284,.80,-4,.5,8);solta(tl,X['fei_'],t,b-.02,540,1500,.90,3,.6,10);[estrela(tl,x,y,46*(.6+.4*math.sin(t*9+k)),.2*k) for k,(x,y) in enumerate(((120,520),(960,470),(930,900),(140,960))) if t>b]
def orbita(k,t,f=1):a=k*2*math.pi/12+t*2.6;return 540+455*math.cos(a)*f,780+210*math.sin(a)*f-120*math.cos(a*2)*.35,math.sin(a)
def gente_colada(tl,t,i,qual,b,z,pos,giro=0,n=12,cai_=None,fundo_=None,dy=0,luz=None): # ela com as palavras grudadas no corpo
    moca(tl,qual,b,z,pos,t,i,giro,luz=luz,dy=dy)
    for k in range(12):
        x,y=ONDE[k];x,y=pos[0]+(x-540)*z/.92,pos[1]+(y-700)*z/.92+dy*.3
        if cai_ and k==cai_[0] and t>cai_[1]:e=t-cai_[1];y+=1500*e*e;x-=130*e;cola(tl,X[f'pal{k}'],x,y,.50*z/.92,GI[k]-150*e);continue
        k<n and cola(tl,X[f'pal{k}'],x+1.4*math.sin(t*3+k),y+1.6*math.sin(t*2.6+k),.50*z/.92,GI[k]+1.2*math.sin(t*2.2+k))
@plano
def gira(tl,t,q,u,i): # o que mais pega
    chao(tl,'roxo',t,6*u,1.05,luz=.86);riscos(tl,t,(540,820),(520,700),84,.018,cor=(40,14,70),forca=.4);O_=[(k,*orbita(k,t)) for k in range(12)];f=lambda L:[cola(tl,X[f'pal{k}'],x,y,(.42+.12*s)*(sai(q/.12)),6*math.sin(t*4+k),.55+.45*(s>-.1)) for k,x,y,s in L];f([o_ for o_ in O_ if o_[3]<0]);moca(tl,'aflita',0,.92,(540,700),t,i,3*math.sin(t*9));f(sorted([o_ for o_ in O_ if o_[3]>=0],key=lambda v:v[3]))
@plano
def gruda(tl,t,q,u,i): # é o que a gente joga na gente
    V=.17;pr=[math.exp(-(t-g-V)/.05) for g in GRUDA if t>g+V];j=max(pr) if pr else 0;chao(tl,'roxo',t,6+5*u,1.05,luz=.86);riscos(tl,t,(540,820),(520,700),84,.018,cor=(40,14,70),forca=.4);O_=[(k,*orbita(k,t)) for k in range(12) if t<=GRUDA[k]];[cola(tl,X[f'pal{k}'],x,y,.42+.12*s,6*math.sin(t*4+k),.6) for k,x,y,s in O_ if s<0];moca(tl,'aflita',0,.92,(540+7*j*math.sin(t*90),700+10*j),t,i,4*j*math.sin(t*70))
    for k,g in enumerate(GRUDA):
        if t>g:
            x0,y0,_=orbita(k,g);v=ss(0,V,t-g);e=t-g-V;x,y=lerp(x0,ONDE[k][0],v),lerp(y0,ONDE[k][1],v)-90*math.sin(math.pi*v)*(k%2)
            if e>0:x+=9*j;y+=9*j
            cola(tl,X[f'pal{k}'],x,y,lerp(.52,.50,v)+.16*math.exp(-max(0,e)/.045)*(e>0),lerp(20,GI[k],v))
    [cola(tl,X[f'pal{k}'],x,y,.42+.12*s,6*math.sin(t*4+k)) for k,x,y,s in O_ if s>=0]
@plano
def desfaz(tl,t,q,u,i): # e como desfaz?
    chao(tl,'azul',t,-3+5*u,1.05,luz=.88);riscos(tl,t,(540,880),(500,680),80,.016,cor=(6,50,80),forca=.3);gente_colada(tl,t,i,'aflita',BM[i],1.02+.06*u,(540,720),-2+3*math.sin(t*3))
@plano
def boa(tl,t,q,u,i): # fala uma coisa boa de você
    a=W(20,2);noite(tl,t,2.6+.14*u,(300,640),(540,880),.74,(1.10,.94,.80));clareia(tl,540,520,760,(255,196,110),.22+.16*u);exu_(tl,BE[i],1.52+.13*u,(430,650),(586,930),0,-3+6*u,-6*EN[i],halo=1.0,cor=(255,206,120));poeira(tl,t,540,1900,.8,larg=520,alto=1700)
@plano
def muda(tl,t,q,u,i): # ela abre a boca e não sai nada
    b=1 if (.38<q<.80 or 1.10<q<1.36 or 1.52<q<1.78 or 2.10<q<2.50) else 0;chao(tl,'moca',t,-3+5*u,1.05);riscos(tl,t,(500,960),(520,680),80,.016,cor=(6,70,80),forca=.28);clareia(tl,440,900,520,(255,220,150),.10+.22*ss(TOMBA-.05,TOMBA+.4,t));gente_colada(tl,t,i,'aflita',b,.88,(430,905),-2+4*math.sin(t*2.4),12,(0,TOMBA),dy=-8*b);s=pula(q-.42,.16,.25);s>0 and cola(tl,X['balao'],812,742,.70*s*(1+.02*math.sin(t*5)),2*math.sin(t*3))
    t>TOMBA and [estrela(tl,430+x,1080+y,(44,30)[k]*math.sin(math.pi*min(1,(t-TOMBA)/.5)),.3*k) for k,(x,y) in enumerate(((-120,20),(130,-20)))]
@plano
def proximo(tl,t,q,u,i): # próximo!
    h=tranco(t,W(21),20);chao(tl,'ogab',t,-4+9*u,1.06);riscos(tl,t,(540,1040),(480,640),90,.020,cor=(110,24,10),forca=.45);ogao(tl,'grita',BO[i],1.22+.10*u,(570,450),(520+h[0],990+h[1]),t,i,0,-3+5*math.sin(t*6),jab=1.0*pulso(t,W(21)-.05,W(21)+.08,9e3,9e4))
@plano
def abre(tl,t,q,u,i):entrada(tl,t,t-D+.10,i,1)
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k][1];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i)
    if n=='porta':cola(tl,TIT,540,352,1+.05*math.exp(-t/.09)*math.cos(t*30),-1.6)
    if n in('muda','proximo','abre'):
        e=C['muda'];s=ss(D-.36,D-.20,t);s<1 and solta(tl,PERG,t,e+.10,540,356-700*s,1+.012*math.sin(t*5),-1.6,.5,6)
        k_=t-e-.52;g=ss(C['proximo']-.10,C['proximo']+.02,t)
        if k_>0 and g<1:y=1548+560*g+520*(1-sai(k_/.18));cola(tl,X['campo'],540,y,.98,-.8);(t*2.2)%1<.55 and k_>.2 and g<.05 and cv2.line(tl,(694,int(y-42)),(693,int(y+36)),(60,50,46),8,cv2.LINE_AA)
        if t>D-.22:cola(tl,TIT,540,352-640*(1-sai((t-D+.22)/.18)),1,-1.6)
    for (x,z,tx,cor,tam,y),im in zip(LEG,LI):
        if x<=t<z:carimba(tl,im,t,x,540,y,0,.18 if x>.02 else 0)
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':print('duração',round(D,2),'quadros',N);print('cortes',[(p[1].__name__,round(p[0],2)) for p in PL])
