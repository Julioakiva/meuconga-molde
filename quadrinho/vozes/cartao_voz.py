# áudio para ele aprovar, com a fala escrita na tela: python3 cartao_voz.py <saida.mp4> <nome>…   (nomes: tia sal risadas anjo iemanja cheiro mulambo)
import sys,json,wave,numpy as np,glob,subprocess,os,textwrap
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/549310663634/scratchpad/';A='/home/user/meuconga-molde/audios/';SR=48000;TR=S+'vozes/junto-quarta/cart-'+sys.argv[1].split('/')[-1][:-4]+'/';os.makedirs(TR,exist_ok=True)
TIT={'roupa-branca':('A roupa branca da virada','quarta, 12h30'),'nivel-impossivel':('Nível impossível','quarta, 10h'),'lembro':('Lembro de tudo da gira','quarta, 15h')}
TIT.update(dict(tia=('Minha tia fala mal de macumba!','amanhã, 10h'),sal=('Joguei sal grosso na cabeça!','amanhã, 12h30'),risadas=('De quem é essa risada?','amanhã, 15h'),anjo=('Vela no chão, não!','amanhã, 18h'),iemanja=('Iemanjá devolveu meu presente!','amanhã, 20h'),cheiro=('Cheiro de café','guardado'),mulambo=('Mulambo quer dizer trapo!','quinta')))
TIT.update({'erros-virada':('5 erros na virada','quinta, 7h'),'primeira-palavra':('A primeira palavra de 2027','quinta, 18h'),'banho-virada':('Banho da virada','ensina, sem piada')})
GEN=dict(Velho=('Preto-Velho',(104,70,44)),Medium=('Médium',(28,112,108)),Oga=('Ogã',(38,92,150)),Rapaz=('Rapaz',(206,112,28)),Moca=('Moça',(150,52,110)),Tia=('Tia',(34,120,84)),Riso=('Risada',(196,60,44)),Dama=('Dama',(150,30,50)))
F=lambda t:[f for f in glob.glob(S+'tia/fontes/*.ttf') if t in f][0];fb,fk=F('Bangers'),F('Kalam-Bold');cr,pr=(255,248,232),(24,14,10)
def le(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype('float64')
def quebra(e,t,f,larg):
    L=[];a=''
    for p in t.split():
        if e.textlength((a+' '+p).strip(),font=f)>larg and a:L.append(a);a=p
        else:a=(a+' '+p).strip()
    return L+[a]
def cartao(n,quem,txt,p):
    im=Image.new('RGB',(1080,1080),cr);e=ImageDraw.Draw(im);t,h=TIT[n];cor=GEN[quem][1] if quem else (70,50,110);e.rounded_rectangle([40,40,1040,1040],60,fill=cor,outline=pr,width=12);f=ImageFont.truetype(fb,76)
    while e.textlength(t,font=f)>900:f=ImageFont.truetype(fb,f.size-3)
    e.text((540,150),t,font=f,fill=(255,214,70),anchor='mm',stroke_width=6,stroke_fill=pr);e.text((540,240),h+'  |  só a voz',font=ImageFont.truetype(fk,46),fill=cr,anchor='mm')
    if quem:
        g=ImageFont.truetype(fb,64);w=e.textlength(GEN[quem][0],font=g)/2+44;e.rounded_rectangle([540-w,345,540+w,445],40,fill=cr,outline=pr,width=8);e.text((540,395),GEN[quem][0],font=g,fill=pr,anchor='mm')
    s=92 if len(txt)<50 else 78;f=ImageFont.truetype(fk,s);L=quebra(e,txt,f,880);y=720-(len(L)-1)*s*.62
    for k,l in enumerate(L):e.text((540,y+k*s*1.24),l,font=f,fill=cr,anchor='mm',stroke_width=3,stroke_fill=pr)
    im.save(p)
sai,*N=sys.argv[1:];Y=[];C=[];t0=0
for n in N:
    if n=='risadas':
        x=le(S+'risadas/som/tudo-final.wav');J=json.load(open(S+'vozes/junto-terca/risadas-linha.json'));nome=dict(abre='(risada do Ogã)',ere='(risada do Erê)',ze='(risada do Seu Zé)',exu='(gargalhada do Seu Tranca Rua)',minha='(Ogã rindo)',longe='(gargalhada de longe)',fim='(gargalhada da Pomba Gira)')
        T=[(a,{'M':'Moca','O':'Oga'}[q],t) for q,a,b,t in J['L']]+[(v[1],'Riso',nome[k]) for k,v in J['R'].items() if k!='minha'];T.sort();x=x*.95
    else:
        x=le(A+n+'/conversa.wav');T=[(u['ini'],u['quem'],u['texto']) for u in json.load(open(A+n+'/tempos.json'))]
    r=np.sqrt((x[np.abs(x)>.01]**2).mean());x=x*min(.13/r,.95/np.abs(x).max());ab=.9;Y+=[np.zeros(int(ab*SR)),x,np.zeros(int(.5*SR))];d=len(x)/SR;E=[(0,None,TIT[n][1])]+[(ab+max(0,a-.05),q,t) for a,q,t in T];fim=ab+d+.5
    for k,(a,q,t) in enumerate(E):
        b=E[k+1][0] if k+1<len(E) else fim;p=f'{TR}{n}-{k:02d}.png';cartao(n,q,t,p);C.append((p,b-a))
y=np.concatenate(Y);w=wave.open(TR+'s.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
open(TR+'l.txt','w').write(''.join(f"file '{p}'\nduration {d:.3f}\n" for p,d in C)+f"file '{C[-1][0]}'\n")
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',TR+'l.txt','-i',TR+'s.wav','-vf','fps=15,format=yuv420p','-af','loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000','-c:v','libx264','-preset','veryfast','-tune','stillimage','-crf','23','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',sai],check=True)
print(sai.split('/')[-1],round(len(y)/SR,1),'s',os.path.getsize(sai)//1024,'KB')
