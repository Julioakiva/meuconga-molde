# em cada emenda do vídeo: quanto a voz ainda soa na hora do corte (0 dB = pico da fala). Acima de -26 dB já dá para ouvir cortado
import sys,os,json,subprocess,numpy as np
o=sys.argv[1];sys.path.insert(0,o);sys.argv=[sys.argv[0],o];mod=os.environ['TEMPO'];TN=__import__(mod);A=TN.AUD+'conversa.wav';sr=16000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',A,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'<f4');pk=np.abs(x).max();db=lambda a,b:20*np.log10(np.sqrt((x[int(max(0,a)*sr):int(b*sr)]**2).mean()+1e-12)/pk*1.0+1e-9)
for (f,a,b,g),(p,q,d) in zip(TN.PEDA,TN.PED):
    F=TN.FALAS[f];ini,fim=db(p,p+.012),db(q-.012,q);m=lambda v:'  <<< CORTA' if v>-30 else ''
    print(f'{f}:{a}-{b} {F[a][0]:>10s} … {F[b][0]:<10s} no vídeo {p+d:6.2f}-{q+d:6.2f} | começo {ini:6.1f}{m(ini)} | fim {fim:6.1f}{m(fim)}')
