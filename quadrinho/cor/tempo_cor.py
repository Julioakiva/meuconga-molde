# tempos de "Que cor eu uso na virada?": falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','cor-da-virada')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','cor-da-virada-final.json')))['falas'];QUEM='MOMOMOMOMOMOO'
K=float(os.environ.get('SILENCIO','.50'));INI=.08
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,5,0),(1,0,4,.24),(2,0,0,.40),(2,1,2,.22),(3,0,2,.36),(3,3,6,.20),(4,0,0,.60),(4,1,3,.24),(5,0,2,.36),(5,3,6,.30),(6,0,1,.70),(6,2,3,.26),(7,0,0,.60),(7,1,3,1.30),(7,4,6,.24),(8,0,1,.80),(9,0,3,.50),(9,4,4,.44),(10,0,5,1.40),(11,0,2,.60),(11,3,6,.56),(12,0,6,.80),(12,7,11,.40)]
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
PERGUNTA=E(12)+.28;D_=PERGUNTA+3.6;N=round(D_*FPS);D=N/FPS
CENAS=[
    ('abre',0),                # que cor eu uso na virada?!
    ('dono',W(1)-.12),         # cada cor tem dono, moça!
    ('dourado',W(2)-.12),      # dourado! quero dinheiro!
    ('oxum',W(3)-.14),         # é de Oxum,
    ('ouro',W(3,3)-.10),       # a dona do ouro!
    ('rosa',W(4)-.14),         # rosa! quero um amor!
    ('eres',W(5)-.12),         # é dos Erês!
    ('bagunca',W(5,3)-.12),    # vai ganhar é bagunça!
    ('preto',W(6)-.14),        # preto não! dá azar!
    ('azar',W(7)-.14),         # azar? (silêncio)
    ('exu_',W(7,1)-.14),       # é de Exu,
    ('caminho',W(7,4)-.10),    # que abre caminho!
    ('oncinha',W(8)-.14),      # e oncinha?!
    ('tia',W(9)-.14),          # oncinha é da sua… tia!
    ('passado',W(10)-.14),     # e a roupa do ano passado?
    ('lava',W(11)-.14),        # lava e agradece.
    ('etiqueta',W(11,3)-.14),  # Orixá não olha etiqueta.
    ('sua',W(12)-.16),         # e a sua cor, de quem é?
    ('conto',W(12,7)-.12),     # comenta, que eu te conto!
    ('fim',PERGUNTA),          # a pergunta na tela
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));GOLPES=[(-9,0.),(999,0.)];assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
if __name__=='__main__':
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
