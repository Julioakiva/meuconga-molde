# tempos de "Não guarda a árvore ainda!" (segunda 4/1, 10h): falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','reis-v')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','reis-v-final.json')))['falas'];QUEM='OROOOROOOO'
K=float(os.environ.get('SILENCIO','.30'));INI=.06
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,4,0),(1,0,3,1.),(2,0,0,1.),(2,1,4,1.),(3,0,2,1.),(3,3,5,1.),(3,6,6,1.),(3,7,7,1.),(3,8,9,1.),(4,0,2,1.),(5,0,3,1.),(6,0,1,1.),(6,2,4,1.),(6,5,7,1.),(6,8,9,1.),(7,0,4,1.),(7,5,11,1.),(8,0,3,1.),(8,4,8,1.),(9,0,3,1.),(9,4,5,1.)]
# silêncios em segundos: o maior é o das três batidas na porta
FIXO={(1,0):.14,(2,0):.18,(2,1):.14,(3,0):1.24,(3,3):.12,(3,6):.20,(3,7):.12,(3,8):.12,(4,0):.28,(5,0):.22,(6,0):.22,(6,2):.10,(6,5):.12,(6,8):.12,(7,0):.32,(7,5):.14,(8,0):.28,(8,4):.08,(9,0):.26,(9,4):.14}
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
D_=E(9)+1.16;N=round(D_*FPS);D=N/FPS
BATE=[E(2)+.16+.25*k for k in range(3)] # as três batidas na porta
ABRE=BATE[2]+.30 # a porta começa a abrir
APERTA=W(8,5)-.02 # o dedo no "seguir"
CENAS=[
    ('para',0),                  # não guarda a árvore ainda! (o rapaz para com o enfeite na mão)
    ('passou',W(1)-.10),         # o Natal já passou!
    ('oga',W(2)-.14),            # passou.
    ('falta',W(2,1)-.10),        # mas falta chegar visita
    ('bate',BATE[0]-.10),        # toc, toc, toc
    ('abre',ABRE-.04),           # seis de janeiro: a porta abre, e entra luz
    ('reis',W(3,3)-.10),         # Dia de Reis
    ('ouro',W(3,6)-.12),         # ouro
    ('incenso',W(3,7)-.10),      # incenso
    ('mirra',W(3,8)-.12),        # e mirra
    ('cheiro',W(4)-.18),         # conhece esse cheiro?
    ('defuma',W(5)-.16),         # é o da defumação!
    ('dia',W(6)-.18),            # nesse dia
    ('guarda',W(6,2)-.08),       # guarda a árvore
    ('casa',W(6,5)-.10),         # defuma a casa
    ('fala',W(6,8)-.10),         # e fala:
    ('verso',W(7)-.24),          # eu defumo a minha casa
    ('mal',W(7,5)-.12),          # pro mal sair
    ('feliz',W(7,8)-.06),        # e a felicidade entrar
    ('salva',W(8)-.22),          # salva pro dia seis
    ('segue',W(8,4)-.08),        # e segue o Meu Congá!
    ('arvore',W(9)-.20),         # e a sua árvore?
    ('guardou',W(9,4)-.12),      # já guardou? (a mesma pose do começo: o vídeo recomeça)
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
GOLPES=[(-9,0.),(999,0.)]
if __name__=='__main__':
    print('emendas ruins:',[e for e in EMENDA if max(e[5],e[6])>-30])
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
