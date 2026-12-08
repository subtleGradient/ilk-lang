#!/usr/bin/env python3
"""Capture numeric poses from the pinned upstream static suites (NumPy + SciPy)."""

import argparse
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / "repos/asymmetric-tensor/Nuclear Geometry"


def load(prefix):
    path, = SOURCE.glob(f"trefoil_{prefix}_*.py")
    spec = importlib.util.spec_from_file_location("upstream_" + prefix, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def pack(module, specs, centers, grouped):
    poses = []
    for spec, center in zip(specs, centers, strict=True):
        if grouped:
            name, proton, group, _, _, reference, axis, phase = spec
        else:
            name, proton, _, reference, axis, phase = spec
            group = "seed"
        poses.append({
            "name": name,
            "kind": "p" if proton else "n",
            "group": group,
            "center": np.asarray(center).tolist(),
            "rotation": module.frame_from_z_and_ref(axis, reference, phase).tolist(),
        })
    return poses


def record(title, source, poses, **metrics):
    return {
        "title": title, "source": source,
        "Z": sum(p["kind"] == "p" for p in poses),
        "N": sum(p["kind"] == "n" for p in poses),
        "poses": poses, "metrics": metrics,
    }


def suite02(module):
    proton, tp = module.build_arclength_tube(module.B_U_P, module.L_P)
    neutron, tn = module.build_arclength_tube(module.B_U_N, module.L_N)
    seeds, seed_metrics = module.build_seed_blocks(proton, tp, neutron, tn)
    print(f"2H seed metadata: d_deut_fm = {seed_metrics['d_deut_fm']:.12f}", flush=True)
    cards = {}
    for key, label, lines in [
        ("d", "²H · Coaxial deuteron", "184–200"),
        ("3H", "³H · Polar–equatorial trimer", "204–219"),
        ("3He", "³He · Polar–equatorial trimer", "204–219"),
        ("4He", "⁴He · Orthogonal disphenoid", "221–238"),
    ]:
        poses = pack(module, seeds[key], [node[2] for node in seeds[key]], False)
        metrics = {"d_deut_fm": seed_metrics["d_deut_fm"]} if key == "d" else {}
        cards[key] = record(label, f"M02 L142–182, L{lines}", poses, **metrics)

    original_run_opt = module.run_opt
    archive = {"tournaments": {}}

    def capture(fn, *args, **kwargs):
        result, x = original_run_opt(fn, *args, **kwargs)
        specs, _ = fn(x)
        row = sys._getframe(1).f_locals
        isotope = row["key_iso"]
        index = len(archive["tournaments"].get(isotope, []))
        poses = pack(module, specs, result[9], True)
        line = fn.__code__.co_firstlineno
        cards[f"{isotope}-{index}"] = record(
            row["title"].strip(), f"M02 L{line}; L255–351", poses, R_cm_fm=result[6],
        )
        return result, x

    module.run_opt = capture
    module.run_sec11_lithium_rings_and_12c(seeds, proton, tp, neutron, tn, archive)
    module.run_sec12_be9_b10_c14_tournaments(seeds, proton, tp, neutron, tn, archive)

    # The tracer keeps both alpha poses fixed while moving their centers
    # along opposite rays. Tap the completed calculation for its root.
    path = module.run_sec13_rearrangement_tracers
    scission = {}

    def capture_path(frame, event, result):
        if event == "return" and frame.f_code is path.__code__:
            local = frame.f_locals
            specs = local["nucs8"]
            if "r_turn_8be" in local:
                scission.update(
                    poses=pack(module, specs, local["dr8"], True),
                    rays=local["ur8"].tolist(),
                    horizon_fm=module.R_E,
                    turnover_fm=local["r_turn_8be"],
                )

    sys.setprofile(capture_path)
    try:
        path(seeds, seed_metrics, proton, tp, neutron, tn, archive)
    finally:
        sys.setprofile(None)
    return {"cards": cards, "scission": scission}


def suite01(module):
    p = module.build_unit_radius_state(module.B_U_P)
    n = module.build_unit_radius_state(module.B_U_N)
    jp, _ = module.gonzalez_maddocks_exact_thickness(p)
    jn, focal = module.gonzalez_maddocks_exact_thickness(n)
    scales = module.compute_v32_relaxed_scales(p, n, jp, jn)

    def writhe(state):
        return module.gauss_writhe_curve(state["r"][::2], state["r1"][::2] * 2 * state["dphi"])

    module.run_sec1_geometry_and_meson(p, n, scales, focal, writhe(p), writhe(n))
    mup, mun, rep, re2n, _ = module.run_sec3_single_nucleon_ledger(p, n, scales)
    couplings = (*module.calibrate_a2_and_run_quantum_cg(scales, mup, mun, rep**2, re2n), rep**2)
    distances, phases = module.run_sec6_contact_spectrum(scales, couplings)
    blocks = module.run_sec8_a3_a4_decompositions(scales, couplings, phases)
    cards = {}

    def capture(frame, event, result):
        if event != "return" or result is None or frame.f_code.co_name != "eval_exact_contact_assembly":
            return
        caller = frame.f_back
        if caller.f_code.co_name == "solve_16o_v4_orbit":
            builder = caller.f_locals["r0_fn"].__name__
            label = {"rot_z": "axis-parallel", "r0_protons_in": "protons-inward",
                     "r0_neutrons_in": "neutrons-inward"}[builder]
            key, source = f"16O-{label}", "M01 L1674–1747, L1784–1877, L1916–1958"
            title = f"¹⁶O · V₄ tetrahedron, {label}"
        elif caller.f_code is module.run_sec9_macroblocks_and_11li.__code__:
            n = len(frame.f_locals["blk_nucs"])
            if n == 8:
                key, source = "8Be", "M01 L1784–1896"
                title = "⁸Be · SO(3)-relaxed alpha pair"
            elif n == 9:
                key, source = "9Be-M01", "M01 L1784–1877, L1898–1914"
                title = "⁹Be · Two alphas plus free mediator (M01)"
            elif n == 12:
                key, source = "12C-M01", "M01 L1784–1877, L1916–1923"
                title = "¹²C · Euler-relaxed three-alpha ring (M01)"
            else:
                return
        else:
            return
        energy, separation, clearance, _, centers, _ = result
        poses = pack(module, frame.f_locals["blk_nucs"], centers, True)
        cards[key] = record(title, source, poses, R_aa_fm=separation, sampled_clearance_fm=clearance,
                            V_inter_MeV=energy)

    sys.setprofile(capture)
    try:
        module.run_sec9_macroblocks_and_11li(scales, couplings, distances, phases, blocks)
    finally:
        sys.setprofile(None)
    return {"cards": cards, "scales": scales}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("module", choices=("01", "02"))
    args = parser.parse_args()
    sys.dont_write_bytecode = True
    library = load(args.module)
    data = suite01(library) if args.module == "01" else suite02(library)
    path = HERE / f"static_{args.module}.json"
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
