# tempos de "Moro longe do mar. Iemanjá me escuta daqui?" (versão séria, sem as piadas): falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','mar-serio')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','mar-serio-final.json')))['falas'];QUEM='MOMOOMO'
K=float(os.environ.get('SILENCIO','.50'));INI=.08
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,3,0),(0,4,7,.70),(1,0,3,1.70),(2,0,5,1.10),(3,0,3,.80),(3,4,6,.70),(3,7,9,.70),(4,0,3,1.30),(4,4,8,.60),(5,0,2,2.40),(5,3,7,.80),(6,0,1,6.60),(6,2,9,1.40)]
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
PERGUNTA=E(6)+.34;D_=PERGUNTA+3.9;N=round(D_*FPS);D=N/FPS
SOBE=E(5)+.50 # a ondinha começa a subir dentro do copo
CENAS=[
    ('abre',0),                # moro longe do mar.
    ('escuta',W(0,4)-.16),     # Iemanjá me escuta daqui?
    ('longe',W(1)-.62),        # (silêncio) mãe escuta de longe.
    ('faco',W(2)-.20),         # e o que eu faço, então?
    ('copo',W(3)-.20),         # um copo de água.
    ('flor',W(3,4)-.16),       # uma flor branca.
    ('conversa',W(3,7)-.16),   # e uma conversa.
    ('coracao',W(4)-.30),      # ela olha o coração,
    ('onda',W(4,4)-.14),       # não o tamanho da onda.
    ('odoya',W(5)-.80),        # odoyá, minha mãe!
    ('olha',W(5,3)-.18),       # olha eu aqui em Minas!
    ('sobe',SOBE-.34),         # silêncio: a ondinha sobe no copo
    ('viu',SOBE+1.36),         # silêncio: ele vê
    ('ouviu',W(6)-.34),        # ela ouviu.
    ('voce',W(6,2)-.16),       # e você, fala com ela de que cidade?
    ('fim',PERGUNTA),          # a pergunta na tela
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));GOLPES=[(-9,0.),(999,0.)];assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
if __name__=='__main__':
    print('duração',round(D,2),'quadros',N,'sobe',round(SOBE,2))
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
