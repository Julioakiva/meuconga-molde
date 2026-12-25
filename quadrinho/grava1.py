# grava a abertura e a cena 1 nos mesmos moldes da conversa
import sys,os,subprocess,time
from multiprocessing import Pool
o=sys.argv[1];qual=sys.argv[2];sys.argv=[sys.argv[0],o,'nada'];sys.path.insert(0,o)
import importlib
M=importlib.import_module({'abertura':'abertura','cena1':'cena1','ogan':'ogan'}[qual]);N=round(M.FIMA*30) if qual=='abertura' else M.ND if qual=='ogan' else M.N
X264=['-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-g','60','-bf','2','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-video_track_timescale','15360']
def q(i):return M.quadro(i).tobytes()
if __name__=='__main__':
    t0=time.time();G=o+'/seg';os.makedirs(G,exist_ok=True);ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv',*X264,f'{G}/tmp-{qual}.mp4'],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for f in p.imap(q,range(N),chunksize=2):ff.stdin.write(f)
    ff.stdin.close();ff.wait();os.replace(f'{G}/tmp-{qual}.mp4',f'{G}/{qual}.mp4');print(qual,N,'quadros',round(time.time()-t0),'s',flush=True)
