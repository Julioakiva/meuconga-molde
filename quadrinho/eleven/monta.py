# monta conversa.wav + tempos.json com o corte certo de cada fala: python3 monta.py <nome> [k=<pasta/tN>:<fala>]…   (k = número da fala trocada; tN = tentativa do tenta.py; <fala> = número dela lá dentro)
import sys,json,os,re,subprocess,wave,numpy as np
V='/tmp/claude-0/s/549310663634/scratchpad/vozes/';A='/home/user/meuconga-molde/audios/';SR=48000;H=200
def le(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype('float64')
def pontos(y,segs,n):
    p=SR//H;rm=np.array([np.sqrt((y[max(0,(i-2)*p):(i+2)*p]**2).mean()+1e-12) for i in range(len(y)//p)]);lim=max(.004,np.percentile(rm,92)*.045);sil=[];a=None
    for i,v in enumerate(list(rm<lim)+[False]):
        if v and a is None:a=i
        if not v and a is not None:
            if i-a>=.03*H:sil.append((a/H,i/H))
            a=None
    ini=lambda k:min(x['start_time_seconds'] for x in segs if x['dialogue_input_index']==k);fim=lambda k:max(x['end_time_seconds'] for x in segs if x['dialogue_input_index']==k);C=[0.];av=[]
    for k in range(n-1):
        b=(fim(k)+ini(k+1))/2+.10;L=[((min(z,b+.45)-max(x,b-.30))*np.exp(-(max(0,x-b,b-z)/.18)),x,z) for x,z in sil if z>b-.30 and x<b+.45]
        if L:_,x,z=max(L);C.append((x+z)/2)
        else:j=np.arange(int((b-.12)*H),int((b+.25)*H));C.append(float(j[np.argmin(rm[j])]/H));av.append(k)
    C.append(len(y)/SR);T=[]
    for k in range(n):j=np.nonzero(rm[int(C[k]*H):int(C[k+1]*H)]>=lim)[0];T.append((max(C[k],C[k]+j[0]/H-.045),min(C[k+1],C[k]+j[-1]/H+.09)))
    return T,av
def monta(n,trocas={},novas=()): # novas = falas que não existem no original.mp3 (entraram depois)
    F=json.load(open(V+n+'.json',encoding='utf8'));P=A+n+'/';y=le(P+'original.mp3');T0,av=pontos(y,json.load(open(P+'segmentos.json')),len(F)-len(novas));T=[];o=0
    for k in range(len(F)):
        if k in novas:T.append(None)
        else:T.append(T0[o]);o+=1
    O=[];t=0;R=[]
    for k,(q,tx) in enumerate(F):
        gap=(.12 if (T[k] is None or T[k-1] is None) else np.clip(T[k][0]-T[k-1][1],.05,.42)) if k else .06
        if k in trocas:f,i=trocas[k];z=le(f+'.mp3');g=json.load(open(f+'.json'));Q,_=pontos(z,g,1+max(x['dialogue_input_index'] for x in g));a,b=Q[i];w=z[int(a*SR):int(b*SR)].copy()
        else:a,b=T[k];w=y[int(a*SR):int(b*SR)].copy()
        e=int(.008*SR);w[:e]*=np.linspace(0,1,e);w[-e:]*=np.linspace(1,0,e);O+=[np.zeros(int(gap*SR)),w];t+=int(gap*SR)/SR;R.append(dict(quem=q,ini=round(t,3),fim=round(t+len(w)/SR,3),texto=re.sub(r'\s*\[[^\]]*\]\s*',' ',tx).strip()));t+=len(w)/SR
    O.append(np.zeros(int(.12*SR)));x=np.concatenate(O);x*=min(1,.97/np.abs(x).max());w=wave.open(P+'conversa.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).round().astype('<i2').tobytes());w.close();json.dump(R,open(P+'tempos.json','w'),ensure_ascii=False,indent=0)
    if os.path.exists(P+'conversa-original.wav'):os.unlink(P+'conversa-original.wav')
    print('==',n,f'{len(x)/SR:.1f} s','| sem silêncio entre:',av);return R
if __name__=='__main__':
    tr={};nv=set()
    for a in sys.argv[2:]:
        k,v=a.split('=');f,i=v.rsplit(':',1)
        if k[0]=='i':k=k[1:];nv.add(int(k))
        tr[int(k)]=(f,int(i))
    for r in monta(sys.argv[1],tr,nv):print(f"{r['ini']:6.2f} {r['fim']:6.2f} {r['quem']:5s} {r['texto']}")
