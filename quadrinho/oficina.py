# oficina: carrega os desenhos uma vez só e tira quadros de prova na hora: escreve "t1,t2,…|arquivo.jpg|escala|colunas" em pedido.txt
import sys,time,os,traceback,importlib
from multiprocessing import Pool
from PIL import Image
o=sys.argv[1];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o);import parte2;print('pronta',flush=True);open(o+'/resposta.txt','w').write('pronta\n')
def um(i):return sys.modules['natal'].quadro(i)
while True:
    p=o+'/pedido.txt'
    if not os.path.exists(p):time.sleep(.1);continue
    time.sleep(.05);q=open(p).read().strip();os.remove(p);t0=time.time()
    if q=='sai':break
    try:
        for m in('natal','flash_natal','pecas_natal'):sys.modules.pop(m,None)
        import linecache;linecache.clearcache();importlib.invalidate_caches();sys.argv=[sys.argv[0],o,'nada'];M=importlib.import_module('natal');ts,arq,esc,col=q.split('|');esc=float(esc);col=int(col);I=[]
        for x in ts.split(','):
            if x.startswith('@'): # @plano:fração
                n,f=x[1:].split(':');k=[f_.__name__ for _,f_ in M.PL].index(n);I.append(min(M.N-1,int((M.CORT[k]+float(f)*(M.CORT[k+1]-M.CORT[k]))*30)+(float(f)==0)))
            else:I.append(min(M.N-1,round(float(x)*30)))
        with Pool(4) as P_:F=P_.map(um,I,chunksize=1)
        w,h=int(1080*esc),int(1920*esc);L=-(-len(F)//col);S=Image.new('RGB',((w+6)*col,(h+6)*L))
        for k,f in enumerate(F):S.paste(Image.fromarray(f).resize((w,h),Image.LANCZOS),((k%col)*(w+6),(k//col)*(h+6)))
        S.save(o+'/'+arq,quality=90);r=f'ok {arq} {len(F)} quadros {time.time()-t0:.1f}s dur {M.D:.2f} cortes '+' '.join(f'{f.__name__}:{a:.2f}' for a,f in M.PL)
    except Exception:r='ERRO\n'+traceback.format_exc()[-1800:]
    open(o+'/resposta.txt','w').write(r+'\n');print(r,flush=True)
