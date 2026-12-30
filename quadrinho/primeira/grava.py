# grava o jogo Nível impossível cena por cena (cada plano vira um pedaço), para regravar só o que mudar
import sys,os,subprocess,time
from multiprocessing import Pool
o=sys.argv[1];so=sys.argv[2:];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
import primeira as P
G=o+'/seg';os.makedirs(G,exist_ok=True);INI=[next(i for i in range(P.N+1) if i/30+1e-6>=c) if c<P.D-1e-6 else P.N for c in P.CORT];NOME=[f'{k:02d}-{f.__name__}' for k,(a,f) in enumerate(P.PL)]
X264=['-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-g','60','-bf','2','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-video_track_timescale','15360']
def q(i):return P.quadro(i).tobytes()
if __name__=='__main__':
    t0=time.time();K=[k for k,n in enumerate(NOME) if not so or n[3:] in so];FR=[(k,i) for k in K for i in range(INI[k],INI[k+1])];ff=None;at=None
    with Pool(4) as p:
        for (k,i),f in zip(FR,p.imap(q,[i for _,i in FR],chunksize=2)):
            if k!=at:
                if ff:ff.stdin.close();ff.wait();os.replace(f'{G}/tmp.mp4',f'{G}/{NOME[at]}.mp4');print(NOME[at],round(time.time()-t0),'s',flush=True)
                at=k;ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv',*X264,f'{G}/tmp.mp4'],stdin=subprocess.PIPE)
            ff.stdin.write(f)
    ff.stdin.close();ff.wait();os.replace(f'{G}/tmp.mp4',f'{G}/{NOME[at]}.mp4');open(o+'/seg/lista.txt','w').write(''.join(f"file '{n}.mp4'\n" for n in NOME));print('pronto',len(FR),'quadros',round(time.time()-t0),'s',flush=True)
