# peças de "Cheiro de cigarro, e ninguém fuma!": a casa azul à noite, a janela por dentro com a rua lá fora, o calendário e os comentários (sem nome de ninguém)
import sys,numpy as np,cv2,math
o='/tmp/claude-0/s/549310663634/scratchpad/cigarro-video';S='/tmp/claude-0/s/549310663634/scratchpad/';sys.path.insert(0,o)
from nanquim import Folha,curva,reta,caixa,bola,TINTA
from PIL import Image,ImageDraw,ImageFont
FT=lambda n,t:ImageFont.truetype(S+f'tia/fontes/{n}.ttf',int(t))
PX0,PY0,PX1,PY1=190,300,890,1660
def pinta(im,m,c,p=.75):l=im.mean(2,keepdims=True)/112.;return im*(1-m)+np.clip(l**p*np.array(c,'float32'),0,255)*m
def casa(): # a mesma porta, numa casa azul
    im=np.load(S+'canela/casa.npz')['pf'].astype('float32');m=np.ones(im.shape[:2],'float32');m[PY0-110:PY0-2,PX0-101:PX1+101]=0;m[PY0-4:PY1+8,PX0-79:PX1+79]=0;m[PY1-8:]=0;[cv2.fillPoly(m,[np.array(P,'int32')],1.) for P in([(0,PY1-8),(62,PY1-8),(18,PY1+140),(22,PY1+196),(0,PY1+196)],[(1080,PY1-8),(1018,PY1-8),(1062,PY1+140),(1058,PY1+196),(1080,PY1+196)])];m=cv2.GaussianBlur(m,(0,0),1.2)[...,None];return pinta(im,m,(112,152,196))
def janela(): # a janela de madeira, com a parede clara
    a=np.load(S+'trancarua/cache/janela.npz')['mold'].astype('float32');h,w=a.shape[:2];m=np.zeros((h,w),'float32');m[:]=0;P=[(0,0),(w,0),(w,356),(1052,378),(1052,362),(192,362),(192,378),(0,356)];cv2.fillPoly(m,[np.array(P,'int32')],1.);P=[(0,h),(w,h),(w,1540),(1052,1500),(1112,1500),(1108,1548),(134,1548),(130,1500),(190,1500),(0,1540)];cv2.fillPoly(m,[np.array(P,'int32')],1.);m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]*(a[...,3:]/255);rgb=pinta(a[...,:3],m,(226,206,168),.72);return np.dstack([rgb*(a[...,3:]/255),a[...,3]])
def rua(): # lá fora: o céu, os telhados e a casa do vizinho com a luz acesa
    w,h=1300,1300;q=np.zeros((h,w,3),'float32');v=np.linspace(0,1,h)[:,None,None];q[:]=np.array((20,26,72),'float32')*(1-v)+np.array((84,84,150),'float32')*v;r=np.random.default_rng(5)
    for _ in range(80):cv2.circle(q,(int(r.random()*w),int(r.random()*h*.6)),int(2+3*r.random()),(238,242,255),-1,cv2.LINE_AA)
    for x,y,l,c in((-60,800,330,(46,42,86)),(930,820,420,(42,38,80)),(250,890,330,(38,34,74))):
        P=np.array([(x,h+20),(x,y),(x+l/2,y-110),(x+l,y),(x+l,h+20)],'float32');cv2.fillPoly(q,[np.round(P*16).astype('int32')],c,cv2.LINE_AA,4);cv2.polylines(q,[np.round(P*16).astype('int32')],True,TINTA,9,cv2.LINE_AA,4)
    x,y,l=560,690,470;P=np.array([(x,h+20),(x,y),(x+l/2,y-150),(x+l,y),(x+l,h+20)],'float32');cv2.fillPoly(q,[np.round(P*16).astype('int32')],(108,84,120),cv2.LINE_AA,4);cv2.polylines(q,[np.round(P*16).astype('int32')],True,TINTA,11,cv2.LINE_AA,4)
    T=np.array([(x-40,y+16),(x+l/2,y-170),(x+l+40,y+16),(x+l/2,y-96)],'float32');cv2.fillPoly(q,[np.round(T*16).astype('int32')],(150,72,62),cv2.LINE_AA,4);cv2.polylines(q,[np.round(T*16).astype('int32')],True,TINTA,11,cv2.LINE_AA,4)
    cv2.rectangle(q,(x+130,y+90),(x+340,y+330),(255,214,120),-1);cv2.rectangle(q,(x+130,y+90),(x+340,y+330),TINTA,11,cv2.LINE_AA);cv2.line(q,(x+235,y+90),(x+235,y+330),TINTA,8,cv2.LINE_AA);cv2.line(q,(x+130,y+210),(x+340,y+210),TINTA,8,cv2.LINE_AA);return q
DIAS=[(c,l) for l in range(6) for c in range(7)]
def calendario(): # a folha do mês, para marcar os dias em que o cheiro voltou (1º de janeiro de 2027 é sexta)
    w,h=820,860;f=Folha(w,h,21,2);f.forma(reta([(16,16),(w-16,14),(w-18,h-18),(18,h-16)],True,12),(250,246,236),13,mancha=.02,beira=.10,treme=.5);f.forma(reta([(16,16),(w-16,14),(w-16,170),(16,172)],True,12),(206,46,42),11,mancha=.03,beira=.08,treme=.4);im=Image.fromarray(np.clip(f.pronta(),0,255).round().astype('uint8'),'RGBA');d=ImageDraw.Draw(im);d.text((w/2,96),'JANEIRO',font=FT('Bangers',138),fill=(255,250,240,255),anchor='mm')
    for c,n in enumerate('DSTQQSS'):d.text((76+c*111,216),n,font=FT('Bangers',62),fill=(206,46,42,255),anchor='mm')
    n=1
    for l in range(6):
        for c in range(7):
            if (l,c)>=(0,5) and n<=31:d.text((76+c*111,300+l*98),str(n),font=FT('Kalam-Bold',58),fill=(40,34,60,255),anchor='mm');n+=1
    return np.array(im).astype('float32')
def balao(txt,cor,lado=1): # um comentário: a bolinha da pessoa e a frase
    e=3;f=FT('Kalam-Bold',66*e);L_=f.getlength(txt)/e;w,h=int(L_+250),150;im=Image.new('RGBA',(w*e,h*e),(0,0,0,0));d=ImageDraw.Draw(im);z=lambda *a:[v*e for v in a]
    d.rounded_rectangle(z(140,20,w-14,h-18),radius=46*e,fill=(20,12,10,255));d.polygon([(122*e,86*e),(168*e,58*e),(168*e,112*e)],fill=(20,12,10,255));d.rounded_rectangle(z(149,29,w-23,h-27),radius=38*e,fill=(255,253,246,255));d.polygon([(136*e,86*e),(172*e,68*e),(172*e,102*e)],fill=(255,253,246,255))
    d.ellipse(z(10,26,118,134),fill=(20,12,10,255));d.ellipse(z(18,34,110,126),fill=(*cor,255));m=Image.new('L',im.size,0);ImageDraw.Draw(m).ellipse(z(18,34,110,126),fill=255);p=Image.new('RGBA',im.size,(0,0,0,0));q=ImageDraw.Draw(p);q.ellipse(z(47,50,81,86),fill=(255,250,240,255));q.ellipse(z(30,92,98,160),fill=(255,250,240,255));im.paste(p,(0,0),Image.composite(p.getchannel('A'),Image.new('L',im.size,0),m));d.text(((149+w-23)/2*e,82*e),txt,font=f,fill=(34,24,30,255),anchor='mm');a=np.array(im.resize((w,h),Image.LANCZOS)).astype('float32');a[...,:3]*=a[...,3:]/255;return a
if __name__=='__main__':
    G=dict(casa=casa(),janela=janela(),rua=rua(),cal=calendario());CO=((214,92,84),(86,150,196),(236,176,72),(110,168,110),(170,120,190),(226,130,160))
    for k,t in enumerate(('É de cigarro?','E de cigarro?','E cigarro?','Aqui é de cigarro!','E cheiro de cigarro?','Cigarro, quem é?')):G[f'b{k}']=balao(t,CO[k])
    np.savez_compressed(o+'/cigarro.npz',**{k:np.clip(v,0,255).round().astype('uint8') for k,v in G.items()})
    def ve(a,w,h,bg=(120,150,170)):
        a=a.astype('float32')
        if a.shape[2]==4:a=a[...,:3]+np.array(bg,'float32')*(1-a[...,3:]/255)
        k=min(w/a.shape[1],h/a.shape[0]);q=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);r=np.full((h,w,3),80,'float32');r[:q.shape[0],:q.shape[1]]=q;return r
    L=[ve(G['casa'],420,800),ve(G['janela'],470,800),ve(G['rua'],470,800),ve(G['cal'],600,800)];B=np.vstack([ve(G[f'b{k}'],640,133) for k in range(6)]);B=np.vstack([B,np.full((800-B.shape[0],640,3),80,'float32')]);cv2.imwrite(o+'/ver/pecas.jpg',np.hstack(L+[B])[...,::-1].clip(0,255).astype('uint8'),[1,90])
