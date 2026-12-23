# mede a mixagem: voz x fundo por cena, picos, e se cada som bate no tempo da imagem
import sys,json,subprocess,wave,numpy as np
trab,base=sys.argv[1],sys.argv[2];SR=48000
def wav(f):
    w=wave.open(f);n=w.getnframes();a=np.frombuffer(w.readframes(n),dtype='<i2').reshape(-1,w.getnchannels()).astype(np.float32)/32768;return a.mean(1),a
def mp3(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,dtype='<f4')
P=json.load(open(trab+'/projeto.json'));fundo,_=wav(base+'-music.wav')
voz=np.zeros_like(fundo)
for f,t in zip(P['vo'],P['voAt']):
    v=mp3(f);i=int(t*SR);n=min(len(v),len(voz)-i);voz[i:i+n]+=v[:n]*2.0*.9
db=lambda x:20*np.log10(max(1e-6,float(np.sqrt(np.mean(np.square(x))))))
cenas=json.load(open(sys.argv[3])) if len(sys.argv)>3 else [[i+1,c['t0'],c['t1']] for i,c in enumerate(P['cenas'])]
print('cena   tempo          voz(dB) fundo(dB) sobra   pico do fundo')
for n,a,b in cenas:
    s=slice(int(a*SR),int(b*SR));v,f=voz[s],fundo[s];fala=np.abs(v)>.01;m=np.convolve(fala,np.ones(4800),'same')>200
    dv=db(v[m]) if m.any() else None;df=db(f[m]) if m.any() else db(f)
    print(f"{n:>3} {a:6.2f}-{b:6.2f} "+(f"{dv:8.1f} {df:8.1f} {dv-df:7.1f}" if dv is not None else f"   (sem voz) {df:6.1f}       ")+f"   {np.abs(f).max():.2f}   pausa: {db(f[~m]) if (~m).any() else 0:6.1f}")
# ataque: energia logo depois do evento contra logo antes, no fundo sem voz
ev=json.load(open(base+'-eventos.json'));ruim=[]
hp=np.diff(fundo,prepend=0) # realça os agudos
off={'queda':.55,'fogo':0,'brilho':0,'trinco':0,'portao':0}
imp={'corrente','tranco','trinco','queda','chave','estalo','letra','tambor','certo','maos','passo','tique','gira','fogo'}
def en(x,a,b):
    i,j=max(0,int(a*SR)),max(1,int(b*SR));return float(np.mean(np.square(x[i:j])))+1e-10
tot=0
for t,k,v in ev:
    if k not in imp:continue
    q=t+off.get(k,0);
    if q>P['dur']-.2:continue
    r=max(10*np.log10(en(x,q,q+.03)/en(x,q-.05,q-.008)) for x in(hp,fundo));tot+=1
    if r<1.0:ruim.append((round(q,2),k,v,round(r,1)))
print(f'{tot} sons de impacto conferidos; {len(ruim)} encobertos ou fracos:');print(ruim)
if len(sys.argv)>4:
    m,st=wav(base+'-tudo.wav');print('mixagem: pico %.2f, amostras no teto %d'%(np.abs(st).max(),int((np.abs(st)>=.999).sum())))
