# tempos de "A primeira palavra de 2027": falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','primeira-palavra')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','primeira-palavra-final.json')))['falas'];QUEM='ROROROROROROROR'[:14]
K=float(os.environ.get('SILENCIO','.50'));INI=.08
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,0,0),(0,1,1,.12),(0,2,2,.12),(0,3,3,.20),(1,0,0,.04),(2,0,2,1.90),(2,3,4,.30),(3,0,7,.50),(4,0,2,.44),(5,0,4,.60),(5,5,6,.56),(6,0,0,.44),(7,0,4,.54),(8,0,4,.54),(9,0,3,.50),(9,4,5,.50),(10,0,0,1.70),(10,1,1,.16),(11,0,1,4.20),(11,2,3,.40),(12,0,0,.90),(12,1,3,.60),(13,0,4,1.90),(13,5,7,.24)]
PED=[];_fim=0;TODAS=[w for F in FALAS for w in F]
for n,(f,a,b,g) in enumerate(PEDA):
    p,q=FALAS[f][a][1],FALAS[f][b][2];ant=[w for w in TODAS if w[2]<=p+1e-6];pos=[w for w in TODAS if w[1]>=q-1e-6];t=INI if n==0 else _fim+g*K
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
PERGUNTA=E(13)+.30;D_=PERGUNTA+3.5;N=round(D_*FPS);D=N/FPS
CLEC=E(10)+.42;ABRE=CLEC+.42 # o cadeado solta; o portão abre
CENAS=[
    ('abre',0),                # três, dois, um!
    ('feliz',W(0,3)-.08),      # Feliz…
    ('espera',W(1)-.06),       # espera!
    ('para',E(1)+.10),         # tudo parado no ar: a palavra cai no chão
    ('oque',W(2)-.12),         # esperar o quê?!
    ('meia',W(2,3)-.10),       # é meia-noite!
    ('naoe',W(3)-.14),         # a primeira palavra do ano não é essa.
    ('qual',W(4)-.12),         # e qual é?
    ('portao',W(5)-.14),       # a virada é um portão.
    ('quem',W(5,5)-.14),       # quem abre?
    ('exu_',W(6)-.12),         # Exu!
    ('fala',W(7)-.14),         # então fala com ele primeiro.
    ('mae',W(8)-.14),          # antes de abraçar minha mãe?!
    ('uma',W(9)-.14),          # é uma palavra só.
    ('ela',W(9,4)-.12),        # ela espera.
    ('quieto',E(9)+.12),       # silêncio: ele fecha os olhos
    ('laroie',W(10)-.10),      # Laroiê, Exu!
    ('clec',CLEC-.16),         # o cadeado solta
    ('luz',ABRE-.04),          # o portão abre
    ('passa',W(11)-.14),       # agora, sim. pode passar.
    ('mamae',W(12)-.16),       # mãe!
    ('novo',W(12,1)-.12),      # feliz ano novo!
    ('sua',W(13)-.16),         # e a sua primeira palavra, qual vai ser?
    ('fim',PERGUNTA),          # a pergunta na tela
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));GOLPES=[(-9,0.),(999,0.)];assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
if __name__=='__main__':
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
