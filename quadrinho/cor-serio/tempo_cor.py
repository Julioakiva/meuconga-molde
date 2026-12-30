# tempos de "Que cor eu uso na virada?" (versão séria: do que o seu ano precisa?): falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','cor-seria')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','cor-seria-final.json')))['falas'];QUEM='MOOOOOOOMOOO'
K=float(os.environ.get('SILENCIO','.50'));INI=.08
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,5,0),(1,0,5,.70)]+[q for f in range(2,8) for v in [(0,0,1,1,2,4) if f!=4 else (0,2,3,3,4,6)] for q in ((f,v[0],v[1],1.06),(f,v[2],v[3],.60),(f,v[4],v[5],.40))]+[(8,0,2,1.30),(9,0,3,1.30),(9,4,6,.44),(10,0,5,1.40),(10,6,8,.70),(11,0,11,1.40),(11,12,15,.70)]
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
PERGUNTA=E(11)+.30;D_=PERGUNTA+5.0;N=round(D_*FPS);D=N/FPS
CENAS=[
    ('abre',0),                # que cor eu uso na virada?
    ('ano',W(1)-.18),          # do que o seu ano precisa?
    ('paz',W(2)-.20),          # paz? branco.
    ('oxala',W(2,2)-.30),      # é de Oxalá.
    ('amor',W(3)-.20),         # amor? dourado.
    ('oxum',W(3,2)-.30),       # é de Oxum.
    ('colo',W(4)-.20),         # colo de mãe? azul-claro.
    ('iemanja',W(4,4)-.30),    # é de Iemanjá.
    ('coragem',W(5)-.20),      # coragem? vermelho.
    ('ogum',W(5,2)-.30),       # é de Ogum.
    ('fartura',W(6)-.20),      # fartura? verde.
    ('oxossi',W(6,2)-.30),     # é de Oxóssi.
    ('justica',W(7)-.20),      # justiça? marrom.
    ('xango',W(7,2)-.30),      # é de Xangô.
    ('preto',W(8)-.22),        # e preto, pode?
    ('exu_',W(9)-.42),         # preto é de Exu,
    ('caminho',W(9,4)-.10),    # que abre caminho.
    ('casas',W(10)-.22),       # cada casa tem as suas cores.
    ('fe',W(10,6)-.16),        # vai com fé.
    ('sua',W(11)-.22),         # e você, do que precisa em 2027?
    ('conto',W(11,12)-.14),    # comenta a sua cor.
    ('fim',PERGUNTA),          # a tabela das cores
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));GOLPES=[(-9,0.),(999,0.)];assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
if __name__=='__main__':
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
