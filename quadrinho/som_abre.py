# som da abertura inteira: o ponto que o Ogã canta, o rufo, a incorporação com o gemido e o chamado do Seu Zé
import os,re,json,subprocess,wave,numpy as np
from som_base import *
from efeitos_abre import lista
import toque as TQ
A_=os.path.dirname(os.path.abspath(__file__));R_=os.environ.get('MOLDE',os.path.dirname(A_))
ATA=-1.5 # volume do atabaque contra a voz (dB)
DO=3.10 # quanto dura o plano do Ogã (seis batidas do ponto)
def tempos():
    s=open(A_+'/abertura.py').read();T=dict(zip(('T0','T1','T2','T3','T4','FIMA'),[float(x) for x in re.search(r'^T0,T1,T2,T3,T4,FIMA=([\d.,]+)',s,re.M)[1].split(',')]));T.update(zip(('K1','K2','K3','K4'),[float(x) for x in re.search(r'^K1,K2,K3,K4=([\d.,]+)',s,re.M)[1].split(',')]));return T
def abre(arq,n=None):
    r=subprocess.run(['ffmpeg','-v','error','-i',arq]+(['-t',str(n)] if n else [])+['-ac','2','-ar',str(SR),'-f','s16le','-'],capture_output=True,check=True).stdout;return np.frombuffer(r,'<i2').astype('float32').reshape(-1,2)/32768
ativo=lambda x:db(x[np.abs(x)>.01])
def nivela(x,alvo,jan=.18): # segura os trechos que passam do volume da voz
    h=int(.02*SR);e=np.array([db(x[max(0,i-int(jan*SR)//2):i+int(jan*SR)//2]) for i in range(0,len(x),h)]);g=np.clip(alvo-e,-14,0);g=np.convolve(np.pad(g,4,'edge'),np.ones(9)/9,'valid');return x*(10**(np.interp(np.arange(len(x)),np.arange(len(g))*h,g)/20))[:,None].astype('float32')
def poe_em(x,y,t,g=1.):
    a=int(t*SR);m=min(len(y),len(x)-a);x[a:a+m]+=y[:m]*g
def abertura(o,rv,ponto,do=DO):
    """devolve o som de 0 até o fim da abertura (mais 1,5 s de sobra)"""
    T=tempos();e=Efeitos(o).monta([q for q in lista(T['T1'],T['T2'],T['T3'],T['T4'],T['FIMA'],T0=T['T0']) if not(do and q[1]=='tambor')],T['FIMA']+1.5,rv);x=np.zeros((int((do+T['FIMA']+1.5)*SR),2),'float32');poe_em(x,e,do)
    c=Efeitos(o).monta([[.03,'crepita',-24,{'d':round(do+T['FIMA'],2)}]],do+T['FIMA']+1.5,rv);poe_em(x,c,0)
    p=abre(ponto,do+T['T2']+.2);t=np.arange(len(p))/SR;g=10**((rv-0.5-ativo(p))/20)*np.interp(t,[0,do,do+.35,do+T['K1'],do+T['K1']+.35,do+T['T2']-.03,do+T['T2']+.10],[1,1,.74,.74,.44,.44,0]);p=nivela(p*(10**((rv-.5-ativo(p))/20)),rv-1.5)*(g/g[0])[:,None].astype('float32');p[:240]*=np.linspace(0,1,240)[:,None];poe_em(x,p,0)
    if do:q=TQ.Toque(o).monta(TQ.lista(do,T['T1'],T['T2']),do+T['T2']+1.3).astype('float32');q[-9600:]*=np.linspace(1,0,9600)[:,None];q=nivela(q*10**((rv+ATA-ativo(q[:int(do*SR)]))/20),rv+3.5,.10);poe_em(x,q,0) # atabaque
    f=o+'/som/chamado.json'
    if os.path.exists(f): # tambor, canto e efeitos abaixam enquanto ele geme
        i0=json.load(open(f)).get('gemido',{}).get('ini')
        if i0:t=np.arange(len(x))/SR-do;x*=(10**(-np.interp(t,[i0-.12,i0+.10,T['K1'],T['K1']+.25,T['K2']-.05,T['K2']+.03,T['T2']-.06,T['T2']+.02],[0,2.5,3,4,4,5,5,0])/20))[:,None].astype('float32')
    x=nivela(x,rv+2.5,.25);x.flags.writeable=True;global BASE;BASE=x.copy()
    if os.path.exists(f):
        J=json.load(open(f));v=abre(o+'/som/chamado.wav');poe_em(x,v,do+J['ini'],10**((rv-ativo(v))/20));k=J.get('gemido')
        if k:v=abre(o+'/som/gemido.wav');poe_em(x,v,do+k['ini'],10**((rv+k.get('ganho',0)-ativo(v))/20))
    x[-24000:]*=np.linspace(1,0,24000)[:,None];return x,do+T['FIMA']
