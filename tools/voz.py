#!/usr/bin/env python3
"""Gera a narração de cada cena (Microsoft Edge TTS, voz pt-BR-AntonioNeural) com o tempo de cada palavra.
Uso: python3 tools/voz.py receitas/<nome>.json trabalho/<nome>
Guarda em cache: se o texto da cena não mudou, não gera de novo."""
import asyncio, hashlib, json, os, re, subprocess, sys
import edge_tts

PROXY = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
MARC = re.compile(r"[*_~#|]")

def limpa(fala):
    """tira as marcações de destaque (* _ ~ #) e as quebras de legenda (|)"""
    return re.sub(r"\s+", " ", MARC.sub(" ", fala)).strip()

async def gera(texto, voz, vel, tom, mp3):
    c = edge_tts.Communicate(texto, voz, rate=vel, pitch=tom, boundary="WordBoundary", proxy=PROXY)
    palavras = []
    with open(mp3 + ".tmp", "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                palavras.append({"w": ch["text"], "s": ch["offset"] / 1e7, "d": ch["duration"] / 1e7})
    os.replace(mp3 + ".tmp", mp3)
    return palavras

def duracao(mp3):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3], capture_output=True, text=True)
    return float(out.stdout.strip())

async def main():
    rec = json.load(open(sys.argv[1], encoding="utf-8"))
    trab = sys.argv[2]
    os.makedirs(os.path.join(trab, "voz"), exist_ok=True)
    v = rec.get("voz", {})
    voz = v.get("nome", "pt-BR-AntonioNeural")
    vel = v.get("velocidade", "-6%")
    tom = v.get("tom", "-8Hz")
    res = []
    for i, cena in enumerate(rec["cenas"]):
        texto = limpa(cena["fala"])
        h = hashlib.sha1(f"{texto}|{voz}|{vel}|{tom}".encode()).hexdigest()[:12]
        mp3 = os.path.join(trab, "voz", f"{h}.mp3")
        js = mp3[:-4] + ".json"
        if os.path.exists(mp3) and os.path.exists(js):
            palavras = json.load(open(js))
        else:
            for tent in range(4):
                try:
                    palavras = await gera(texto, voz, vel, tom, mp3)
                    break
                except Exception as e:  # rede instável: tenta de novo
                    print("  voz: nova tentativa", tent + 1, e)
                    await asyncio.sleep(2 * (tent + 1))
            else:
                sys.exit("Não consegui gerar a narração (sem internet?).")
            json.dump(palavras, open(js, "w"), ensure_ascii=False)
        res.append({"texto": texto, "arquivo": mp3, "palavras": palavras, "dur": duracao(mp3)})
        print(f"  cena {i+1}: {len(palavras)} palavras, {res[-1]['dur']:.2f}s")
    json.dump(res, open(os.path.join(trab, "voz.json"), "w"), ensure_ascii=False, indent=1)

asyncio.run(main())
