# várias tentativas de um trecho curto, para escolher a fala que se entende melhor: python3 tenta.py <pasta de saída> <trecho.json> <índice da fala que importa>[,outro] <sementes separadas por vírgula>
import sys,json,base64,os,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from gera import chama
P,tr,al,se=sys.argv[1:5];os.makedirs(P,exist_ok=True);F=json.load(open(tr,encoding='utf8'));AL=[int(x) for x in al.split(',')];SE=[int(x) for x in se.split(',')]
def um(s):
    j=chama(F,s);open(f'{P}/t{s}.mp3','wb').write(base64.b64decode(j['audio_base64']));json.dump(j['voice_segments'],open(f'{P}/t{s}.json','w'));return s
with ThreadPoolExecutor(3) as e:L=list(e.map(um,SE))
import sherpa_onnx
M='/root/.cache/meuconga/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/';r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=M+'encoder.int8.onnx',decoder=M+'decoder.int8.onnx',joiner=M+'joiner.int8.onnx',tokens=M+'tokens.txt',model_type='nemo_transducer',num_threads=3)
def ouve(x):z=np.concatenate([np.zeros(8000,'float32'),x,np.zeros(8000,'float32')]);s=r.create_stream();s.accept_waveform(16000,z);r.decode_stream(s);return s.result.text
for s in L:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{P}/t{s}.mp3','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,'<i2').astype('float32')/32768;G=json.load(open(f'{P}/t{s}.json'));print('semente',s,'| tudo:',ouve(x))
    for k in AL:g=[y for y in G if y['dialogue_input_index']==k];a,b=min(y['start_time_seconds'] for y in g),max(y['end_time_seconds'] for y in g);print('    fala',k,f'{a:.2f}-{b:.2f}','|',ouve(x[int(max(0,a)*16000):int((b+.16)*16000)]))
