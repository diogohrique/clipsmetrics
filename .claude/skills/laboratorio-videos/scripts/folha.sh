#!/bin/bash
# folha.sh VIDEO SAIDA.jpg t1 t2 ... : quadros lado a lado para conferencia
v=$1; o=$2; shift 2; d=$(mktemp -d); a=(); i=0
for t in "$@"; do ffmpeg -nostdin -y -loglevel error -ss $t -i "$v" -frames:v 1 -vf scale=300:-1 $d/$i.png & a+=(-i $d/$i.png); i=$((i+1)); done; wait
ffmpeg -nostdin -y -loglevel error "${a[@]}" -filter_complex hstack=$i "$o"
