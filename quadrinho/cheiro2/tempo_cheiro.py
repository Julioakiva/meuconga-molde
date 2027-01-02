# tempos de "Cheiro de café e ninguém fez café!": falas e o segundo em que cada cena começa
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','cheiro-teste')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','cheiro-palavras.json')))['falas'][:10];QUEM='MOMOMOMOMO' # versão sem a piada do feijão: para em "Caboclo na porta"
K=float(os.environ.get('SILENCIO','1'));INI=.10
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,2,0),(0,3,6,.26),(1,0,4,.36),(2,0,1,.26),(3,0,2,.30),(3,3,5,.24),(4,0,3,.74),(5,0,2,.26),(6,0,1,.70),(7,0,1,.24),(8,0,1,.62),(9,0,2,.28)]
PED=[];_fim=0;TODAS=[w for F in FALAS for w in F]
for n,(f,a,b,g) in enumerate(PEDA):
    p,q=FALAS[f][a][1],FALAS[f][b][2];ant=[w for w in TODAS if w[2]<=p+1e-6];pos=[w for w in TODAS if w[1]>=q-1e-6];t=INI if n==0 else _fim+g*K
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
VAZIO=E(9)+.95;CANECA=VAZIO+.85;PERGUNTA=CANECA+1.75;D_=PERGUNTA+3.80;N=round(D_*FPS);D=N/FPS
CENAS=[
    ('cheiro',0),                    # o cheiro entra e chega no nariz dela
    ('bule',W(0,3)-.12),             # e ninguém fez café: o bule está vazio
    ('veio',W(1)-.14),               # então ele veio te ver
    ('quem',W(2)-.14),               # ele quem?! (e a sombra do chapéu passa atrás dela)
    ('antigos',W(3)-.14),            # os antigos dizem
    ('velho',W(3,3)-.14),            # café é Preto-Velho
    ('rosa',W(4)-.42),               # e cheiro de rosa?
    ('gira',W(5)-.14),               # Pomba Gira passou
    ('doce',W(6)-.40),               # de doce?
    ('ere',W(7)-.12),                # Erê aprontando
    ('mato',W(8)-.36),               # de mato?
    ('caboclo',W(9)-.14),            # Caboclo na porta
    ('vazio',VAZIO),                 # silêncio: a cozinha vazia, de noite
    ('caneca',CANECA),               # o Preto-Velho está sentado, tomando o café dele
    ('fim',PERGUNTA),                # qual cheiro já visitou sua casa?
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
GOLPES=[(-9,0.),(999,0.)]
if __name__=='__main__':
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
