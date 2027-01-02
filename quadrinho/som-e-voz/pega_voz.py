# guarda uma tentativa de voz do vidIQ: python3 pega_voz.py <grupo> <n> <endereço do mp3> '<turns em json>'   (falas em vozes/<grupo>.json)
import sys,json,os,subprocess
S='/tmp/claude-0/s/549310663634/scratchpad/vozes/';g,n,u=sys.argv[1:4];T=json.loads(sys.argv[4]);F=json.load(open(S+g+'.json'));P=S+f'tentativas/{g}/';os.makedirs(P,exist_ok=True)
assert len(T)==len(F),(len(T),len(F));assert u.startswith('https://assets.vidiq.com/'),'endereço estranho'
subprocess.run(['curl','-sSLf',u,'-o',P+f'tv{n}.mp3'],check=True)
json.dump(dict(falas=F,seg=[dict(dialogue_input_index=t['index'],start_time_seconds=t['startSeconds'],end_time_seconds=t['startSeconds']+t['durationSeconds']) for t in T]),open(P+f'tv{n}.json','w'),ensure_ascii=False);print('ok',P+f'tv{n}.mp3',os.path.getsize(P+f'tv{n}.mp3'),'bytes',len(T),'falas')
