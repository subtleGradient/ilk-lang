"""Extract a detector frame as PGM; no model integration or interpolation."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("frame",type=int,choices=range(1153),metavar="0..1152")
j = parser.parse_args().frame
with np.load(Path(__file__).with_suffix(".npz")) as z:
    step = j*int(z["rate"])//8
    print(z["name"], "time",j/8,"peak speed",z["speed"][step],
          "count >= c",z["count"][step],"peak d",z["dmax"][j],file=sys.stderr)
    for i,track in enumerate(json.loads(str(z["tracks"]))):
        for t,area,spin,r,x,y in track:
            if t==j/8:
                print("track",i,"area",area,"radius",r,"peak",x,y,file=sys.stderr)
    possible = np.unpackbits(z["possible"][j]).reshape(96,96)
    empty = np.unpackbits(z["witness"][j]).reshape(96,96)
    assert (empty<=possible).all()
    pixels = (255-100*possible-155*empty).T[::-1]
    sys.stdout.buffer.write(b"P5\n96 96\n255\n"+pixels.tobytes())
