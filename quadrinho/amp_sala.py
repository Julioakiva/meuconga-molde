import numpy as np,time
from PIL import Image
from amplia import Ampliador
t=time.time();a=np.array(Image.open('../quadrinho/terreiro-chao.png').convert('RGB'));r=Ampliador('realesr-animevideov3-x4',4).rgb(a).round().astype('uint8');Image.fromarray(r).resize((2268,4032),Image.LANCZOS).save('amp/sala3.png',compress_level=2);print(r.shape,round(time.time()-t,1),'s')
