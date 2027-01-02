# monta a voz da história escolhendo a tentativa de cada fala: python3 monta_historia.py 1,1,2,… [k=velocidade …]   (velocidade sai do tom medido; só velocidade, nunca efeito)
import sys,json,glob
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import monta_falas as M
S='/tmp/claude-0/s/549310663634/scratchpad/vozes/';F=json.load(open(S+'historia.json'));E=sys.argv[1].split(',');X=dict((int(a.split('=')[0]),float(a.split('=')[1])) for a in sys.argv[2:]);assert len(E)==len(F)
m={(x['s'],x['k']):x for f in glob.glob(S+'tentativas/historia/medidas-v*.json') for x in json.load(open(f))};L=[]
for k,((q,t),e) in enumerate(zip(F,E)):
    x=m[('v'+e,k)];v=X.get(k,1.06 if q=='Moca' else .95 if x['tom']>=175 else .975 if x['tom']>=150 else 1.0);L.append([q,t,f'historia:v{e}',k,v]);print(k,q,'v'+e,'tom',x['tom'],'igual',x['igual'],'×',v,'|',x['ouviu'])
M.monta('historia-v',L)
