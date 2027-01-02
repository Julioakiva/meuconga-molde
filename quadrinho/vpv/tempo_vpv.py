# tempos de "Você é um Preto-Velho": falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','vpv-prov')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','vpv-prov-final.json')))['falas'];QUEM='OOPOOOOOOOMOVOPO'
K=float(os.environ.get('SILENCIO','.40'));INI=.10
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,3,0),(1,0,6,1.5),(2,0,2,.8),(3,0,9,1.2),(4,0,5,1.4),(4,6,7,1.),(4,8,9,1.),(4,10,12,1.),(5,0,5,2.),(6,0,2,2.8),(6,3,5,1.),(6,6,7,1.),(7,0,2,1.8),(7,3,5,.8),(7,6,9,.8),(7,10,10,1.),(8,0,2,5.),(8,3,5,.8),(9,0,3,1.5),(9,4,6,.5),(10,0,4,1.5),(11,0,3,2.),(11,4,7,1.1),(11,8,10,.8),(12,0,0,2.8),(12,1,5,1.),(13,0,3,2.4),(13,4,8,.9),(14,0,2,.9),(15,0,6,2.3)]
# silêncios em segundos: o piscar dos olhos, antes da fé e depois dela, a incorporação, antes do conselho e depois dele
FIXO={(1,0):.56,(2,0):.32,(3,0):.44,(4,0):.50,(4,6):.42,(4,8):.42,(4,10):.46,(5,0):.62,(6,0):1.10,(6,3):.42,(6,6):.46,(7,0):.64,(7,3):.32,(7,6):.34,(7,10):.40,(8,0):2.20,(8,3):.34,(9,0):.50,(9,4):.16,(10,0):.62,(11,0):.74,(11,4):.46,(11,8):.32,(12,0):1.05,(12,1):.44,(13,0):1.25,(13,4):.36,(14,0):.36,(15,0):.62}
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
D_=E(15)+2.5;N=round(D_*FPS);D=N/FPS
APERTA=W(3,5)+.10 # o dedo no botão
DESCE=E(7,9)+.02  # a luz do Preto-Velho encosta no médium
GEME=E(7,10)+.16  # o gemido da chegada
PUF=W(8)-.26      # a luz estoura e ele já está ali
QUEBRA=E(12)+.05  # ele termina a frase e a corrente se parte
CENAS=[
    ('abre',0),                  # você é um Preto-Velho (a câmera entra nos olhos dele)
    ('olhos',E(0)+.04),          # as pálpebras fecham e abrem: agora quem olha é você
    ('benca',W(1)-.06),          # e aqui ninguém te chama de senhor
    ('vo',W(2)-.14),             # a bença, vô!
    ('segue',W(3)-.20),          # segue o Meu Congá, que hoje a história é sua
    ('tudo',W(4)-.24),           # em vida, levaram tudo de você
    ('terra',W(4,6)-.16),        # a terra
    ('familia',W(4,8)-.16),      # a família
    ('nome',W(4,10)-.18),        # até o nome
    ('fe',W(5)-.40),             # só não levaram a sua fé (e um silêncio)
    ('voltou',W(6)-.10),         # e você voltou
    ('cobrar',W(6,3)-.16),       # não pra cobrar
    ('cuidar',W(6,6)-.16),       # pra cuidar
    ('gira',W(7)-.26),           # hoje tem gira
    ('atabaque',W(7,3)-.14),     # o atabaque chama
    ('chega',W(7,6)-.16),        # e você chega devagar, curvado (a incorporação)
    ('toco',PUF),                # senta no toco
    ('cafe',W(8,3)-.14),         # pede um café
    ('moca',W(9)-.24),           # e na sua frente, senta uma moça
    ('aguento',W(10)-.22),       # vô, eu não aguento mais
    ('milagre',W(11)-.32),       # você não promete milagre
    ('mao',W(11,4)-.20),         # segura a mão dela
    ('baixinho',W(11,8)-.14),    # e fala baixinho (e um silêncio)
    ('fia',W(12)-.22),           # fia,
    ('corrente',W(12,1)-.18),    # corrente nenhuma é pra sempre
    ('leve',W(13)-.30),          # ela levanta mais leve
    ('terreiro',W(13,4)-.16),    # e o terreiro te saúda:
    ('adorei',W(14)-.12),        # adorei as almas!
    ('fim',W(15)-.30),           # qual conselho de Preto-Velho você nunca esqueceu?
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
GOLPES=[(-9,0.),(999,0.)]
if __name__=='__main__':
    print('emendas ruins:',[e for e in EMENDA if max(e[5],e[6])>-30])
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
