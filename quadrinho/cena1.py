# Consulta com Seu Zé, cena 1, em quadrinho
import sys,json,math,subprocess,os,numpy as np,cv2
from multiprocessing import Pool
from PIL import Image
o=sys.argv[1];modo=sys.argv[2] if len(sys.argv)>2 else 'video';sys.argv=[sys.argv[0],o];sys.path.insert(0,o)
from base import *
import os;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';C1,P1,C2,P2=3.36,.45,7.58,.25 # duas pausas a mais: antes do Zé responder e depois do "Respira…"
v=lambda a:a+.2+(P1 if a>C1 else 0)+(P2 if a>C2 else 0)
cj=json.load(open(R+'trabalho/consulta-olho-gordo/conversa.json'));eb=np.array(cj['boca']['d'],float).reshape(-1,5)[:,1]/100
def au(t): # tempo do vídeo → tempo do áudio (None dentro das pausas novas)
    t-=.2
    if t<=C1:return t
    if t<=C1+P1:return None
    t-=P1
    if t<=C2:return t
    if t<=C2+P2:return None
    return t-P2
import wave
_w=wave.open(R+'audios/consulta-1/conversa.wav');SR=_w.getframerate();VOZ=np.frombuffer(_w.readframes(int(SR*8.80)),'<i2').astype('float32')/32768
_rm=np.array([np.sqrt((VOZ[int(i*SR/100):int((i+2.5)*SR/100)]**2).mean()) for i in range(int(len(VOZ)/SR*100)-3)])
def som(t):a=au(t);return 0 if a is None or a<0 or a>8.62 else float(_rm[min(len(_rm)-1,int(a*100))])
def en(t):a=au(t);return 0 if a is None or a<0 or a>8.62 else eb[min(len(eb)-1,int(round(a*60)))]
fala=lambda t:.1 if max(som(t-.01),som(t+.01))>.034 else 0
F=[[{**w,'s':v(w['s'])} for w in f] for f in cj['falas']];FIM=v(8.78)+.62;N=round(FIM*FPS);D=N/FPS
BM,BZ=boca(F[0],fala,N),boca(F[1],fala,N);W=lambda f,k:next(w['s'] for w in F[f] if w['w'].startswith(k))
EN=np.convolve([en(i/FPS) for i in range(N)],np.hanning(9)/np.hanning(9).sum(),'same')
tO,tD,tA,tR,tE=W(0,'É'),W(0,'Dos'),W(1,'aí'),W(1,'Respira'),W(1,'e')
K1,K2,K3,K4,K5,K6,K7=tO-.03,tD-.03,C1+.2+.02,W(1,'senta')-.04,tR-.12,v(7.36)+.02,tE-.08
PIS=tE+.80 # piscadela do Seu Zé
CORTES=[0,K1,K2,K3,K4,K5,K6,K7,D]
# ---------- fundo ----------
from terreiro import Terreiro
TE=Terreiro(o);fundo=TE.fundo
OURO=(255,211,77,255);BRANCO=(255,250,240,255)
LEG=[(0,K1,'Seu Zé!',BRANCO,150,-4),(K1,K2,'É olho gordo!',BRANCO,118,0),(K2,K3-.1,'Dos brabos!',BRANCO,146,3),(W(1,'Ô')-.04,K4,'Ô, minha filha…',OURO,104,0),(K4,W(1,'um')-.03,'senta aí',OURO,104,0),(W(1,'um')-.03,K5,'um minutinho.',OURO,104,0),(tR-.04,K6,'Respira…',OURO,112,0),(tE-.04,D,'e me conta.',OURO,104,0)]
LI=[legenda(x[2],x[3],x[4]) for x in LEG];PL=placa('CONSULTA COM SEU ZÉ',108)
def sombra(tl,*L): # escurece a sala atrás de cada um, para soltar do fundo
    q=np.ones((ALT//8,LARG//8),'float32');y,x=np.mgrid[0:ALT//8,0:LARG//8].astype('float32')*8
    for cx,cy,rx,ry in L:q*=1-.42*np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2)**1.6)
    tl*=cv2.resize(q,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]
def lid(t):
    for a,z in ((K1+.55,K1+.66),(K3+.24,K3+.44),(W(1,'filha')+.62,W(1,'filha')+.74),(K5+.02,K6)):
        if a-.034<=t<a or z<t<=z+.05:return .5
        if a<=t<=z:return 1
    if PIS-.034<=t<PIS or PIS+.34<t<=PIS+.39:return 1.5
    return 2 if PIS<=t<=PIS+.34 else 0
def quadro(i):
    t=i/FPS;tl=np.zeros((ALT,LARG,3),'float32');bm,bz,e=BM[i],BZ[i],EN[i];p=next(k for k in range(8) if t<CORTES[k+1]);u=(t-CORTES[p])/(CORTES[p+1]-CORTES[p]);fz=.6*math.sin(t*2.1);zr=.45*math.sin(2*math.pi*t/3.7+.4)
    if p==0: # "Seu Zé!": grito na cara da tela
        tz=W(0,'Zé');sx,sy=tranco(t,tz,20);z=1.30+.05*u+.13*ss(tz-.05,tz+.07,t);fundo(tl,t,2.05+.10*u,(478,640),(540+sx,860+sy),luz=.72,tinta=(1.18,.84,.66));riscos(tl,t,(540,900),(430,640),96,.024,forca=.35+.6*ss(tz-.06,tz+.03,t))
        moca(tl,bm,z,(485,1040),(540+sx,975+sy),giro=-1.5+2.5*pulso(t,tz-.05,tz+.05,tz+.2,tz+.5),brow=16*ss(tz-.1,tz+.05,t),dy=-10*e,cabelo=7,t=t)
    elif p in(1,4): # os dois na mesa, com o congá no meio
        zs=1.50+.03*u;zm=1.50+.05*u;fundo(tl,t,zs,(378,620),(540,866),nitido=True,luz=.80);tl*=VIN
        if p==1:cai=-62;zg,lz=zr+.8,lid(t);mg=3.2*math.sin((t-K1)*15)*pulso(t,K1,K1+.1,K2-.3,K2);dx=-10*math.sin((t-K1)*15);rs=.0;cb=9
        else:
            q=t-tA;cai=-62*(1-ss(0,.13,q))+ (22*math.exp(-(q-.13)/.09)*math.cos((q-.13)*22) if q>.13 else 0);zg,lz=zr-1.2*pulso(t,K4,K4+.2,tA+.3,tA+.6),lid(t);mg=1.5*math.sin(t*5)*math.exp(-max(0,q-.13)*3);dx=0;rs=(-.045*math.exp(-(q-.13)/.10)*math.cos((q-.13)*20) if q>.13 else .012);cb=4+(16*math.exp(-(q-.13)/.22) if q>.13 else 0)
        sombra(tl,(292,1190,330,420),(800+dx*.6,1200+cai,330,430))
        ze(tl,bz if p==4 else 0,lz,.80+.02*u,(400,640),(292,962),zg,-2*e*(p==4),1+.004*math.sin(t*2));moca(tl,bm if p==1 else 0,.545+.012*u,(560,1000),(800+dx*.6,1010+cai),giro=mg,resp=rs,cabelo=cb,t=t,brow=10 if p==1 else 4)
        TE.mesa_(tl,poe,zm,(378,930),(540,1400),((292,250,.20),(800,240,.20)))
        if p==1:
            for k,(ax,ay,vx,vy) in enumerate(((770,600,-60,-400),(995,625,190,-430),(850,580,15,-480),(935,590,100,-450))):
                q=(t-K1-.12-.09*k)%.62
                if 0<=t-K1-.12-.09*k:gota(tl,ax+vx*q,ay+vy*q+1500*q*q,.36,math.atan2(vx,-(vy+3000*q))*.6,al=1-ss(.42,.6,q))
    elif p==2: # "Dos brabos!"
        tb=W(0,'brabos');sx,sy=tranco(t,tb,16);z=1.12+.10*u+.08*ss(tb-.04,tb+.08,t);tr=2.2*math.sin(t*75)*ss(K3-.35,K3-.2,t);fundo(tl,t,2.0+.12*u,(478,650),(540+sx,860+sy),luz=.74,tinta=(1.30,.50,.42));riscos(tl,t,(545,860),(440,560),110,.024,forca=.9*(1-ss(K3-.36,K3-.2,t)),seed=2);moca(tl,bm,z,(485,1040),(545+sx+tr,960+sy),giro=1.5-3*ss(tb-.1,tb+.1,t),brow=14*ss(tb-.1,tb+.05,t),dy=-8*e,cabelo=6,t=t)
        q=t-(tb+.28)
        if q>0:gota(tl,905-40*q,470+230*q,.5,.12)
    elif p==3: # Seu Zé, calmo
        fundo(tl,t,2.00+.06*u,(178,698),luz=.78);tl*=VIN;tO2=W(1,'Ô');ze(tl,bz,lid(t),1.58+.09*u,(396,585),(540,820),zr-1.5*pulso(t,tO2-.05,tO2+.2,K4-.3,K4)+1.0*pulso(t,K3+.2,K3+.35,tO2-.2,tO2),-2.6*e,1+.004*math.sin(t*2))
    elif p==5: # "Respira…"
        fundo(tl,t,2.30+.06*u,(104,690),luz=.72);tl*=VIN;ze(tl,bz,lid(t),2.12+.07*u,(432,668),(548,800),zr-1.3*pulso(t,K5,tR+.3,K6-.1,K6+.4),-5*pulso(t,K5,tR+.4,K6,K6+.5)-2*e,1+.016*pulso(t,K5,tR+.4,K6+.3,K6+.6))
    elif p==6: # a moça puxa o ar
        fundo(tl,t,1.95,(478,640),luz=.76);tl*=VIN;q=ss(K6+.03,K7-.1,t);moca(tl,0,1.06+.03*u,(500,1080),(540,980-16*q),resp=.040*q,giro=-1.2*q,brow=20*q,cabelo=4,t=t)
    else: # "e me conta."
        fundo(tl,t,2.12+.07*u,(84,700),luz=.76);tl*=VIN;ze(tl,bz,lid(t),1.84+.09*u,(420,630),(544,820),zr+1.6*pulso(t,tE-.02,tE+.2,D-.3,D+.4),4*pulso(t,tE+.1,tE+.28,tE+.6,tE+.95)-2*e,1+.004*math.sin(t*2));q=(t-PIS-.05)/.46
        if 0<q<1:estrela(tl,388,640,128*math.sin(math.pi*q)**.7,-.22+.44*q)
    if p in(0,2):tl*=VIN**.6
    for (a,z,tx,cor,tam,gi),im in zip(LEG,LI):
        if a<=t<z:carimba(tl,im,t,a,540,1530 if p in(0,1,2,4) else 1490,gi*(1+.25*math.sin(t*40)*(tam>140)),.14 if a>0 else 0)
    if t<K3:s=1-ss(K3-.16,K3-.02,t);carimba(tl,PL,t,-1,540,392-(1-s)*560,-1.6,0)
    tl*=np.array([1.015,.99,.95],'float32');return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':
    print('duração',round(D,2),'cortes',[round(x,2) for x in CORTES]);print('moça',''.join('O' if x else '-' for x in BM));print('zé  ',''.join('O' if x else '-' for x in BZ))
    if modo.startswith('q:'):
        ts=[float(x) for x in modo[2:].split(',')]
        with Pool(4) as p:fr=p.map(quadro,[min(N-1,round(t*FPS)) for t in ts])
        c=5;P=Image.new('RGB',(326*c,580*math.ceil(len(fr)/c)));[P.paste(Image.fromarray(f).resize((324,576),Image.LANCZOS),(326*(i%c),580*(i//c))) for i,f in enumerate(fr)];P.save(o+'/cena1-quadros.jpg',quality=90)
    if modo=='video':
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-i',o+'/som/cena1.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-t',f'{D:.3f}','-movflags','+faststart',o+'/cena1.mp4'],stdin=subprocess.PIPE)
        with Pool(4) as p:
            for f in p.imap(quadro,range(N),chunksize=3):ff.stdin.write(f.tobytes())
        ff.stdin.close();ff.wait()
