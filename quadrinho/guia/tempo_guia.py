# tempos de "É a guia ou é o guia?": falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','guia-prov')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','guia-prov-final.json')))['falas'];QUEM='TOOTOOTOTOOOO'
K=float(os.environ.get('SILENCIO','.40'));INI=.10
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,2,0),(0,3,6,.8),(1,0,2,1.),(1,3,7,1.),(1,8,14,1.),(2,0,5,1.2),(3,0,2,1.2),(4,0,5,1.),(5,0,5,1.2),(5,6,6,.6),(6,0,1,1.4),(7,0,2,1.),(7,3,7,1.),(7,8,13,1.),(8,0,1,1.6),(9,0,3,3.),(10,0,4,1.2),(11,0,5,1.3),(11,6,9,.7),(11,10,12,1.4),(12,0,3,1.6)]
# silêncios em segundos: o maior é depois de "E Exu?"
FIXO={(0,3):.26,(1,0):.34,(1,3):.34,(1,8):.40,(2,0):.42,(3,0):.40,(4,0):.34,(5,0):.46,(5,6):.16,(6,0):.62,(7,0):.32,(7,3):.40,(7,8):.44,(8,0):.62,(9,0):1.15,(10,0):.52,(11,0):.62,(11,6):.20,(11,10):.62,(12,0):.70}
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
D_=E(12)+2.9;N=round(D_*FPS);D=N/FPS
APERTA=W(5,6)+.12 # o dedo no botão
CENAS=[
    ('abre',0),                  # é a guia?
    ('ouo',W(0,3)-.12),          # ou é o guia?
    ('dois',W(1)-.18),           # os dois existem!
    ('colar',W(1,3)-.16),        # a guia é o colar (as contas entram uma por uma)
    ('caminha',W(1,8)-.18),      # o guia é quem caminha com você
    ('nome',W(2)-.18),           # e ela ganhou o nome dele
    ('conga',W(3)-.20),          # e o congá?
    ('altar',W(4)-.18),          # congá é o altar do terreiro (acende no escuro)
    ('segue',W(5)-.18),          # e o Meu Congá é aqui. Segue!
    ('ponto',W(6)-.24),          # e ponto?
    ('sao2',W(7)-.16),           # também são dois
    ('cantado',W(7,3)-.16),      # o cantado chama a entidade
    ('riscado',W(7,8)-.18),      # o riscado é a assinatura dela
    ('exu',W(8)-.28),            # e Exu?
    ('calou',E(8)+.16),          # silêncio
    ('exu2',W(9)-.16),           # Exu também são dois
    ('orixa',W(10)-.18),         # um é Orixá, o mensageiro
    ('terra',W(11)-.18),         # o outro já viveu na Terra, como eu e você
    ('guardiao',W(11,10)-.18),   # hoje, é guardião
    ('fim',W(12)-.26),           # qual dessas você confundia?
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
GOLPES=[(-9,0.),(999,0.)]
if __name__=='__main__':
    print('emendas ruins:',[e for e in EMENDA if max(e[5],e[6])>-30])
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
