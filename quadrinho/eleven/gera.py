# conversa inteira pela ElevenLabs (plano pago): python3 gera.py <nome> [semente] -> audios/<nome>/original.mp3 + tempos.json (corte exato de cada fala) + conversa.wav
# falas em vozes/<nome>.json: [[quem, "[etiqueta] texto"], …]. Gasta 1 crédito por letra (as etiquetas contam).
import sys,json,base64,subprocess,os,re,wave,numpy as np
V='/tmp/claude-0/s/549310663634/scratchpad/vozes/';A='/home/user/meuconga-molde/audios/'
VOZ=dict(Moca='RGymW84CSmfVugnA5tvA',Oga='rpNe0HOx7heUulPiOEaG',Medium='CstacWqMhJQlnfLPxRG4',Rapaz='CstacWqMhJQlnfLPxRG4',Tia='33B4UnXyTNbgLmdEDh5P',Velho='pqHfZKP75CvOlQylNhV4')
def chama(falas,semente=None,estab=.5):
    d=dict(model_id='eleven_v3',language_code='pt',inputs=[dict(text=t,voice_id=VOZ[q]) for q,t in falas],settings=dict(stability=estab))
    if semente is not None:d['seed']=int(semente)
    r=subprocess.run(['curl','-s','--max-time','110','-X','POST','-H','Content-Type: application/json','-d','@-','https://api.elevenlabs.io/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128'],input=json.dumps(d).encode(),capture_output=True).stdout
    j=json.loads(r)
    if 'audio_base64' not in j:raise SystemExit('ERRO '+json.dumps(j,ensure_ascii=False)[:400])
    return j
def corta(pasta,falas,segs): # tempos exatos de cada fala, aparando o silêncio das pontas
    subprocess.run(['ffmpeg','-y','-v','error','-i',pasta+'/original.mp3','-ac','1','-ar','48000',pasta+'/conversa.wav'],check=True)
    w=wave.open(pasta+'/conversa.wav');s=w.getframerate();y=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float32')/32768;H=200;p=s//H;rm=np.array([np.sqrt((y[max(0,(i-2)*p):(i+2)*p]**2).mean()+1e-12) for i in range(len(y)//p)]);lim=max(.004,np.percentile(rm,92)*.045);T=[]
    for i,(q,t) in enumerate(falas):
        g=[x for x in segs if x['dialogue_input_index']==i];a,b=min(x['start_time_seconds'] for x in g),max(x['end_time_seconds'] for x in g);ant=max([x['end_time_seconds'] for x in segs if x['dialogue_input_index']==i-1] or [0]);prox=min([x['start_time_seconds'] for x in segs if x['dialogue_input_index']==i+1] or [len(y)/s]);a0,b0=max((ant+a)/2 if i else 0,a-.15),min((prox+b)/2 if i<len(falas)-1 else len(y)/s,b+.25)
        j=np.nonzero(rm[int(a0*H):int(b0*H)]>=lim)[0]
        T.append(dict(quem=q,ini=round(max(a0,a0+j[0]/H-.05),3),fim=round(min(b0,a0+j[-1]/H+.10),3),texto=re.sub(r'\s*\[[^\]]*\]\s*',' ',t).strip()))
    json.dump(T,open(pasta+'/tempos.json','w'),ensure_ascii=False,indent=0);return T
if __name__=='__main__':
    n=sys.argv[1];sem=sys.argv[2] if len(sys.argv)>2 else None;F=json.load(open(V+n+'.json',encoding='utf8'));P=A+n;os.makedirs(P,exist_ok=True);j=chama(F,sem);open(P+'/original.mp3','wb').write(base64.b64decode(j['audio_base64']));json.dump(j['voice_segments'],open(P+'/segmentos.json','w'))
    T=corta(P,F,j['voice_segments']);print('==',n,sum(len(t) for _,t in F),'letras |',len(j['voice_segments']),'pedaços')
    for x in T:print(f"{x['ini']:6.2f} {x['fim']:6.2f} {x['quem']:5s} {x['texto']}")
