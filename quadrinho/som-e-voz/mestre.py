# volume final sem amassar a voz: (1) compressão lenta só na voz; (2) teto com ganho suave (janela de 30 ms, não acompanha cada vibração da voz grave)
import numpy as np,subprocess,re
from scipy.ndimage import minimum_filter1d,uniform_filter1d
from scipy.signal import resample_poly,oaconvolve
def _han(w):h=np.hanning(2*w+3)[1:-1];return h/h.sum()
def _lisa(g,w):return oaconvolve(np.pad(g,(w,w),mode='edge'),_han(w),mode='valid')
def suave(y,sr,razao=2.2,joelho=6.,abaixo=7.):
    y=np.asarray(y,'float64');e=np.sqrt(uniform_filter1d(y*y,int(.030*sr))+1e-12);L=20*np.log10(e);t=np.percentile(L[L>L.max()-30],90)-abaixo;d=L-t
    r=np.where(d<-joelho/2,0,np.where(d>joelho/2,d*(1-1/razao),(1-1/razao)*(d+joelho/2)**2/(2*joelho)));g=_lisa(-r,int(.045*sr));z=y*10**(g/20);v=np.abs(y)>.01;z*=np.sqrt((y[v]**2).mean()/(z[v]**2).mean());return z.astype('float32'),float(np.percentile(-g[v],95))
def teto(x,sr,lim,w=.015):
    p=np.abs(np.stack([resample_poly(x[:,c],4,1) for c in range(x.shape[1])],1)).max(1);p=p[:len(x)*4].reshape(-1,4).max(1);g=np.minimum(1,lim/np.maximum(p,1e-9));k=int(w*sr);g=_lisa(minimum_filter1d(g,2*k+1),k)[:len(x)];return x*g[:,None],g
def lufs(wav):r=subprocess.run(['ffmpeg','-hide_banner','-i',wav,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
def mestre(x,sr,grava,sai,voz=None,alvo=-14.0,lim=.80): # x = mistura inteira; devolve volume, pico e quanto o teto apertou onde tem voz
    g=1.;x=np.asarray(x,'float64')
    for _ in range(6):
        z,q=teto(x*g,sr,lim);grava(sai,z.astype('float32'));I,pk=lufs(sai)
        if abs(I-alvo)<.12:break
        g*=10**((alvo-I)/20)
    v=np.ones(len(x),bool) if voz is None else np.abs(voz[:len(x)])>.02;a=-20*np.log10(q[v]);print(f'volume {I} LUFS, pico {pk} | o teto aperta a voz {np.median(a):.1f} dB (meio) {np.percentile(a,95):.1f} dB (pior)');return z,q
