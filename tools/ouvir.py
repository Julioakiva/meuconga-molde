#!/usr/bin/env python3
"""Ouve uma música cantada e marca o segundo de cada palavra da letra, as batidas e a força da voz.
Uso: python3 tools/ouvir.py audios/ponto.mp3 audios/ponto.txt [--ate 33.5]      (a letra tem um verso por linha)
Escreve audios/ponto.json: {"versos":[[["Vou",0.06],...],...],"batidas":[...],"voz":[0..1 a cada 1/30 s]}
Os modelos (uns 520 MB, licenças abertas) são baixados uma vez para ~/.cache/meuconga. Precisa de: pip install sherpa-onnx soundfile numpy"""
import argparse, difflib, glob, json, os, re, subprocess, unicodedata
import numpy as np
CASA = os.path.expanduser(os.environ.get('MEUCONGA_MODELOS', '~/.cache/meuconga')); URL = 'https://github.com/k2-fsa/sherpa-onnx/releases/download/'
SEP, REC = 'source-separation-models/sherpa-onnx-spleeter-2stems-fp16', 'asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8'

def modelo(rel):
    d = os.path.join(CASA, os.path.basename(rel))
    if not os.path.isdir(d):
        os.makedirs(CASA, exist_ok=True); t = d + '.tar.bz2'; subprocess.run(['curl', '-sSL', '--fail', '-o', t, URL + rel + '.tar.bz2'], check=True); subprocess.run(['tar', 'xjf', t, '-C', CASA], check=True); os.remove(t)
    return d

def le(arq, sr, canais, ini=0, dur=None):
    c = ['ffmpeg', '-v', 'error', '-ss', str(ini)] + (['-t', str(dur)] if dur else []) + ['-i', arq, '-ac', str(canais), '-ar', str(sr), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).reshape(-1, canais).T.copy()

def separa(arq):
    import sherpa_onnx as so
    d = modelo(SEP); m = lambda n: [f for f in glob.glob(d + '/*.onnx') if n in f][0]
    cfg = so.OfflineSourceSeparationConfig(model=so.OfflineSourceSeparationModelConfig(spleeter=so.OfflineSourceSeparationSpleeterModelConfig(vocals=m('vocals'), accompaniment=m('accompaniment')), num_threads=4, debug=False, provider='cpu'))
    o = so.OfflineSourceSeparation(cfg).process(sample_rate=44100, samples=le(arq, 44100, 2)); return [np.asarray(s.data).mean(0) for s in o.stems], o.sample_rate

def reconhece(x16, trechos):
    import sherpa_onnx as so
    d = modelo(REC); g = lambda s: glob.glob(d + '/*' + s + '*')[0]
    r = so.OfflineRecognizer.from_transducer(encoder=g('encoder'), decoder=g('decoder'), joiner=g('joiner'), tokens=g('tokens'), num_threads=4, model_type='nemo_transducer'); out = []
    for a, b in trechos:
        x = x16[int(a * 16000):int(b * 16000)]; x = x / max(1e-6, np.abs(x).max()) * .9; s = r.create_stream(); s.accept_waveform(16000, x); r.decode_stream(s); pal = []
        for t, z in zip(s.result.tokens, s.result.timestamps):
            if t.startswith((' ', '▁')) or not pal: pal.append([t.strip(' ▁'), round(a + z, 2)])
            else: pal[-1][0] += t
        out += [p for p in pal if not out or p[1] > out[-1][1] + .02]       # trechos se sobrepõem: não repete
    return out

n = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s.lower()))
def casa(versos, ouvidas, fim):
    """encaixa a letra escrita nas palavras ouvidas e completa por interpolação as que não foram reconhecidas"""
    W = [(i, w) for i, v in enumerate(versos) for w in v.split()]; a, b = [n(w) for _, w in W], [n(w) for w, _ in ouvidas]; t = [None] * len(W); custo = np.zeros((len(a) + 1, len(b) + 1)); custo[:, 0] = np.arange(len(a) + 1); custo[0] = np.arange(len(b) + 1) * .8
    dif = lambda x, y: 1.6 * (1 - difflib.SequenceMatcher(None, x, y).ratio())
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1): custo[i, j] = min(custo[i-1, j-1] + dif(a[i-1], b[j-1]), custo[i-1, j] + 1, custo[i, j-1] + .8)
    i, j = len(a), len(b)
    while i and j:
        if custo[i, j] == custo[i-1, j-1] + dif(a[i-1], b[j-1]):
            if dif(a[i-1], b[j-1]) < .9: t[i-1] = ouvidas[j-1][1]
            i, j = i - 1, j - 1
        elif custo[i, j] == custo[i-1, j] + 1: i -= 1
        else: j -= 1
    ok = [k for k in range(len(t)) if t[k] is not None]; certas = len(ok); t = np.interp(range(len(t)), ok, [t[k] for k in ok]).round(2) if ok else np.linspace(0, fim, len(t)); vs = [[] for _ in versos]
    for (v, w), z in zip(W, t): vs[v].append([w, float(z)])
    return vs, certas, len(W)

def batidas(y, sr, fim):
    """batidas por programação dinâmica: segue o andamento mesmo quando a roda acelera ou segura"""
    h, N = 441, 2048; w = np.hanning(N); S = np.log1p(30 * np.abs(np.array([np.fft.rfft(y[i:i+N] * w)[4:420] for i in range(0, len(y) - N, h)]))); f = np.maximum(0, np.diff(S, axis=0)).sum(1); f = np.maximum(0, f - np.convolve(f, np.ones(50) / 50, 'same')); f /= f.std() + 1e-9; fps = sr / h
    ac = np.correlate(f - f.mean(), f - f.mean(), 'full')[len(f)-1:]; faixa = np.arange(int(.40 * fps), int(.75 * fps)); p = faixa[np.argmax(ac[faixa] + .5 * ac[2 * faixa] + .5 * ac[4 * faixa])]; D = f.copy(); de = np.full(len(f), -1)
    for i in range(int(p * .5), len(f)):
        k = np.arange(max(0, i - int(1.6 * p)), i - int(.6 * p)); 
        if len(k): v = D[k] - 60 * np.log((i - k) / p) ** 2; m = int(v.argmax()); D[i] = f[i] + v[m]; de[i] = k[m]
    i = int(len(D) - p + D[-int(p):].argmax()) if len(D) > p else len(D) - 1; r = []
    while i >= 0: r.append(i / fps + N / 2 / sr); i = de[i]
    return [round(float(x), 3) for x in reversed(r) if x <= fim + 1], p / fps

def main():
    p = argparse.ArgumentParser(); p.add_argument('audio'); p.add_argument('letra'); p.add_argument('--ate', type=float); o = p.parse_args()
    versos = [l.strip() for l in open(o.letra, encoding='utf-8') if l.strip()]; (voz, fundo), sr = separa(o.audio); dur = len(voz) / sr; ate = min(o.ate or dur, dur); x16 = np.interp(np.arange(0, dur, 1 / 16000), np.arange(len(voz)) / sr, voz).astype(np.float32)
    tr, a = [], 0.0
    while a < ate: tr.append((a, min(dur, a + 15))); a += 14.4
    vs, c, tot = casa(versos, reconhece(x16, tr), ate); bt, per = batidas(fundo, sr, ate); q = sr / 30; env = np.array([np.sqrt((voz[int(i*q):int((i+1)*q)] ** 2).mean()) for i in range(int(min(ate + 1, dur) * 30) - 1)]); env = np.clip(env / np.percentile(env, 95), 0, 1)
    s = os.path.splitext(o.letra)[0] + '.json'; json.dump({'versos': vs, 'batidas': bt, 'voz': [round(float(e), 2) for e in env]}, open(s, 'w', encoding='utf-8'), ensure_ascii=False); print(f'{c} de {tot} palavras achadas pela voz; batida média {60/per:.0f}/min, {len(bt)} batidas; salvo em {s}')
    for v in vs: print('  ' + ' '.join(f'{w}@{t:.2f}' for w, t in v))

if __name__ == '__main__': main()
