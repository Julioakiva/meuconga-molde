# tempos de "Nível impossível", versão séria: falas e o segundo em que cada cena começa
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','jogo-serio')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','jogo-serio-final.json')))['falas'];QUEM='OROOROOROOOR'
K=float(os.environ.get('SILENCIO','.60'));INI=.08
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,1,0),(0,2,4,.34),(0,5,5,.40),(1,0,2,1.62),(2,0,0,.60),(2,1,3,.42),(2,4,6,.20),(3,0,1,.90),(4,0,2,1.52),(5,0,0,.56),(5,1,4,.40),(5,5,7,.44),(5,8,10,.44),(6,0,3,.80),(6,4,5,.70),(7,0,3,1.52),(7,4,5,.34),(8,0,2,.72),(8,3,4,.30),(9,0,4,.96),(9,5,5,.66),(10,0,3,.95),(10,4,7,.34),(11,0,1,.80),(11,2,3,.42)]
FIXO={(1,0):1.62,(4,0):1.52,(7,0):1.52,(10,0):.95} # o tempo de pensar não encolhe
PED=[];_fim=0;TODAS=[w for F in FALAS for w in F]
for n,(f,a,b,g) in enumerate(PEDA):
    p,q=FALAS[f][a][1],FALAS[f][b][2];ant=[w for w in TODAS if w[2]<=p+1e-6];pos=[w for w in TODAS if w[1]>=q-1e-6];t=INI if n==0 else _fim+FIXO.get((f,a),g*K)
    x0=max(0,p-(.05 if not ant else min(.05,(p-ant[-1][2])/2)));x1=q+(.18 if not pos else min(.12,(pos[0][1]-q)/2));PED.append((x0,x1,t-p));_fim=t+q-p
def T(a):
    for x,z,d in PED:
        if x<=a<=z:return a+d
    return min(((abs(a-(x+z)/2),a+d) for x,z,d in PED))[1]
def au(t):
    for x,z,d in PED:
        if x+d<=t<z+d:return t-d
    return None
W=lambda f,k=0:T(FALAS[f][k][1]+1e-4);E=lambda f,k=-1:T(FALAS[f][k][2]-1e-4)
PERGUNTA=E(11)+.36;D_=PERGUNTA+3.9;N=round(D_*FPS);D=N/FPS
CENAS=[
    ('abre',0),                 # nível impossível. de quem é?
    ('optcha',W(0,5)-.12),      # Optchá!
    ('pensa1',E(0)+.14),        # o vulto, e ele pensando: 3, 2, 1
    ('cigano',W(1)-.12),        # do povo Cigano!
    ('ciganos',W(2)-.14),       # isso. é um viva, cheio de alegria.
    ('oni',W(3)-.16),           # Oni Beijada!
    ('pensa2',E(3)+.14),        # 3, 2, 1
    ('seraere',W(4)-.12),       # é dos Erês?
    ('eres',W(5)-.14),          # é. dizem que quer dizer:
    ('dois',W(5,5)-.14),        # ele é dois. como os gêmeos.
    ('quase',W(6)-.20),         # essa quase ninguém sabe:
    ('obax',W(6,4)-.14),        # Obá xirê!
    ('pensa3',E(6)+.14),        # 3, 2, 1
    ('naosei',W(7)-.12),        # essa eu não sei… me ensina?
    ('oba',W(8)-.30),           # é de Obá, a guerreira: a luz chega nela
    ('ultima',W(9)-.24),        # a última é com você:
    ('xetrua',W(9,5)-.14),      # Xetruá!
    ('sertao',E(9)+.22),        # ele vem do sertão, de laço na mão
    ('eusei',W(11)-.14),        # eu sei! e você?
    ('fim',PERGUNTA),           # Xetruá: de quem é?
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
CHAMA={'optcha':W(0,5),'oni':W(3),'obax':W(6,4),'xetrua':W(9,5)} # quando ele diz cada saudação
CONTA={n:[C[n]+(C[z]-C[n])*k/3 for k in range(3)] for n,z in(('pensa1','cigano'),('pensa2','seraere'),('pensa3','naosei'))} # 3, 2, 1
LUZ_=W(8)-.10 # a luz começa a subir em Obá
GOLPES=[(-9,0.)]+[(v-.02,1.) for v in CHAMA.values()]+[(999,0.)]
if __name__=='__main__':
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
