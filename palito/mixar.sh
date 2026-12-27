#!/bin/bash
# mixar.sh <video_com_voz.mp4> <musica.mp3> <voz.mp3> <duracao> <saida.mp4> — põe a música sob a narração
set -e; d=$4
ffmpeg -y -loglevel error -i "$1" -i "$2" -i "$3" -filter_complex "[0:a]aresample=44100,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2,aresample=44100[v];[2:a]aresample=44100,aformat=channel_layouts=stereo,apad=whole_dur=$d[s];[1:a]aresample=44100,atrim=0:$d,loudnorm=I=-20:TP=-3,aresample=44100,afade=t=out:st=$(echo "$d-1"|bc -l):d=1[m];[m][s]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=300[k];[k][v]amix=2:normalize=0,atrim=0:$d,volume=1.5dB,alimiter=limit=0.84:level=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 44100 -movflags +faststart "$5"
