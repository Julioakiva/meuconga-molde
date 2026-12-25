# junta as cenas com o som e tira a versão muda: python3 junta_tr.py <pasta de saída>
import sys,subprocess,json,os
S=sys.argv[1];os.makedirs(S,exist_ok=True);V=['-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart']
v=S+'/ponto-tranca-rua.mp4';m=S+'/ponto-tranca-rua-sem-som.mp4'
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','seg/lista.txt','-i','som-final.wav','-map','0:v','-map','1:a',*V,'-c:a','aac','-b:a','256k','-ar','48000',v],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',v,'-map','0:v','-c','copy','-an','-movflags','+faststart',m],check=True)
for a in(v,m):q=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration','-of','json',a],capture_output=True,text=True).stdout);print(os.path.basename(a),round(os.path.getsize(a)/1e6,1),'MB',[{k:s.get(k) for k in('codec_name','width','height','nb_frames','duration')} for s in q['streams']])
