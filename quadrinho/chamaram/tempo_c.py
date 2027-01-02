# tempos de "Chamaram meu nome!" (domingo 3/1, 10h): falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','chamaram-v')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','chamaram-v-final.json')))['falas'];QUEM='TMTMOMOOOOO'
K=float(os.environ.get('SILENCIO','.30'));INI=.10
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,0,0),(1,0,2,1.),(2,0,0,1.),(2,1,1,1.),(3,0,0,1.),(3,1,2,1.),(4,0,1,1.),(5,0,1,1.),(6,0,4,1.),(6,5,8,1.),(6,9,10,1.),(7,0,1,1.),(7,2,6,1.),(7,7,10,1.),(8,0,3,1.),(8,4,7,1.),(9,0,4,1.),(9,5,8,1.),(10,0,1,1.),(10,2,2,1.)]
# silêncios em segundos: o maior é antes de "Você respondeu?"; outro antes de "Ou a mediunidade acordando"
FIXO={(1,0):.14,(2,0):.20,(2,1):.14,(3,0):.14,(3,1):.12,(4,0):.52,(5,0):.26,(6,0):.28,(6,5):.16,(6,9):.18,(7,0):.30,(7,2):.18,(7,7):.28,(8,0):.34,(8,4):.10,(9,0):.32,(9,5):.12,(10,0):.34,(10,2):.22}
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import corte_limpo as _CL;EMENDA=[];PED=_CL.pedacos(FALAS,PEDA,FIXO,K,INI,AUD,EMENDA) # corta só no silêncio
def T(a):
    for x,z,d in PED:
        if x<=a<=z:return a+d
    return min(((abs(a-(x+z)/2),a+d) for x,z,d in PED))[1]
def au(t):
    for x,z,d in PED:
        if x+d<=t<z+d:return t-d
    return None
W=lambda f,k=0:T(FALAS[f][k][1]+1e-4);E=lambda f,k=-1:T(FALAS[f][k][2]-1e-4)
D_=E(10)+1.35;N=round(D_*FPS);D=N/FPS
APERTA=W(9,5)-.02 # o dedo no botão verde: atende
CENAS=[
    ('ana',0),                   # Ana… (ela escuta; o nome chega pelo ar, como um fio de luz)
    ('mae',W(1)-.06),            # mãe, me chamou?
    ('nao',W(2)-.16),            # eu? não. (a voz vem da porta acesa, no fim do corredor)
    ('quem',W(3)-.14),           # então… quem foi?
    ('respondeu',W(4)-.44),      # silêncio; você respondeu?
    ('podia',W(5)-.18),          # não podia?
    ('nigeria',W(6)-.20),        # na Nigéria, as mães ensinam
    ('primeiro',W(6,5)-.12),     # primeiro vê quem chamou (o dedo nos lábios)
    ('depois',W(6,9)-.12),       # depois responde
    ('calma',W(7)-.22),          # mas calma
    ('sono',W(7,2)-.14),         # pode ser o sono chegando (os olhos fecham)
    ('desperta',W(7,7)-.20),     # ou a mediunidade acordando (os olhos abrem, e o corredor é luz)
    ('prece',W(8)-.24),          # faz a sua prece
    ('terreiro',W(8,4)-.09),     # e conta no terreiro
    ('chamado',W(9)-.24),        # esse chamado você pode atender
    ('segue',W(9,5)-.10),        # segue o Meu Congá!
    ('voce',W(10)-.22),          # e você?
    ('fim',W(10,2)-.14),         # respondeu? (o nome volta pelo ar e emenda com o começo)
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
GOLPES=[(-9,0.),(999,0.)]
if __name__=='__main__':
    print('emendas ruins:',[e for e in EMENDA if max(e[5],e[6])>-30])
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
