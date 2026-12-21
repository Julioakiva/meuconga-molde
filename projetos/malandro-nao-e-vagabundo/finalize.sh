#!/bin/bash
# Junta os 3 pedaços do vídeo com o som e põe o MP4 em entregas/.  Uso: ./finalize.sh [audio.wav]
set -e
cd "$(dirname "$0")"
AUD=${1:-audio.wav}
printf "file 'seg0.mp4'\nfile 'seg1.mp4'\nfile 'seg2.mp4'\n" > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy video.mp4
mkdir -p entregas
ffmpeg -v error -y -i video.mp4 -i "$AUD" -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest entregas/malandro-nao-e-vagabundo.mp4
cp index.html entregas/malandro-nao-e-vagabundo.html
ffprobe -v error -show_entries format=duration,size -of compact entregas/malandro-nao-e-vagabundo.mp4
