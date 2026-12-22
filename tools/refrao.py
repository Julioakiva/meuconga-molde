# Acerta as palavras dos refrões repetidos que o ouvir.py perdeu: alinha cada repetição com um refrão bem medido (mesma melodia, mesmas palavras).
# python3 tools/refrao.py audios/ponto.mp3 --modelo 10,11 --repete 12,13 14,15          → só mostra a diferença
# python3 tools/refrao.py audios/ponto.mp3 --modelo 10,11 --repete 12,13 14,15 --grava  → corrige audios/ponto.json
# Os números são os versos da letra, contando a partir do zero.
import argparse, json, os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ouvir as O
a = argparse.ArgumentParser(); a.add_argument('mp3'); a.add_argument('--modelo', required=True); a.add_argument('--repete', nargs='+', required=True); a.add_argument('--grava', action='store_true')
o = a.parse_args(); arq = os.path.splitext(o.mp3)[0] + '.json'; d = json.load(open(arq)); V = d['versos']
lista = lambda s: [int(x) for x in s.split(',')]; limpa = lambda s: re.sub(r'\W', '', s.lower())
(vz, _), sr = O.separa(o.mp3); vz = np.asarray(vz, np.float32)
N, h = 4096, int(sr * .01); w = np.hanning(N); f = np.fft.rfftfreq(N, 1 / sr); ok = (f > 150) & (f < 2200); nota = (np.round(36 * np.log2(f[ok] / 440)) % 36).astype(int)
def melodia(a, b):  # 36 notas por oitava + volume, a cada 10 ms
    out = []
    for i in range(int(a * sr), int(b * sr), h):
        s = vz[max(0, i - N // 2):max(0, i - N // 2) + N]; s = np.pad(s, (0, N - len(s))); c = np.bincount(nota, np.abs(np.fft.rfft(s * w))[ok], 36); e = np.sqrt((s ** 2).mean())
        out.append(np.r_[c / (np.linalg.norm(c) + 1e-6) * min(1, e * 40), min(1, e * 20) * .6])
    return np.array(out)
seg = lista(o.modelo)[-1] + 1; mod = [p for v in lista(o.modelo) for p in V[v]]; r0, r1 = mod[0][1] - .3, min(mod[-1][1] + .8, V[seg][0][1] - .1 if seg < len(V) else 1e9); A = melodia(r0, r1)
for grupo in o.repete:
    vs = lista(grupo); alvo = [p for v in vs for p in V[v]]
    if [limpa(p[0]) for p in alvo] != [limpa(p[0]) for p in mod]: sys.exit(f'os versos {grupo} não têm as mesmas palavras do modelo {o.modelo}')
    a0 = V[vs[0] - 1][-1][1] - .2 if vs[0] else 0; a1 = V[vs[-1] + 1][0][1] if vs[-1] + 1 < len(V) else len(vz) / sr
    B = melodia(a0, a1); C = ((A[:, None] - B[None]) ** 2).sum(2); L, M = C.shape; D = np.full((L + 1, M + 1), 1e9); D[0] = np.maximum(0, np.arange(M + 1) - 60) * .1  # começar tarde custa caro: senão a primeira palavra é engolida
    for i in range(1, L + 1):
        p, r = D[i - 1], D[i]; base = C[i - 1] + np.minimum(p[:-1], p[1:] + .25)
        for j in range(1, M + 1): r[j] = min(base[j - 1], C[i - 1, j - 1] + r[j - 1] + .25)
    j = int(np.argmin(D[L, 1:])) + 1; i = L; mapa = {}
    while i > 0 and j > 0:
        mapa[i - 1] = j - 1; k = int(np.argmin([D[i - 1, j - 1], D[i - 1, j] + .25, D[i, j - 1] + .25])); i, j = (i - 1, j - 1) if k == 0 else (i - 1, j) if k == 1 else (i, j - 1)
    novos = [round(a0 + mapa.get(int(round((t - r0) * 100)), 0) / 100, 3) for _, t in mod]
    if any(y <= x for x, y in zip(novos, novos[1:])): print(f'versos {grupo}: tempos fora de ordem, confira antes de gravar')
    print(f'versos {grupo}:', ' '.join(f'{p[0]} {p[1]:.2f}→{t:.2f}' for p, t in zip(alvo, novos)))
    if o.grava:
        for p, t in zip(alvo, novos): p[1] = t
if o.grava: json.dump(d, open(arq, 'w'), ensure_ascii=False); print('gravado em', arq)
