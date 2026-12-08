#!/usr/bin/env python3
"""Export model curves and rigid poses as JSON, or rebuild the offline catalog."""

import argparse
import json
from pathlib import Path
import re

import numpy as np


HERE = Path(__file__).resolve().parent
HBAR_C = 197.3269804
M_P, M_N, M_E = 938.272088, 939.565420, 0.51099895
JAM = 0.014954337
R_P, R_N = HBAR_C / (np.sqrt(3) * np.array([M_P, M_N]))
L_P, L_N = R_P / JAM, R_N / JAM
STATIC_GUESS = (
    "One drawable common phase: τ = 0 from the script’s phase grid. Smooth circular "
    "sweeps depict the filament, with no wall deformation or exterior field. "
    "Some candidate walls overlap where the coarse steric grid missed contact."
)
TITLES = {
    "6Li*-0": "⁶Li · Three-deuteron vortex ring",
    "12C-0": "¹²C · Closed three-alpha ring",
    "12C*-0": "¹²C · Static Hoyle three-alpha hinge",
    "12C-1": "¹²C · Six-deuteron hexagonal ring",
}
STATIC_TEXT = {
    "d": "V3.4 describes a spin-triplet pn pair with an S–D halo (NG L983–990); it gives no rigid equilibrium pose.",
    "3H": "V3.4 seals the triton as a three-nucleon block (NG L998–1007).",
    "3He": "V3.4 seals the helion as a three-nucleon block (NG L998–1007).",
    "4He": "V3.4 specifies antiparallel protons on one ridge and antiparallel neutrons on the orthogonal ridge (NG L842–855).",
    "6Li": "V3.4 describes an α plus a quasideuteron in a T-bridge (NG L990–993, L1198); Module 02 also tests other arrangements.",
    "7Li": "V3.4 describes an α plus a triton (NG L1199).",
    "7Be": "V3.4 describes an α plus a helion (NG L1199).",
    "8Be": "V3.4 describes a two-α resonance (NG L1204); its quantum barrier is separate from the static calculation.",
    "9Be": "V3.4 describes a two-α core with a neutron and a bent V-hinge basis (NG L1205).",
    "10B": "V3.4 describes a two-α core plus a quasideuteron (NG L1205).",
    "11Li": "V3.4 describes a three-triton C₃ core plus an axial neutron pair with a diffuse halo (NG L1374–1380).",
    "12C": "V3.4 describes the ground state as a three-α assembly (NG L1210–1225).",
    "12C*": "V3.4 models Hoyle as a dilute three-α resonance in Jacobi coordinates (NG L1160, L1227).",
    "14C": "V3.4 describes a three-α core with cis-bevel neutron pairing (NG L1228).",
    "14N": "V3.4 describes three α blocks plus a quasideuteron, with coupled polar and bevel stages (NG L1228, L1406).",
    "16O": "V3.4 identifies a four-α sealed core (NG L1350–1351); Module 01 tests three V₄ tetrahedral orientations.",
}


def trefoil(t, b):
    rho = 0.6 + 0.4 * np.cos(3 * t)
    er = np.array([np.sin(2 * t), -np.cos(2 * t), np.zeros_like(t)])
    ep = np.array([np.cos(2 * t), np.sin(2 * t), np.zeros_like(t)])
    ez = np.array([[0], [0], [1]])
    points = rho * er + b * np.sin(3 * t) * ez
    tangent = -1.2 * np.sin(3 * t) * er + 2 * rho * ep + 3 * b * np.cos(3 * t) * ez
    return points, tangent


def pion(t):
    return (np.array([np.sin(t), 0.5 * np.sin(2 * t), 0.25 * np.cos(3 * t)]),
            np.array([np.cos(t), np.cos(2 * t), -0.75 * np.sin(3 * t)]))


def circle(t):
    return (np.array([np.cos(t), np.sin(t), np.zeros_like(t)]),
            np.array([-np.sin(t), np.cos(t), np.zeros_like(t)]))


def sampled_curve(parametrize, length, radius):
    # Periodic trapezoid for smooth periodic speed; exact phi samples for the sweep.
    dense = np.arange(8192) * (2 * np.pi / 8192)
    _, derivative = parametrize(dense)
    scale = length / (2 * np.pi * np.mean(np.linalg.norm(derivative, axis=0)))
    phase = np.arange(240) * (2 * np.pi / 240)
    points, derivative = parametrize(phase)
    return {
        "points": (scale * points.T).round(8).tolist(),
        "tangents": (derivative / np.linalg.norm(derivative, axis=0)).T.round(8).tolist(),
        "radius": float(radius), "length": float(length),
        "major_scale": float(scale),
    }


def prototypes(scales):
    shallow, deep = np.sqrt(2) / 6, np.sqrt(2) / 3
    return {
        "p02": sampled_curve(lambda t: trefoil(t, shallow), L_P, R_P),
        "n02": sampled_curve(lambda t: trefoil(t, deep), L_N, R_N),
        "p01": sampled_curve(lambda t: trefoil(t, shallow), scales["l_p"], scales["r_tp"]),
        "n01": sampled_curve(lambda t: trefoil(t, deep), scales["l_n"], scales["r_tn"]),
        "p_core": sampled_curve(lambda t: trefoil(t, deep), L_P, R_P),
        "pion": sampled_curve(pion, 2 * L_N / 3, 0.025),
        "electron": sampled_curve(circle, 2 * np.pi * HBAR_C / M_E, 0.15 * HBAR_C / M_E),
    }


def card(title, source, stated, computed, guessed, **geometry):
    return dict(title=title, source=source, stated=stated, computed=computed, guessed=guessed, **geometry)


def single(title, kind, shape, source, stated, computed, guessed, **counts):
    pose = dict(name=kind, kind=kind, group=kind, center=[0, 0, 0],
                rotation=np.eye(3).tolist(), shape=shape)
    return card(title, source, stated, computed, guessed, poses=[pose], **counts)


def static_card(key, raw, suffix):
    family = re.split(r"[-_]", key, maxsplit=1)[0]
    if family != "12C*":
        family = family.rstrip("*")
    poses = [dict(pose, shape=pose["kind"] + suffix) for pose in raw["poses"]]
    detail = ""
    if "d_deut_fm" in raw["metrics"]:
        detail = f" Axis-to-axis separation {raw['metrics']['d_deut_fm']:.4f} fm."
    if "R_aa_fm" in raw["metrics"]:
        detail = f" The script’s separation parameter is {raw['metrics']['R_aa_fm']:.4f} fm."
    return dict(
        raw, title=TITLES.get(key, raw["title"]), poses=poses, stated=STATIC_TEXT[family],
        computed=f"Module {suffix} optimized this candidate’s static trefoil centers and orientations.{detail} "
                 "The script uses the relaxed proton pitch even in bound assemblies; NG L740 "
                 "and M03 L138–159 instead use cubic in-medium cores.",
        guessed=STATIC_GUESS,
    )


def cards_and_curves():
    old = json.loads((HERE / "static_01.json").read_text())
    static = json.loads((HERE / "static_02.json").read_text())
    curves = prototypes(old["scales"])
    cards = {}
    for kind, title, z, n, pitch in (
        ("p", "¹H · Free proton", 1, 0, "√2/6 (relaxed)"),
        ("n", "Free neutron", 0, 1, "√2/3 (self-contacting)"),
    ):
        shape = curves[kind + "01"]
        cards[kind] = single(
            title, kind, kind + "01",
            "NG eqs. master_trefoil & relaxed_proton_scales (L175–196, L223–235, L291–316); M01 L185–276, L380–386",
            f"A (2,3) torus-knot centerline; dimensionless axial pitch {pitch}.",
            f"Arc length {shape['length']:.4f} fm; outer centerline radius {shape['major_scale']:.4f} fm; "
            f"circular tube radius {shape['radius']:.5f} fm.",
            "A circular normal-plane sweep depicts the reference tube. The solved exterior field "
            "and any deformed or ovalized wall are not depicted.", Z=z, N=n,
        )
    cards["p-core"] = single(
        "Proton · In-medium reference", "p", "p_core",
        "NG L739–744; M03 L138–159",
        "V3.4 squeezes bound protons to cubic pitch √2/3 with species Compton scaling.",
        "Sampled universal centerline at the proton’s arc length and tube radius. "
        "An isolated reference element for comparing filament shapes.",
        "Circular sweep only; no embedding in a particular nucleus.", Z=1, N=0,
    )
    for key, raw in static["cards"].items():
        cards[key] = static_card(key, raw, "02")
    for key, raw in sorted(old["cards"].items(), key=lambda item: item[1]["metrics"]["V_inter_MeV"]):
        cards[key] = static_card(key, raw, "01")

    path = static["scission"]
    cards["8Be-scission"] = card(
        "⁸Be · Two-alpha scission scan", "M02 §13 Path 3, L808–854",
        "Two α blocks separate along their shared axis after removal of the bridge neutron. "
        "This panel starts with the two α blocks already separated from the neutron.",
        f"Module 02 varies Rₐₐ with two fixed α poses, finding a static energy zero at "
        f"{path['turnover_fm']:.4f} fm. Playback scans separation, not physical time.",
        STATIC_GUESS + " Displayed scan starts at rₑ and ends at the root bracket’s 4.8 fm upper bound.",
        Z=4, N=4, poses=[dict(pose, shape=pose["kind"] + "02") for pose in path["poses"]],
        scan={**{k: path[k] for k in ("rays", "horizon_fm", "turnover_fm")}, "end_fm": 4.8},
    )
    stages = []
    for separation in (2.45, 3.85, 5.40):
        for jacobi in (3.40, 5.10):
            stages.append(dict(
                label=f"d(α, α) = {separation:.2f} fm · R(Jacobi) = {jacobi:.2f} fm",
                centers=[[-separation / 2, -jacobi / 3, 0],
                         [separation / 2, -jacobi / 3, 0], [0, 2 * jacobi / 3, 0]],
            ))
    cards["hoyle-basis"] = card(
        "¹²C · Hoyle generator coordinates", "M04 L1270–1290, L3144–3204; NG L1160, L1227",
        "V3.4 describes a dilute three-α resonance; the coupled-K Jacobi solution is not a rigid three-α object.",
        "All six input (α–α distance, Jacobi displacement) stages from the earlier GCM basis. "
        "The three points per stage are packet centers; no probability weights are shown.",
        "Marker size is for legibility only. These are unweighted basis inputs, not snapshots of the state.",
        Z=6, N=6, stages=stages,
    )
    cards["pion"] = single(
        "Pion · Figure-eight filament", "pion", "pion",
        "NG §3, eq. two_lobe_meson (L382–391); M01 L370–378",
        "One filament with two oppositely circulating lobes. It looks like a figure-eight from "
        "above and is topologically an unknot (0₁).",
        f"Exact harmonics rescaled by arc length to ⅔ Lₙ = {2 * L_N / 3:.4f} fm.",
        "Stroke/tube radius 0.025 fm for visibility; the cited equation fixes only the centerline.",
    )
    cards["electron"] = single(
        "Electron · Single-lobe vortex ring", "electron", "electron",
        "CS The Unified Topological Engine (L2894–2905), L1828, L4403",
        "V3.4 describes an unknotted single-lobe lepton torus and an electron Compton scale.",
        f"The sketch uses ℏc/Mₑ = {HBAR_C / M_E:.2f} fm for the ring centerline radius.",
        "Circular centerline with the Compton scale assigned to its major radius; circular "
        "minor radius set to 15% of that value for visibility. No derived torus cross section.",
    )

    for key, z, n, title, source, composition in [
        ("5He", 2, 3, "⁵He", "NG Table unified_a2_a5_ledger (L870–899); M03 L1079–1243", "1 α + n; unbound"),
        ("6He", 2, 4, "⁶He", "NG Table master_supernucleon_basis (L1404); L1203", "1 α + 1 dineutron"),
        ("13C", 6, 7, "¹³C", "NG L1228", "3 α + n; polar, bevel and waist basis sites"),
        ("28Si", 14, 14, "²⁸Si", "NG L1351", "Sealed 0⁺ anchor"),
        ("40Ca", 20, 20, "⁴⁰Ca", "NG L1351", "10 α"),
        ("48Ca", 20, 28, "⁴⁸Ca", "NG L1351", "10 α + 4 dineutrons"),
        ("56Ni", 28, 28, "⁵⁶Ni", "NG L1351", "14 α"),
        ("56Fe", 26, 30, "⁵⁶Fe", "NG L1382–1388, eq. iron56_two_body_path", "13 α + 2 dineutrons"),
        ("208Pb", 82, 126, "²⁰⁸Pb", "NG L1351", "41 α + 22 dineutrons"),
    ]:
        cards[key] = card(
            f"{title} · Block inventory", source, composition,
            "This entry has no unique rigid 3D configuration in this export.",
            "None. A block inventory does not set a spatial arrangement.", Z=z, N=n, inventory=composition,
        )
    shell = [[x / np.sqrt(2), y / np.sqrt(2), z / np.sqrt(2)]
             for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if x*x + y*y + z*z == 2]
    cards["52Fe"] = card(
        "⁵²Fe · Kissing-shell schematic", "NG §15, L1382–1385",
        "One central α and twelve equal-sized neighbors kissing the central sphere.",
        "A cuboctahedral example of the stated kissing arrangement, at unit center-to-shell distance.",
        "Cuboctahedral shell chosen for illustration; the source does not pick a unique shell "
        "or specify its physical scale. Spheres indicate α blocks, not tube walls.",
        Z=26, N=26, centers=[[0, 0, 0], *shell], sphere_radius=0.5, units="normalized",
    )
    for key, value in cards.items():
        value["id"] = key
        value.setdefault("units", None if "inventory" in value else "fm")
    order = lambda c: (c.get("Z", 999) + c.get("N", 999), c.get("Z", 999))
    return {"schema": 1, "curves": curves, "cards": sorted(cards.values(), key=order)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    pick = parser.add_mutually_exclusive_group(required=True)
    pick.add_argument("--nuclide", nargs=2, type=int, metavar=("Z", "N"))
    pick.add_argument("--id", help="variant ID; see --list")
    pick.add_argument("--list", action="store_true", help="list IDs and nuclides")
    pick.add_argument("--catalog", action="store_true", help="rewrite catalog.js for the offline viewer")
    args = parser.parse_args()
    data = cards_and_curves()
    if args.catalog:
        (HERE / "catalog.js").write_text("window.NUCLEAR_CATALOG = " + compact_json(data) + ";\n")
        return
    cards = data["cards"]
    if args.list:
        for entry in cards:
            print(f"{entry['id']:20} {entry.get('Z', '-'):>3} {entry.get('N', '-'):>3}  {entry['title']}")
        return
    if args.id:
        cards = [entry for entry in cards if entry["id"] == args.id]
    else:
        cards = [entry for entry in cards if (entry.get("Z"), entry.get("N")) == tuple(args.nuclide)]
    if not cards:
        parser.error("no sourced entry matches; use --list")
    # Include every matching variant; they are not interchangeable geometries.
    used = {pose["shape"] for entry in cards for pose in entry.get("poses", [])}
    curves = {shape: curve for shape, curve in data["curves"].items() if shape in used}
    print(compact_json({"schema": 1, "curves": curves, "cards": cards}))


def compact_json(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


if __name__ == "__main__":
    main()
