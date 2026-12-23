# folhas de contato direto das partes já desenhadas (2 quadros por segundo), sem esperar o arquivo final
import subprocess,sys,os,re,json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
import io
pd,saida,passo=sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else .5
L=sorted((int(m[1]),int(m[2]),f,int(m[0])) for f in os.listdir(pd) for m in [re.findall(r'^c(\d+)-(\d+)-(\d+)\.mp4$',f)] if m for m in m)
N=L[-1][1];q=[int(round(i*passo*30)) for i in range(int(N/30/passo)+1) if int(round(i*passo*30))<N]
def um(f):
    a,b,arq,c=[x for x in L if x[0]<=f<x[1]][0]
    d=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,(f-a)/30-.004)),'-i',os.path.join(pd,arq),'-frames:v','1','-vf','scale=252:-1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    return f,c,Image.open(io.BytesIO(d)).convert('RGB')
with ThreadPoolExecutor(4) as ex:R=list(ex.map(um,q))
col,lin=8,3
for k in range(0,len(R),col*lin):
    B=R[k:k+col*lin];o=Image.new('RGB',(col*256,((len(B)-1)//col+1)*470),(18,18,18));d=ImageDraw.Draw(o)
    for i,(f,c,im) in enumerate(B):
        x,y=(i%col)*256,(i//col)*470;o.paste(im,(x,y+20));d.text((x+4,y+4),f'cena {c}  {f/30:.1f}s',fill=(255,230,80))
    o.save(f'{saida}{k//(col*lin)}.jpg',quality=86)
print(len(R),'quadros em',(len(R)-1)//(col*lin)+1,'folhas')
