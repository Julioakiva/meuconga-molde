# tempos de "5 erros na virada": falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','erros-virada')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','erros-virada-final.json')))['falas'];QUEM='MOMOMOMOMOMOMOMOMO'
K=float(os.environ.get('SILENCIO','.50'));INI=.08
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,3,0),(1,0,1,.36),(1,2,3,.26),(2,0,0,.34),(3,0,1,.50),(3,2,2,.40),(4,0,4,.52),(5,0,2,.44),(5,3,3,.44),(6,0,2,.54),(7,0,3,.46),(8,0,3,.70),(9,0,0,.44),(9,1,4,.34),(10,0,2,.60),(11,0,3,.46),(11,4,6,.10),(12,0,2,.64),(13,0,4,.52),(14,0,6,.50),(15,0,3,1.35),(15,4,7,.50),(16,0,0,2.10),(17,0,5,.50)]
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
PERGUNTA=E(17)+.34;D_=PERGUNTA+3.6;N=round(D_*FPS);D=N/FPS
APERTA=E(11)+.10;RI=E(15)+.10;TROCA=W(5,3)-.04;LIXO=W(3,2)+.10;PORTA=W(15)-.72
CENAS=[
    ('abre',0),                # tô pronta pra virada!
    ('nada',W(1)-.12),         # tá nada. cinco erros.
    ('cinco',W(2)-.10),        # cinco?!
    ('copo',W(3)-.14),         # copo trincado?
    ('lixo',W(3,2)-.10),       # lixo.
    ('ceia',W(4)-.14),         # e o frango da ceia?!
    ('cisca',W(5)-.14),        # cisca pra trás.
    ('troca',W(5,3)-.12),      # troca.
    ('velas',W(6)-.14),        # prometi sete velas!
    ('janeiro',W(7)-.14),      # pagou as de janeiro?
    ('postei',W(8)-.14),       # já postei meus planos!
    ('apaga',W(9)-.12),        # apaga.
    ('conta',W(9,1)-.12),      # conta quando der certo.
    ('quinto',W(10)-.14),      # e o quinto?
    ('segue',W(11)-.14),       # segue o Meu Congá, que eu conto.
    ('seguindo',W(12)-.12),    # já tô seguindo!
    ('todos',W(13)-.14),       # o quinto todo mundo faz.
    ('oi',W(14)-.14),          # é só um oi pro meu ex!
    ('tranca',PORTA),          # silêncio: a chave vira no cadeado
    ('porta',W(15)-.12),       # Exu fechou essa porta.
    ('abrir',W(15,4)-.16),     # vai abrir de novo? e a risada dele
    ('apaguei',W(16)-.16),     # apaguei!
    ('manda',W(17)-.14),       # manda pra quem faz o cinco!
    ('fim',PERGUNTA),          # os cinco na lista e a pergunta
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));GOLPES=[(-9,0.),(999,0.)];assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
if __name__=='__main__':
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
