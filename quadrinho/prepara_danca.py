# desenhos novos (dança, giro, cambono, charuto): guia preta e vermelha, corte por figura e ampliação 4x
import sys,numpy as np,time
from PIL import Image,ImageDraw
from guia import troca
import cv2
GU={'exu-danca':[[(108,554),(120,554),(122,580),(134,597),(146,580),(150,554),(160,554),(158,585),(146,604),(134,608),(120,604),(108,580)],[(353,573),(364,573),(367,595),(382,613),(394,598),(396,573),(406,573),(405,600),(394,618),(382,625),(368,620),(353,590)],[(600,557),(612,557),(614,580),(627,597),(640,580),(642,557),(652,557),(651,585),(640,604),(627,608),(612,604),(600,580)]],
 'exu-roda':[[(152,226),(165,226),(166,262),(182,280),(200,264),(206,226),(219,226),(216,262),(202,284),(182,292),(164,286),(152,262)],[(470,222),(478,222),(470,245),(468,268),(476,282),(488,272),(497,240),(500,224),(510,224),(506,245),(496,275),(484,292),(474,293),(463,282),(458,262),(462,240)]]}
CX={'exu-danca':[(14,430,252,914),(248,448,504,924),(504,432,744,914)],'exu-roda':[(20,55,346,709),(352,55,674,709),(674,56,1002,706),(1010,55,1322,705)],'cambono':[(130,70,422,692),(552,70,822,692),(960,82,1230,693)],'exu-charuto':[(58,56,700,1284)]}
def mini(a,P): # contas pequenas: branco vira preto com um pontinho de brilho
    m=Image.new('L',(a.shape[1],a.shape[0]),0)
    for p in P:ImageDraw.Draw(m).polygon(p,fill=255)
    m=cv2.GaussianBlur(np.array(m).astype('float32')/255,(0,0),.6);c=a[...,:3].astype('float32');mi,mx=c.min(2),c.max(2);t=np.clip((mi-88)/45,0,1)*np.clip((78-(mx-mi))/26,0,1)*m;v=25+70*np.clip((mi-205)/50,0,1)**2;a[...,:3]=(c*(1-t)[...,None]+(v[...,None]*np.array([1.05,.97,.97]))*t[...,None]).clip(0,255).round();return a
if __name__=='__main__':
    n=sys.argv[1];t0=time.time()
    if n=='exu-charuto':a=troca('orig/exu-charuto.png','exu-charuto.png',[(312,372),(334,372),(338,430),(376,482),(414,430),(426,372),(444,372),(439,428),(436,452),(412,494),(376,506),(340,494),(312,440)],2.2,8)
    else:a=np.array(Image.open(f'orig/{n}.png').convert('RGBA'));a=mini(a,GU[n]) if n in GU else a;Image.fromarray(a).save(n+'.png')
    from amplia import Ampliador
    A=Ampliador('realesr-animevideov3-x4',1)
    for k,(x0,y0,x1,y1) in enumerate(CX[n]):Image.fromarray(A.rgba(a[y0:y1,x0:x1])).save(f'amp/{n}{k+1}.png',compress_level=2);print(n,k+1,(x1-x0,y1-y0),round(time.time()-t0,1),'s',flush=True)
