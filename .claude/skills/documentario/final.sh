#!/usr/bin/env bash
# Voz masterizada + trilha + efeitos, renderização em trechos e MP4 final em ~/Documents.
#   setsid nohup systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 bash final.sh <pasta do filme> <nome do arquivo> &
# Um trecho por vez (paralelo estoura a memória) e um filme por vez na máquina (flock: o segundo espera).
# Retomável: trecho pronto (vN.ok) não é refeito. Mudou o roteiro? Use uma pasta de trechos nova: V=v2 bash final.sh ...
export PATH=$HOME/.local/share/mise/installs/node/26.11.1/bin:$PATH
D=$(realpath "$1"); NOME=$2; R=$D/${V:-v1}; mkdir -p "$R"; cd "$(dirname "$0")/../../../tools/voiceover" || exit 1
fim(){ echo "$1" > "$D/done"; echo "$1"; [ "$1" = OK ]; exit; }
echo ESPERANDO > "$D/done"; exec 9> "$HOME/.cache/documentario.lock"; flock 9; echo RODANDO > "$D/done"
dur(){ ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
ffmpeg -nostdin -y -v error -i "$D/voice_raw.wav" -af "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-14:TP=-1.5:LRA=7" -ar 48000 -ac 1 "$D/voice.wav" || fim "FALHA voz"
/usr/bin/python3 check.py before "$(cat "$D/deck.txt")" "$D/timeline.json" "$D/voice.wav" --doc || fim "FALHA checagem"
mapfile -t T < "$D/trilha.txt"; .venv/bin/python bed.py "$D/bed.wav" "$(dur "$D/voice.wav")" "${T[@]}" && ./sfx.sh "$D/voice.wav" "$D/timeline.json" "$D/final.wav" "$D/bed.wav" || fim "FALHA mixagem"
mapfile -t C < <(/usr/bin/python3 - "$D/timeline.json" "$(dur "$D/voice.wav")" <<'P'
import json, sys, math
t = [e['t'] for e in json.load(open(sys.argv[1])) if e['step'] == 0]; d = float(sys.argv[2]); n = math.ceil(d / 95)
r = lambda x: round(round(x * 30) / 30, 4)
print(0, *sorted({r(min(t, key=lambda y: abs(y - d * i / n))) for i in range(1, n)} - {0}), r(d), sep='\n')
P
)
: > "$R/l.txt"; N=$((${#C[@]}-1))
for i in $(seq 1 $N); do echo "file 'v$i.mp4'" >> "$R/l.txt"; [ -f "$R/v$i.ok" ] && continue
 node deck.mjs render "$(cat "$D/deck.txt")" "$D/timeline.json" "$D/voice.wav" "$R/v$i.mp4" --start "${C[i-1]}" --end "${C[i]}" > "$R/r$i.log" 2>&1 && touch "$R/v$i.ok" || fim "FALHA trecho $i"; echo "trecho $i de $N"; done
ffmpeg -nostdin -y -v error -f concat -i "$R/l.txt" -i "$D/final.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$HOME/Documents/$NOME.mp4" || fim "FALHA junção"
/usr/bin/python3 check.py after "$HOME/Documents/$NOME.mp4" "$D/voice.wav" || fim "FALHA checagem do MP4"
fim OK
