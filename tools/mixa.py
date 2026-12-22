#!/usr/bin/env python3
"""Mistura uma música em arquivo (mp3 da pasta audios/) por baixo da narração, abaixando quando a voz fala.
Uso: python3 tools/mixa.py receitas/<nome>.json trabalho/<nome> [saida.wav]   -> imprime o caminho do áudio final
Na receita, "trilha_arquivo": "audios/x.mp3" e um destes:
  "trilha_fim": 55.2   o segundo 55.2 da música cai no último quadro (com crescendo nos 9 s finais)
  "trilha_cena": 9     a música entra no começo da cena 9 e fica até o fim
Sem nenhum dos dois, o último som da música termina junto com o vídeo. Opcional: "trilha_ganho" (padrão 0.6)."""
import json, os, re, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rec, trab = json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2]
som = os.path.join(trab, "som.wav")
arq = rec.get("trilha_arquivo")
if not arq:
    print(som); sys.exit()
arq = arq if os.path.isabs(arq) else os.path.join(RAIZ, arq)
if not os.path.exists(arq):
    sys.exit(f"ERRO: não achei a música '{rec['trilha_arquivo']}' (a pasta audios/ não vai para o GitHub)")
dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True, check=True).stdout)
video, ganho = dur(os.path.join(trab, "video.mp4")), float(rec.get("trilha_ganho", .6))
if rec.get("trilha_cena"):
    ini = float(json.load(open(os.path.join(trab, "projeto.json"), encoding="utf-8"))["trilha_ini"])
    de = float(rec.get("trilha_de", 0)); tam = min(video - ini, dur(arq) - de)
    corte = f"atrim=start={de}:end={de + tam:.3f},asetpts=PTS-STARTPTS"
    vol = f"{ganho}*if(lt(t,.6),t/.6,1)*if(gte(t,{tam - 1.6:.3f}),max(0,({tam:.3f}-t)/1.6),1)"
    aviso = f"entra na cena {rec['trilha_cena']} ({ini:.1f} s) e fica até o fim"
else:
    fim = rec.get("trilha_fim")
    if not fim:
        total = dur(arq)
        log = subprocess.run(["ffmpeg", "-nostats", "-hide_banner", "-i", arq, "-af", "silencedetect=noise=-35dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
        a, b = re.findall(r"silence_start: ([0-9.]+)", log), re.findall(r"silence_end: ([0-9.]+)", log)
        fim = float(a[-1]) if a and len(a) == len(b) and abs(float(b[-1]) - total) < .05 else total
    ini = max(0, video - float(fim))
    corte = f"atrim=end={fim}"
    vol = f"{ganho}*if(lt(t,1.5),t/1.5,1)*if(gte(t,{fim}-9),1+1.2*(t-({fim}-9))/9,1)"
    aviso = f"vai até {fim} s da música, entra em {ini:.1f} s"
ms, out = round(ini * 1000), sys.argv[3] if len(sys.argv) > 3 else os.path.join(trab, "mix.wav")
filtro = (f"[1:a]{corte},aformat=sample_rates=48000:channel_layouts=stereo,volume=eval=frame:volume='{vol}',adelay={ms}|{ms}[m];"
          "[0:a]asplit=2[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=8:attack=10:release=300[mc];"
          "[v1][mc]amix=inputs=2:weights='1 1':normalize=0:duration=longest[mix]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", som, "-i", arq, "-filter_complex", filtro, "-map", "[mix]", "-c:a", "pcm_f32le", out], check=True)
print(f"   música: {rec['trilha_arquivo']} {aviso}", file=sys.stderr)
print(out)
