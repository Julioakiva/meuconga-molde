import sherpa_onnx,wave,subprocess,sys,numpy as np
M='/root/.cache/meuconga/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=M+'encoder.int8.onnx',decoder=M+'decoder.int8.onnx',joiner=M+'joiner.int8.onnx',tokens=M+'tokens.txt',model_type='nemo_transducer',num_threads=3)
src=sys.argv[1];P=[tuple(map(float,a.split('-'))) for a in sys.argv[2:]]
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout;x=np.frombuffer(raw,'<i2').astype('float32')/32768
for a,b in P:
    for v in (1.0,.8):
        y=x[int(a*16000):int(b*16000)]
        if v!=1:
            q=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','16000','-ac','1','-i','-','-af',f'atempo={v}','-f','f32le','-'],input=y.astype('<f4').tobytes(),capture_output=True).stdout;y=np.frombuffer(q,'<f4')
        z=np.concatenate([np.zeros(8000,'float32'),y,np.zeros(8000,'float32')]);s=r.create_stream();s.accept_waveform(16000,z);r.decode_stream(s);print(a,b,'vel',v,'->',s.result.text)
    y=x[int(a*16000):int(b*16000)];h=320;e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]);print('  força:',' '.join(f'{int(100*v/e.max()):d}' for v in e))
