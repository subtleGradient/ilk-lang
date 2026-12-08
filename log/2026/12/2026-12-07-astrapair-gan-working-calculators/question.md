# Which calculators from Binyamin's theory can actually work, and in what order?

## Decision needed

A ranked build plan of 3–5 property calculators derived from Binyamin's
asymmetric-metric-tensor / continuum-mechanics theory (pinned upstream
`d2bda8d`) that have a real chance of matching measurements on data they were
not tuned on, and ideally doing it more cheaply than conventional methods. For
each: the exact physics route (equations, file and line), what we must add
ourselves, the first falsifying test, and the stop rule.

## What has been tried (all preregistered, results in `nuclear/theory/results/`)

| Calculator | Result |
|---|---|
| hydrogenic-1s (Dirac formula with reduced mass) | matches; drift grows with Z (no QED, finite size) |
| alpha-bond (α blocks + 4-point α–α potential, N=Z) | B/A within 2.3% for 12C–60Zn unfitted; overbinds past 56Ni; radii 15–21% large |
| alpha-gas (hyperspherical nα on recomputed V_BO) | Hoyle +0.372 vs +0.379 MeV (calibration); n≥4 mostly misses; pairwise-only overbinds n≥5 |
| cluster-rotor (rigid α rotor) | works for 8Be, 12C, 20Ne/24Mg B(E2); E(2+) 3–12× too low beyond |
| odd-block-moment (block moment + g_l = Z/A) | loses to Schmidt; wrong sign for every j = l−½ |
| block-bond v1 (block sums + constant contacts, lattice) | rms 44.8 MeV vs liquid drop 14.6 |
| block-bond v2 (full V_BO, immersion contacts, annealed) | rms 288 MeV; contact term grows unbounded, α pairs collapse |
| running now | alpha-gas-3b (three-α force fixed on 12C g.s.); ILK port of the working four |

Pattern: the geometry works for few-α clusters and light nuclei; every
attempt to scale up (heavier nuclei, odd nucleons, many-body) fails. Missing
pieces the upstream text names but does not quantify: saturating many-body /
dressing terms, a hard α–α exclusion, Module 05 core ladder, χ₁/χ₂ response,
level ordering for odd-A spins. Questions to Binyamin are open (issues
#103–#109 on lilalittle/asymmetric-tensor).

## Prior

The highest-yield calculators are ones where the theory's structure is
complete enough to compute without per-nucleus invention, the target data are
plentiful and not used in its inputs, and conventional methods are expensive.
Candidates I expect to be strong: light-nucleus (A≤16) spectra and transitions
from the few-α / block geometry, where NCSM/GFMC are expensive; mirror-nucleus
energy differences and isospin-breaking (Coulomb between blocks is simple
geometry); and the atomic sector, where the theory claims Bohr/Dirac
reproduction (helium closed form) — but known physics rewritten is not a win.
Chart-wide masses look premature until a saturating term exists. I may be
wrong about all of this; argue against it.

## Constraints

- Derive from the theory; label every gap-fill as ours. No tuning to held-out
  targets. One calibration observable per new parameter, declared up front.
- Measurements and comparators already in repo: AME2020/NUBASE2020, ENSDF
  levels/gammas/moments, charge radii, post-2020 blind set (353 masses, 142
  discoveries), 23 published models, NIST ASD atomic data.
- Hardware: cake (M4), tosh (i7 + GTX 1080), gold; hours not weeks per run.
- Do not propose what was already tried unless you name the specific change
  that addresses its recorded failure.

## The answer must contain

1. Ranked list of 3–5 calculators with: property and card roster; theory route
   with citations to the upstream files; required gap-fills and how each is
   fixed (calibration observable or derivation); conventional comparator and
   its cost; first falsifying test and numeric stop rule; expected effort.
2. For each failed calculator above: abandon, or the one change that could fix
   it and what would show it worked.
3. What would most change the plan if Binyamin answered one question.
4. The strongest argument that the theory cannot produce a working
   chart-wide calculator at all, and what evidence would refute it.

