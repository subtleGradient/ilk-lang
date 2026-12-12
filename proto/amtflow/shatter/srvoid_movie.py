"""Render the archived detector masks directly; no synthetic intermediate frames."""
from pathlib import Path
import json
import subprocess
import numpy as np

z=np.load("srvoid_replay.npz")
empty=np.unpackbits(z["witness"],axis=1).reshape(-1,96,96)
possible=np.unpackbits(z["possible"],axis=1).reshape(-1,96,96)
assert np.all(empty<=possible)
rate=int(z["rate"])
speed=z["speed"][::rate//8]
area=empty.sum(axis=(1,2))/64
tracks=json.loads(str(z["tracks"]))
ids=[[] for _ in speed]
for i,track in enumerate(tracks):
    for t,*_ in track:
        ids[round(8*t)].append(str(i+1))

fps=48
palette=np.array([[38,62,83],[86,119,136],[255,193,87]],np.uint8)
header="""[Script Info]
ScriptType: v4.00+
PlayResX: 768
PlayResY: 496
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Normal,Liberation Sans,20,&H00FAF6F1,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def stamp(j):
    # Floor to ASS centiseconds so the subtitle is active at the frame's PTS.
    return f"0:00:{(100*j//fps)/100:05.2f}"


def label(x,y,s,size=20,j=None):
    start,end=("0:00:00.00","0:00:30.00") if j is None else (stamp(j),stamp(j+1))
    return f"Dialogue: 0,{start},{end},Normal,,0,0,0,,{{\\pos({x},{y})\\fs{size}}}{s}\n"


lines=[header,label(24,16,"SRVOID   /   radial release    •    48 × 56    •    U = 0.30",26),
       label(25,458,"Gold: certified empty     Slate: possible only     Blue: occupied",17),
       label(442,147,"Maximum parcel speed / c",18),
       label(442,281,"Total certified empty area",18),
       label(442,420,"Time  0                                      144",16)]
for j,v in enumerate(speed):
    lines.append(label(442,62,f"t = {j/8:07.3f}     Track: {', '.join(ids[j]) or 'none'}",21,j))
    lines.append(label(442,99,f"Peak {v:.3f} c      Area {area[j]:.2f}",19,j))
Path("srvoid.ass").write_text("".join(lines))

canvas=np.full((496,768,3),[14,27,40],np.uint8)
for top,values,limit,color in [(175,speed,1,[121,221,213]),(309,area,area.max(),palette[2])]:
    canvas[top:top+96,444:733]=[29,49,66]
    y=top+95-np.rint(values*95/limit).astype(int)
    for j in range(1,len(values)):
        canvas[min(y[j-1:j+1]):max(y[j-1:j+1])+1,444+j//4]=color

cmd=["ffmpeg","-loglevel","error","-y","-filter_threads","1","-f","rawvideo",
     "-pix_fmt","rgb24","-s","768x496","-framerate",str(fps),"-i","-",
     "-vf","ass=srvoid.ass","-c:v","libx264","-threads","1","-preset","veryfast",
     "-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","srvoid.mp4"]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
    for j in range(len(speed)):
        pixels=palette[(possible[j]+empty[j]).T[::-1]]
        canvas[60:444,24:408]=pixels.repeat(4,axis=0).repeat(4,axis=1)
        frame=canvas.copy()
        for top in (175,309):
            frame[top:top+96,444+j//4]=245
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    if proc.wait():
        raise RuntimeError("ffmpeg encode failed")
