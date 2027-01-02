# tempos de "Seu copo amanheceu turvo?": falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','copo-turvo')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','copo-turvo-final.json')))['falas'];QUEM='ROROOROOOROROO'
K=float(os.environ.get('SILENCIO','.50'));INI=.08
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,3,0),(1,0,0,.44),(1,1,4,.52),(2,0,1,.84),(3,0,3,.80),(3,4,8,.80),(3,9,12,1.0),(4,0,3,1.0),(4,4,8,.24),(5,0,6,.90),(6,0,0,.80),(6,1,4,.26),(7,0,0,.90),(7,1,3,.20),(8,0,3,.90),(8,4,9,.36),(9,0,2,1.0),(10,0,6,.80),(11,0,3,.90),(12,0,4,.80),(13,0,1,1.0),(13,2,6,.20),(13,7,11,.56)]
FIXO={(3,9):.56,(4,0):.70,(5,0):.56,(13,0):.80} # silêncios que pedem tempo: antes de "e não em você", do convite, da dúvida e da pergunta final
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
D_=E(13)+3.6;N=round(D_*FPS);D=N/FPS
APERTA=E(4,3)+.10 # o dedo no botão de seguir
CENAS=[
    ('abre',0),                 # meu copo amanheceu turvo!
    ('calma',W(1)-.16),         # calma.
    ('castigo',W(1,1)-.14),     # turvo não é castigo.
    ('sera',W(2)-.18),          # não é?
    ('antigos',W(3)-.18),       # os antigos liam assim:
    ('peso',W(3,4)-.20),        # o peso ficou na água.
    ('voce',W(3,9)-.26),        # e não em você.
    ('segue',W(4)-.18),         # segue o Meu Congá. todo dia tem um ensinamento.
    ('faco',W(5)-.18),          # e o que eu faço com ele?
    ('joga',W(6)-.18),          # um: joga na água corrente.
    ('agradece',W(7)-.20),      # dois: agradece a noite.
    ('lava',W(8)-.20),          # três: lava o copo,
    ('separa',W(8,4)-.12),      # e deixa ele só pra isso.
    ('toda',W(9)-.20),          # faço toda noite?
    ('semana',W(10)-.18),       # uma vez por semana já está bom.
    ('fino',W(11)-.20),         # pode ser sal fino?
    ('grosso',W(12)-.18),       # a tradição fala do grosso.
    ('quem',W(13)-.30),         # e você, aprendeu o copo com quem?
    ('fim',W(13,7)-.20),        # a mãe ou a avó? (a pergunta fica)
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
GOLPES=[(-9,0.),(999,0.)]
if __name__=='__main__':
    print('emendas ruins:',[e for e in EMENDA if max(e[5],e[6])>-30])
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
