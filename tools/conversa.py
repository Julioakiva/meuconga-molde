#!/usr/bin/env python3
"""Vídeo de conversa: em vez da narração, usa um áudio já gravado com as vozes dos personagens.
Prepara o áudio, o tempo de cada palavra e o desenho da boca (abre, fecha, arredonda) para a boca acompanhar a fala.
Na receita: "conversa": {"audio": "audios/x/conversa.wav", "palavras": "audios/x/palavras.json", "ate": 9.0, "comeca": 0.2}
  palavras.json = {"falas": [[["Seu", 0.02, 0.30], ...], ...]}   uma lista por cena: palavra, começo e fim, no tempo do áudio
Uso: python3 tools/conversa.py receitas/<nome>.json trabalho/<nome>"""
import json, os, re, subprocess, sys, unicodedata
import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, R = 60, 16000
# desenho da boca de cada som: abre, largura, redonda, dente
A = {"a": (.80, 1.08, 0, .70), "e1": (.60, 1.14, 0, .85), "e": (.40, 1.14, 0, .85), "i": (.24, 1.20, 0, 1), "o1": (.64, .95, .45, .25), "o": (.44, .86, .75, .05), "u": (.24, .74, .95, 0),
     "mbp": (0, 1.0, .05, 0), "fv": (.09, 1.02, 0, 1), "t": (.18, 1.06, 0, .9), "x": (.22, .92, .40, .7), "k": (.30, 1.02, 0, .5), "lh": (.20, 1.04, .05, .6), "r": (.24, 1.0, .1, .4)}

def sons(palavra):
    """palavra -> [(desenho, peso no tempo)], com a sílaba forte mais longa"""
    p = re.sub(r"[^a-zà-ÿ]", "", palavra.lower())
    sem = "".join(c for c in unicodedata.normalize("NFKD", p) if not unicodedata.combining(c))
    if len(sem) != len(p):
        p = sem
    nuc = [i for i, c in enumerate(sem) if c in "aeiou" and not (c == "u" and i and sem[i-1] in "gq" and sem[i+1:i+2] in ("e", "i", "a", "o"))]
    forte = next((i for i in nuc if p[i] in "áéíóúâêôãõ"), None)
    if forte is None and nuc:
        forte = nuc[-2] if len(nuc) > 1 and re.search(r"([aeo]s?|[ae]m)$", sem) else nuc[-1]
    L, i = [], 0
    while i < len(sem):
        c, d = sem[i], sem[i:i+2]
        if d in ("lh", "nh"):
            L.append((A["lh"], .7)); i += 2; continue
        if d in ("ch",):
            L.append((A["x"], .8)); i += 2; continue
        if d in ("rr", "ss"):
            L.append((A["r" if c == "r" else "t"], .7)); i += 2; continue
        if i in nuc:
            k = {"e": "e1" if p[i] == "é" else "e", "o": "o1" if p[i] == "ó" or (i == forte and sem[i+1:i+3] == "lh") else "o"}.get(c, c)
            fim = i == nuc[-1] and i != forte and len(nuc) > 1
            if fim and c == "o": k = "u"
            if fim and c == "e": k = "i"
            L.append((A[k], 2.1 if i == forte else .95))
        elif c in "mn" and (i == len(sem) - 1 or sem[i+1] not in "aeiouh"):  # nasal no fim da sílaba: a boca quase não muda
            if L: L.append((tuple(v * (.7 if j == 0 else 1) for j, v in enumerate(L[-1][0])), .5))
        elif c in "mbp": L.append((A["mbp"], .7))
        elif c in "fv": L.append((A["fv"], .7))
        elif c in "jxg" and (c != "g" or sem[i+1:i+2] in ("e", "i")): L.append((A["x"], .7))
        elif c in "ckgq": L.append((A["k"], .6))
        elif c == "r": L.append((A["r"], .5))
        elif c in "sztdln": L.append((A["t"], .6))
        i += 1
    return L or [(A["e"], 1)]

def main():
    rec = json.load(open(sys.argv[1], encoding="utf-8")); trab = sys.argv[2]; os.makedirs(trab, exist_ok=True)
    c = rec["conversa"]; src = os.path.join(RAIZ, c["audio"]); ate = float(c.get("ate", 0)); lead = float(c.get("comeca", .2))
    falas = json.load(open(os.path.join(RAIZ, c["palavras"]), encoding="utf-8"))["falas"][:len(rec["cenas"])]
    if len(falas) < len(rec["cenas"]):
        sys.exit("conversa: há mais cenas do que falas em " + c["palavras"])
    corte = ["-t", str(ate), "-af", f"afade=t=out:st={ate-.06:.3f}:d=0.06"] if ate else []
    flac = os.path.join(trab, "conversa.flac")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, *corte, "-ac", "1", "-ar", "48000", flac], check=True)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", flac, "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    n = int((len(x) / R + lead + 1) * FPS); B = np.zeros((n, 5)); B[:, 2] = 1; quem = np.full(n, -1)
    j = int(R * .026); en = np.array([20 * np.log10(np.sqrt(np.mean(x[max(0, a-j//2):a+j//2] ** 2)) + 1e-6) if a - j//2 < len(x) else -99 for a in ((np.arange(n) / FPS - lead) * R).astype(int).clip(0)])
    en[: int(lead * FPS)] = -99
    for q, F in enumerate(falas):
        a, b = int((F[0][1] + lead) * FPS), int((F[-1][2] + lead) * FPS) + 1; pico = np.percentile(en[a:b], 92)
        for w, s0, e0 in F:
            L = sons(w); tot = sum(p for _, p in L); t = s0 + lead
            for d, p in L:
                t1 = t + (e0 - s0) * p / tot; i0, i1 = int(round(t * FPS)), max(int(round(t * FPS)) + 1, int(round(t1 * FPS)))
                B[i0:i1, 1:5] = d; B[i0:i1, 0] = 1; quem[i0:i1] = q; t = t1
        k = np.clip((en[a:b] - (pico - 27)) / 22, 0, 1); B[a:b, 1] *= np.where(k > .03, .30 + .80 * k, 0)  # mais alto o som, mais aberta a boca; silêncio fecha
    g = np.exp(-.5 * (np.arange(-6, 7) / 1.7) ** 2); g /= g.sum()
    S = np.stack([np.convolve(np.pad(B[:, i], 6, mode="edge"), g, mode="valid") for i in range(5)], 1)
    for i in range(1, n):  # quem fala vale também um pouquinho antes e depois da palavra
        if quem[i] < 0: quem[i] = quem[i-1]
    for i in range(n - 2, -1, -1):
        if quem[i] < 0: quem[i] = quem[i+1]
    json.dump({"audio": flac, "comeca": lead, "falas": [[{"w": w, "s": s, "d": round(e - s, 3)} for w, s, e in F] for F in falas],
               "boca": {"fps": FPS, "quem": [int(v) for v in quem], "d": [int(round(v * 100)) for v in S.ravel()]}}, open(os.path.join(trab, "conversa.json"), "w"), ensure_ascii=False)
    print(f"  conversa: {len(falas)} falas, {len(x)/R:.2f}s de áudio, boca em {n} momentos")

main()
