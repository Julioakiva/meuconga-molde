#!/bin/bash
# depois do monta.py: tom do rapaz/médium/ruiva, Ogã calmo, volume igual e mp3 só da voz: bash trata.sh <nome> [Quem semitons garganta]
set -e
S=/tmp/claude-0/s/549310663634/scratchpad;export MOLDE=/home/user/meuconga-molde;V=$S/vozes;n=$1;p=$MOLDE/audios/$n
if [ -n "$2" ]; then python3 $V/afina.py $p $2 $3 $4; fi
python3 $V/acalma.py $p; python3 $V/iguala.py $p
ffmpeg -y -v error -i $p/conversa.wav -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 44100 -ac 1 -b:a 160k $MOLDE/entregas/teste-vozes/$n-so-a-voz.mp3
