# tempos de "Moro longe do mar! E agora, Iemanjá?": falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','longe-do-mar')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','longe-do-mar-final.json')))['falas'];QUEM='MOMOMOMOMOMMO'
K=float(os.environ.get('SILENCIO','.50'));INI=.08
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,4,0),(1,0,1,.40),(2,0,2,.50),(2,3,5,.36),(3,0,4,.40),(4,0,4,.60),(5,0,3,.90),(6,0,5,.70),(7,0,3,.50),(7,4,6,.44),(7,7,9,.44),(8,0,1,.50),(9,0,3,.60),(9,4,8,.36),(10,0,2,1.50),(10,3,7,.50),(11,0,3,3.60),(12,0,1,.90),(12,2,9,.90)]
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
PERGUNTA=E(12)+.30;D_=PERGUNTA+3.7;N=round(D_*FPS);D=N/FPS
SOBE=E(10)+.42 # a ondinha começa a subir dentro do copo
CENAS=[
    ('abre',0),                # pulei sete ondas na bacia!
    ('bacia',W(1)-.12),        # na bacia?!
    ('minas',W(2)-.12),        # moro em Minas!
    ('cade',W(2,3)-.12),       # cadê o mar?!
    ('molhou',W(3)-.12),       # molhou a sala toda, moço.
    ('escuta',W(4)-.14),       # e Iemanjá me escuta daqui?
    ('longe',W(5)-.40),        # mãe escuta de longe.
    ('faco',W(6)-.14),         # e o que eu faço, então?
    ('copo',W(7)-.14),         # um copo de água.
    ('flor',W(7,4)-.12),       # uma flor branca.
    ('conversa',W(7,7)-.12),   # e uma conversa.
    ('soisso',W(8)-.12),       # só isso?!
    ('coracao',W(9)-.14),      # ela olha o coração,
    ('onda',W(9,4)-.12),       # não o tamanho da onda.
    ('odoya',W(10)-.55),       # odoyá, minha mãe!
    ('olha',W(10,3)-.14),      # olha eu aqui em Minas!
    ('sobe',SOBE-.30),         # silêncio: a ondinha sobe no copo
    ('fez',W(11)-.12),         # o copo fez onda!
    ('ouviu',W(12)-.20),       # ela ouviu.
    ('voce',W(12,2)-.14),      # e você, fala com ela de que cidade?
    ('fim',PERGUNTA),          # a pergunta na tela
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));GOLPES=[(-9,0.),(999,0.)];assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
if __name__=='__main__':
    print('duração',round(D,2),'quadros',N,'sobe',round(SOBE,2))
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
