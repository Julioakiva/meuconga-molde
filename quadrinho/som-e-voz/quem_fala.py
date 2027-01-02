# a voz é mesmo da pessoa? compara o tamanho da garganta (formantes F2–F4 nas vogais) de cada fala com as falas certas: python3 quem_fala.py <grupo> <vN>
import sys,json,subprocess,numpy as np,parselmouth
from parselmouth.praat import call
S='/tmp/claude-0/s/549310663634/scratchpad/vozes/tentativas/';g,v=sys.argv[1:3];P=S+g+'/';sr=16000
import glob
m=[x for f in glob.glob(P+'medidas*.json') for x in json.load(open(f)) if x['s']==v];x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',P+f't{v}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype('float64')
for k in sorted(m,key=lambda q:q['k']):
    s=parselmouth.Sound(x[int(k['a']*sr):int(k['b']*sr)],sr);p=s.to_pitch(.01,70,500);f0=p.selected_array['frequency'];F=s.to_formant_burg(.01,5,5300,.025,50);T=[p.get_time_from_frame_number(i+1) for i in range(len(f0)) if f0[i]>0]
    q=[[F.get_value_at_time(n,t) for n in(1,2,3,4)] for t in T];q=np.array([r for r in q if not np.isnan(r).any()]);e=np.median(q,0)
    print(k['k'],k['q'].ljust(5),'tom',k['tom'],'| F1–F4',*[int(z) for z in e],'| garganta',round(float(np.median(q[:,2]/2500+q[:,3]/3500)/2),3))
