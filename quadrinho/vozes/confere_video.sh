# confere um vídeo pronto: volume, quadros e fala por fala (som cheio e filtro de celular)
# uso: bash confere_video.sh <video.mp4> <pasta da oficina> <modulo de tempos> <VOZES>
S=/tmp/claude-0/s/549310663634/scratchpad; V=$1; O=$2/ouve; mkdir -p $O
export MOLDE=/home/user/meuconga-molde VOZES=$4 PALAVRAS=$4-final.json
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration,r_frame_rate -of csv=p=0 $V
ffmpeg -hide_banner -nostats -i $V -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -y -v error -i $V -ac 1 -ar 48000 $O/cheio.wav
ffmpeg -y -v error -i $V -af "highpass=f=350,highpass=f=350,lowpass=f=7500,aresample=48000" -ac 1 $O/celular.wav
P=$(python3 - "$2" "$3" <<'PY'
import sys,importlib
o,m=sys.argv[1:3];sys.argv=['x',o];sys.path.insert(0,o);T=importlib.import_module(m)
print(' '.join(f"{max(0,T.W(f,a)-.08):.2f}-{T.E(f,b)+.14:.2f}" for f,a,b,_ in T.PEDA))
PY
)
set -- $P; n=$#; h=$(( (n+1)/2 )); A="${@:1:$h}"; B="${@:$((h+1))}"
for q in cheio celular; do for p in A B; do python3 -I $S/vozes/ouve_partes.py $O/$q.wav ${!p} 2>/dev/null | grep "vel 1.0" > $O/$q-$p.txt & done; done; wait
paste -d'|' <(cat $O/cheio-A.txt $O/cheio-B.txt) <(cat $O/celular-A.txt $O/celular-B.txt | cut -d'>' -f2)
