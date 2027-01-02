# voz provisória (grátis) só para acertar o tempo das cenas: grava conversa.wav, tempos.json e o segundo de cada palavra
import asyncio,json,os,subprocess,sys,wave,numpy as np,edge_tts
A,SAI=sys.argv[1].rstrip('/')+'/',sys.argv[2];px=os.environ.get('HTTPS_PROXY')
F=[tuple(x) for x in json.load(open(sys.argv[3]))]
V={'Moca':('pt-BR-FranciscaNeural','+16%','+18Hz'),'Oga':('pt-BR-AntonioNeural','+2%','-12Hz'),'Exu':('pt-BR-AntonioNeural','-4%','-38Hz')}
async def g(i,q,t):
    for k in range(4):
        try:
            c=edge_tts.Communicate(__import__('re').sub(r'\[[^\]]*\] ?','',t),V[q][0],rate=V[q][1],pitch=V[q][2],proxy=px,boundary='WordBoundary');au=b'';W=[]
            async for m in c.stream():
                if m['type']=='audio':au+=m['data']
                elif m['type']=='WordBoundary':W.append([m['text'],m['offset']/1e7,(m['offset']+m['duration'])/1e7])
            open(f'{A}{i:02d}.mp3','wb').write(au);return W
        except Exception:
            if k==3:raise
            await asyncio.sleep(1.5*(k+1))
async def tudo():return await asyncio.gather(*[g(i,*x) for i,x in enumerate(F)])
W=asyncio.run(tudo());SR=48000;y=[];t=0;T=[];L=[]
for i,(q,tx) in enumerate(F):
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'{A}{i:02d}.mp3','-ac','1','-ar',str(SR),f'{A}{i:02d}.wav'],check=True);w=wave.open(f'{A}{i:02d}.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float32')/32768
    on=np.where(np.abs(x)>.02)[0];a,b=max(0,on[0]-600),min(len(x),on[-1]+2400);x=x[a:b];y+=[x,np.zeros(int(.12*SR))];p=__import__('re').sub(r'\[[^\]]*\] ?','',tx).split();assert len(p)==len(W[i]),(p,W[i]);L.append([[u,round(t+max(0,s-a/SR),3),round(t+min(len(x)/SR,e-a/SR),3)] for u,(_,s,e) in zip(p,W[i])]);T.append(dict(quem=q,ini=round(t,3),fim=round(t+len(x)/SR,3),texto=tx));t+=len(x)/SR+.12
y=np.concatenate(y);w=wave.open(A+'conversa.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
json.dump(T,open(A+'tempos.json','w'),ensure_ascii=False);json.dump({'falas':L},open(SAI,'w'),ensure_ascii=False);print('total',round(t,2));[print(i,F[i][0],' '.join(f'{a}[{b:.2f}-{c:.2f}]' for a,b,c in l)) for i,l in enumerate(L)]
