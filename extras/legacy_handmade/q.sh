#!/bin/bash
cd /home/claude/pl
for v in "$@"; do FPS=60 MB=4 python3 render.py render $v > log_$v.txt 2>&1; echo "$v done $(date +%T)" >> progress.txt; done
