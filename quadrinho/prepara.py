# amplia 4x o tronco e o rosto dos desenhos de corpo inteiro (guarda em amp/); a parte d é a da abertura: médium e Ogã
import sys,time,numpy as np
from PIL import Image
o=sys.argv[1];parte=sys.argv[2]
from amplia import Ampliador
L={'a':[('moca-graca-f',(60,60,700,780)),('moca-graca-a',(230,270,420,400)),('ze-inteiro-olha-serio',(290,130,440,290))],
   'b':[('ze-inteiro-olha-lado',(100,50,660,770)),('ze-inteiro',(290,130,440,290)),('moca-anima-a',(230,270,420,400))],
   'c':[('moca-anima-f',(240,100,440,390)),('moca-anda-original',(240,100,440,390))],
   'd':[('medium-gira-original',(100,40,656,760)),('medium-agacha3',(50,370,710,1150)),('medium-agacha2',(50,280,710,1150)),('ogan-canta-original',(60,100,700,1344)),('ogan-troca-original',(40,100,700,1344)),('ogan-fecha-original',(240,120,460,400))]}[parte]
A=Ampliador('realesr-animevideov3-x4',int(sys.argv[3]) if len(sys.argv)>3 else 2)
for n,(x0,y0,x1,y1) in L:
    t=time.time();a=np.array(Image.open(f'{o}/{n}.png').convert('RGBA'))[y0:y1,x0:x1];Image.fromarray(A.rgba(a)).save(f"{o}/amp/{n.replace('-original','') if n[:4]=='ogan' else n}_{x0}_{y0}.png",compress_level=3);print(n,round(time.time()-t,1),'s',flush=True)
