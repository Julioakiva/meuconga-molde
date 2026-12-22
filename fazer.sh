#!/bin/bash
# Gera um vídeo a partir de uma receita.
#   ./fazer.sh receitas/<nome>.json            -> vídeo completo (MP4 + página + folha de conferência + capa)
#   ./fazer.sh receitas/<nome>.json --previa   -> só a folha de conferência (rápido, para revisar antes)
#   ./fazer.sh receitas/<nome>.json --som      -> refaz só o som e junta com o vídeo já gerado
#   ./fazer.sh receitas/<nome>.json --capa     -> só a capa com título (precisa do campo "capa" na receita)
set -e
cd "$(dirname "$0")"
R="$1"; MODO="$2"
[ -f "$R" ] || { echo "Uso: ./fazer.sh receitas/<nome>.json [--previa]"; exit 1; }
N=$(basename "$R" .json); T=trabalho/$N; O=entregas/$N; mkdir -p "$T" "$O"
INI=$(date +%s)
mixa() { # se a receita tem "trilha_arquivo", o mp3 vai por baixo da narração e termina no fim do trecho ("trilha_fim") junto com o vídeo
  AUD="$T/som.wav"
  TRI=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1], encoding='utf-8')).get('trilha_arquivo',''))" "$R")
  [ -z "$TRI" ] && return 0
  DV=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$T/video.mp4")
  DT=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$TRI")
  TEND=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1], encoding='utf-8')).get('trilha_fim',''))" "$R")
  if [ -z "$TEND" ]; then TEND=$(ffmpeg -nostats -hide_banner -i "$TRI" -af silencedetect=noise=-35dB:d=0.25 -f null - 2>&1 | python3 -c "import sys,re; s=sys.stdin.read(); st=re.findall(r'silence_start: ([0-9.]+)',s); en=re.findall(r'silence_end: ([0-9.]+)',s); dt=float(sys.argv[1]); t=float(st[-1]) if st and len(st)==len(en) and abs(float(en[-1])-dt)<0.05 else dt; print(round(t,3))" "$DT"); fi
  AT=$(python3 -c "import sys; print(max(0, round((float(sys.argv[1]) - float(sys.argv[2])) * 1000)))" "$DV" "$TEND")
  ffmpeg -v error -y -i "$T/som.wav" -i "$TRI" -filter_complex "[1:a]atrim=end=$TEND,aformat=sample_rates=48000:channel_layouts=stereo,volume=eval=frame:volume='0.6*if(lt(t,1.5),t/1.5,1)*if(gte(t,$TEND-9),1+1.2*(t-($TEND-9))/9,1)',adelay=$AT|$AT[m];[0:a]asplit=2[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=8:attack=10:release=300[mc];[v1][mc]amix=inputs=2:weights='1 1':normalize=0:duration=longest[mix]" -map "[mix]" -c:a pcm_f32le "$T/mix.wav"
  AUD="$T/mix.wav"; echo "   trilha: $TRI, vai até ${TEND} s da música, entra em ${AT} ms"
}
if [ "$MODO" = "--capa" ]; then
  grep -q '"capa"' "$R" || { echo "A receita não tem o campo \"capa\" (veja o LEIA-ME)."; exit 1; }
  node tools/capa.js "$R" "$O/capa.jpg"; exit 0
fi
python3 -c "import edge_tts" 2>/dev/null || pip install -q edge-tts
echo "1/5 narração"; python3 tools/voz.py "$R" "$T"
echo "2/5 montagem"; python3 tools/montar.py "$R" "$T"
if [ "$MODO" = "--som" ] && [ -f "$T/video.mp4" ]; then
  node tools/audio.js "$T/index.html" "$T/som.wav"
  mixa
  ffmpeg -v error -y -i "$T/video.mp4" -i "$AUD" -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$O/$N.mp4"
  cp "$T/index.html" "$O/$N.html"; echo "PRONTO (só o som) em $(( $(date +%s)-INI ))s: $O/$N.mp4"; exit 0
fi
echo "3/5 conferência"
node tools/quadros.js "$T/index.html" "$O/quadros.jpg" "$O/capa.jpg"
node tools/capa.js "$R" "$O/capa.jpg"
if node tools/layout-check.mjs "$T/index.html" --every 0.1 > "$T/textos.txt" 2>&1; then echo "   textos: ok"; else echo "   ATENÇÃO, textos encostando:"; head -12 "$T/textos.txt"; fi
if [ "$MODO" = "--previa" ]; then echo "Prévia pronta: $O/quadros.jpg  ($(( $(date +%s)-INI ))s)"; exit 0; fi
echo "4/5 vídeo e som (alguns minutos)"
node tools/audio.js "$T/index.html" "$T/som.wav" & PA=$!
node tools/render.js "$T/index.html" "$T/video.mp4" 3
wait $PA
mixa
echo "5/5 juntando"
ffmpeg -v error -y -i "$T/video.mp4" -i "$AUD" -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$O/$N.mp4"
cp "$T/index.html" "$O/$N.html"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O/$N.mp4"); S=$(du -m "$O/$N.mp4" | cut -f1)
echo "PRONTO em $(( $(date +%s)-INI ))s: $O/$N.mp4  (${D%.*}s, ${S} MB)"
