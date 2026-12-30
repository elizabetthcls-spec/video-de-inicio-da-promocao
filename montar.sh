#!/usr/bin/env bash
# uso: ./montar.sh clipe-original.mp4 [saida.mp4]
# precisa de ffmpeg, curl e python3 com: pip install -r requirements.txt
set -euo pipefail
[ $# -ge 1 ] || { echo "uso: ./montar.sh clipe-original.mp4 [saida.mp4]"; exit 1; }
CLIPE=$(realpath "$1"); SAIDA=$(realpath -m "${2:-mabe-inicio-promocao.mp4}"); cd "$(dirname "$0")"; mkdir -p trabalho fontes
G=https://raw.githubusercontent.com/google/fonts/main/ofl
[ -s fontes/Bebas.ttf ] || curl -fsSL -o fontes/Bebas.ttf "$G/bebasneue/BebasNeue-Regular.ttf"
[ -s fontes/Spartan.ttf ] || curl -fsSL -g -o fontes/Spartan.ttf "$G/leaguespartan/LeagueSpartan%5Bwght%5D.ttf"
# quadros do clipe a partir de 0,85 s (cerca de 2,4 GB em trabalho/, apagados no fim)
ffmpeg -v error -y -ss 0.85 -i "$CLIPE" -vf "fps=30,scale=720:1280:in_color_matrix=bt709:in_range=tv,format=rgb24" -an -frames:v 875 -f rawvideo trabalho/src.rgb
python3 monta.py tudo
for i in 0 1 2 3 4 5 6 7; do echo "file 'b$i.mkv'"; done > trabalho/lista.txt
# voz: ganho fixo e limitador (cerca de -14 LUFS)
ffmpeg -v error -y -i "$CLIPE" -vn -af "atrim=0.85:29.85,asetpts=PTS-STARTPTS,aresample=192000,volume=-0.9dB,alimiter=limit=0.80:attack=2:release=60:level=0,aresample=48000,afade=t=in:d=0.02,afade=t=out:st=28.94:d=0.06" -c:a pcm_s16le trabalho/voz.wav
ffmpeg -v error -y -f concat -i trabalho/lista.txt -i trabalho/voz.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 17 -maxrate 7M -bufsize 10M -pix_fmt yuv420p -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t 29 "$SAIDA"
rm -f trabalho/src.rgb trabalho/b?.mkv
echo "pronto: $SAIDA"
