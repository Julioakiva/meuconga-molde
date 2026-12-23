# procura trancos na imagem: diferença entre quadros vizinhos, fora dos cortes; e quadros congelados
import sys,json,subprocess,numpy as np
v,cenas,partes=sys.argv[1],json.load(open(sys.argv[2])),sys.argv[3]
W,H=135,240
raw=subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',f'scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],capture_output=True,check=True).stdout
F=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32);print('quadros',len(F))
D=np.abs(np.diff(F,axis=0)).mean((1,2));g=[(i+1)%5==0 for i in range(len(D))];gr=float(np.percentile(D[g],8)-np.percentile(D[~np.array(g)],8));D=D-np.array(g)*max(0,gr);print('grão que troca a cada 5 quadros: %.2f (descontado)'%gr)
import os
emenda={int(x.split('-')[1]) for x in os.listdir(partes) if x.startswith('c')}
corte={int(np.ceil((c[1]-1e-6)*30)) for c in cenas}
print('congelados fora do normal:',[round((i+1)/30,2) for i in range(len(D)) if D[i]<.015 and not g[i]][:20])
ruins=[]
for i in range(2,len(D)-2):
    q=i+1
    if q in corte:continue
    viz=np.median([D[j] for j in range(max(0,i-4),min(len(D),i+5)) if j!=i and (j+1) not in corte])
    if D[i]>2.6*viz+.8:ruins.append((q,round(q/30,2),round(float(D[i]),2),round(float(viz),2),'EMENDA' if q in emenda else ''))
print(len(ruins),'saltos:');[print('  ',r) for r in ruins[:60]]
e=[D[q-1]/(np.median([D[j] for j in range(max(0,q-5),min(len(D),q+4)) if j!=q-1 and (j+1) not in corte])+.05) for q in emenda if q>0 and q not in corte]
print('emendas dentro de cena: %d; salto médio %.2f, maior %.2f (1 = igual aos vizinhos)'%(len(e),np.mean(e),np.max(e)))
