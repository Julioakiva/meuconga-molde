# caminhada com dois desenhos: A (uma perna na frente) e B (a outra na frente). Perto do meio do passo um desenho vira o outro, com um borrão de movimento só nas pernas.
import math,numpy as np,cv2
MEIA=217 # no desenho, cada pé fica a 217 pontos do meio do corpo
def pose(d,b,lim=122):
    """d de -0,5 a 0,5 em volta do apoio: movimento de cada ponto pelo papel (F = da frente, T = de trás)"""
    a=min(.5,abs(d));St=434*b;q=min(MEIA-St/2+a*St,lim);k=q/MEIA;alto=46*math.sin(math.pi*a)**1.1;fr,tr=(alto,0) if d<0 else (0,alto)
    return dict(peF=(q,-fr),torF=(q*.84,-fr*.8),joeF=(q*.36,-fr*.42),peT=(-q,-tr),torT=(-q*.88,-tr*.85),joeT=(-q*.24,-tr*.40),maoF=(k*150,k*26),cotF=(k*52,0),maoT=(-k*112,-k*10),cotT=(-k*32,0)),k
def passo(f,b=.74):
    """f: quantos passos já deu (0 = A de pernas abertas, 1 = B, 2 = A…); b: tamanho do passo (1 = o do desenho). O corpo anda 434*b por passo.
    Devolve [(0=A ou 1=B, movimentos, peso)], quanto as pernas estão juntas e a força do borrão (0 a 1)"""
    s=math.floor(f+.5);d=f-s;m,k=pose(d,b);x=max(0,(abs(d)-.33)/.17);L=[(int(s)%2,m,1-.5*x)]
    if x>0:L.append((int(s+(1 if d>0 else -1))%2,pose(-d,b)[0],.5*x))
    return L,k,x
def nomes(m,perna,mao): # troca os papéis (frente/trás) pelos nomes dos pontos: perna e mão que estão na frente naquele desenho
    o={'E':'D','D':'E'};r={}
    for n,v in m.items():l=mao if n[:3] in('mao','cot') else perna;r[n[:-1]+(l if n[-1]=='F' else o[l])]=v
    return r
def borra(x,y0,y1,forca,cam=90): # borrão deitado que cresce do quadril (y0) até o pé (y1)
    if forca<=0:return x
    w=max(3,int(cam*forca))|1;y0,y1=int(max(0,y0)),int(min(x.shape[0],y1));p=x[y0:y1];g=np.clip((np.arange(y1-y0)/max(1,(y1-y0)*.45)),0,1)[:,None,None].astype('float32')*min(1,forca*1.6);x[y0:y1]=p*(1-g)+cv2.blur(p,(w,1))*g;return x
