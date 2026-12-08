---
id: task-nuclear-calc-he4-ff
level: low
status: done
blocked_by: []
---

# Transfer the frozen form-factor operator to ⁴He (earned by the LOCV A=3 pass)

The [LOCV A=3 retest](../nuclear/theory/results/trinucleon-ff-locv.md) passed its preregistered
screen (`eb016f5`). That earns an unchanged-operator transfer to ⁴He. The caveat: it beat a
same-slope Gaussian by only 0.07 and 0.19 percentage points, so the A=3 gain is mostly the
radius. ⁴He's elastic charge form factor has a **diffraction minimum** (near q² ≈ 10 fm⁻²) and a
second maximum, which tests shape in a way a radius alone cannot.

1. **Data before model.** Choose and transcribe measured |F_ch(q)| for ⁴He from published
   electron scattering, e.g. Frosch et al., Phys. Rev. 160, 874 (1967), and McCarthy, Sick &
   Whitney, Phys. Rev. C 15, 1396 (1977). Check against the scans, with sources, uncertainty and
   row list, and with no model value computed yet.
2. **State source.** The theory's ⁴He (−28.243249 MeV, Part III LOCV block) from M04 or M05 at
   `03af72a`. Use the same intrinsic CM-subtracted operator, M01 Sachs factors and
   `trinucleon_ff.py` operator code, imported unchanged.
3. **Prereg** (committed before computing): rows, the frozen A=3 criteria (C1–C3) adapted
   unchanged in spirit, plus an explicit minimum-position test (predicted q² of the first zero
   within a tolerance fixed now) and the second-maximum height. Comparators: same-slope Gaussian
   and dipole (which have no zero, so they automatically fail the minimum test; say so), and a
   published ab initio or Argonne ⁴He density if available.
4. Export, then score, in separate commits.

Done when data, prereg, export and score are committed in that order, with a verdict.

## Evidence

- `bb8b82e` — [Frosch rows](../nuclear/cards/data/reference/he4-ff-frosch1967.csv) and
  [transcription audit](../nuclear/theory/results/he4-ff-data.md). 21 rows extracted from
  Camsonne's vector replots and checked against Arnold's independent scan; 20 were scored.
- `e32c12e` — [preregistration](../nuclear/theory/results/he4-ff-prereg.md), fixed code and
  Argonne AV18+UX control, before any ⁴He prediction. Both original A = 3 modules were
  imported unchanged.
- `e64f48a` — [model export](../nuclear/theory/results/he4-ff-model.json). M04 `03af72a`
  gives −28.243249470 MeV and an intrinsic charge slope radius of 1.690010 fm. Norm,
  overlap, translation and slope checks pass.
- `124a8a7` — [results](../nuclear/theory/results/he4-ff.md) and
  [score](../nuclear/theory/results/he4-ff-score.json). **STOP**: C1/C2 pass, C3/C4/C5 fail.
  Resolved median error 50.14%, first zero 22.65 fm⁻² (required 9.5–11.0), and
  \(\lvert F\rvert=0.000282\) at 16 fm⁻² vs 0.009810 observed.
- Ran the [frozen export and score commands](../nuclear/theory/results/he4-ff-prereg.md#frozen-artifacts-and-run-order)
  on cake with `tools/ilk-remote --lane he4-ff`: 0.738 s wall / 203.9 MiB peak RSS for export
  and 0.040 s / 26.8 MiB for score. Verified input and output hashes, all 120 pulls, and
  Git commit order. `tools/ilk-remote clean cake he4-ff` removed the lane.
