# tempos de "Banho da virada": falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','banho-virada')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','banho-virada-final.json')))['falas'];QUEM='VVMVVVVMVVVV'
K=float(os.environ.get('SILENCIO','.80'));INI=.10
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,5,0),(0,6,12,.36),(1,0,5,.44),(1,6,6,.44),(1,7,10,.24),(2,0,6,.44),(3,0,0,.40),(3,1,2,.12),(3,3,4,.40),(4,0,0,.56),(4,1,5,.26),(5,0,0,.52),(5,1,3,.26),(5,4,4,.34),(5,5,9,.42),(6,0,0,.62),(6,1,1,.26),(6,2,3,.34),(6,4,9,.36),(7,0,2,.40),(8,0,2,.46),(8,3,7,.42),(9,0,0,.52),(9,1,5,.26),(10,0,0,.52),(10,1,5,.28),(10,6,7,.34),(11,0,8,.56)]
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
PERGUNTA=E(11)+.40;D_=PERGUNTA+4.3;N=round(D_*FPS);D=N/FPS
XIS=W(0,10)+.02;APAGA=W(5,4)+.10;TAMPA=W(5,9)+.04
CENAS=[
    ('abre',0),                      # vai pra praia no dia primeiro?
    ('nada',W(0,6)-.12),             # nada de banho de arruda na virada
    ('queima',W(1)-.16),             # arruda com sol queima a pele
    ('mancha',W(1,6)-.12),           # mancha, e dá até bolha
    ('ervas',W(2)-.14),              # e que ervas eu posso usar, vô?
    ('boas',W(3)-.14),               # alecrim e manjericão
    ('assim',W(3,3)-.14),            # faz assim
    ('um',W(4)-.16),                 # banho normal
    ('dois',W(5)-.16),               # ferve a água, desliga
    ('tampa',W(5,5)-.14),            # põe as ervas e tampa
    ('coa',W(6)-.16),                # coa, espera amornar
    ('joga',W(6,4)-.14),             # do pescoço pra baixo
    ('cabeca',W(7)-.14),             # e na cabeça?
    ('sagrada',W(8)-.16),            # cabeça é sagrada
    ('casa',W(8,3)-.16),             # só com o seu terreiro
    ('quatro',W(9)-.16),             # deixa o corpo secar sozinho
    ('cinco',W(10)-.16),             # devolve as folhas pra terra
    ('agradece',W(10,6)-.14),        # e agradece
    ('manda',W(11)-.18),             # manda pra quem vai passar a virada na praia
    ('fim',PERGUNTA),                # a receita inteira na tela e a pergunta
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
if __name__=='__main__':
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
