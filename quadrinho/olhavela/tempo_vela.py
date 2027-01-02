# tempos de "Olha bem pra essa vela": falas e o segundo em que cada cena começa (imagem e som usam os mesmos números)
import json,os,sys,math
o=sys.argv[1];FPS=30;R=os.environ.get('MOLDE','/home/user/meuconga-molde')+'/'
AUD=R+'audios/'+os.environ.get('VOZES','olha-a-vela')+'/'
FALAS=json.load(open(o+'/tempo/'+os.environ.get('PALAVRAS','vela2-final.json')))['falas'];QUEM='OOOOOOMOOO'
K=float(os.environ.get('SILENCIO','.50'));INI=.10
# pedaços: (fala, primeira palavra, última, silêncio antes)
PEDA=[(0,0,4,0),(0,5,9,.44),(1,0,2,1.0),(1,3,5,.60),(1,6,7,.50),(2,0,2,1.0),(2,3,6,.60),(2,7,9,.80),(3,0,3,.90),(3,4,9,.10),(4,0,0,1.0),(4,1,2,.60),(4,3,6,.70),(5,0,0,1.0),(5,1,3,.60),(5,4,6,.24),(6,0,0,1.0),(6,1,4,.60),(7,0,2,1.0),(7,3,6,1.0),(8,0,2,1.0),(8,3,6,.30),(9,0,1,1.0),(9,2,5,.30)]
FIXO={(1,0):.80,(2,0):.56,(4,0):.78,(5,0):.62,(6,0):1.75,(7,0):.80,(7,3):.60,(8,0):.86,(9,0):.62} # a chama muda primeiro e a fala vem depois; o silêncio maior é o da vela que apaga
# cada pedaço começa e acaba onde a voz está mesmo em silêncio (nunca no meio de uma palavra)
import wave,numpy as _np
_w=wave.open(AUD+'conversa.wav');_s=_w.getframerate();_x=_np.frombuffer(_w.readframes(_w.getnframes()),'<i2').astype('float32')/32768;_h=_s//200;_r=_np.array([_np.sqrt((_x[max(0,i*_h-_h):i*_h+_h]**2).mean()) for i in range(len(_x)//_h)]);_r=20*_np.log10(_r/_np.percentile(_r,97)+1e-6);FAL=json.load(open(AUD+'tempos.json'))
def vale(a,b):i,j=int(a*200),max(int(a*200)+1,int(b*200));k=i+int(_np.argmin(_r[i:j]));return k/200,float(_r[k])
PED=[];_fim=0;TODAS=[w for F in FALAS for w in F];EMENDA=[]
for n,(f,a,b,g) in enumerate(PEDA):
    F=FALAS[f];p,q=F[a][1],F[b][2]
    if a==0:x0=max(FAL[f]['ini'],p-.12)
    else:x0,v=vale(F[a-1][2]-.10,F[a][1]+.06);EMENDA.append((f,a,round(v,1)))
    x1=FAL[f]['fim'] if b==len(F)-1 else vale(F[b][2]-.10,F[b+1][1]+.06)[0];p=max(p,x0);q=max(q,x1-.03) if b==len(F)-1 else x1;t=INI if n==0 else _fim+FIXO.get((f,a),g*K);PED.append((x0,x1,t-p));_fim=t+q-p
def T(a):
    for x,z,d in PED:
        if x<=a<=z:return a+d
    return min(((abs(a-(x+z)/2),a+d) for x,z,d in PED))[1]
def au(t):
    for x,z,d in PED:
        if x+d<=t<z+d:return t-d
    return None
W=lambda f,k=0:T(FALAS[f][k][1]+1e-4);E=lambda f,k=-1:T(FALAS[f][k][2]-1e-4)
D_=E(9)+3.5;N=round(D_*FPS);D=N/FPS
APERTA=E(3,3)+.10;FECHA=E(5,4)-.02;PUF=W(6)-.62;RISCA=W(8)-.52;PEGA=W(8)-.10 # o dedo no botão; a janela bate; a vela apaga sozinha; o fósforo risca; o pavio pega
CENAS=[
    ('abre',0),                 # olha bem pra essa vela.
    ('quantas',W(0,5)-.16),     # quantas vezes ela vai mudar?
    ('alta',W(1)-.62),          # alta e parada.
    ('leem',W(1,3)-.18),        # muita gente lê: pedido aceito.
    ('sobe',W(2)-.36),          # sobe e desce.
    ('longe',W(2,3)-.18),       # sua cabeça está longe.
    ('volta',W(2,7)-.22),       # volta pro pedido.
    ('segue',W(3)-.18),         # segue o Meu Congá, e aprende a olhar a sua.
    ('chorou',W(4)-.58),        # chorou.
    ('dificil',W(4,1)-.16),     # pedido difícil.
    ('reza',W(4,3)-.20),        # reza mais um pouco.
    ('dancou',W(5)-.44),        # dançou.
    ('janela',W(5,1)-.18),      # antes de tudo, fecha a janela.
    ('calma',E(5)+.34),         # silêncio: a chama fica quieta… e apaga
    ('cade',W(6)-.14),          # apagou! e o meu pedido?
    ('apaga',W(7)-.30),         # a vela apaga.
    ('pedido',W(7,3)-.32),      # o seu pedido, não.
    ('acende',W(8)-.60),        # acende de novo,
    ('perto',W(8,3)-.16),       # e fica perto dela.
    ('fim',W(9)-.22),           # e aí, quantas vezes ela mudou?
]
assert len(QUEM)==len(FALAS) and all(max(p[2] for p in PEDA if p[0]==f)==len(F)-1 for f,F in enumerate(FALAS)) and all(PEDA[i][0]!=PEDA[i+1][0] or PEDA[i+1][1]==PEDA[i][2]+1 for i in range(len(PEDA)-1)),'palavra fora dos pedaços'
NOMES=[n for n,_ in CENAS];CORT=[round(round(float(a)*FPS)/FPS,5) for _,a in CENAS]+[D];C=dict(zip(NOMES,CORT));assert all(b>a for a,b in zip(CORT,CORT[1:])),list(zip(NOMES,CORT))
GOLPES=[(-9,0.),(999,0.)]
if __name__=='__main__':
    print('emendas (dB, quanto menor melhor):',EMENDA)
    print('duração',round(D,2),'quadros',N)
    for i,F in enumerate(FALAS):print(i,QUEM[i],round(W(i,0),2),'→',round(E(i),2),' '.join(p[0] for p in F))
    print(' '.join(f'{n}:{a:.2f}({b-a:.2f})' for (n,a),b in zip(zip(NOMES,CORT),CORT[1:])))
