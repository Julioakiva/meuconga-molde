#!/usr/bin/env python3
"""Cadastra personagens no molde.

  Imagem parada (fundo transparente, verde ou magenta):
    python3 tools/personagem.py novo <id> <imagem.png> [--nome "Pombagira"] [--cores vermelho|noite|verde|azul|dourado|roxo|branco]

  Clipe com movimento (vídeo do Gemini/Veo com fundo verde ou magenta):
    python3 tools/personagem.py clipe <id> <nome_do_clipe> <video.mp4> [--inicio 0] [--fim 10]

O <id> é curto e sem acento (ex.: pombagira, preto-velho). O clipe vira personagens/<id>/<nome_do_clipe>.webm
e é usado na receita com "clipe": "<nome_do_clipe>"."""
import argparse, glob, json, os, shutil, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageFilter

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PALETAS = {
    "vermelho": {"fundo0": "#0c0303", "fundo1": "#2c0806", "fundo2": "#120303", "luz1": "#ff3b1f", "luz2": "#ffb347", "ouro": "#ffc24d", "saudacao": "#ff4a32"},
    "noite":    {"fundo0": "#120d0b", "fundo1": "#1e1512", "fundo2": "#0e0a09", "luz1": "#ff9f3a", "luz2": "#f3b23f", "ouro": "#ffd884", "saudacao": "#ffd884"},
    "verde":    {"fundo0": "#04130d", "fundo1": "#08291c", "fundo2": "#03170f", "luz1": "#22c07f", "luz2": "#c6f24e", "ouro": "#ffd27a"},
    "azul":     {"fundo0": "#03101c", "fundo1": "#06243f", "fundo2": "#020c16", "luz1": "#2f8cff", "luz2": "#9fe3ff", "ouro": "#e8f4ff", "saudacao": "#9fe3ff"},
    "dourado":  {"fundo0": "#140d02", "fundo1": "#3a2604", "fundo2": "#120b02", "luz1": "#ffb000", "luz2": "#ffe27a", "ouro": "#ffe9a6", "saudacao": "#ffd24a"},
    "roxo":     {"fundo0": "#0d0614", "fundo1": "#26103a", "fundo2": "#0a0410", "luz1": "#b04bff", "luz2": "#ff7ad9", "ouro": "#ffd27a", "saudacao": "#ff7ad9"},
    "branco":   {"fundo0": "#0b0d12", "fundo1": "#1d2430", "fundo2": "#0a0c10", "luz1": "#9fb7ff", "luz2": "#ffffff", "ouro": "#fff3cf", "saudacao": "#ffffff"},
}

def cor_do_fundo(arr):
    """cor dominante nas bordas da imagem (o fundo verde/magenta)"""
    b = np.concatenate([arr[:8].reshape(-1, 3), arr[-8:].reshape(-1, 3), arr[:, :8].reshape(-1, 3), arr[:, -8:].reshape(-1, 3)])
    return np.median(b, axis=0)

def recorta_fundo(img):
    a = np.asarray(img.convert("RGBA")).astype(np.float32)
    if (a[..., 3] < 250).mean() > .05:  # já tem transparência
        return img.convert("RGBA")
    rgb = a[..., :3]; key = cor_do_fundo(rgb.astype(np.uint8))
    dist = np.sqrt(((rgb - key) ** 2).sum(-1))
    # mede quanto o fundo varia (na moldura da imagem) e corta logo acima disso:
    # assim o que é escuro ou parecido com o fundo (cabelo, faixa do chapéu) não fica transparente
    m = max(2, min(dist.shape) // 50)
    moldura = np.concatenate([dist[:m].ravel(), dist[-m:].ravel(), dist[:, :m].ravel(), dist[:, -m:].ravel()])
    t0 = float(np.clip(np.percentile(moldura, 99) + 8, 25, 60))
    alpha = np.clip((dist - t0) / 40, 0, 1)
    # tira o "vazamento" da cor do fundo nas bordas
    kd = key - key.mean(); kd = kd / (np.linalg.norm(kd) + 1e-6)
    v = rgb - rgb.mean(-1, keepdims=True); s = np.clip((v * kd).sum(-1), 0, None)
    borda = alpha < .999
    rgb2 = rgb - (s * .95 * borda)[..., None] * kd
    out = np.dstack([np.clip(rgb2, 0, 255), alpha * 255]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")

def novo(a):
    pdir = os.path.join(RAIZ, "personagens", a.id); os.makedirs(pdir, exist_ok=True)
    im = recorta_fundo(Image.open(a.imagem))
    bb = im.split()[-1].point(lambda v: 255 if v > 40 else 0).getbbox()
    if not bb:
        sys.exit("Não achei o personagem na imagem (o fundo é de uma cor só?).")
    m = int((bb[3] - bb[1]) * .03)
    im = im.crop((max(0, bb[0] - m), max(0, bb[1] - m), min(im.width, bb[2] + m), min(im.height, bb[3] + m)))
    if im.height > 2000:
        im = im.resize((round(im.width * 2000 / im.height), 2000), Image.LANCZOS)
    im.save(os.path.join(pdir, "imagem.webp"), quality=90, method=6)
    ip = os.path.join(pdir, "info.json")
    info = json.load(open(ip, encoding="utf-8")) if os.path.exists(ip) else {}
    info["nome"] = a.nome or info.get("nome", a.id)
    if a.cores or "cores" not in info:
        info["cores"] = PALETAS.get(a.cores or "verde", PALETAS["verde"])
    json.dump(info, open(ip, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"ok: personagens/{a.id}/imagem.webp ({im.width}x{im.height})")

def clipe(a):
    pdir = os.path.join(RAIZ, "personagens", a.id); os.makedirs(pdir, exist_ok=True)
    tmp = tempfile.mkdtemp()
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(a.inicio)] + (["-to", str(a.fim)] if a.fim else []) + \
          ["-i", a.video, "-an", "-vf", "fps=24,scale=-2:'min(1100,ih)'", "-t", "10", "-pix_fmt", "rgb24", f"{tmp}/f%04d.png"]
    subprocess.run(cmd, check=True)
    fs = sorted(glob.glob(f"{tmp}/f*.png"))
    if not fs:
        sys.exit("Não consegui ler quadros do vídeo.")
    hexkey = "#%02x%02x%02x" % tuple(int(x) for x in cor_do_fundo(np.asarray(Image.open(fs[0]).convert("RGB"))))
    # tira o fundo quadro a quadro com o mesmo recorte das imagens (o chromakey do ffmpeg apagava o
    # terno branco no verde escuro); borda suave: come 1 pixel e desfoca de leve
    for f in fs:
        r, g, b, al = recorta_fundo(Image.open(f)).split()
        al = al.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.9))
        Image.merge("RGBA", (r, g, b, al)).save(f)
    out = os.path.join(pdir, a.nome + ".webm")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "24", "-i", f"{tmp}/f%04d.png", "-c:v", "libvpx-vp9",
                    "-pix_fmt", "yuva420p", "-b:v", "2M", "-auto-alt-ref", "0", out], check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    if not os.path.exists(os.path.join(pdir, "imagem.webp")):  # sem imagem parada: usa um quadro do clipe
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-c:v", "libvpx-vp9", "-i", out, "-frames:v", "1", "-c:v", "libwebp", "-q:v", "90", os.path.join(pdir, "imagem.webp")], check=True)
    if not os.path.exists(os.path.join(pdir, "info.json")):
        json.dump({"nome": a.id, "cores": PALETAS["verde"]}, open(os.path.join(pdir, "info.json"), "w"), ensure_ascii=False, indent=1)
    print(f"ok: personagens/{a.id}/{a.nome}.webm (fundo {hexkey} removido)")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Cadastra personagens e clipes no molde")
    sp = p.add_subparsers(dest="cmd", required=True)
    n = sp.add_parser("novo"); n.add_argument("id"); n.add_argument("imagem"); n.add_argument("--nome"); n.add_argument("--cores", choices=list(PALETAS))
    c = sp.add_parser("clipe"); c.add_argument("id"); c.add_argument("nome"); c.add_argument("video"); c.add_argument("--inicio", type=float, default=0); c.add_argument("--fim", type=float)
    a = p.parse_args()
    novo(a) if a.cmd == "novo" else clipe(a)
