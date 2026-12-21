import sys,glob
from PIL import Image,ImageDraw
ts=[float(x) for x in sys.argv[2].split(',')]
cols=int(sys.argv[3]) if len(sys.argv)>3 else 6
w,h=216,384
rows=(len(ts)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*(h+22)),(20,20,20))
d=ImageDraw.Draw(S)
for i,t in enumerate(ts):
    try: im=Image.open(f'shots/f_{t:g}.jpg').resize((w,h))
    except Exception as e: continue
    x,y=(i%cols)*w,(i//cols)*(h+22)
    S.paste(im,(x,y+22));d.text((x+4,y+4),f'{t:g}s',fill=(255,255,0))
S.save(sys.argv[1],quality=88)
