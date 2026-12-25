# troca as contas brancas da guia por contas pretas (guia de Exu: preta e vermelha), com o mesmo brilho e contorno do desenho
import sys,numpy as np,cv2
from PIL import Image
def troca(ent,sai,poly,rmin,rmax,redonda=False):
    a=np.array(Image.open(ent).convert('RGBA'));H,W=a.shape[:2];Z=4;g=cv2.resize(a[...,:3],(W*Z,H*Z),interpolation=cv2.INTER_CUBIC).astype('float32');m=np.zeros((H*Z,W*Z),'uint8');cv2.fillPoly(m,[(np.array(poly)*Z).astype('int32')],255)
    mx,mi=g.max(2),g.min(2);b=((mi>112)&(mx-mi<62)&(m>0)).astype('uint8');b=cv2.morphologyEx(b,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(rmin*Z*.7)|1,)*2));n,L,S,C=cv2.connectedComponentsWithStats(b);k=0;beira=set(np.unique(L[(m>0)&(cv2.erode(m,np.ones((7,7),'uint8'))==0)]))
    yy,xx=np.mgrid[0:H*Z,0:W*Z].astype('float32');out=g.copy()
    for i in range(1,n):
        r=np.sqrt(S[i,4]/np.pi)/Z;w,h=S[i,2]/Z,S[i,3]/Z
        if not rmin<=r<=rmax or redonda and (i in beira or not .62<w/h<1.6 or S[i,4]/(S[i,2]*S[i,3])<.55):continue # fora: pedaço de blusa
        k+=1;cx,cy=C[i];R=max(w,h)/2*Z+Z*.6;x0,x1,y0,y1=[int(v) for v in(max(0,cx-R-4),min(W*Z,cx+R+4),max(0,cy-R-4),min(H*Z,cy+R+4))];X,Y=(xx[y0:y1,x0:x1]-cx)/R,(yy[y0:y1,x0:x1]-cy)/R;d=np.hypot(X,Y)
        v=26+20*np.clip(1-np.hypot(X+.18,Y+.22)/.95,0,1)-14*np.clip((d-.6)/.4,0,1);cor=np.dstack([v*1.06,v*.97,v*.97]);br=np.exp(-(((X+.30)/.20)**2+((Y+.36)/.15)**2))[...,None];cor=cor*(1-br*.78)+np.array([206,198,196])*br*.78;br=np.exp(-(((X-.30)/.26)**2+((Y-.46)/.12)**2))[...,None];cor=cor+np.array([58,40,40])*br*.5 # brilho de vela e reflexo vermelho
        z=(cv2.dilate((L[y0:y1,x0:x1]==i).astype('uint8'),np.ones((5,5),'uint8'))>0).astype('float32');z=cv2.GaussianBlur(z,(0,0),1.3)[...,None];q=out[y0:y1,x0:x1];q[:]=q*(1-z)+cor*z
    r=cv2.resize(out,(W,H),interpolation=cv2.INTER_AREA).clip(0,255).round().astype('uint8');dif=np.abs(r.astype(int)-a[...,:3]).max(2)>6;a[...,:3][dif]=r[dif];Image.fromarray(a).save(sai);print(ent,'contas trocadas:',k);return a
def pinta(arq,L): # contas que o contorno aberto não deixou achar: (x, y, raio)
    a=np.array(Image.open(arq).convert('RGBA'));Z=6
    for cx,cy,r in L:
        x0,y0=int(cx-r-3),int(cy-r-3);w=int(2*r+7);q=a[y0:y0+w,x0:x0+w,:3];g=cv2.resize(q,(w*Z,w*Z),interpolation=cv2.INTER_CUBIC).astype('float32');Y,X=np.mgrid[0:w*Z,0:w*Z].astype('float32')/Z;X,Y=(X+x0-cx)/r,(Y+y0-cy)/r;d=np.hypot(X,Y)
        v=26+20*np.clip(1-np.hypot(X+.18,Y+.22)/.95,0,1)-14*np.clip((d-.6)/.4,0,1);cor=np.dstack([v*1.06,v*.97,v*.97]);br=np.exp(-(((X+.30)/.20)**2+((Y+.36)/.15)**2))[...,None];cor=cor*(1-br*.78)+np.array([206,198,196])*br*.78;m=np.clip((1-d)*r*2+.5,0,1)[...,None]
        q[:]=cv2.resize(g*(1-m)+cor*m,(w,w),interpolation=cv2.INTER_AREA).clip(0,255).round().astype('uint8')
    Image.fromarray(a).save(arq)
if __name__=='__main__':
    PT=[(250,1130),(300,1130),(330,1240),(362,1344),(318,1344),(280,1262)];PD=[(540,1085),(592,1085),(596,1344),(548,1344)]
    for n in('exu-perto','exu-ri'):
        a=np.array(Image.open(f'orig/{n}.png').convert('RGBA'));Image.fromarray(a).save(f'{n}.png')
        for p in(PT,PD):troca(f'{n}.png',f'{n}.png',p,5,17)
    CO=[(312,372),(334,372),(338,430),(376,482),(414,430),(426,372),(446,372),(442,440),(412,494),(376,506),(340,494),(312,440)]
    for n in('exu-pe','exu-capa'):troca(f'orig/{n}.png',f'{n}.png',CO,2.2,8)
