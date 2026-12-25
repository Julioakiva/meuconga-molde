# tira as batidas de tambor de mão do banco de sons FluidR3 (Frank Wen, licença MIT): python3 -I tira_tambores.py FluidR3_GM.sf2 <pasta>/som/tambores
import sys,struct,wave,numpy as np,mmap,re
arq,sai=sys.argv[1:3];f=open(arq,'rb');m=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ);i=m.find(b'smpl',0,4096*16);tam=struct.unpack('<I',m[i+4:i+8])[0];base=i+8;j=m.rfind(b'shdr');n=struct.unpack('<I',m[j+4:j+8])[0]//46
R=[]
for k in range(n):
    r=m[j+8+k*46:j+8+k*46+46];nome=r[:20].split(b'\0')[0].decode('latin1');a,z,la,lz,sr,op,pc,lk,ty=struct.unpack('<IIIIIBbHH',r[20:46]);R.append((nome,a,z,sr,ty))
q=[x for x in R if re.search(r'conga|bongo|djem|tumba|quinto|hand',x[0],re.I)];print(len(R),'sons;',[(x[0],round((x[2]-x[1])/x[3],2),x[3],x[4]) for x in q])
for nome,a,z,sr,ty in q:
    y=np.frombuffer(m[base+a*2:base+z*2],'<i2');w=wave.open(f"{sai}/{re.sub(r'[^A-Za-z0-9]+','-',nome)}.wav",'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes());w.close()
