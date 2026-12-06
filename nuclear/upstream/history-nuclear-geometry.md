# Nuclear Geometry: scripts before the manuscript

Upstream `lilalittle/asymmetric-tensor`, main through `d2bda8d`. Static source inspection, not a physics receipt. This index covers all main-branch commits touching the folder; the interpretation below is selective, not a verification of every change. Commit links can be opened as `https://github.com/lilalittle/asymmetric-tensor/commit/<hash>`.

**Carbon-12 shows why revision matters.** The November 25 upload (`dfe98e5`, TeX line 1394) already lists −92.34 MeV. The December 3 text lists −89.28 MeV and reports a 12.76 MeV Hoyle excitation as a miss. Module 04 later acquired separately callable covariant calculation suites. At `d2ef460`, lines 31–36 describe the changed treatment of inertia and give −92.310 MeV and 3406.8 keV for the ground state and first 2⁺ excitation respectively. Lines 3586–3591 call those suites **after** the older `main()`. Saying that running the script only produces the older tables is therefore incorrect. Agreement did not simply improve monotonically across manuscript editions, and these are different calculations.

**Results ahead of TeX.** In `cb149d3:Nuclear Geometry/temp.py:17–27`, the author reports −92.288 MeV for the carbon ground state, 7.466 MeV for the Hoyle excitation with coupled K = 0,2,4,6 components, and 716.7 keV for the boron-10 excitation with full K mixing. The same results appear in the later V3.4 text. Lines 1805–1907, 1909–2087 and 2089–2139 contain the first three calculation stages; the pasted log at 2477–2486 reports them complete at cumulative 49.8, 722.1 and 1636.1 seconds. These are **stage markers, not numerical stdout**. The final summary (including the calculated Hoyle energy at line 2386) prints only after stage 4. The pasted run stopped before that summary on undefined `sp7_b`; the file defines two distinct spin arrays, `sp7_bz` and `sp7_bx` (2289). We do not silently select one. A later independent replay should identify the exact file bytes run, especially if its trailing log was removed.

See [snapshot inventory](inventory-cb149d3.md) and [revision comparison](changes-cb149d3-to-d2bda8d.md) for the reported light-nucleus values and their fitted inputs. Open: per-commit numerical replay. A stage or commit count is not a count of solved observables.

## Revision index

Generated with `git rev-list --reverse d2bda8d -- "Nuclear Geometry/"` and `git diff-tree --root --no-commit-id --numstat -r COMMIT -- "Nuclear Geometry/"`. Times are author timestamps with offsets.

| Commit | Date | Files changed (lines) |
|---|---|---|
| `4d271ff` | 2026-11-25T12:41:34+02:00 | `1` (+1/−0) |
| `c1fe7a8` | 2026-11-25T12:42:17+02:00 | `trefoil_01_part1_hadron_and_static_suite.py` (+2386/−0) |
| `424de96` | 2026-11-25T12:42:47+02:00 | `trefoil_02_static_cuts_and_scission_paths.py` (+880/−0) |
| `dfe98e5` | 2026-11-25T12:44:13+02:00 | `Nuclear Geometry.tex` (+1436/−0) |
| `a78aaa2` | 2026-11-25T18:38:23+02:00 | `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` (+1200/−0) |
| `a0435b5` | 2026-11-29T13:48:41+02:00 | `trefoil_01_part1_hadron_and_static_suite.py` (+188/−1) |
| `4a083e6` | 2026-11-29T13:58:12+02:00 | `trefoil_01_part1_hadron_and_static_suite.py` (+1/−1) |
| `55ca010` | 2026-11-29T14:35:31+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+1183/−0) |
| `e5336b6` | 2026-11-29T20:19:40+02:00 | `trefoil_01_part1_hadron_and_static_suite.py` (+145/−51) |
| `059cd45` | 2026-11-29T20:31:48+02:00 | `trefoil_01_part1_hadron_and_static_suite.py` (+1/−1) |
| `3390956` | 2026-11-29T20:48:19+02:00 | `1` (+0/−1) |
| `8d5973f` | 2026-11-29T20:48:55+02:00 | `trefoil_00_build_step12_bank.py` (+567/−0) |
| `b2544fe` | 2026-11-29T21:27:54+02:00 | `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` (+248/−204) |
| `65b25ea` | 2026-11-29T21:29:13+02:00 | `trefoil_01_part1_hadron_and_static_suite.py` (+1/−1) |
| `e59e992` | 2026-11-29T21:31:35+02:00 | `trefoil_00_build_step12_bank.py` (+2/−2) |
| `e79b976` | 2026-11-29T21:55:24+02:00 | `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` (+81/−35) |
| `2b1052f` | 2026-11-29T21:56:01+02:00 | `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` (+14/−15) |
| `c6bc74a` | 2026-11-29T21:58:49+02:00 | `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` (+40/−41) |
| `29a5f72` | 2026-11-29T21:59:06+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+41/−50) |
| `0c1e656` | 2026-11-29T22:15:06+02:00 | `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` (+27/−6) |
| `a49861b` | 2026-11-29T22:19:43+02:00 | `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` (+69/−93) |
| `14f8708` | 2026-11-29T22:20:05+02:00 | `trefoil_00_build_step12_bank.py` (+4/−0) |
| `df36967` | 2026-11-29T22:30:03+02:00 | `trefoil_01_part1_hadron_and_static_suite.py` (+13/−0) |
| `6ddc7ce` | 2026-11-29T23:47:40+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+167/−88) |
| `2464dc0` | 2026-11-29T23:57:55+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+3/−3) |
| `045b70d` | 2026-11-30T00:43:37+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+64/−29) |
| `aa7fc76` | 2026-11-30T12:00:37+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+44/−24) |
| `d10ca9b` | 2026-11-30T12:07:56+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+10/−15) |
| `1d81f8b` | 2026-11-30T12:42:09+02:00 | `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` (+63/−44) |
| `0693733` | 2026-11-30T13:07:56+02:00 | `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` (+95/−111) |
| `1c311d9` | 2026-11-30T14:20:58+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+55/−61) |
| `1a1cf39` | 2026-11-30T19:52:32+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+431/−334) |
| `5f86c95` | 2026-11-30T20:33:19+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+1/−3) |
| `664af35` | 2026-12-01T00:15:27+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+277/−0) |
| `f745e3a` | 2026-12-01T00:42:46+02:00 | `trefoil_00_build_step12_bank.py` (+2/−1) |
| `acd144e` | 2026-12-01T00:43:50+02:00 | `trefoil_01_part1_hadron_and_static_suite.py` (+11/−13) |
| `62423fd` | 2026-12-01T00:44:12+02:00 | `trefoil_02_static_cuts_and_scission_paths.py` (+17/−15) |
| `5424aab` | 2026-12-02T00:04:35+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+33/−23) |
| `b56e9b5` | 2026-12-02T07:53:35+02:00 | `temp.py` (+1808/−0) |
| `b1d60e9` | 2026-12-02T19:19:35+02:00 | `temp.py` (+181/−235) |
| `2763833` | 2026-12-03T07:31:43+02:00 | `temp.py` (+445/−2) |
| `8b6983b` | 2026-12-03T11:30:55+02:00 | `Nuclear Geometry.tex` (+466/−217) |
| `3edc7c3` | 2026-12-03T16:29:26+02:00 | `temp.py` (+1027/−4) |
| `0cc4aa7` | 2026-12-04T01:49:00+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+845/−50) |
| `d2ef460` | 2026-12-06T06:58:57+02:00 | `trefoil_04_part2_quantum_gcm_z3_to_z7.py` (+1162/−45) |
| `cb149d3` | 2026-12-06T20:32:50+02:00 | `temp.py` (+1364/−2091) |
| `d2bda8d` | 2026-12-06T22:05:50+02:00 | `Nuclear Geometry.tex` (+802/−941) |
