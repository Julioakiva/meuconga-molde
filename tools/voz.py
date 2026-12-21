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

def gera_eleven(texto, voz_id, modelo, mp3):
    """ElevenLabs: áudio e o tempo de cada letra; as letras viram palavras (início e duração).
    A chave não passa por aqui: o proxy da sessão a coloca no pedido."""
    import base64, tempfile
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voz_id}/with-timestamps"
    with tempfile.TemporaryDirectory() as tmp:
        corpo, saida = os.path.join(tmp, "corpo.json"), os.path.join(tmp, "resp.json")
        with open(corpo, "w", encoding="utf-8") as f:
            json.dump({"text": texto, "model_id": modelo}, f, ensure_ascii=False)
        r = subprocess.run(["curl", "-sS", "-m", "180", "-X", "POST", url, "-H", "Content-Type: application/json",
                            "--data-binary", "@" + corpo, "-o", saida, "-w", "%{http_code}"], capture_output=True, text=True)
        if r.stdout.strip() != "200":
            raise RuntimeError(f"ElevenLabs respondeu {r.stdout.strip()} {r.stderr.strip()}")
        with open(saida, encoding="utf-8") as f:
            d = json.load(f)
    with open(mp3 + ".tmp", "wb") as f:
        f.write(base64.b64decode(d["audio_base64"]))
    os.replace(mp3 + ".tmp", mp3)
    al = d["alignment"]
    palavras, atual, ini, fim = [], "", 0.0, 0.0
    for ch, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch.isspace():
            if atual:
                palavras.append({"w": re.sub(r'^[\W_]+|[\W_]+$', '', atual) or atual, "s": ini, "d": max(0.0, fim - ini)})
                atual = ""
            continue
        if not atual:
            ini = a
        atual += ch
        fim = b
    if atual:
        palavras.append({"w": re.sub(r'^[\W_]+|[\W_]+$', '', atual) or atual, "s": ini, "d": max(0.0, fim - ini)})
    return palavras

async def main():
    rec = json.load(open(sys.argv[1], encoding="utf-8"))
    trab = sys.argv[2]
    os.makedirs(os.path.join(trab, "voz"), exist_ok=True)
    v = rec.get("voz", {})
    eleven = v.get("provedor") == "elevenlabs"
    voz = v.get("voz_id", "") if eleven else v.get("nome", "pt-BR-AntonioNeural")
    modelo = v.get("modelo", "eleven_multilingual_v2")
    vel = v.get("velocidade", "-6%")
    tom = v.get("tom", "-8Hz")
    res = []
    for i, cena in enumerate(rec["cenas"]):
        texto = limpa(cena["fala"])
        chave = f"{texto}|{voz}|{modelo}" if eleven else f"{texto}|{voz}|{vel}|{tom}"
        h = hashlib.sha1(chave.encode()).hexdigest()[:12]
        mp3 = os.path.join(trab, "voz", f"{h}.mp3")
        js = mp3[:-4] + ".json"
        if os.path.exists(mp3) and os.path.exists(js):
            palavras = json.load(open(js))
        else:
            for tent in range(4):
                try:
                    palavras = gera_eleven(texto, voz, modelo, mp3) if eleven else await gera(texto, voz, vel, tom, mp3)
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
