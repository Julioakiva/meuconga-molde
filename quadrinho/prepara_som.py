# prepara a página que toca os efeitos sonoros do molde, um por um: python3 quadrinho/prepara_som.py <pasta>
# não precisa das vozes: no lugar da conversa vai um áudio quase mudo. Grava <pasta>/som/efeitos.html e <pasta>/som/efeitos.cjs
import json,os,re,shutil,subprocess,sys
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(A);o=os.path.abspath(sys.argv[1]);t=o+'/som/trab';os.makedirs(t,exist_ok=True)
rec=json.load(open(R+'/receitas/consulta-olho-gordo.json',encoding='utf-8'));F=[];s=.2
for c in rec['cenas']:
    P=[]
    for w in re.sub(r'[*|_~#]',' ',c['fala']).split():P.append([w,round(s,2),round(s+.28,2)]);s+=.32
    F.append(P);s+=.4
json.dump({'falas':F},open(t+'/mudo.json','w'))
subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i','anoisesrc=a=0.002:r=48000','-t',f'{s+.6:.2f}','-ac','1',t+'/mudo.wav'],check=True)
rec['conversa']={'audio':t+'/mudo.wav','palavras':t+'/mudo.json','ate':round(s+.4,2),'comeca':.2};json.dump(rec,open(t+'/receita.json','w'))
for x in('conversa','montar'):subprocess.run([sys.executable,f'{R}/tools/{x}.py',t+'/receita.json',t],check=True,cwd=R,stdout=subprocess.DEVNULL)
h=open(t+'/index.html',encoding='utf-8').read();v="trilha:[[0,'nada']],sons,";assert h.count(v)==1,'o pacote "consulta" mudou: procure onde ele entrega os sons'
open(o+'/som/efeitos.html','w',encoding='utf-8').write(h.replace(v,"trilha:[[0,'nada']],sons:()=>window.MEUS||[],"));shutil.copy(A+'/efeitos.cjs',o+'/som/efeitos.cjs');print('pronto:',o+'/som/efeitos.html')
