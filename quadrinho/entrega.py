# arquivo de entrega: põe o @ do canal no alto do vídeo inteiro e deixa o arquivo leve: python3 entrega.py <pasta> <video.mp4> <saida.mp4> [@canal]
import sys,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
ALTURA=128;TAM=50;CREME=(255,240,206);TINTA=(24,11,7) # centro do @ (fica acima das placas e da imagem de Oxalá), tamanho da letra e cores
def arroba(o,txt='@meuconga'): # mesma letra das legendas, com contorno de nanquim
    k=4;f=ImageFont.truetype(o+'/fontes/Kalam-Bold.ttf',TAM*k);b=f.getbbox(txt);w,h=b[2]-b[0]+60*k,b[3]-b[1]+60*k;p=(30*k-b[0],30*k-b[1])
    s=Image.new('RGBA',(w,h));ImageDraw.Draw(s).text((p[0],p[1]+4*k),txt,font=f,fill=TINTA+(150,),stroke_width=6*k,stroke_fill=TINTA+(150,));s=s.filter(ImageFilter.GaussianBlur(3.5*k))
    m=Image.new('RGBA',(w,h));ImageDraw.Draw(m).text(p,txt,font=f,fill=CREME+(255,),stroke_width=5*k,stroke_fill=TINTA+(255,));s=Image.alpha_composite(s,m).resize((w//k,h//k),Image.LANCZOS)
    T=Image.new('RGBA',(1080,1920));T.paste(s,(540-s.width//2,ALTURA-s.height//2));return T
if __name__=='__main__':
    o,ent,sai=sys.argv[1:4];arroba(o,*(sys.argv[4:5])).save(o+'/som/arroba.png')
    subprocess.run(['ffmpeg','-y','-v','error','-i',ent,'-i',o+'/som/arroba.png','-filter_complex','[0:v][1:v]overlay=0:0:format=yuv420[v]','-map','[v]','-map','0:a','-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','copy','-movflags','+faststart',sai],check=True);print('pronto',sai)
