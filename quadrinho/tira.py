# tira de quadros de um pedaço já gravado: python3 tira.py saida.jpg colunas video:ini:fim:passo …
import sys,subprocess,numpy as np
from PIL import Image
sai,c=sys.argv[1],int(sys.argv[2]);F=[]
for a in sys.argv[3:]:
    v,i,f,p=a.split(':');r=subprocess.run(['ffmpeg','-v','error','-ss',str(float(i)),'-i',v,'-t',str(float(f)-float(i)),'-vf',f'fps={1/float(p):.4f},scale=216:384','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout;F+=list(np.frombuffer(r,'uint8').reshape(-1,384,216,3))
P=Image.new('RGB',(218*c,386*-(-len(F)//c)))
for k,f in enumerate(F):P.paste(Image.fromarray(f),(218*(k%c),386*(k//c)))
P.save(sai,quality=88);print(sai,len(F),'quadros')
