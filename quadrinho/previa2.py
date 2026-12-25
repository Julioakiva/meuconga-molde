# prévia só da abertura (com ou sem o Ogã), com som: python3 previa2.py <pasta> saida.mp4
import sys,os,subprocess,numpy as np,wave
o=sys.argv[1];sai=sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
import som_abre as SA;from som_base import *
M=os.environ.get('MOLDE',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/';w=wave.open(M+'audios/consulta-1/conversa.wav');v=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float32')/32768;rv=db(v[np.abs(v)>.01])
DO=SA.DO if os.path.exists(o+'/seg/ogan.mp4') else 0;x,D=SA.abertura(o,rv,M+'audios/ponto-ze-inteiro.mp3',DO)
w=wave.open(o+'/som/cena1-bruto.wav');c=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float32').reshape(-1,2)/32768;F=3.4;y=np.zeros((int((D+F)*SR),2),'float32');y[:min(len(x),len(y))]+=x[:len(y)];a=int(D*SR);y[a:]+=c[:len(y)-a];y[-4800:]*=np.linspace(1,0,4800)[:,None];y*=.9/np.abs(y).max();grava(o+'/som/previa2.wav',y)
L=(['ogan'] if DO else [])+['abertura','cena1'];open(o+'/seg/previa2.txt','w').write(''.join(f"file '{n}.mp4'\n" for n in L))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',o+'/seg/previa2.txt','-i',o+'/som/previa2.wav','-map','0:v','-map','1:a','-t',f'{D+F:.3f}','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sai],check=True);print('prévia',round(D+F,2),'s')
