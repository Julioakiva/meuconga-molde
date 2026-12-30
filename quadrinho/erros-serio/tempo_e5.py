# tempos de "5 erros na virada", versão séria: falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','erros-serio')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','erros-serio-final.json')))['falas'];QUEM='MOOMOMOMOMOOMOO'
K=float(os.environ.get('SILENCIO','.46'));INI=.08
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,2,0),(0,3,6,.36),(1,0,0,.44),(1,1,5,.50),(2,0,4,.64),(3,0,4,1.0),(4,0,0,.60),(4,1,3,.34),(4,4,7,.76),(5,0,5,1.0),(6,0,0,.60),(6,1,3,.34),(6,4,7,.16),(7,0,4,.96),(8,0,0,.60),(8,1,3,.34),(8,4,9,.90),(9,0,2,1.0),(10,0,3,.50),(10,4,7,.10),(11,0,0,1.0),(11,1,6,.50),(12,0,0,1.0),(12,1,2,.50),(13,0,2,.90),(13,3,8,.80),(14,0,1,1.0),(14,2,4,.24)]
FIXO={(3,0):.78,(7,0):1.0,(9,0):.95,(11,0):.62,(12,0):.66} # os três silêncios que pedem tempo: o que já venceu, o quinto erro e "esse… eu faço"
PED=[];_fim=0;TODAS=[w for F in FALAS for w in F]
for n,(f,a,b,g) in enumerate(PEDA):
    p,q=FALAS[f][a][1],FALAS[f][b][2];ant=[w for w in TODAS if w[2]<=p+1e-6];pos=[w for w in TODAS if w[1]>=q-1e-6];t=INI if n==0 else _fim+FIXO.get((f,a),g*K)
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
D_=E(14)+3.5;N=round(D_*FPS);D=N/FPS
APERTA=E(10)-.18;ACENDE=W(13,2)-.05 # o dedo no botão; o altar acende no "hoje"
CENAS=[
    ('abre',0),                 # acendi a vela. vou ver os fogos!
    ('espera',W(1)-.14),        # espera. esse é o primeiro erro.
    ('sozinha',W(2)-.16),       # vela acesa não fica sozinha.
    ('barco',W(3)-.18),         # e o barquinho pra Iemanjá?
    ('plastico',W(4)-.14),      # dois: plástico no mar.
    ('flor',W(4,4)-.22),        # leva só a flor.
    ('promessa',W(5)-.18),      # e se eu fizer uma promessa?
    ('antiga',W(6)-.14),        # três: prometer de novo sem cumprir a antiga.
    ('pedir',W(7)-.18),         # então eu vou só pedir.
    ('agradecer',W(8)-.14),     # quatro: pedir sem agradecer.
    ('venceu',W(8,4)-.26),      # olha o que você já venceu.
    ('quinto',W(9)-.16),        # e o quinto?
    ('segue',W(10)-.14),        # segue o Meu Congá, que eu te conto.
    ('lembrar',W(11)-.22),      # cinco: só lembrar do Orixá na virada.
    ('eufaco',W(12)-.36),       # esse… eu faço.
    ('comeca',W(13)-.24),       # então começa hoje.
    ('inteiro',W(13,3)-.20),    # ele te escuta o ano inteiro.
    ('fim',W(14)-.26),          # e você, qual deles faz? a lista dos cinco
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));GOLPES=[(-9,0.),(999,0.)];assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
if __name__=='__main__':
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
