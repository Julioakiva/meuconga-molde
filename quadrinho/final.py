# junta tudo: abertura + cena 1 + conversa, com o som inteiro em -14 LUFS e pico abaixo de -1,5
import os,sys,json,re,subprocess,wave,numpy as np
o=sys.argv[1];sai=sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
from som_base import *;from efeitos_abre import lista
import importlib.util,ast
src=open(os.path.dirname(os.path.abspath(__file__))+'/abertura.py').read();T=dict(zip(('T0','T1','T2','T3','T4','FIMA'),[float(x) for x in re.search(r'^T0,T1,T2,T3,T4,FIMA=([\d.,]+)',src,re.M)[1].split(',')]))
NC=309;NA=round(T['FIMA']*30);p2=np.load(o+'/som/parte2.npy');NP=round(len(p2)/SR*30);N=NA+NC+NP;x=np.zeros((round(N/30*SR)+SR,2),'float32')
w=wave.open(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'+'audios/consulta-1/conversa.wav');v=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float32')/32768;rv=db(v[np.abs(v)>.01])
e=Efeitos(o).monta(lista(T['T1'],T['T2'],T['T3'],T['T4'],T['FIMA'],T0=T['T0'])+[[.03,'crepita',-24,{'d':T['FIMA']}]],T['FIMA']+1.5,rv);e[-24000:]*=np.linspace(1,0,24000)[:,None];x[:len(e)]+=e
w=wave.open(o+'/som/cena1-bruto.wav');c=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float32').reshape(-1,2)/32768;a=round(NA/30*SR);b=round((NA+NC)/30*SR);c=c[:b-a+4800];c[-4800:]*=np.linspace(1,0,4800)[:,None];x[a:a+len(c)]+=c;x[b:b+len(p2)]+=p2
x=x[:round(N/30*SR)];x[-2400:]*=np.linspace(1,0,2400)[:,None];pk=float(np.abs(x).max());x*=.9/pk;grava(o+'/som/tudo.wav',x)
r=subprocess.run(['ffmpeg','-hide_banner','-i',o+'/som/tudo.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;m=json.loads(r[r.rindex('{'):r.rindex('}')+1]);g=-14-float(m['input_i']);print('duração',round(N/30,2),'antes',m['input_i'],'LUFS; ganho',round(g,1))
for _ in range(3): # ganho + limitador; repete até cravar -14
    subprocess.run(['ffmpeg','-y','-v','error','-i',o+'/som/tudo.wav','-af',f'aresample=192000,volume={g:.2f}dB,alimiter=limit=0.785:attack=4:release=70:level=disabled,aresample=48000',o+'/som/tudo-final.wav'],check=True)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',o+'/som/tudo-final.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);P=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1]);print('volume',I,'LUFS pico',P)
    if abs(I+14)<.25:break
    g+=-14-I
L=['abertura','cena1']+[l.split("'")[1][:-4] for l in open(o+'/seg/lista.txt')];open(o+'/seg/tudo.txt','w').write(''.join(f"file '{n}.mp4'\n" for n in L))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',o+'/seg/tudo.txt','-i',o+'/som/tudo-final.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',sai],check=True)
q=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration','-of','json',sai],capture_output=True,text=True).stdout;print([{k:s.get(k) for k in('codec_name','width','height','nb_frames','duration')} for s in json.loads(q)['streams']],'quadros esperados',N)
