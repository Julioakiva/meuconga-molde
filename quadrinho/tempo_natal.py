# tempos do vídeo de Natal: as falas, os silêncios e o segundo em que cada cena começa (a imagem e o som usam os mesmos números)
import json,os,sys
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
# ---------- tempo: as falas gravadas, com respiro novo entre algumas palavras ----------
FALAS=json.load(open(o+'/tempo/natal-palavras.json'))['falas'];QUEM='MZMZZMZZZZZ';INI=.05
RESP={(0,9):.20,(1,2):.26,(1,8):.17,(2,4):.20,(2,16):.62,(3,3):.46,(4,4):.26,(4,8):1.30,(5,4):.22,(6,0):.24,(6,5):.34,(7,4):.18,(7,9):.52,(7,12):.95,(8,2):.24,(8,11):.55,(9,3):.32,(10,1):.24,(10,6):.28,(10,8):.24} # (fala, palavra): segundos de silêncio depois dela
_P=[(f,k,*w[1:]) for f,F in enumerate(FALAS) for k,w in enumerate(F)];PED=[];_a0=_P[0][2]-.05;_off=INI-_P[0][2]
for q,(f,k,a,b) in enumerate(_P):
    if q+1==len(_P):PED.append((_a0,b+.18,_off))
    elif (f,k) in RESP:
        c=_P[q+1][2];g=c-b;PED.append((_a0,b+min(.12,g/2),_off));_a0=c-min(.05,g/2);_off+=RESP[f,k]-g
def T(a):
    for x,z,d in PED:
        if a<z:return max(a,x)+d
    return a+PED[-1][2]
def au(t):
    for x,z,d in PED:
        if x+d<=t<z+d:return t-d
    return None
def _k(f,k):
    if isinstance(k,int):return FALAS[f][k]
    n=0
    if isinstance(k,tuple):k,n=k
    return [p for p in FALAS[f] if p[0].lower().startswith(k.lower())][n]
W=lambda f,k:T(_k(f,k)[1]+1e-6);E=lambda f,k=-1:T(_k(f,k)[2]-1e-6)
FIM=E(10)+1.15;N=round(FIM*FPS);D=N/FPS
CENAS=[
    ('grito',0),
    ('fora',W(0,'Minha')-.06),
    ('minhafilha',W(1,0)-.10),
    ('oquefoi',W(1,'o')-.08),
    ('semnatal',W(2,0)-.10),
    ('grupo',W(2,('que',1))-.08),
    ('trancada',W(2,('e',1))-.07),
    ('arabanada',E(2)+.12),
    ('maldade',W(3,'foi')-.10),
    ('quem',W(4,0)-.16),
    ('noalto',W(4,'no')-.12),
    ('ejesus',W(5,0)-.14),
    ('aqui1',W(6,0)-.12),
    ('oxala',W(6,'atende')-.10),
    ('casatia',W(7,0)-.18),
    ('visita',W(7,('ele',0))-.10),
    ('aqui2',W(7,'Aqui')-.18),
    ('mora',W(7,('ele',1))-.12),
    ('abraco',W(8,0)-.16),
    ('aniver',W(8,('o',0))-.10),
    ('traz',E(8)+.16),
    ('evoce',W(10,0)-.16),
    ('contaaqui',W(10,'Conta')-.10),
    ('feliz',W(10,('e',1))-.10),
]
NOMES=[n for n,_ in CENAS];CORT=[float(a) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT))
MSG=[W(2,'macumbeiro')-.04,W(2,('que',1))-.03,W(2,'acredita')+.06];PISZ=E(9)+.02 # mensagens da tia; piscada do Seu Zé
