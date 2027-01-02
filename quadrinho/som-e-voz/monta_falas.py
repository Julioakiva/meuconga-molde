# monta conversa.wav e tempos.json de um vídeo com falas de vários lugares: python3 monta_falas.py <pasta nova> '<lista json: [quem, texto, fonte, chave, velocidade]>'
# fonte: "tv1"/"t0" = vozes/tentativas/<grupo>/ (usa medidas-*.json) escrito como "grupo:tentativa"; ou "audio:<pasta>" = conversa-original.wav (ou conversa.wav) daquela pasta
import sys,json,os,re,subprocess,wave,numpy as np
from scipy.signal import resample_poly
S='/tmp/claude-0/s/549310663634/scratchpad/';R='/home/user/meuconga-molde/audios/';SR=48000;C={}
def ler(a):
    if a not in C:C[a]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',a,'-af','pan=mono|c0=c0','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype('float64')
    return C[a]
def pega(fonte,k):
    if fonte.startswith('audio:'):
        A=R+fonte[6:]+'/';w=A+('conversa-original.wav' if os.path.exists(A+'conversa-original.wav') else 'conversa.wav');t=json.load(open(A+'tempos.json'))[k];return ler(w)[int(t['ini']*SR):int(t['fim']*SR)].copy()
    g,s=fonte.split(':');P=S+f'vozes/tentativas/{g}/';m=[x for f in sorted(os.listdir(P)) if f.startswith('medidas') for x in json.load(open(P+f)) if x['s']==s and x['k']==k][0];return ler(P+f't{s}.mp3')[int(m['a']*SR):int(m['b']*SR)].copy()
def forca(x):h=int(.05*SR);q=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,max(1,len(x)-h),h//2)]);q=q[q>q.max()*.12];return 20*np.log10(np.sqrt((q**2).mean())+1e-9)
def monta(nome,L,alvo=-16.):
    A=R+nome+'/';os.makedirs(A,exist_ok=True);Y=[np.zeros(int(.35*SR))];T=[];t=.35
    for q,tx,fonte,k,v in L:
        x=pega(fonte,k)
        if v!=1:x=resample_poly(x,1000,int(round(1000*v)),window=('kaiser',12.)) # velocidade: tom e garganta sobem juntos, sem efeito de robô
        n=int(.006*SR);x[:n]*=np.linspace(0,1,n);n=int(.022*SR);x[-n:]*=np.linspace(1,0,n)**1.5;x*=10**((alvo-forca(x))/20);x*=min(1,.92/np.abs(x).max());T.append(dict(quem=q,ini=round(t,3),fim=round(t+len(x)/SR,3),texto=re.sub(r'\s*\[[^\]]*\]\s*',' ',tx).strip()));Y+=[x,np.zeros(int(.6*SR))];t+=len(x)/SR+.6
    y=np.concatenate(Y);w=wave.open(A+'conversa.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).round().astype('<i2').tobytes());w.close();json.dump(T,open(A+'tempos.json','w'),ensure_ascii=False,indent=0);print(nome,len(T),'falas',round(len(y)/SR,1),'s, pico',round(np.abs(y).max(),2))
if __name__=='__main__':monta(sys.argv[1],json.loads(sys.argv[2]))
