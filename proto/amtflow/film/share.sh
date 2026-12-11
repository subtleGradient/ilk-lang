#!/bin/sh
# gather the finished videos and the page into film-out/share (on tosh) and print what is there; serve.py shows that folder
set -e
o=../../../film-out; s=$o/share; mkdir -p $s
for f in film-16x9 film-9x16 loop-fluid-vs-medium-16x9 loop-fluid-vs-medium-9x16 loop-proton-neutron-16x9 loop-proton-neutron-9x16 loop-helium4-16x9 loop-helium4-9x16; do
  [ ! -f $o/$f.mp4 ] || cp -u $o/$f.mp4 $s/; done
cp index.html $s/
ffmpeg -v error -y -ss 3.2 -i $s/film-16x9.mp4 -frames:v 1 -q:v 3 $s/poster.jpg
ffmpeg -v error -y -i $s/film-16x9.mp4 -vf "fps=1/2.2,scale=640:-1,tile=5x8:padding=6:margin=6:color=0x111111" -frames:v 1 -q:v 3 $s/contact-sheet.jpg
[ ! -f $s/film-9x16.mp4 ] || ffmpeg -v error -y -i $s/film-9x16.mp4 -vf "fps=1/4.4,scale=360:-1,tile=10x2:padding=6:margin=6:color=0x111111" -frames:v 1 -q:v 3 $s/contact-sheet-9x16.jpg
ls -la $s
