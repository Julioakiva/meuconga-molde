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
mixa() { AUD=$(python3 tools/mixa.py "$R" "$T"); }  # junta a música em arquivo, se a receita tiver "trilha_arquivo"
if [ "$MODO" = "--capa" ]; then
  grep -q '"capa"' "$R" || { echo "A receita não tem o campo \"capa\" (veja o LEIA-ME)."; exit 1; }
  node tools/capa.js "$R" "$O/capa.jpg"; exit 0
fi
python3 -c "import edge_tts" 2>/dev/null || pip install -q edge-tts
if grep -q '"conversa"' "$R"; then echo "1/5 conversa gravada"; python3 tools/conversa.py "$R" "$T"
else echo "1/5 narração"; python3 tools/voz.py "$R" "$T"; fi
echo "2/5 montagem"; python3 tools/montar.py "$R" "$T"
if [ "$MODO" = "--som" ] && [ -f "$T/video.mp4" ]; then
  node tools/audio.js "$T/index.html" "$T/som.wav"
  mixa
  ffmpeg -v error -y -i "$T/video.mp4" -i "$AUD" -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$O/$N.mp4"
  cp "$T/index.html" "$O/$N.html"; echo "PRONTO (só o som) em $(( $(date +%s)-INI ))s: $O/$N.mp4"; exit 0
fi
echo "3/5 conferência"
if grep -q '"visual": *"barro"' "$R"; then  # uma imagem por cena, com a frase falada
  node tools/folha.js "$T/index.html" "$O/quadros.jpg" "$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['titulo'])" "$R")" --capa "$O/capa.jpg"
else node tools/quadros.js "$T/index.html" "$O/quadros.jpg" "$O/capa.jpg"; fi
node tools/capa.js "$R" "$O/capa.jpg"
if node tools/layout-check.mjs "$T/index.html" --every 0.1 > "$T/textos.txt" 2>&1; then echo "   textos: ok"; else echo "   ATENÇÃO, textos encostando:"; head -12 "$T/textos.txt"; fi
if [ "$MODO" = "--previa" ]; then echo "Prévia pronta: $O/quadros.jpg  ($(( $(date +%s)-INI ))s)"; exit 0; fi
echo "4/5 vídeo e som (alguns minutos)"
node tools/audio.js "$T/index.html" "$T/som.wav"
PROC=3; grep -q '"visual": *"barro"' "$R" && PROC=4  # os estilos antigos ocupam mais memória
node tools/render.js "$T/index.html" "$T/video.mp4" $PROC
mixa
echo "5/5 juntando"
ffmpeg -v error -y -i "$T/video.mp4" -i "$AUD" -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$O/$N.mp4"
cp "$T/index.html" "$O/$N.html"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O/$N.mp4"); S=$(du -m "$O/$N.mp4" | cut -f1)
echo "PRONTO em $(( $(date +%s)-INI ))s: $O/$N.mp4  (${D%.*}s, ${S} MB)"
