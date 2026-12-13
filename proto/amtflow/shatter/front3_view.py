"""Render a velocity NPZ as an offline mid-y engineering viewer."""

import argparse
import base64
import html
import json
from pathlib import Path

import numpy as np


def scalar(data, key, kinds):
    value = data[key]
    if value.shape != () or value.dtype.kind not in kinds:
        raise ValueError(f"invalid scalar: {key}")
    return value.item()


def slices(velocity, dx):
    """Return [field, frame, row, column], with +z up and +x right."""
    y = velocity.shape[2] // 2
    vx, vz = velocity[:, :, y, :, 0], velocity[:, :, y, :, 2]
    # The central y stencil needs both adjacent planes, even in an XZ view.
    vy = velocity[:, :, y - 1:y + 2, :, 1]
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        dx_vx, dz_vx = np.gradient(vx, dx, axis=(1, 2), edge_order=2)
        dx_vz, dz_vz = np.gradient(vz, dx, axis=(1, 2), edge_order=2)
        dy_vy = np.gradient(vy, dx, axis=2, edge_order=2)[:, :, 1, :]
        fields = np.stack((vx, vz, dz_vx, dx_vz, dz_vx - dx_vz,
                           dx_vx + dy_vy + dz_vz))
    return fields.swapaxes(-1, -2)[:, :, ::-1, :]


def encode(field):
    # Quantize only for display, after taking derivatives and choosing one
    # symmetric range for this channel across the entire recording.
    peak = float(np.abs(field).max())
    pixels = np.rint((field / peak) * 127) if peak else field
    return dict(peak=peak, pixels=base64.b64encode(
        (pixels + 127).astype(np.uint8).tobytes()).decode("ascii"))


def render(source):
    with np.load(source, allow_pickle=False) as data:
        velocity, steps = data["velocity"], data["steps"]
        dx, dt = (float(scalar(data, key, "fiu")) for key in ("dx", "dt"))
        drive = scalar(data, "drive_steps", "iu")
        metadata = json.loads(scalar(data, "metadata", "US"))

    if velocity.ndim != 5 or velocity.dtype != np.float64 or velocity.shape[-1] != 3:
        raise ValueError("expected float64 velocity [frames,nx,ny,nz,3]")
    frames, nx, ny, nz, _ = velocity.shape
    if not frames or min(nx, ny, nz) < 3 or not np.isfinite(velocity).all():
        raise ValueError("need finite frames with at least three samples per axis")
    if (steps.dtype != np.int64 or steps.shape != (frames,) or steps[0] < 0
            or np.any(steps[1:] <= steps[:-1])):
        raise ValueError("expected strictly increasing nonnegative int64 steps")
    if drive < 0 or not (0 < dx < np.inf and 0 < dt < np.inf):
        raise ValueError("need nonnegative drive_steps and finite positive dx, dt")

    # A saved step counts completed intervals. Step D ends the last driven one.
    payload = dict(nx=nx, nz=nz, y=ny // 2, dx=dx, dt=dt, drive=str(drive),
                   steps=[str(step) for step in steps],
                   fields=[encode(field) for field in slices(velocity, dx)])
    # Only generated numbers, decimal strings and base64 enter the script.
    return PAGE.replace("@DATA@", json.dumps(payload, allow_nan=False)).replace(
        "@META@", html.escape(json.dumps(metadata, indent=2, ensure_ascii=True)))


PAGE = """<!doctype html>
<html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Front 3 · XZ engineering viewer</title>
<style>
body{max-width:850px;margin:2rem auto;padding:0 1rem;background:#111820;
     color:#eff4fa;font:16px/1.5 system-ui}
h1{font-size:1.35rem} p,summary{color:#bdcbd8}
section{display:flex;gap:.7rem;align-items:center;flex-wrap:wrap}
button,select{font:inherit;padding:.4rem;background:#243443;color:inherit;
              border:1px solid #71879b;border-radius:5px}
button{min-width:5rem} input{flex:1;min-width:8rem}
canvas{display:block;margin:auto;max-width:100%;max-height:55vh;
       width:auto;height:auto;image-rendering:pixelated}
figure{margin:1rem 0;text-align:center;background:#080e14;padding:.6rem}
figcaption{margin-top:.5rem} output,pre{font:14px/1.6 monospace;overflow-wrap:anywhere}
pre{white-space:pre-wrap} #scale{justify-content:space-between}
#bar{height:.7rem;background:linear-gradient(90deg,#419bff,#111820,#ff8547)}
</style>
<h1>Front 3 · XZ engineering viewer</h1>
<p id="grid"></p>
<section>
<select aria-label="Signed field" id="field">
<option>vx</option><option>vz</option><option>∂z vx</option><option>∂x vz</option>
<option>curl_y = ∂z vx − ∂x vz</option><option>div v = ∂x vx + ∂y vy + ∂z vz</option>
</select>
<button id="play">Play</button>
<input type="range" id="frame" min="0" value="0" aria-label="Frame">
</section>
<figure><canvas id="map" aria-label="Signed XZ slice"></canvas>
<figcaption>↑ +z &nbsp; · &nbsp; +x → &nbsp; · &nbsp; origin at lower left (grid indices)</figcaption>
</figure>
<div id="bar"></div>
<section id="scale"><output id="low"></output><span>0</span><output id="high"></output></section>
<p><output id="status"></output></p>
<p>Signed range fixed per field across frames. Stage refers to the interval ending at the displayed step.</p>
<details><summary>Recording metadata</summary><pre>@META@</pre></details>
<script>
"use strict";
const data = @DATA@;
const get = id => document.getElementById(id);
const canvas = get("map"), field = get("field"), frame = get("frame"), play = get("play");
canvas.width = data.nx;
canvas.height = data.nz;
const ctx = canvas.getContext("2d"), image = ctx.createImageData(data.nx, data.nz);
function resize() {
  canvas.style.width = Math.min(canvas.parentElement.clientWidth - 20,
                               innerHeight * .55 * data.nx / data.nz) + "px";
}
resize();
window.addEventListener("resize", resize);
get("grid").textContent = `${data.nx} × ${data.nz} · y index ${data.y} · dx ${data.dx} · dt ${data.dt} · ${data.drive} driven intervals`;
frame.max = data.steps.length - 1;
play.disabled = data.steps.length === 1;
let pixels, timer;
function draw() {
  const f = +frame.value, step = data.steps[f], n = data.nx * data.nz;
  const stage = step === "0" ? "Initial" : BigInt(step) <= BigInt(data.drive) ? "Drive" : "Free";
  get("status").textContent = `${stage} · step ${step} · frame ${f+1}/${data.steps.length}`;
  for (let i = 0; i < n; i++) {
    const value = (pixels.charCodeAt(f*n+i) - 127) / 127;
    const a = Math.abs(value), rgb = image.data;
    rgb[4*i]   = 17 + a * (value < 0 ? 48 : 238);
    rgb[4*i+1] = 24 + a * (value < 0 ? 131 : 109);
    rgb[4*i+2] = 32 + a * (value < 0 ? 223 : 39);
    rgb[4*i+3] = 255;
  }
  ctx.putImageData(image, 0, 0);
}
function selectField() {
  const channel = data.fields[field.selectedIndex];
  pixels = atob(channel.pixels);
  const peak = channel.peak.toExponential(4);
  get("low").textContent = channel.peak ? "−" + peak : "0";
  get("high").textContent = channel.peak ? "+" + peak : "0";
  get("bar").style.background = channel.peak ? "" : "#111820";
  draw();
}
field.onchange = selectField;
frame.oninput = draw;
play.onclick = () => {
  if (timer) {
    clearInterval(timer);
    timer = null;
    play.textContent = "Play";
  } else {
    play.textContent = "Pause";
    timer = setInterval(() => {
      frame.value = (+frame.value + 1) % data.steps.length;
      draw();
    }, 125);
  }
};
selectField();
</script></html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        parser.error("output must differ from input")
    args.output.write_text(render(args.input), encoding="utf-8")


if __name__ == "__main__":
    main()
