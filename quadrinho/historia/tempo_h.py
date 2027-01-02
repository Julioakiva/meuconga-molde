# tempos de "As feridas viraram pipoca" (história de domingo): falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','historia-prov')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','historia-prov-final.json')))['falas'];QUEM='OMOMOOOOOMOOOO'
K=float(os.environ.get('SILENCIO','.40'));INI=.10
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,4,0),(1,0,1,1.),(2,0,0,1.),(2,1,8,1.),(2,9,14,1.),(3,0,4,1.),(4,0,0,1.),(4,1,7,1.),(5,0,1,1.),(5,2,6,1.),(5,7,10,1.),(5,11,11,1.),(6,0,1,1.),(6,2,7,1.),(7,0,3,1.),(7,4,5,1.),(8,0,2,1.),(8,3,8,1.),(8,9,11,1.),(9,0,3,1.),(10,0,1,1.),(10,2,7,1.),(11,0,5,1.),(11,6,10,1.),(12,0,3,1.),(12,4,8,1.),(13,0,1,1.),(13,2,7,1.)]
# silêncios em segundos: os maiores são antes de "E soprou" e depois de "E viraram pipoca"
FIXO={(1,0):.34,(2,0):.30,(2,1):.34,(2,9):.16,(3,0):.40,(4,0):.46,(4,1):.44,(5,0):.56,(5,2):.34,(5,7):.16,(5,11):.26,(6,0):.50,(6,2):.36,(7,0):.66,(7,4):.95,(8,0):.50,(8,3):.40,(8,9):.46,(9,0):1.05,(10,0):.50,(10,2):.40,(11,0):.55,(11,6):.44,(12,0):.56,(12,4):.14,(13,0):.60,(13,2):.40}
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
D_=E(13)+2.25;N=round(D_*FPS);D=N/FPS
APERTA=W(12,3)-.02 # o dedo no botão
CENAS=[
    ('sozinho',0),               # ninguém quis dançar com ele (ele encolhido, a festa atrás)
    ('comquem',W(1)-.18),        # com quem?
    ('nome',W(2)-.18),           # Obaluaê.
    ('festa',W(2,1)-.18),        # conta a tradição que era festa dos Orixás
    ('porta',W(2,9)-.10),        # e ele ficou parado na porta
    ('porque',W(3)-.20),         # por que ele não entrava?
    ('vergonha',W(4)-.24),       # vergonha; o corpo dele era coberto de feridas (as brasas acendem)
    ('ogum',W(5)-.24),           # Ogum viu; fez uma roupa de palha
    ('veste',W(5,7)-.14),        # cobriu ele e disse: entra
    ('entrou',W(6)-.20),         # ele entrou
    ('longe',W(6,2)-.18),        # e mesmo assim, ninguém chegou perto
    ('iansa',W(7)-.30),          # até que Iansã foi (silêncio)
    ('soprou',W(7,4)-.16),       # e soprou
    ('palha',W(8)-.18),          # a palha subiu; as feridas pularam do corpo dele
    ('virou',W(8,9)-.16),        # e viraram pipoca (chuva branca no pátio inteiro)
    ('debaixo',W(9)-.24),        # e debaixo da palha?
    ('luz',W(10)-.22),           # só luz; era o mais bonito da festa
    ('dele',W(11)-.24),          # por isso a pipoca é dele
    ('sarou',W(11,6)-.18),       # é a ferida que sarou (a brasa vira pipoca)
    ('segue',W(12)-.22),         # segue o Meu Congá, que aqui ninguém dança sozinho
    ('voce',W(13)-.24),          # e você?
    ('fim',W(13,2)-.16),         # qual ferida sua já virou pipoca?
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
GOLPES=[(-9,0.),(999,0.)]
if __name__=='__main__':
    print('emendas ruins:',[e for e in EMENDA if max(e[5],e[6])>-30])
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
