"""Standalone display of the manufactured PP §13.1 skew-tensor control."""
import argparse
import base64
import json
from pathlib import Path

import numpy as np

from amt_transverse import step
from amt_transverse_check import wave


def render():
    n = 32
    a = wave(n, 0.)
    rows, errors = [], []
    # A01, A02 and A12 show the two transverse signs and the oriented plane.
    for i in range(65):
        exact = wave(n, i/(2*n))
        errors.append(float(np.max(abs(a-exact))))
        rows.append(a[[0, 1, 5], :, :, n//2].transpose(0, 2, 1)[:, ::-1])
        if i != 64:
            a = step(a, .5/n, 1/n)
    values = np.stack(rows)
    scale = float(np.max(abs(values)))
    pixels = np.rint(127*values/scale+127).astype(np.uint8)
    payload = dict(errors=errors, scale=scale, pixels=base64.b64encode(pixels.tobytes()).decode("ascii"))
    return PAGE.replace("@DATA@", json.dumps(payload, allow_nan=False))


PAGE = """<!doctype html>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AMT · Transverse tensor check</title>
<style>
body{max-width:32rem;margin:auto;padding:1.2rem;background:#101820;color:#eff5fc;font:16px/1.45 system-ui}
h1{font-size:1.4rem;margin:.2rem 0}p{color:#c0cfdb;margin:.6rem 0}
canvas{display:block;margin:.8rem auto;width:min(100%,45vh);image-rendering:pixelated}
section{display:flex;align-items:center;gap:.7rem;margin:.8rem 0}
button,select{font:inherit;background:#253b4d;color:inherit;padding:.65rem;border-radius:.5rem;border:1px solid #647487}
input{flex:1;min-width:0}output{font-variant-numeric:tabular-nums}
small{color:#9ddfd4}strong{color:#ffa76b}
</style>
<small>AST / NUMERICAL CONTROL · §13.1</small>
<h1>Transverse tensor wave</h1>
<p>One slice of a 32³ grid. The wave moves along all three axes and wraps around the box.</p>
<section><select id="plane" aria-label="Tensor entry"><option>A₀₁</option><option>A₀₂</option><option>A₁₂</option></select>
<output id="status"></output></section>
<canvas width="32" height="32" id="grid" aria-label="Signed XY tensor slice at z index 16"></canvas>
<div style="display:flex;justify-content:space-between"><span style="color:#79bfff" id="lo"></span>
<span>0</span><strong id="hi"></strong></div>
<section><button id="play">Play</button><input type="range" id="slider" aria-label="Step" min="0" max="64" value="0"></section>
<output id="error"></output>
<p>Switch between A₀₁ and A₀₂ at the same step to see the sign reverse. A₁₂ is a spatial tensor entry. The color scale stays fixed.</p>
<p>We supply a known wave to test the update. The error compares all six skew entries across the entire grid with the analytic solution. This is not spontaneous formation or a cavitation run.</p>
<script>
const data=@DATA@, pixels=atob(data.pixels), el=id=>document.getElementById(id);
const ctx=el('grid').getContext('2d'), image=ctx.createImageData(32,32);
const slider=el('slider'), plane=el('plane'), play=el('play');
el('lo').textContent='−'+data.scale.toFixed(3);el('hi').textContent='+'+data.scale.toFixed(3);
function draw(){
 const t=Number(slider.value),offset=1024*(3*t+plane.selectedIndex);
 for(let i=0;i<1024;i++){
  const v=(pixels.charCodeAt(offset+i)-127)/127, a=Math.abs(v);
  image.data.set([16+a*(v<0?55:239),24+a*(v<0?145:122),32+a*(v<0?223:43),255],4*i);
 }
 ctx.putImageData(image,0,0);
 el('status').textContent=`Step ${t}/64 · ct/L = ${(t/64).toFixed(3)}`;
 el('error').textContent='Max error · '+data.errors[t].toExponential(3);
}
let timer;
function pause(){clearInterval(timer);timer=null;play.textContent='Play'}
play.onclick=()=>{
 if(timer){pause();return}
 if(+slider.value===64){slider.value=0;draw()}
 play.textContent='Pause';
 timer=setInterval(()=>{slider.value=Number(slider.value)+1;draw();if(+slider.value===64)pause()},100);
};
slider.oninput=()=>{pause();draw()};plane.onchange=draw;draw();
</script>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    output = parser.parse_args().output
    page = render()
    with output.open("x") as file:
        file.write(page)
