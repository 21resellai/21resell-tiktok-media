#!/bin/bash
# finalm.sh VID NAME [MUSVOL] -> concat chunks + voice + cinematic music (sidechain ducked)
set -e; cd /home/claude/pl; V=$1; NAME=$2; MV=${3:-0.42}; D=out60/$V
ls $D/c*.mp4 | grep -v tmp | sort -V | sed "s|^|file '$PWD/|;s|$|'|" > $D/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $D/list.txt -c copy $D/video.mp4
mkdir -p final
ffmpeg -y -loglevel error -i $D/video.mp4 -i vo_$V.wav -i mus_$V.wav -filter_complex \
"[1:a]aresample=48000,aformat=channel_layouts=stereo,apad,asplit=2[vo][sc];[2:a]aresample=48000,volume=$MV[m];[m][sc]sidechaincompress=threshold=0.035:ratio=4:attack=20:release=380[md];[vo][md]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart final/$NAME.tmp.mp4
mv final/$NAME.tmp.mp4 final/$NAME.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 final/$NAME.mp4
