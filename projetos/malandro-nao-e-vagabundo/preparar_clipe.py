#!/usr/bin/env python3
"""Prepara um clipe do Gemini para o vídeo do Malandro.

Uso: python3 preparar_clipe.py <video.mp4> <B|C|D> [--inicio 0] [--fim 8]
  B = Zé tirando o chapéu (cena "Salve"), C = médium soltando o corpo (cena da gira),
  D = Zé leve, depois firme (cena "direita e esquerda").

- tira o fundo (verde ou magenta, descoberto sozinho) e suaviza a borda
- recorta em volta da figura e grava clipB.webm, clipC.webm ou clipD.webm (24 quadros por segundo)
- calcula onde o clipe cai sobre a imagem parada (clipX.json), para a troca não dar pulo
Depois: python3 build.py
"""
import argparse, glob, json, os, shutil, subprocess, tempfile
import sys
import numpy as np
from PIL import Image, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "tools"))
from personagem import recorta_fundo  # o mesmo recorte das imagens do molde (funciona no verde escuro)
# contorno da figura na imagem parada (x0, y0, x1, y1): Zé = assets/ze.webp, médium = assets/medium.webp
REF = {"ze": (328, 125, 1337, 2496), "medium": (272, 4, 758, 1528)}
QUEM = {"B": "ze", "C": "medium", "D": "ze"}


def cor_do_fundo(a):
    borda = np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3), a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)])
    return np.median(borda, axis=0)


def caixa(alpha, minimo=3):
    """Caixa da figura: linhas e colunas com pelo menos `minimo` pixels visíveis (ignora sujeira)."""
    m = alpha > 64
    ys = np.where(m.sum(1) >= minimo)[0]; xs = np.where(m.sum(0) >= minimo)[0]
    if not len(ys) or not len(xs):
        return None
    return xs[0], ys[0], xs[-1] + 1, ys[-1] + 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("letra", choices=list("BCD"))
    ap.add_argument("--inicio", type=float, default=0); ap.add_argument("--fim", type=float, default=None)
    a = ap.parse_args()
    tmp = tempfile.mkdtemp()
    try:
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(a.inicio)] + (["-to", str(a.fim)] if a.fim else []) + \
              ["-i", a.video, "-an", "-vf", "fps=24", "-pix_fmt", "rgb24", f"{tmp}/f%04d.png"]
        subprocess.run(cmd, check=True)
        fs = sorted(glob.glob(f"{tmp}/f*.png"))
        if not fs:
            raise SystemExit("ERRO: nenhum quadro lido do vídeo.")
        hexkey = "#%02x%02x%02x" % tuple(int(x) for x in cor_do_fundo(np.asarray(Image.open(fs[0]).convert("RGB"))))
        # tira o fundo quadro a quadro; borda suave: come 1 pixel (tira a franja de cor) e desfoca de leve
        quadros = []
        for f in fs:
            im = recorta_fundo(Image.open(f))
            r, g, b, al = im.split()
            al = al.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.9))
            quadros.append(Image.merge("RGBA", (r, g, b, al)))
        # recorte: a caixa que contém a figura em todos os quadros, com folga
        cx = [caixa(np.asarray(q)[..., 3]) for q in quadros]
        cx = [c for c in cx if c]
        W, H = quadros[0].size
        x0 = max(0, min(c[0] for c in cx) - 12); y0 = max(0, min(c[1] for c in cx) - 12)
        x1 = min(W, max(c[2] for c in cx) + 12); y1 = min(H, max(c[3] for c in cx) + 12)
        if (x1 - x0) % 2: x1 = x1 + 1 if x1 < W else x1 - 1
        if (y1 - y0) % 2: y1 = y1 + 1 if y1 < H else y1 - 1
        for i, q in enumerate(quadros):
            q.crop((x0, y0, x1, y1)).save(f"{tmp}/c{i + 1:04d}.png")
        saida = os.path.join(AQUI, f"clip{a.letra}.webm")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "24", "-i", f"{tmp}/c%04d.png", "-c:v", "libvpx-vp9",
                        "-pix_fmt", "yuva420p", "-b:v", "4M", "-auto-alt-ref", "0", saida], check=True)
        # encaixe sobre a imagem parada, pelo primeiro quadro (que é a imagem enviada ao Gemini)
        bx0, by0, bx1, by1 = caixa(np.asarray(quadros[0])[..., 3])
        bx0 -= x0; bx1 -= x0; by0 -= y0; by1 -= y0
        sx0, sy0, sx1, sy1 = REF[QUEM[a.letra]]
        if QUEM[a.letra] == "ze":
            k = (sy1 - sy0) / (by1 - by0)          # Zé: mesma altura (do chapéu aos pés)
        else:
            k = (sx1 - sx0) / (bx1 - bx0)          # médium: mesma largura (o chapéu muda a altura)
        rx = (sx0 + sx1) / 2 - (bx0 + bx1) / 2 * k
        ry = sy1 - by1 * k                          # pés no mesmo lugar
        cw, ch = int(x1 - x0), int(y1 - y0)
        info = {"rect": [round(float(v), 1) for v in (rx, ry, cw * k, ch * k)], "quadros": len(quadros),
                "dur": round(len(quadros) / 24, 2), "fundo": hexkey, "tamanho": [cw, ch]}
        json.dump(info, open(os.path.join(AQUI, f"clip{a.letra}.json"), "w"), indent=1)
        print(f"ok: clip{a.letra}.webm  {cw}x{ch}, {len(quadros)} quadros ({info['dur']} s), fundo {hexkey}")
        print(f"   figura no 1º quadro: {by1 - by0} px de altura")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
