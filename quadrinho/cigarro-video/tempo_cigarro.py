# tempos de "Cheiro de cigarro, e ninguém fuma!": falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','cigarro')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','cigarro-final.json')))['falas'];QUEM='MMOMOOOMOMOOOOO'
K=float(os.environ.get('SILENCIO','.50'));INI=.08
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,2,0),(0,3,6,.40),(1,0,2,.80),(2,0,2,.64),(2,3,4,.60),(2,5,7,.60),(3,0,0,.64),(3,1,3,.44),(4,0,0,1.0),(4,1,3,.84),(5,0,3,1.2),(5,4,7,.10),(6,0,2,.80),(6,3,5,.30),(7,0,3,.70),(8,0,1,.70),(8,2,4,.12),(9,0,4,.80),(10,0,0,.80),(10,1,3,.28),(10,4,7,.32),(11,0,0,.84),(11,1,3,.28),(12,0,0,.84),(12,1,3,.28),(12,4,6,.12),(12,7,9,.56),(13,0,5,.70),(14,0,3,1.0),(14,4,9,.16)]
FIXO={(2,3):.36,(4,0):.56,(4,1):.46,(5,0):.80,(12,7):.34,(14,0):.62} # silêncios que pedem tempo: antes de Exu, do não, de veio te guardar e da pergunta final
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
D_=E(14)+3.5;N=round(D_*FPS);D=N/FPS
APERTA=E(5,3)+.10 # o dedo no botão
CENAS=[
    ('abre',0),                 # cheiro de cigarro! (os comentários enchem a sala)
    ('ninguem',W(0,3)-.12),     # e aqui ninguém fuma!
    ('quem',W(1)-.18),          # e quem é?
    ('terreiro',W(2)-.16),      # em muito terreiro,
    ('exu',W(2,3)-.12),         # é Exu.
    ('gira',W(2,5)-.12),        # ou Pomba Gira.
    ('susto',W(3)-.16),         # Exu?! veio me assustar?
    ('nao',W(4)-.32),           # não.
    ('guarda',W(4,1)-.22),      # veio te guardar.
    ('segue',W(5)-.18),         # segue o Meu Congá, e perde esse medo.
    ('cachimbo',W(6)-.18),      # cachimbo é Preto-Velho.
    ('charuto',W(6,3)-.10),     # charuto é Caboclo.
    ('porque',W(7)-.16),        # e por que fumaça?
    ('limpa',W(8)-.16),         # no terreiro, a fumaça limpa.
    ('faco',W(9)-.18),          # e o que eu faço?
    ('janela',W(10)-.18),       # um: confere a janela. pode vir de fora.
    ('agradece',W(11)-.18),     # dois: agradece a proteção.
    ('volta',W(12)-.18),        # três: só você sente, e volta sempre?
    ('medico',W(12,7)-.14),     # procura um médico.
    ('fe',W(13)-.14),           # cuidar do corpo também é fé.
    ('fim',W(14)-.24),          # e na sua casa, é de dia ou de madrugada?
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
GOLPES=[(-9,0.),(999,0.)]
if __name__=='__main__':
    print('emendas ruins:',[e for e in EMENDA if max(e[5],e[6])>-30])
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
