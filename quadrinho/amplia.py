# aumenta desenho 4x sem borrar o traço (Real-ESRGAN, licença BSD, roda no processador)
import numpy as np,cv2,ncnn,os,sys,time
from PIL import Image
import os;MOD=os.environ.get('AMPLIA_MODELOS',os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'+'trabalho/amplia/models/') # pasta com os modelos do Real-ESRGAN (ncnn)
class Ampliador:
    def __init__(s,nome='realesrgan-x4plus-anime',fios=4):
        s.n=ncnn.Net();s.n.opt.use_vulkan_compute=False;s.n.opt.num_threads=fios;s.n.load_param(MOD+nome+'.param');s.n.load_model(MOD+nome+'.bin')
    def rgb(s,a,lado=192,bord=12):
        H,W=a.shape[:2];p=cv2.copyMakeBorder(a,bord,bord,bord,bord,cv2.BORDER_REPLICATE);out=np.zeros((H*4,W*4,3),'float32')
        for y in range(0,H,lado):
            for x in range(0,W,lado):
                h,w=min(lado,H-y),min(lado,W-x);q=p[y:y+h+2*bord,x:x+w+2*bord].astype('float32')/255
                arr=np.ascontiguousarray(q.transpose(2,0,1));ent=ncnn.Mat(arr).clone();e=s.n.create_extractor();e.input('data',ent);_,m=e.extract('output');r=np.array(m).copy().transpose(1,2,0);del e,ent
                out[y*4:(y+h)*4,x*4:(x+w)*4]=r[bord*4:(bord+h)*4,bord*4:(bord+w)*4]
        return (out*255).clip(0,255)
    def rgba(s,a):
        al=a[...,3];c=a[...,:3].copy();m=(al<200).astype('uint8');d,l=cv2.distanceTransformWithLabels(m,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);ys,xs=np.where(m==0);L=np.zeros(l.max()+1,'int64');L[l[ys,xs]]=np.arange(len(ys));k=L[l];c=c[ys[k],xs[k]] # cor da borda estendida para fora
        r=s.rgb(c);q=s.rgb(np.repeat(al[...,None],3,2))[...,:1];q=np.clip((q-10)*255/235,0,255);return np.concatenate([r,q],2).round().astype('uint8')
if __name__=='__main__':
    o,ent,x,y,w,h,sai=sys.argv[1:8];x,y,w,h=map(int,(x,y,w,h));t=time.time();a=np.array(Image.open(f'{o}/{ent}').convert('RGBA'))[y:y+h,x:x+w];r=Ampliador(*(sys.argv[8:9] or ['realesrgan-x4plus-anime'])).rgba(a);Image.fromarray(r).save(f'{o}/{sai}');print(ent,r.shape,round(time.time()-t,1),'s')
