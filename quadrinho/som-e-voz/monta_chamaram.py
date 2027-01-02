# monta a voz de "Chamaram meu nome!": velocidade só pela regra do tom do Ogã; o sussurro e a mãe ganham a distância de outro cômodo (eco leve, sem mexer no tom)
import sys,json,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
sys.path.insert(0,'/tmp/claude-0/s/549310663634/scratchpad/sab');import monta_falas as M
S='/tmp/claude-0/s/549310663634/scratchpad/vozes/';F=json.load(open(S+'chamaram.json'));P=S+'tentativas/chamaram/medidas.json';R=json.load(open(P))
for r in R:
    if r['k']==7:r['b']=17.84 # acabava dentro da fala seguinte
json.dump(R,open(P,'w'),ensure_ascii=False);m={r['k']:r for r in R};L=[]
for k,(q,t) in enumerate(F):v=1. if q!='Oga' else {4:1.03,7:1.04,8:1.03}.get(k,1.);L.append([q,t,'chamaram:v1',k,v])
M.monta('chamaram-v',L);A='/home/user/meuconga-molde/audios/chamaram-v/';w=wave.open(A+'conversa.wav');sr=w.getframerate();y=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float64')/32768;T=json.load(open(A+'tempos.json'))
def longe(x,baixo,alto,eco,seg): # voz vinda de outro cômodo
    z=sosfilt(butter(2,[baixo,alto],'band',fs=sr,output='sos'),x);n=int(seg*sr);r=np.random.default_rng(5).normal(0,1,n)*np.exp(-np.arange(n)/(seg*sr/5.5));r=sosfilt(butter(2,[300,3000],'band',fs=sr,output='sos'),r);r/=np.sqrt((r**2).sum());c=int(.14*sr);e=fftconvolve(z,r)[:len(x)+c];q=np.r_[z,np.zeros(c)]*(1-eco*.35)+e*eco;q[-int(.10*sr):]*=np.linspace(1,0,int(.10*sr))**1.5;return q*10**((M.forca(x)-M.forca(q))/20)
for k,(a_,b_,e_) in {0:(240,6500,.34),2:(260,3400,.42)}.items():
    i,j=int(T[k]['ini']*sr),int(T[k]['fim']*sr);q=longe(y[i:j],a_,b_,e_,.45);g=.92/max(.92,np.abs(q).max());y[i:i+len(q)]=q*g;T[k]['fim']=round(T[k]['ini']+len(q)/sr,3)
w=wave.open(A+'conversa.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(y,-1,1)*32767).round().astype('<i2').tobytes());w.close();json.dump(T,open(A+'tempos.json','w'),ensure_ascii=False,indent=0);[print(k,t['quem'],t['ini'],t['fim'],t['texto']) for k,t in enumerate(T)]
