import sys,importlib
from multiprocessing import Pool
from PIL import Image
o,mod,ts,sai_=sys.argv[1:5];L=float(sys.argv[5]) if len(sys.argv)>5 else .5;ts=[float(x) for x in ts.split(',')];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o);M=importlib.import_module(mod)
if __name__=='__main__':
    with Pool(4) as p:F=p.map(M.quadro,[round(t*30) for t in ts],chunksize=1)
    w,h=int(1080*L),int(1920*L);P=Image.new('RGB',((w+6)*len(F),h))
    for i,f in enumerate(F):P.paste(Image.fromarray(f).resize((w,h),Image.LANCZOS),(i*(w+6),0))
    P.save(o+'/'+sai_,quality=90)
