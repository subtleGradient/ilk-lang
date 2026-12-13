# Independent audit of spacelike arrival contacts

## Freeze · AT265

Audit the [AT265 draft](AMT-CONE-ARRIVAL.md) through its two numbered
estimates. Reconstruct the tilted maximum and launch test from the weak
current, check which velocity and measure the normal controls, and test
the exceptional-set argument against multiple contacts and graph edges.
Derive both layer inclusions and the small-mass exponent independently.
Distinguish thickness from mere support. Analytic only.

## Verdict

Pass for the draft (blob `3a934727`), reading “patch” as a graph over
an **open spatial neighborhood** of the covered point in the forward
slab. Read the final velocity statement as a `μ=ρ+p` weighted mean,
as specified in §1. Neither a one-sided spatial edge nor a `ρ`-only
velocity estimate at zero slope follows from this proof.

### Contact and weak test

Start with the [strict cap](AMT-CONE-CURVATURE.md#2-construct-the-graph-for-a-specified-strict-event)
before any curvature correction. Compactness gives an open ball of
tilts preserving positivity at the witness, negativity on the sides
and top, and a strict gradient margin. For any maximizing contact
`(a_*,y)` set `L=F+l·x−H`, `r=|x−y|`, `d=t−L+δr²`. On support
`t≥L`, so `d=0` forces `x=y,t=a_*`, even in a tie. Choose δ positive
with `2δ diam(Ω)` below the gradient margin. Every layer `d<s` has
positive μ mass by relative support, including at time zero.

Test the [launch identity](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate)
with the gradient of `Φ=(s−d)₊²/2`, `0<s<H`, smoothing the scalar
positive-part square first. The traces pair with zero initial energy
and zero initial momentum divergence. The Hessians are uniformly
bounded and converge off a null graph (`∂t d=1`); skew cancels. Thus

    ∫_{d<s} S(dd,dd) = ∫_{d<s} (s−d) S:∂²d ≤ C s M,
    M = ∫_{d<s} μ,     C = 3 sup ‖∂²d‖.

Here `dd` denotes the differential of d; the upper bound uses positive
semidefiniteness, the trace bound and `d≥0` on load. No surface trace
of the current at contact is needed.

Put `z=∇L−2δ(x−y)`, `D=1−|z|²≥D₀>0`. The
[exact square](AMT-CONE-CONCENTRATION.md#1-a-timelike-cap-measures-velocity-mismatch-as-well-as-rest-energy)
gives `N≥D₀(e+μ|w−z|²)`. Near `w=z` the boost is bounded uniformly
and `e/μ=q(1−|w|²)/(1+q)`; away from z the mismatch suffices.
Thus a local pressure bound forces `N≥cμ`, impossible since the
loaded layer shrinks to contact and `M>0`. Also `r²<s/δ` gives
`|z−∇L(y)|²=O(s)`, proving the stated μ mean-square rate.
For nonzero limiting slope, `ρ≥μ|w|²` then gives `∫ρ≳M` on the
layer. At zero slope this comparison can degenerate (`w=0,q→0`).

### Which points and which volumes?

The entire graph in support gives `a−L≥0` locally with equality
at y, even at launch. Hence `l=∇a−∇F` there and
`0≤a−L≤K r²`. A spatial boundary minimum would give only an
inequality on directional derivatives; a truncated graph crossing
launch cannot be used there without another covering patch. A full
nonnegative patch touching launch has `∇a=0`.

On each chart extend μ by zero outside the compact cylinder. For
almost every y, all `m_j(x)=∫_{|t−a(x)|<1/j} μ dt` differentiate
in spatial balls at y and `m_j(y)↓0` by Fubini and absolute continuity.
Discard these exceptions and the thickness failures for rational b.
The tilt map is Lipschitz on each closed ball compactly inside the
chart. A countable such cover over all charts sends the discarded
sets to a null union. One remaining tilt works for **all** its
contacts; there is no measurable choice of maximizer to justify.

For a selected contact, on loaded `d<s` one has

    r²<s/δ,      −Ks/δ ≤ t−a(x) < s.

For each fixed j and sufficiently small s, `M/s^(3/2)` is therefore
bounded by the spatial average of `m_j` on that ball times
`4π/(3δ^(3/2))`. Take limsup first and then send j to infinity.
The weak test now gives `∫_{d<s} e=o(s^(5/2))`.

Conversely, throughout `r<b√s`, `0≤t−a(x)<s/2`,
`d≤s/2+(K+δ)b²s<s` for small enough fixed rational b.
This region stays inside the cylinder since contact avoids the sides
and top. Its volume is `2π b³ s^(5/2)/3`, so its mean rest energy
tends to zero, contradicting (1). The upper inclusion also works
backwards at interior times since negative d carries no load.
Support alone supplies positive mass in neighborhoods, with no
positive lower bound on this normalized limsup. The audit therefore
does not exclude sparse spikes or establish a continuation law.
