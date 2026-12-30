# junta as cenas gravadas com o som: python3 junta_natal.py <pasta> saida.mp4
import sys,subprocess,json
o,sai=sys.argv[1:3]
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',o+'/seg/lista.txt','-i',o+'/som/tudo-final.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',sai],check=True)
q=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration','-of','json',sai],capture_output=True,text=True).stdout;print([{k:s.get(k) for k in('codec_name','width','height','nb_frames','duration')} for s in json.loads(q)['streams']])
