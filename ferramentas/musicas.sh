#!/bin/bash
# uso: musicas.sh NN  -> trata 1.wav..N.wav da pasta atual e grava videos/NN/N.opus (sem agudos, sem sustos, -23 LUFS, inicio e fim suaves)
R="$(cd "$(dirname "$0")/.." && pwd)"; mkdir -p "$R/videos/$1"
for w in [0-9]*.wav; do i=${w%.wav}; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$w")
 ffmpeg -y -loglevel error -i "$w" -af "lowpass=f=7000:p=1,acompressor=threshold=-26dB:ratio=3:attack=60:release=900:knee=6,dynaudnorm=f=1000:g=31:p=0.5:m=4:r=0.09" -ar 48000 "t_$i.wav"
 I=$(ffmpeg -hide_banner -nostats -i "t_$i.wav" -af ebur128 -f null - 2>&1 | grep -E "^ +I:" | tail -1 | awk '{print $2}')
 V=$(python3 -c "print(-23-($I))"); F=$(python3 -c "print($D-10)")
 ffmpeg -y -loglevel error -i "t_$i.wav" -af "volume=${V}dB,alimiter=limit=0.4:level=0,afade=t=in:d=4,afade=t=out:st=$F:d=10" -c:a libopus -b:a 160k "$R/videos/$1/$i.opus"
 rm "t_$i.wav"; echo "$i: ${D}s, $(ffmpeg -hide_banner -nostats -i "$R/videos/$1/$i.opus" -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|LRA|Peak):' | tr -s ' ' | tr '\n' ' ')"
done
