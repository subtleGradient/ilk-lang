// /3d.html: the paper's proton and neutron trefoils in real 3D (plain WebGL, no libraries).
//
// Curve: eq:exact_closed_trefoil in repos/asymmetric-tensor/Cavitation Mechanics/Cavitation Mechanics.tex,
// r(φ) = (R0 + a cos 3φ) ρ(2φ) + b sin(3φ) d111, with R0 = 3√2/5, a = 2√2/5, b = 2/3 (neutron), 1/3 (proton).
// Only the centre line comes from the paper. The tube's thickness is a viewing choice with its own slider.

export const trefoilPage = () => `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Proton and neutron trefoils in 3D</title>
<style>
html,body{margin:0;height:100%;background:#101216;color:#e8e8ea;font:14px/1.4 system-ui,sans-serif}
body{display:flex;flex-direction:column}header,footer{padding:8px 14px}footer{font-size:12px;color:#aaa}
header{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center}
button{font:inherit;background:#2c3038;color:#fff;border:1px solid #555;border-radius:4px;padding:4px 10px}
#stage{position:relative;flex:1;min-height:0}canvas{width:100%;height:100%;display:block;touch-action:none;cursor:grab}
.name{position:absolute;bottom:8px;width:50%;text-align:center;pointer-events:none}
</style></head><body>
<header><b>The paper's (2,3) trefoils</b><span>drag to rotate, wheel or slider to zoom</span>
<button data-view="axis">down the spin axis</button><button data-view="side">side</button><button data-view="angle">angled</button>
<label>spin <input type="checkbox" id="spin"></label>
<label>tube <input type="range" id="tube" min="0.04" max="0.32" step="0.01" value="0.16"></label>
<label>zoom <input type="range" id="zoom" min="0.5" max="2.5" step="0.05" value="1"></label></header>
<div id="stage"><canvas id="c"></canvas><div class="name" style="left:0">neutron · b = 2/3</div><div class="name" style="left:50%">proton · b = 1/3</div></div>
<footer>Centre line: eq. “exact_closed_trefoil” of the asymmetric-tensor repository (Cavitation Mechanics), with its R₀, a and b.
Tube thickness is not from the paper. This shows what the paper proposes; it is not a solution computed or checked by us. UNRATIFIED.</footer>
<script>
const R0 = 3 * Math.SQRT2 / 5, A = 2 * Math.SQRT2 / 5;
const unit = (v) => { const n = Math.hypot(...v); return v.map((x) => x / n); };
const add = (a, b, s = 1) => a.map((x, i) => x + s * b[i]);
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const u0 = unit([2, -1, -1]), v0 = unit([0, 1, -1]), d = unit([1, 1, 1]);
// in the frame (u0, v0, d111) so that z is the spin axis
function curve(t, b) {
  const r = [0, 1, 2].map((i) => (R0 + A * Math.cos(3 * t)) * (Math.sin(2 * t) * u0[i] - Math.cos(2 * t) * v0[i]) + b * Math.sin(3 * t) * d[i]);
  return [dot(r, u0), dot(r, v0), dot(r, d)];
}
// closed tube by parallel transport; the leftover twist is spread along the loop so the seam closes
function tube(b, radius, N = 480, M = 20) {
  const p = [], t = [], n = [];
  for (let i = 0; i < N; i++) {
    const s = 2 * Math.PI * i / N;
    p.push(curve(s, b));
    t.push(unit(add(curve(s + 1e-4, b), curve(s - 1e-4, b), -1)));
  }
  let frame = unit(cross(t[0], [0, 0, 1]));
  for (let i = 0; i < N; i++) { frame = unit(add(frame, t[i], -dot(frame, t[i]))); n.push(frame); }
  const last = unit(add(frame, t[0], -dot(frame, t[0])));
  const twist = Math.atan2(dot(cross(last, n[0]), t[0]), dot(last, n[0]));
  const pos = [], nor = [], idx = [];
  for (let i = 0; i < N; i++) {
    const side = cross(t[i], n[i]);
    for (let j = 0; j < M; j++) {
      const q = 2 * Math.PI * j / M + twist * i / N;
      const out = add(n[i].map((x) => x * Math.cos(q)), side, Math.sin(q));
      pos.push(...add(p[i], out, radius));
      nor.push(...out);
      const a = i * M + j, c = ((i + 1) % N) * M + j, a1 = i * M + (j + 1) % M, c1 = ((i + 1) % N) * M + (j + 1) % M;
      idx.push(a, c, a1, a1, c, c1);
    }
  }
  return { pos: new Float32Array(pos), nor: new Float32Array(nor), idx: new Uint16Array(idx) };
}
const canvas = document.getElementById("c"), gl = canvas.getContext("webgl", { antialias: true, preserveDrawingBuffer: true });
if (!gl) document.getElementById("stage").textContent = "This browser has WebGL turned off, so the 3D view cannot be drawn.";
const shader = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
const prog = gl.createProgram();
gl.attachShader(prog, shader(gl.VERTEX_SHADER, "attribute vec3 p, n; uniform mat3 R; uniform vec2 scale; varying vec3 N; varying float z;" +
  "void main(){ vec3 q = R * p; N = R * n; z = q.z; float w = 1.0 - q.z / 9.0; gl_Position = vec4(q.xy * scale, -q.z / 6.0 * w, w); }"));
gl.attachShader(prog, shader(gl.FRAGMENT_SHADER, "precision mediump float; uniform vec3 colour; varying vec3 N; varying float z;" +
  "void main(){ vec3 n = normalize(N); vec3 L = normalize(vec3(-0.5, 0.6, 0.65)); float diff = max(dot(n, L), 0.0);" +
  "float spec = pow(max(dot(n, normalize(L + vec3(0.0, 0.0, 1.0))), 0.0), 40.0); float depth = clamp(0.82 + z * 0.14, 0.6, 1.05);" +
  "gl_FragColor = vec4(colour * (0.28 + 0.75 * diff) * depth + vec3(0.45 * spec), 1.0); }"));
gl.linkProgram(prog); gl.useProgram(prog); gl.enable(gl.DEPTH_TEST);
const knots = [{ b: 2 / 3, colour: [0.56, 0.66, 0.8] }, { b: 1 / 3, colour: [0.86, 0.55, 0.3] }];
for (const k of knots) k.buffers = [gl.createBuffer(), gl.createBuffer(), gl.createBuffer()];
function build() {
  const radius = +document.getElementById("tube").value;
  for (const k of knots) {
    const m = tube(k.b, radius);
    gl.bindBuffer(gl.ARRAY_BUFFER, k.buffers[0]); gl.bufferData(gl.ARRAY_BUFFER, m.pos, gl.STATIC_DRAW);
    gl.bindBuffer(gl.ARRAY_BUFFER, k.buffers[1]); gl.bufferData(gl.ARRAY_BUFFER, m.nor, gl.STATIC_DRAW);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, k.buffers[2]); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, m.idx, gl.STATIC_DRAW);
    k.count = m.idx.length;
  }
}
const views = { axis: [0, 0], side: [0, -Math.PI / 2], angle: [0.5, -0.95] };
let [yaw, pitch] = views[new URLSearchParams(location.search).get("view")] || views.angle;
function draw() {
  const w = Math.round(canvas.clientWidth * devicePixelRatio), h = Math.round(canvas.clientHeight * devicePixelRatio);
  if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
  gl.clearColor(0.063, 0.071, 0.086, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  // turn about the spin axis (z), then tip toward the viewer; column-major
  const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
  gl.uniformMatrix3fv(gl.getUniformLocation(prog, "R"), false, [cy, cp * sy, sp * sy, -sy, cp * cy, sp * cy, 0, -sp, cp]);
  const half = w / 2, fit = Math.min(half, h) / 2 / 1.85 * +document.getElementById("zoom").value;
  gl.uniform2f(gl.getUniformLocation(prog, "scale"), fit / (half / 2), fit / (h / 2));
  knots.forEach((k, i) => {
    gl.viewport(i * half, 0, half, h);
    ["p", "n"].forEach((name, j) => {
      const at = gl.getAttribLocation(prog, name);
      gl.bindBuffer(gl.ARRAY_BUFFER, k.buffers[j]); gl.enableVertexAttribArray(at); gl.vertexAttribPointer(at, 3, gl.FLOAT, false, 0, 0);
    });
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, k.buffers[2]); gl.uniform3fv(gl.getUniformLocation(prog, "colour"), k.colour);
    gl.drawElements(gl.TRIANGLES, k.count, gl.UNSIGNED_SHORT, 0);
  });
}
let from = null;
canvas.onpointerdown = (e) => { from = [e.clientX, e.clientY]; canvas.setPointerCapture(e.pointerId); };
canvas.onpointerup = canvas.onpointercancel = () => (from = null);
canvas.onpointermove = (e) => {
  if (!from) return;
  yaw += (e.clientX - from[0]) * 0.01; pitch += (e.clientY - from[1]) * 0.01;
  from = [e.clientX, e.clientY]; draw();
};
canvas.addEventListener("wheel", (e) => { e.preventDefault(); const z = document.getElementById("zoom"); z.value = +z.value * Math.exp(-e.deltaY * 0.001); draw(); }, { passive: false });
for (const button of document.querySelectorAll("[data-view]")) button.onclick = () => { [yaw, pitch] = views[button.dataset.view]; draw(); };
document.getElementById("tube").oninput = () => { build(); draw(); };
document.getElementById("zoom").oninput = draw;
function turn() { if (document.getElementById("spin").checked) { yaw += 0.012; draw(); requestAnimationFrame(turn); } }
document.getElementById("spin").onchange = turn;
addEventListener("resize", draw);
build(); draw();
</script></body></html>
`;
