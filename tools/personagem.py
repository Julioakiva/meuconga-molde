#!/usr/bin/env python3
"""Cadastra personagens no molde.

  Imagem parada (fundo transparente, verde ou magenta):
    python3 tools/personagem.py novo <id> <imagem.png> [--nome "Pombagira"] [--cores vermelho|noite|verde|azul|dourado|roxo|branco]

  Clipe com movimento (vídeo do Gemini/Veo com fundo verde ou magenta):
    python3 tools/personagem.py clipe <id> <nome_do_clipe> <video.mp4> [--inicio 0] [--fim 10]

  Objetos reais (imagem do Gemini com vários objetos em grade, fundo magenta):
    python3 tools/personagem.py figuras <imagem.png> arruda guine alecrim benjoim [--grade 2x2]

O <id> é curto e sem acento (ex.: pombagira, preto-velho). O clipe vira personagens/<id>/<nome_do_clipe>.webm
e é usado na receita com "clipe": "<nome_do_clipe>". Cada objeto vira figuras/<nome>.webp."""
import argparse, glob, json, os, shutil, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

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
    rgb = a[..., :3]; key = cor_do_fundo(rgb.astype(np.uint8)).astype(np.float32)
    bg = fundo_suave(rgb, key)  # o fundo pode ter degradê, vinheta, chão mais claro
    dist = np.sqrt(((rgb - bg) ** 2).sum(-1))
    # mede quanto o fundo varia (na moldura da imagem) e corta logo acima disso:
    # assim o que é escuro ou parecido com o fundo (cabelo, faixa do chapéu) não fica transparente
    m = max(2, min(rgb.shape[:2]) // 50)
    moldura = np.concatenate([dist[:m].ravel(), dist[-m:].ravel(), dist[:, :m].ravel(), dist[:, -m:].ravel()])
    t0 = float(np.clip(np.percentile(moldura, 99) + 8, 20, 60))
    a_dist = np.clip((dist - t0) / 40, 0, 1)
    # fumaça, véu e bordas são "cinza misturado com o fundo": mede quanto da cor do fundo tem no pixel
    bc = bg - bg.mean(-1, keepdims=True); nb = np.linalg.norm(bc, axis=-1); kd = bc / (nb[..., None] + 1e-6)
    v = rgb - rgb.mean(-1, keepdims=True)
    along = (v * kd).sum(-1); perp = np.sqrt(np.clip((v ** 2).sum(-1) - along ** 2, 0, None))
    a_mix = np.clip((nb - along - 12) / np.maximum(nb - 24, 10), 0, 1)
    # objeto colorido (foge da linha cinza<->fundo) ou fundo pouco colorido: vale a distância
    w = np.maximum(np.clip(perp / 25, 0, 1), np.clip((40 - nb) / 20, 0, 1))
    alpha = w * a_dist + (1 - w) * a_mix
    # sombra no fundo (mesma cor, mais escura) não é objeto
    sombra = (rgb.mean(-1) < bg.mean(-1) - 4) & (perp < 18) & (along > 0) & (alpha < .7)
    alpha = np.where(sombra, 0, alpha)
    # buraco fechado (ex.: o defumador na frente da camisa): o que está cercado pelo personagem não é fundo (só cor diferente do fundo: fumaça rosada presa nas curvas não conta)
    mk = Image.fromarray(np.pad((alpha < .5).astype(np.uint8) * 255, 1, constant_values=255))
    ImageDraw.floodfill(mk, (0, 0), 128)
    buraco = np.asarray(mk)[1:-1, 1:-1] == 255
    if buraco.any():
        alpha = np.where(buraco, np.maximum(alpha, np.clip((dist - 10) / 25, 0, 1) * w), alpha)
    # tira a cor do fundo que ficou misturada (fumaça rosada vira branca, borda sem halo)
    al = np.maximum(alpha, .05)[..., None]
    rgb2 = np.where((alpha < .999)[..., None], (rgb - (1 - alpha[..., None]) * bg) / al, rgb)
    # reflexo da cor do fundo no personagem (ex.: perna rosada): tira só o que tem o mesmo tom do fundo
    v2 = rgb2 - rgb2.mean(-1, keepdims=True); al2 = (v2 * kd).sum(-1)
    cos = al2 / (np.linalg.norm(v2, axis=-1) + 1e-6)
    tom = np.clip((cos - .85) / .1, 0, 1) * np.clip((nb - 30) / 20, 0, 1)
    rgb2 = rgb2 - (np.clip(al2, 0, None) * tom)[..., None] * kd
    out = np.dstack([np.clip(rgb2, 0, 255), alpha * 255]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")

def _caixa(a, r, n=3):
    """desfoque rápido (caixa repetida) num array 2D"""
    for _ in range(n):
        for ax in (0, 1):
            b = np.moveaxis(a, ax, 0)
            c = np.cumsum(np.pad(b, ((r + 1, r), (0, 0)), mode="edge"), axis=0)
            a = np.moveaxis((c[2 * r + 1:] - c[:-2 * r - 1]) / (2 * r + 1), 0, ax)
    return a

def fundo_suave(rgb, key):
    """Cor do fundo em cada ponto, como um campo suave: média só das áreas de fundo, bem desfocada
    (preenche por baixo do objeto a partir do que está em volta)."""
    H, W = rgb.shape[:2]
    d0 = np.sqrt(((rgb - key) ** 2).sum(-1)); m = max(2, min(H, W) // 50)
    mold = np.concatenate([d0[:m].ravel(), d0[-m:].ravel(), d0[:, :m].ravel(), d0[:, -m:].ravel()])
    lim = float(np.clip(np.percentile(mold, 98) + 25, 40, 120))
    mask = Image.fromarray(((d0 < lim) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9))
    mask = np.asarray(mask, np.float32) / 255
    f = max(1, min(H, W) // 160); hs, ws = H // f, W // f
    red = lambda x: x[:hs * f, :ws * f].reshape(hs, f, ws, f).mean((1, 3))
    ms = red(mask); r = max(2, min(hs, ws) // 7)
    den = _caixa(ms, r)
    out = []
    for c in range(3):
        num = _caixa(red(rgb[..., c] * mask), r)
        ch = np.where(den > .02, num / np.maximum(den, 1e-6), key[c]).astype(np.float32)
        out.append(np.asarray(Image.fromarray(ch, "F").resize((W, H), Image.BILINEAR)))
    return np.stack(out, -1)

def figuras(a):
    """Recorta os objetos de uma imagem em grade (ex.: 4 objetos em 2x2 num fundo magenta) e salva cada um
    em figuras/<nome>.webp (com fundo transparente), na ordem: da esquerda pra direita, de cima pra baixo."""
    src = Image.open(a.imagem); im = src.convert("RGB"); W, H = im.size; n = len(a.nomes)
    rgba = src.convert("RGBA") if (src.mode in ("RGBA", "LA", "PA") or "transparency" in src.info) else None
    if rgba is not None and (np.asarray(rgba)[..., 3] < 250).mean() < .05: rgba = None  # "transparente" mas sem transparência de verdade
    cols, lins = (int(x) for x in a.grade.split("x")) if a.grade else ((2, 2) if n == 4 else (3, 2) if n in (5, 6) else (n, 1))
    os.makedirs(os.path.join(RAIZ, "figuras"), exist_ok=True)
    for k, nome in enumerate(a.nomes):
        c, l = k % cols, k // cols
        caixa = (c * W // cols, l * H // lins, (c + 1) * W // cols, (l + 1) * H // lins)
        if rgba is not None:  # a imagem já vem com fundo transparente (ex.: Gemini): usa a transparência dela
            cel = rgba.crop(caixa).convert("RGBa")  # pré-multiplica: some a cor escondida embaixo do transparente
            al = np.asarray(cel)[..., 3] > 24
            ys = np.where(al.sum(1) >= 3)[0]; xs = np.where(al.sum(0) >= 3)[0]
            if not len(ys):
                print(f"  {nome}: não achei objeto"); continue
            cel = cel.crop((max(0, xs[0] - 16), max(0, ys[0] - 16), xs[-1] + 17, ys[-1] + 17)); cel.thumbnail((900, 900))
            cel = cel.convert("RGBA"); out = os.path.join(RAIZ, "figuras", nome + ".webp"); cel.save(out, quality=92)
            print(f"  ok (transparente): figuras/{nome}.webp ({cel.size[0]}x{cel.size[1]})"); continue
        if a.luz:  # objeto de luz em fundo preto: limpa o preto e corta, sem recortar o fundo
            arr = np.asarray(im.crop(caixa)).astype(np.float32)
            arr = np.clip((arr - 10) * 255 / 245, 0, 255); lum = arr.max(-1) > 28
            ys = np.where(lum.sum(1) >= 2)[0]; xs = np.where(lum.sum(0) >= 2)[0]
            if not len(ys):
                print(f"  {nome}: não achei objeto"); continue
            cel = Image.fromarray(arr.astype(np.uint8)).crop((max(0, xs[0] - 12), max(0, ys[0] - 12), xs[-1] + 13, ys[-1] + 13))
            cel.thumbnail((900, 900)); out = os.path.join(RAIZ, "figuras", nome + ".webp"); cel.save(out, quality=92)
            print(f"  ok (luz): figuras/{nome}.webp ({cel.size[0]}x{cel.size[1]})"); continue
        cel = recorta_fundo(im.crop(caixa))
        al = np.asarray(cel)[..., 3] > 60
        ys = np.where(al.sum(1) >= 3)[0]; xs = np.where(al.sum(0) >= 3)[0]
        if not len(ys):
            print(f"  {nome}: não achei objeto"); continue
        r, gg, b, aa = cel.split(); aa = aa.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))
        cel = Image.merge("RGBA", (r, gg, b, aa)).crop((max(0, xs[0] - 6), max(0, ys[0] - 6), xs[-1] + 7, ys[-1] + 7))
        cel.thumbnail((700, 700))
        out = os.path.join(RAIZ, "figuras", nome + ".webp"); cel.save(out, quality=90)
        print(f"  ok: figuras/{nome}.webp ({cel.size[0]}x{cel.size[1]})")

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
    f = sp.add_parser("figuras"); f.add_argument("imagem"); f.add_argument("nomes", nargs="+"); f.add_argument("--grade", help="colunas x linhas, ex.: 2x2"); f.add_argument("--luz", action="store_true", help="objetos de luz em fundo preto")
    a = p.parse_args()
    {"novo": novo, "clipe": clipe, "figuras": figuras}[a.cmd](a)
