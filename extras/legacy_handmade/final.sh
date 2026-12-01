#!/bin/bash
# final.sh VID NAME FPSDIR  -> concat chunks + voice only (no music)
set -e; cd /home/claude/pl; V=$1; NAME=$2; DIR=${3:-out60}; D=$DIR/$V
ls $D/c*.mp4 | grep -v tmp | sort -V | sed "s|^|file '$PWD/|;s|$|'|" > $D/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $D/list.txt -c copy $D/video.mp4
mkdir -p final
ffmpeg -y -loglevel error -i $D/video.mp4 -i vo_$V.wav -filter_complex "[1:a]apad,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart final/$NAME.tmp.mp4
mv final/$NAME.tmp.mp4 final/$NAME.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 final/$NAME.mp4
