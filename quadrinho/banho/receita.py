# a receita do banho num papel (para a pessoa parar, ler e salvar) e as bolinhas dos cinco passos
import os,sys,math,numpy as np,cv2
AQ=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQ)
from PIL import Image,ImageDraw,ImageFont
from nanquim import Folha,curva,reta,caixa,bola,TINTA
F_=lambda n,s:ImageFont.truetype(f'{AQ}/fontes/{n}.ttf',s)
def receita():
    w,h=900,950;f=Folha(w,h,901,2);P=[(26,40),(w-34,24),(w-20,h-52),(40,h-26)];f.forma(reta(P,True,9),(255,248,226),12,mancha=.03,beira=.10,treme=.7);x=np.clip(f.pronta(),0,255);im=Image.fromarray(x.round().astype('uint8'),'RGBA');d=ImageDraw.Draw(im)
    d.rounded_rectangle((70,72,w-74,190),18,fill=(38,112,72,255),outline=(20,12,10,255),width=8);d.text((w/2-2,134),'BANHO DA VIRADA',font=F_('Bangers',92),fill=(255,226,110,255),anchor='mm')
    L=[('1','Banho normal, com sabonete'),('2','Ferve, desliga, põe as ervas','e tampa: 10 minutos'),('3','Coa e espera amornar.','Joga do pescoço pra baixo'),('4','Seca sozinho, sem toalha'),('5','Folhas na terra, e agradece')];y=248;fk=F_('Kalam-Bold',50)
    for n,*t in L:
        dy=62*len(t);c=y+dy/2-4;d.ellipse((66,c-39,144,c+39),fill=(206,52,46,255),outline=(20,12,10,255),width=6);d.text((105,c+3),n,font=F_('Bangers',58),fill=(255,250,238,255),anchor='mm')
        for k,l in enumerate(t):d.text((172,y+62*k+28),l,font=fk,fill=(44,28,20,255),anchor='lm')
        y+=dy+26
    d.line((80,y+2,w-90,y-4),fill=(190,160,110,255),width=5);d.text((w/2-2,y+44),'1 litro de água  +  1 punhado de cada erva',font=F_('Kalam-Bold',38),fill=(38,112,72,255),anchor='mm')
    z=np.array(im).astype('float32');z[...,:3]=np.minimum(z[...,:3],255);return z,y
def passo(n,cor,tinta=(255,250,238)):
    f=Folha(170,170,910+n,2);f.forma(bola(85,85,68),cor,11,mancha=.05,beira=.22);f.pena(curva([(46,66),(60,46),(84,36)]),7,cor=tuple(min(255,v+70) for v in cor));x=f.pronta();im=Image.fromarray(np.clip(x,0,255).round().astype('uint8'),'RGBA');d=ImageDraw.Draw(im);d.text((85,89),str(n),font=F_('Bangers',100),fill=(*tinta,255),anchor='mm',stroke_width=5,stroke_fill=(20,12,10,255));return np.array(im).astype('float32')
def feito():
    f=Folha(170,170,920,2);f.forma(bola(85,85,68),(64,150,84),11,mancha=.05,beira=.22);P=[(48,88),(76,116),(126,56)];f.pena(reta(P,False),30,afina=False);f.pena(reta(P,False),17,cor=(255,250,238),afina=False);return f.pronta()
if __name__=='__main__':
    r,y=receita();Z=dict(receita=r,feito=feito());Z.update({f'n{k}':passo(k,(206,52,46)) for k in range(1,6)});Z.update({f'c{k}':passo(k,(120,112,104),(228,222,212)) for k in range(1,6)});np.savez(AQ+'/receita.npz',**{k:np.clip(v,0,255).round().astype('uint8') for k,v in Z.items()});print('receita ok, sobra',900-y)
    b=lambda a:(a[...,:3]+np.array((120,170,130.))*(1-a[...,3:]/255)).clip(0,255).astype('uint8');t=np.zeros((950,900+360,3),'uint8');t[:]=(120,170,130);t[:950,:900]=b(Z['receita'])
    for k in range(5):t[k*175:k*175+170,906:1076]=b(Z[f'n{k+1}'])
    t[:170,1080:1250]=b(Z['feito']);t[175:345,1080:1250]=b(Z['c2']);cv2.imwrite(AQ+'/ver/receita.jpg',cv2.resize(t,None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA)[...,::-1],[1,90])
