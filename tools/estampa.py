#!/usr/bin/env python3
"""Transforma um personagem (imagem ou vídeo com fundo transparente) em estampa de baralho: poucas tintas, traço preto e retícula.
Uso: python3 tools/estampa.py entrada.(webp|png|webm) saida.webp|pasta [--escala 1.8] [--fps 15] [--de 0 --ate 10] [--recorte x0,y0,x1,y1]
Vídeo vira uma pasta com quadros 000.webp, 001.webp... A pele azulada vira morena; vermelhos continuam vermelhos; o resto vira creme."""
import argparse, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np
cv2.setNumThreads(1)
cor = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], np.float32)
TINTA = cor('#160d0b')
CREME = [(0.0, '#4a2f22'), (.30, '#a98a62'), (.52, '#d9c398'), (.68, '#f3e5c6'), (.82, '#fff8e8')]
PELE = [(0.0, '#2b130c'), (.24, '#55291a'), (.40, '#83472c'), (.57, '#a8663f'), (.80, '#c88b5b')]
VERM = [(0.0, '#6b0810'), (.20, '#a50f18'), (.33, '#cf1a20'), (.52, '#e8443a')]

def degraus(L, rampa, macio=.018):
    """escada de cores: cada faixa de luz vira uma tinta só, com a borda da faixa levemente macia"""
    out = np.broadcast_to(cor(rampa[0][1]), L.shape + (3,)).copy()
    for lim, c in rampa[1:]:
        k = np.clip((L - lim) / macio + .5, 0, 1)[..., None]; out = out * (1 - k) + cor(c) * k
    return out

def estampa(rgba, escala=1.0, reticula=7.0, contorno=4):
    a = rgba[..., 3].astype(np.float32) / 255; rgb = rgba[..., :3].astype(np.float32)
    if escala != 1:
        d = (round(rgba.shape[1] * escala), round(rgba.shape[0] * escala)); pre = cv2.resize(rgb * a[..., None], d, interpolation=cv2.INTER_CUBIC); a = np.clip(cv2.resize(a, d, interpolation=cv2.INTER_CUBIC), 0, 1)
        rgb = np.clip(pre / np.maximum(a, .02)[..., None], 0, 255)
    H, W = a.shape; dentro = a > .5
    m = cv2.GaussianBlur(a, (0, 0), 6); fora = cv2.GaussianBlur(rgb * a[..., None], (0, 0), 6) / np.maximum(m, .02)[..., None]; rgb = np.where(dentro[..., None], rgb, fora)   # continua a cor para fora: sem halo na borda
    liso = cv2.bilateralFilter(rgb.astype(np.uint8), 0, 26, 3.2 * max(1, escala)).astype(np.float32); hsv = cv2.cvtColor(liso.astype(np.uint8), cv2.COLOR_RGB2HSV)
    h, s, L = hsv[..., 0].astype(int), hsv[..., 1].astype(int), (liso @ np.array([.299, .587, .114], np.float32)) / 255
    macio = lambda b: np.clip(cv2.GaussianBlur(b.astype(np.float32), (0, 0), 1.3) * 1.6 - .3, 0, 1)[..., None]
    azul = ((h > 78) & (h < 130) & (s > 13)).astype(np.uint8); k3 = max(3, int(3 * escala)) | 1; azul = cv2.morphologyEx(azul, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k3 * 2 + 1,) * 2)); azul = cv2.morphologyEx(azul, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k3,) * 2))      # brilhos claros da pele também são pele
    pele = macio(azul > 0); verm = macio(((h < 9) | (h > 168)) & (s > 118))
    base = degraus(L, CREME); base = base * (1 - verm) + degraus(L, VERM) * verm; base = base * (1 - pele) + degraus(L * 1.12, PELE) * pele
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); u, v = (xx + yy) * .7071, (xx - yy) * .7071; pt = (np.cos(u * 2 * np.pi / reticula) + np.cos(v * 2 * np.pi / reticula)) / 4 + .5      # pontos a 45 graus
    escuro = np.clip((.60 - L) * 1.25, 0, .62) * (1 - .62 * pele[..., 0]) * (1 - .35 * verm[..., 0]); ret = np.clip((pt - (1 - escuro)) * reticula * .55 + .5, 0, 1) * (escuro > .03)
    g = (rgb @ np.array([.299, .587, .114], np.float32)) / 255; sg = 1.15 * max(1, escala * .8); d1, d2 = cv2.GaussianBlur(g, (0, 0), sg), cv2.GaussianBlur(g, (0, 0), sg * 1.7); traco = np.clip((-(d1 - d2) - .0125) * 46, 0, 1)     # traço nas dobras e no rosto
    ink = np.maximum(traco, ret * .92)[..., None]; out = base * (1 - ink) + TINTA * ink
    al = np.clip((cv2.GaussianBlur(a, (0, 0), 1.1) - .5) * 3 + .5, 0, 1)
    if contorno:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * contorno + 1,) * 2); g2 = cv2.GaussianBlur(cv2.dilate(al, k), (0, 0), .8); out = out * al[..., None] + TINTA * (1 - al[..., None]); al = np.maximum(al, g2)
    return np.dstack([np.clip(out, 0, 255), al * 255]).astype(np.uint8)

def grava(p, im, q=88):
    from PIL import Image; Image.fromarray(im, 'RGBA').save(p, quality=q, method=2)

def main():
    p = argparse.ArgumentParser(); p.add_argument('entrada'); p.add_argument('saida'); p.add_argument('--escala', type=float, default=1); p.add_argument('--fps', type=float, default=15)
    p.add_argument('--de', type=float, default=0); p.add_argument('--ate', type=float, default=10); p.add_argument('--recorte'); p.add_argument('--reticula', type=float, default=7); p.add_argument('--contorno', type=int, default=4); o = p.parse_args()
    rec = [int(v) for v in o.recorte.split(',')] if o.recorte else None; corta = lambda x: x[rec[1]:rec[3], rec[0]:rec[2]] if rec else x
    if not o.entrada.endswith(('.webm', '.mov', '.mp4')):
        from PIL import Image; grava(o.saida, estampa(corta(np.asarray(Image.open(o.entrada).convert('RGBA'))), o.escala, o.reticula, o.contorno), 92); return
    os.makedirs(o.saida, exist_ok=True); w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', o.entrada], capture_output=True, text=True).stdout.split(','))
    bruto = subprocess.run(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-ss', str(o.de), '-t', str(o.ate - o.de), '-i', o.entrada, '-vf', f'fps={o.fps}', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True).stdout
    q = np.frombuffer(bruto, np.uint8).reshape(-1, h, w, 4)
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda i: grava(f'{o.saida}/{i:03d}.webp', estampa(corta(q[i]), o.escala, o.reticula, o.contorno)), range(len(q))))
    print(len(q), 'quadros em', o.saida)

if __name__ == '__main__': main()
