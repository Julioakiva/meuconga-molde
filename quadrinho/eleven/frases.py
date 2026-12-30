# cada frase sozinha, som cheio e som de celular (sem graves): python3 -I frases.py <nome>…  (nome = pasta em audios/)
import sherpa_onnx,wave,subprocess,sys,json,numpy as np
M='/root/.cache/meuconga/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/';A='/home/user/meuconga-molde/audios/'
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=M+'encoder.int8.onnx',decoder=M+'decoder.int8.onnx',joiner=M+'joiner.int8.onnx',tokens=M+'tokens.txt',model_type='nemo_transducer',num_threads=2)
def ouve(x):z=np.concatenate([np.zeros(8000,'float32'),x,np.zeros(8000,'float32')]);s=r.create_stream();s.accept_waveform(16000,z);r.decode_stream(s);return s.result.text
for n in sys.argv[1:]:
    T=json.load(open(A+n+'/tempos.json'));L=[]
    for f in(None,'highpass=f=420:p=2,highpass=f=420:p=2,lowpass=f=7000'):
        c=['ffmpeg','-v','error','-i',A+n+'/conversa.wav']+(['-af',f] if f else [])+['-ac','1','-ar','16000','-f','s16le','-'];x=np.frombuffer(subprocess.run(c,capture_output=True).stdout,'<i2').astype('float32')/32768;L.append([ouve(x[int(t['ini']*16000):int(t['fim']*16000)]) for t in T])
    print('==',n)
    for k,t in enumerate(T):print(f"{k:2d} {t['quem']:5s} {t['texto'][:60]:60s} | cheio: {L[0][k]} | celular: {L[1][k]}")
