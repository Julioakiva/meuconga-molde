# junta as cenas com o som e tira a versão muda: python3 junta_tr.py <pasta de saída> [nome] [pasta com cenas trocadas]
import sys,subprocess,json,os
S=sys.argv[1];os.makedirs(S,exist_ok=True);nome=sys.argv[2] if len(sys.argv)>2 else 'ponto-tranca-rua';troca=sys.argv[3] if len(sys.argv)>3 else None
V=['-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart']
L=[l.split("'")[1] for l in open('seg/lista.txt') if l.strip()];lista=f'lista-{nome}.txt'
open(lista,'w').write(''.join("file '%s'\n"%(f'{troca}/{a}' if troca and os.path.exists(f'{troca}/{a}') else f'seg/{a}') for a in L))
v=f'{S}/{nome}.mp4';m=f'{S}/{nome}-sem-som.mp4'
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lista,'-i','som-final.wav','-map','0:v','-map','1:a',*V,'-c:a','aac','-b:a','256k','-ar','48000',v],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',v,'-map','0:v','-c','copy','-an','-movflags','+faststart',m],check=True)
for a in(v,m):q=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration','-of','json',a],capture_output=True,text=True).stdout);print(os.path.basename(a),round(os.path.getsize(a)/1e6,1),'MB',[{k:s.get(k) for k in('codec_name','width','height','nb_frames','duration')} for s in q['streams']])
