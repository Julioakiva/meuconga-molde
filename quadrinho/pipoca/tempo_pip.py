# tempos de "Levei pipoca pro Orixá errado!": falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','pipoca-prov')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','pipoca-prov-final.json')))['falas'];QUEM='MOMOMOOOMOMOMMOO'
K=float(os.environ.get('SILENCIO','.40'));INI=.10
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,4,0),(1,0,3,1.),(2,0,1,1.),(3,0,3,1.),(3,4,6,1.),(4,0,5,1.2),(5,0,1,3.4),(5,2,5,1.2),(6,0,6,1.6),(6,7,10,1.),(7,0,2,1.2),(7,3,4,1.2),(8,0,0,2.),(9,0,0,2.),(10,0,0,2.),(11,0,0,2.),(12,0,0,2.),(13,0,5,2.2),(14,0,4,1.3),(14,5,11,2.2),(15,0,3,2.),(15,4,5,1.)]
# silêncios em segundos: o maior é depois de "E a pipoca é de quem?"; na rodada rápida sobra um tempinho para a pessoa responder antes
FIXO={(1,0):.24,(2,0):.30,(3,0):.36,(3,4):.30,(4,0):.42,(5,0):1.20,(5,2):.38,(6,0):.56,(6,7):.22,(7,0):.40,(7,3):.36,(8,0):.74,(9,0):.68,(10,0):.70,(11,0):.68,(12,0):.66,(13,0):.72,(14,0):.42,(14,5):.86,(15,0):.76,(15,4):.34}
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
D_=E(15)+2.15;N=round(D_*FPS);D=N/FPS
APERTA=W(6,8)-.02 # o dedo no botão
CENAS=[
    ('abre',0),                  # levei pipoca pro Orixá errado! (rosto, tigela e placa)
    ('quem',W(1)-.18),           # pra quem você levou?
    ('xango',W(2)-.20),          # pra Xangô (tempestade)
    ('quiabo',W(3)-.20),         # pra Xangô é quiabo; é o amalá (o céu abre)
    ('dequem',W(4)-.20),         # e a pipoca é de quem?
    ('calou',E(4)+.16),          # silêncio: a aldeia cinza, o vulto de palha
    ('obaluae',W(5)-.18),        # de Obaluaê: a pipoca estoura e a aldeia fica dourada; o senhor da cura
    ('domingo',W(6)-.26),        # domingo eu conto a história da pipoca (noite, pipoca vira estrela)
    ('segue',W(6,7)-.14),        # segue o Meu Congá!
    ('rapido',W(7)-.20),         # agora responde rápido (três pratos no escuro)
    ('canjica',W(7,3)-.20),      # canjica branca?
    ('oxala',W(8)-.12),          # Oxalá!
    ('acaraje',W(9)-.22),        # acarajé?
    ('iansa',W(10)-.12),         # Iansã!
    ('feijoada',W(11)-.22),      # feijoada?
    ('ogum',W(12)-.12),          # Ogum!
    ('errar',W(13)-.24),         # e se eu errar de novo?
    ('prato',W(14)-.22),         # o prato a gente aprende (os cinco pratos com os nomes)
    ('respeito',W(14,5)-.50),    # o respeito a gente traz de casa (ela entrega a pipoca)
    ('fim',W(15)-.34),           # e por que pipoca? você sabe?
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
GOLPES=[(-9,0.),(999,0.)]
if __name__=='__main__':
    print('emendas ruins:',[e for e in EMENDA if max(e[5],e[6])>-30])
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
