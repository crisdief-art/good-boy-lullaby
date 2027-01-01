#!/bin/bash
# uso: [VB=3000] videos.sh NN deitado_hq.mp4 em_pe_hq.mp4 -> cria intro, loop, tiktok-intro, tiktok-loop e tiktok-cena em videos/NN (24 s, 24 qps)
R="$(cd "$(dirname "$0")/.." && pwd)"; D="$R/videos/$1"; mkdir -p "$D"; T="$R/ferramentas"
# titulo proprio da cena, se existir em cenas/NN
TD="$T/titulo-deitado.png"; TP="$T/titulo-em-pe.png"; [ -f "$R/cenas/$1/titulo-deitado.png" ] && TD="$R/cenas/$1/titulo-deitado.png"; [ -f "$R/cenas/$1/titulo-em-pe.png" ] && TP="$R/cenas/$1/titulo-em-pe.png"
P="-an -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -r 24 -g 48 -keyint_min 48 -sc_threshold 0 -x264-params open-gop=0 -video_track_timescale 24000"
ffmpeg -y -loglevel error -i "$2" $P -maxrate ${VB:-1500}k -bufsize $((2*${VB:-1500}))k "$D/loop.mp4"
ffmpeg -y -loglevel error -i "$2" -loop 1 -framerate 24 -t 24 -i "$TD" -filter_complex "[1]format=rgba,fade=in:st=1:d=1.5:alpha=1,fade=out:st=9:d=2:alpha=1[t];[0][t]overlay,fade=in:d=1.2" -t 24 $P -maxrate ${VB:-1500}k -bufsize $((2*${VB:-1500}))k "$D/intro.mp4"
ffmpeg -y -loglevel error -i "$3" -i "$TP" -filter_complex overlay $P -maxrate 1900k -bufsize 3800k "$D/tiktok-loop.mp4"; cp "$D/tiktok-loop.mp4" "$D/tiktok-intro.mp4"
ffmpeg -y -loglevel error -i "$3" -t 20 -an -c:v libx264 -crf 19 -pix_fmt yuv420p "$D/tiktok-cena.mp4"
for f in intro loop tiktok-intro tiktok-loop; do echo "$f $(ffprobe -v error -count_frames -select_streams v -show_entries stream=width,height,nb_read_frames,bit_rate -of csv=p=0 "$D/$f.mp4") (tem que ter 576 quadros)"; done
