"use strict";

const $ = (id) => document.getElementById(id);
const { cards, curves } = window.NUCLEAR_CATALOG;
const query = new URLSearchParams(location.search);
document.documentElement.classList.toggle("render", query.has("render"));

const symbols = {0:"n", 1:"H", 2:"He", 3:"Li", 4:"Be", 5:"B", 6:"C", 7:"N", 8:"O",
  14:"Si", 20:"Ca", 26:"Fe", 28:"Ni", 82:"Pb"};
const groups = new Map();
for (const card of cards) {
  const key = card.Z === undefined ? card.id : `${card.Z},${card.N}`;
  if (!groups.has(key)) groups.set(key, []);
  groups.get(key).push(card);
}
for (const [key, entries] of groups) {
  const card = entries[0];
  const name = card.Z > 0
    ? `${card.Z + card.N}${symbols[card.Z]}  ·  Z ${card.Z} / N ${card.N}`
    : card.title;
  $("nuclide").add(new Option(name, key));
}

let renderer;
try {
  renderer = new THREE.WebGLRenderer({ alpha:true, antialias:true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.setClearColor(0x000000, 0);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.22;
  renderer.domElement.tabIndex = 0;
  renderer.domElement.setAttribute("aria-label", "Interactive model geometry");
  $("view").prepend(renderer.domElement);
} catch {
  $("message").textContent = "WebGL is unavailable. The model captions and static PNGs are still available.";
  $("message").hidden = false;
}

const scene = new THREE.Scene();
const model = new THREE.Group();
model.rotation.x = -Math.PI / 2; // Source +z remains up; handedness is preserved.
scene.add(model);
const camera = new THREE.OrthographicCamera();
scene.add(new THREE.HemisphereLight(0xb4d8ff, 0x536887, 1.4));
for (const [color, intensity, position] of [
  [0xffead1, 3.15, [3, 6, 4]],
  [0x8abfff, 2.5, [-5, 1, -4]],
  [0xc5dbff, 0.55, [0, -4, 3]],
]) {
  const light = new THREE.DirectionalLight(color, intensity);
  light.position.set(...position);
  scene.add(light);
}

const vector = (values) => new THREE.Vector3(...values);
const colors = { p:0xf0a269, n:0x55a8d9, pion:0xbe9aef, electron:0x57c8c3, alpha:0x78bbd9 };
const surfaces = {}, wires = {};
for (const [kind, color] of Object.entries(colors)) {
  surfaces[kind] = new THREE.MeshStandardMaterial({ color, metalness:.28, roughness:.33 });
  wires[kind] = new THREE.LineBasicMaterial({ color });
}
const geometry = new Map();
const sphere = new THREE.SphereGeometry(1, 32, 24);

function curveGeometry(key) {
  if (geometry.has(key)) return geometry.get(key);
  const { points, tangents, radius } = curves[key];
  const stations = points.map(vector);
  const directions = tangents.map(vector);
  const sides = 20;
  const positions = [], normals = [], faces = [];
  for (let i = 0; i < stations.length; i++) {
    const previous = (i + stations.length - 1) % stations.length;
    const next = (i + 1) % stations.length;
    const t = directions[i];
    const n = directions[next].clone().sub(directions[previous]);
    n.addScaledVector(t, -t.dot(n));
    if (n.lengthSq() < 1e-14) {
      const axis = Math.abs(t.z) < .9 ? new THREE.Vector3(0, 0, 1) : new THREE.Vector3(0, 1, 0);
      n.crossVectors(t, axis);
    }
    n.normalize();
    const b = new THREE.Vector3().crossVectors(t, n).normalize();
    for (let j = 0; j < sides; j++) {
      const theta = j / sides * 2 * Math.PI;
      const normal = n.clone().multiplyScalar(Math.cos(theta)).addScaledVector(b, Math.sin(theta));
      const p = stations[i].clone().addScaledVector(normal, radius);
      normals.push(normal.x, normal.y, normal.z);
      positions.push(p.x, p.y, p.z);
      const k = (j + 1) % sides;
      const a = i * sides + j, d = i * sides + k;
      const e = next * sides + j, f = next * sides + k;
      faces.push(a, d, e, d, f, e);
    }
  }
  const tube = new THREE.BufferGeometry();
  tube.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
  tube.setAttribute("normal", new THREE.Float32BufferAttribute(normals, 3));
  tube.setIndex(faces);
  const line = new THREE.BufferGeometry().setFromPoints(stations);
  const pair = { tube, line };
  geometry.set(key, pair);
  return pair;
}

let active, poseNodes = [], markers = [], focus = new THREE.Vector3();
let yaw, elevation, zoom, extent, lines = false, playback = 0, playbackStart = 0;
let pendingDraw = false;

function draw() {
  pendingDraw = false;
  if (!renderer || !active) return;
  const { width, height } = $("view").getBoundingClientRect();
  if (!width || !height) return;
  renderer.setSize(width, height, false);
  const aspect = width / height;
  const span = extent / zoom;
  const horizontal = span * Math.max(1, aspect);
  const vertical = span * Math.max(1, 1 / aspect);
  camera.left = -horizontal;
  camera.right = horizontal;
  camera.top = vertical;
  camera.bottom = -vertical;
  camera.near = extent / 100;
  camera.far = extent * 16;
  camera.position.set(Math.cos(elevation) * Math.sin(yaw), Math.sin(elevation),
    Math.cos(elevation) * Math.cos(yaw)).multiplyScalar(extent * 4).add(focus);
  camera.lookAt(focus);
  camera.updateProjectionMatrix();
  renderer.render(scene, camera);

  if (active.units) {
    const pixelsPerUnit = width / (2 * horizontal);
    const desired = 95 / pixelsPerUnit;
    const decade = Math.pow(10, Math.floor(Math.log10(desired)));
    const tick = [1, 2, 5, 10].find((n) => n * decade >= desired * .75) * decade;
    $("bar").style.width = `${tick * pixelsPerUnit}px`;
    $("unit").textContent = `${Number(tick.toPrecision(3))} ${active.units === "fm" ? "fm" : "normalized unit"}`;
  }
}

function scheduleDraw() {
  if (!pendingDraw) {
    pendingDraw = true;
    requestAnimationFrame(draw);
  }
}

function resetView() {
  yaw = .24;
  elevation = ["p", "n", "p-core", "pion"].includes(active.id) ? 1.03 : .61;
  zoom = 1;
  scheduleDraw();
}

function buildView() {
  model.clear();
  markers = [];
  poseNodes = active.poses?.map((pose) => {
    const pair = curveGeometry(pose.shape);
    const mesh = new THREE.Mesh(pair.tube, surfaces[pose.kind]);
    const centerline = new THREE.LineLoop(pair.line, wires[pose.kind]);
    mesh.visible = !lines;
    centerline.visible = lines;
    const parent = new THREE.Group();
    const m = pose.rotation;
    parent.quaternion.setFromRotationMatrix(new THREE.Matrix4().set(
      ...m[0], 0, ...m[1], 0, ...m[2], 0, 0, 0, 0, 1));
    parent.position.set(...pose.center);
    parent.add(mesh, centerline);
    model.add(parent);
    return { parent, mesh, centerline };
  }) ?? [];
  if (active.stages || active.centers) {
    const centers = active.stages?.[0].centers ?? active.centers;
    markers = centers.map((point) => {
      const marker = new THREE.Mesh(sphere, surfaces.alpha);
      marker.scale.setScalar(active.sphere_radius ?? .12);
      marker.position.set(...point);
      model.add(marker);
      return marker;
    });
  }
}

function frameModel() {
  model.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(model);
  if (active.stages) {
    for (const stage of active.stages) {
      for (const p of stage.centers) box.expandByPoint(model.localToWorld(vector(p)));
    }
    box.expandByScalar(.12);
  }
  if (box.isEmpty()) {
    focus.set(0, 0, 0);
    extent = 1;
  } else {
    focus = box.getCenter(focus);
    extent = Math.max(...box.getSize(new THREE.Vector3()).toArray()) * .66;
  }
}

function setStage() {
  const value = Number($("step").value);
  if (active.scan) {
    poseNodes.forEach(({ parent }, i) => {
      parent.position.set(...active.poses[i].center).addScaledVector(vector(active.scan.rays[i]), value);
    });
    $("scan-label").textContent = `Rₐₐ = ${value.toFixed(3)} fm · zero at ${active.scan.turnover_fm.toFixed(3)} fm`;
  } else if (active.stages) {
    const stage = active.stages[value];
    markers.forEach((marker, i) => marker.position.set(...stage.centers[i]));
    $("scan-label").textContent = `Stage ${value + 1} of ${active.stages.length} · ${stage.label}`;
  }
  scheduleDraw();
}

function stopScan() {
  cancelAnimationFrame(playback);
  playback = 0;
  $("play").textContent = "Play scan";
}

function selectCard(card) {
  stopScan();
  active = card;
  for (const field of ["title", "source", "stated", "computed", "guessed"]) $(field).textContent = card[field];
  $("tag").textContent = card.inventory ? "Block inventory"
    : card.scan ? "Static separation scan · fm"
    : card.stages ? "GCM basis · fm"
    : card.units === "normalized" ? "Packing schematic · normalized"
    : card.Z === undefined ? "Particle reference · fm"
    : card.id === "p-core" || card.Z + card.N === 1 ? "Nucleon reference · fm"
    : "Legacy static arrangement · fm";
  $("ruler").hidden = !card.units || !renderer;
  $("legend").hidden = card.Z === undefined || !card.poses;
  $("inventory").hidden = !card.inventory;
  $("blocks").textContent = card.inventory ?? "";
  $("reset").disabled = !!card.inventory;
  $("lines").disabled = !card.poses;
  $("scan").hidden = !card.scan && !card.stages;
  $("play").hidden = !card.scan;
  buildView();
  if (card.scan) {
    $("step").min = card.scan.horizon_fm;
    $("step").max = card.scan.end_fm;
    $("step").step = "any";
    $("step").value = card.scan.end_fm;
    setStage();
  }
  frameModel();
  if (card.scan) $("step").value = card.scan.horizon_fm;
  if (card.stages) {
    $("step").min = 0;
    $("step").max = card.stages.length - 1;
    $("step").step = 1;
    $("step").value = 0;
  }
  if (card.scan || card.stages) setStage();
  resetView();
}

function selectGroup(key, selectedId) {
  const entries = groups.get(key);
  $("nuclide").value = key;
  $("variant").replaceChildren(...entries.map((card) => new Option(card.title, card.id)));
  $("variant").value = selectedId ?? entries[0].id;
  $("variant").disabled = entries.length === 1;
  selectCard(entries.find((card) => card.id === $("variant").value));
}

$("nuclide").addEventListener("change", (event) => selectGroup(event.target.value));
$("variant").addEventListener("change", (event) => selectCard(cards.find((card) => card.id === event.target.value)));
$("reset").addEventListener("click", resetView);
$("lines").addEventListener("click", () => {
  lines = !lines;
  $("lines").setAttribute("aria-pressed", lines);
  for (const { mesh, centerline } of poseNodes) {
    mesh.visible = !lines;
    centerline.visible = lines;
  }
  scheduleDraw();
});
$("step").addEventListener("input", () => { stopScan(); setStage(); });

function animateScan(now) {
  const fraction = Math.min((now - playbackStart) / 4500, 1);
  $("step").value = active.scan.horizon_fm + fraction * (active.scan.end_fm - active.scan.horizon_fm);
  setStage();
  if (fraction < 1) playback = requestAnimationFrame(animateScan);
  else stopScan();
}

$("play").addEventListener("click", () => {
  if (playback) {
    stopScan();
    return;
  }
  $("play").textContent = "Pause scan";
  const { horizon_fm, end_fm } = active.scan;
  const position = Number($("step").value);
  const fraction = position >= end_fm - 1e-8 ? 0 : (position - horizon_fm) / (end_fm - horizon_fm);
  playbackStart = performance.now() - 4500 * fraction;
  playback = requestAnimationFrame(animateScan);
});

function rotate(dx, dy) {
  yaw -= dx;
  elevation = THREE.MathUtils.clamp(elevation + dy, -1.55, 1.55);
  scheduleDraw();
}

function magnify(factor) {
  zoom = THREE.MathUtils.clamp(zoom * factor, .45, 8);
  scheduleDraw();
}

if (renderer) {
  const canvas = renderer.domElement;
  const pointers = new Map();
  canvas.addEventListener("pointerdown", (event) => {
    canvas.setPointerCapture(event.pointerId);
    pointers.set(event.pointerId, [event.clientX, event.clientY]);
  });
  canvas.addEventListener("pointermove", (event) => {
    const previous = pointers.get(event.pointerId);
    if (!previous) return;
    const now = [event.clientX, event.clientY];
    if (pointers.size === 2) {
      const other = [...pointers].find(([id]) => id !== event.pointerId)[1];
      const distance = ([x, y]) => Math.hypot(x - other[0], y - other[1]);
      if (distance(previous) > 0) magnify(distance(now) / distance(previous));
    } else if (pointers.size === 1) {
      rotate((now[0] - previous[0]) * .008, (now[1] - previous[1]) * .008);
    }
    pointers.set(event.pointerId, now);
  });
  canvas.addEventListener("lostpointercapture", (event) => pointers.delete(event.pointerId));
  canvas.addEventListener("wheel", (event) => {
    event.preventDefault();
    magnify(Math.exp(-event.deltaY * .0015));
  }, { passive:false });
  canvas.addEventListener("keydown", (event) => {
    switch (event.key) {
      case "ArrowLeft": rotate(-.13, 0); break;
      case "ArrowRight": rotate(.13, 0); break;
      case "ArrowUp": rotate(0, -.13); break;
      case "ArrowDown": rotate(0, .13); break;
      case "+": case "=": magnify(1.12); break;
      case "-": magnify(1 / 1.12); break;
      default: return;
    }
    event.preventDefault();
  });
  new ResizeObserver(scheduleDraw).observe($("view"));
}

const initial = cards.find((card) => card.id === (query.get("id") || "p")) ?? cards[0];
selectGroup(initial.Z === undefined ? initial.id : `${initial.Z},${initial.N}`, initial.id);
