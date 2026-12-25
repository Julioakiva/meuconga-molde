# mede o toque de uma gravação (python3 mede_toque.py ponto.mp3 <começo> <duração>): em que ponto da batida cai cada pancada e quais são fortes no grave, no médio e no agudo
import subprocess,sys,numpy as np
SR=32000;W=1024;H=80
def carrega(f,a,d):r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout;return np.frombuffer(r,'<i2').astype(float)/32768
def fluxo(x):
    n=(len(x)-W)//H;w=np.hanning(W);fr=np.fft.rfftfreq(W,1/SR);S=np.array([np.abs(np.fft.rfft(x[i*H:i*H+W]*w)) for i in range(n)]);L=np.log1p(S*20);d=np.maximum(0,L[6:]-L[:-6]);T=(np.arange(len(d))*H+W/2+3*H)/SR
    return T,{k:d[:,(fr>=a)&(fr<b)].mean(1) for k,(a,b) in dict(grave=(40,140),medio=(140,900),agudo=(2500,9000)).items()}
def dobra(T,e,B,f0,n):
    f=((T-f0)/B)%n;k=np.floor(f*24+.5).astype(int)%(n*24);return np.array([e[k==i].mean() if (k==i).any() else 0 for i in range(n*24)])
if __name__=='__main__':
    f,a,d=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);x=carrega(f,a,d);T,E=fluxo(x);T=T+a
    # acha o tempo exato da batida pelo agudo
    m=(-1,)
    for B in np.arange(.508,.525,.00025):
        for f0 in np.arange(0,B,.006):
            p=np.interp(f0+a+np.arange(int(d/B)-1)*B,T,E['agudo']).mean()
            if p>m[0]:m=(p,B,f0+a)
    _,B,f0=m;print('batida',round(B,4),'s; fase',round(f0,3))
    q=dobra(T,E['agudo'],B,f0,1);q=q/q.max();print('dentro de uma batida (agudo, 24 partes):',[int(round(v*100)) for v in q])
    for k in E:
        z=dobra(T,E[k],B,f0,8).reshape(8,24);z=z/z.max();print(k,'por tempo (0 / 1/2 / 3/4):',[[int(round(100*z[i,[(s-1)%24,s,(s+1)%24]].max())) for s in (0,12,17)] for i in range(8)])
