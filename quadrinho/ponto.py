# tempo do ponto cantado: palavras, batidas e legenda (a letra e o áudio ficam fora do repositório, em audios/)
import os,json,numpy as np
from base import *
A_=os.path.dirname(os.path.abspath(__file__));M_=os.environ.get('MOLDE',os.path.dirname(A_));J_=json.load(open(M_+'/audios/ponto-ze-inteiro.json'))
DO=3.10;V1=J_['versos'][0];_p=[(w,float(s)) for w,s in V1];_f=[s for _,s in _p[1:]]+[_p[-1][1]+.72]
PAL=[dict(w=w,s=s,d=min(f-s,.9)-.02) for (w,s),f in zip(_p,_f)];energia=lambda t:float(J_['voz'][min(len(J_['voz'])-1,max(0,int(t*30)))])
BAT=[b for b in J_['batidas'] if b<DO+4.4];GOLPES=sorted([b for b in BAT]+[(a+b)/2 for a,b in zip(BAT,BAT[1:])])
def _corta(): # duas linhas: a vírgula do verso separa
    k=next((i for i,p in enumerate(PAL) if p['w'].endswith(',')),len(PAL)//2-1)+1;return PAL[:k],PAL[k:]
_a,_b=_corta();LINHAS=[(max(0,_a[0]['s']-.10),_b[0]['s']-.05,' '.join(p['w'] for p in _a)),(_b[0]['s']-.05,_b[-1]['s']+_b[-1]['d']+.12,' '.join(p['w'] for p in _b))]
CREME=(255,236,196,255);LETRA=[(a,z,legenda(x.strip(' ,:'),CREME,108)) for a,z,x in LINHAS]
def mostra(tl,t,y=1500): # t = tempo do ponto
    for a,z,im in LETRA:
        if a<=t<z:carimba(tl,im,t,a,540,y,0,.10)
def _nota(d): # nota musical desenhada em nanquim (simples e dupla)
    n=260;im=np.zeros((n*4,n*4,4),'float32');m=np.zeros((n*4,n*4),'uint8')
    def cab(x,y):cv2.ellipse(m,(x*4,y*4),(34*4,25*4),-24,0,360,255,-1,cv2.LINE_AA)
    if d:cab(74,196);cab(178,176);cv2.fillPoly(m,[np.array([(94,186),(108,186),(108,74),(196,54),(196,166),(212,166),(212,26),(94,54)],'int32')*4],255,cv2.LINE_AA)
    else:cab(100,196);cv2.fillPoly(m,[np.array([(120,190),(135,190),(135,92),(170,112),(178,150),(190,104),(160,72),(135,40),(120,40)],'int32')*4],255,cv2.LINE_AA)
    b=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)));f=lambda x:cv2.resize(x,(n,n),interpolation=cv2.INTER_AREA).astype('float32')/255;p,q=f(m),f(b);return np.dstack([np.array([255,211,77],'float32')*p[...,None]+np.array([24,11,7],'float32')*(q-q*p)[...,None],255*np.maximum(p,q)])
NOTA=[_nota(0),_nota(1)]
