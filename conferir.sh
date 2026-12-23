#!/bin/bash
# Confere um vídeo de massinha já gravado. Uso: ./conferir.sh <nome>   (<nome> é a pasta dentro de trabalho/)
# Mostra: voz x fundo em cada cena, sons encobertos, quadros parados, saltos e texto em cima de texto.
# As folhas de imagem (2 quadros por segundo) ficam em trabalho/<nome>/conferir/
cd "$(dirname "$0")" || exit 1
N=$1; T=trabalho/$N; C=$T/conferir; D=tools/conferir
[ -f "$T/video.mp4" ] || { echo "Não achei $T/video.mp4. Grave o vídeo antes."; exit 1; }
mkdir -p "$C"; rm -f "$C"/folha*.jpg
node $D/cenas.cjs "$T/index.html" "$C/cenas.json" 2>&1 | grep -v "GPU stall"
(node $D/som.cjs "$T/index.html" "$C/som" tudo,music 2>&1 | grep -v "GPU stall" > "$C/som.txt"; python3 $D/mede.py "$T" "$C/som" "$C/cenas.json" x >> "$C/som.txt" 2>&1) &
(python3 $D/salto.py "$T/video.mp4" "$C/cenas.json" "$T/partes" > "$C/saltos.txt" 2>&1; python3 $D/fita.py "$T/partes" "$C/folha" .5 >> "$C/saltos.txt" 2>&1) &
(node tools/layout-check.mjs "$T/index.html" --every 0.25 2>&1 | grep -v "GPU stall" > "$C/texto.txt") &
wait
echo "== SOM"; cat "$C/som.txt"; echo "== IMAGEM"; grep -v "^ *(" "$C/saltos.txt"; echo "maiores saltos (quadro, segundo, tamanho, vizinhos):"; grep "^ *(" "$C/saltos.txt" | sort -t, -k3 -rn | head -5
echo "== TEXTO"; tail -3 "$C/texto.txt"
