# tempos de "Soprar canela na porta": falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','canela')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','canela-final.json')))['falas'];QUEM='MOOOOOMOOMOOO'
K=float(os.environ.get('SILENCIO','.50'));INI=.08
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,5,0),(1,0,0,.40),(1,1,3,.40),(1,4,5,.44),(2,0,0,.80),(2,1,5,.30),(3,0,0,.90),(3,1,2,.30),(3,3,7,.20),(4,0,0,.80),(4,1,6,.36),(4,7,8,1.0),(5,0,3,1.0),(5,4,9,.10),(6,0,3,.80),(7,0,3,.70),(7,4,10,.80),(8,0,6,.80),(8,7,9,1.0),(8,10,10,.60),(9,0,4,.90),(10,0,2,.60),(10,3,6,.70),(11,0,6,1.0),(12,0,8,1.0)]
FIXO={(4,7):.62,(5,0):1.00,(8,10):.42,(11,0):.72,(12,0):.78} # silêncios que pedem tempo: antes do sopro, o pó entrando, a lembrança e a porta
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
D_=E(12)+3.6;N=round(D_*FPS);D=N/FPS
SOPRA=E(4,8)-.10;APERTA=E(5,3)+.10;ABRE=W(12)-.42 # quando o pó sai da mão; o dedo no botão; a porta do fim se abre
CENAS=[
    ('abre',0),                 # hoje é dia de soprar canela?
    ('todo',W(1)-.14),          # é. todo dia primeiro.
    ('assim',W(1,4)-.14),       # faz assim.
    ('um',W(2)-.16),            # um: canela em pó na mão.
    ('dois',W(3)-.18),          # dois: na porta, virada pra dentro de casa.
    ('pensa',W(4)-.16),         # três: pensa no que quer que entre.
    ('sopra',W(4,7)-.30),       # e sopra.
    ('segue',W(5)-.16),         # segue o Meu Congá, que o ano só está começando.
    ('dinheiro',W(6)-.18),      # e o dinheiro vem?
    ('milagre',W(7)-.14),       # canela não faz milagre.
    ('lembra',W(7,4)-.18),      # ela te lembra do que você pediu.
    ('chao',W(8)-.20),          # o pó fica no chão até amanhã.
    ('passou',W(8,7)-.24),      # passou por ele, lembrou.
    ('umbanda',W(9)-.20),       # e isso é da Umbanda?
    ('povo',W(10)-.14),         # é do povo. quem tem fé, faz.
    ('porta',W(11)-.40),        # mas porta não é só pra dinheiro.
    ('quem',ABRE-.10),          # quem você quer ver entrar por ela este ano?
    ('fim',E(12)+.16),          # a pergunta fica
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
GOLPES=[(-9,0.),(999,0.)]
if __name__=='__main__':
    print('emendas ruins:',[e for e in EMENDA if max(e[5],e[6])>-30])
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
