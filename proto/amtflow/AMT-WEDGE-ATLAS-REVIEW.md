# Independent review of AT115: one chart at onset

## Analytic freeze

Audit the [AT115 draft](AMT-WEDGE-ATLAS.md) against the
[area](AMT-WEDGE-BIRTH.md) and [massive](AMT-WEDGE-FAST.md)
tests. Try to lose an extremum through the cap boundary or a
critical fibre. Recompute the jet, boosted Hessian restriction
and compatible principal determinant, including degenerate
directions. Check whether the conclusion needs lab hyperbolicity,
causality, or chart extension. Analytic only; no run.

## Verdict · passes for the stated local chart and direct action

Reviewed draft `38540317fb01` after freeze `2477999`. The cap
forces an electric invariant in the area test. In the massive test
it defeats **joint** regularity, hyperbolicity and light-cone
causality. A tilted complex frequency by itself does not establish
a complex lab frequency at real lab wavevector.

### Boundary and Sard checks

Uniform spatial boundedness gives a convergent subsequence of
nonzero events as their times decrease to the infimum. Continuity
and the cold data give zero on that entire slice, even when it is
the initial slice. For each fixed positive δ the subsequence
eventually satisfies both strict cap inequalities. The cap is
compact inside the chart; its rim belongs to both faces. Fixed r
forces times, not necessarily positions, to converge to onset.
If spatial convergence is wanted, take r decreasing to zero with
`δ/r → 0`, choosing a fresh event and value for each cap.

Apply Sard on the open cap interior and on an open spatial
neighbourhood of the closed bottom disk within the cold slice.
This avoids any convention about critical points at corners.

* Nonzero F gives an open set of pair values by submersion.
  Bottom rank at most one makes its entire image null. Remove
  that and the interior critical values. The compact fibre has
  minimum τ strictly below δ and off the bottom. Its tangent
  annihilator is the pair span, so `F=dτ∧q` with q independent
  of dτ. Writing `s=∇ₓτ`, one gets `B=s×E` in the lab. Thus
  `|B|≤(2δ/r)|E|` with E nonzero, stronger than a sign check
  but short of exact lab B zero.
* Nonzero R gives an open interval of β values. Remove only
  **critical values** of both β maps: the bottom image need
  not be null. At bottom preimages `dₓβ≠0` forces λ zero.
  The roof weight vanishes even at critical roof points because
  λ itself extends smoothly. Thus the positive maximum lies on
  a regular interior level. Differentiating its log there gives
  `dλ−λ dτ/(δ−τ)=c dβ`. No regular roof value is needed, in
  contrast to the weaker potential assumptions in [AT113](AMT-WEDGE-MASS-BIRTH.md).

### Tilt and principal roots

Use the pure boost with `e⁰=dτ/√(1−|s|²)` frozen at the maximum.
Then `dλ=c dβ+Lλ e⁰`, with `L=√(1−|s|²)/(δ−τ) → ∞`.
For the temporal inclusion J in launch components, the boosted
inclusion is `J+D`, `‖D‖=O(δ/r)` by the tensor transformation
of the independent arguments. The restriction changes in norm
by at most `‖H‖(2‖J‖+‖D‖)‖D‖` for full Hessian H. This tends
to zero **before** substitution of the scalar jets. Small tilt
does not justify neglecting `L s` in those jets.

Write `dβ=(p₀,P)` in this tetrad. At P zero a pure λ rate
changes neither principal argument, so the full time matrix
has a kernel. Otherwise take `p=P/|P|`, unit `n⊥p`,
`ρ=p₀/|P|`, `S²=L²+ρ²`, `(l,h)=(L,ρ)/S`. For amplitudes x,y
and `k=(−Sν,n)` the principal changes are
`k∧[(x−cy)dβ−Lλ y e⁰]` and `λ y k`. Set `a=S|P|(x−cy)`,
`b=Sλ y`, and scale label amplitudes by `1/S`. The temporal
columns are

    −ν p−h n,   −ν W+l n,   −ν e_j

with W the R time axis and e_j the label rates. Spatial columns
are O(1/S). The wedge correction vanishes by `k∧k=0`.
Along a converging subsequence the temporal metric stays positive.
For real ν nonzero the columns are independent. More precisely,
their exterior product factors as a power `ν^(1+#labels)` times
a linear bivector wedged with the label volume, up to sign:

    ν p∧W + h n∧W − l p∧n.

The two coefficients remain independent even at either limiting
rate endpoint. Their bilinear Gram norm squared therefore has
strictly negative discriminant. This retains all material mixing.
Coefficient convergence preserves a simple upper-half-plane root
on a small disk away from zero. There the label block is invertible
and timelike transport cannot resonate. A finite-event mode changes
F: either `a n×p/S≠0` or `a=0` and `l b n≠0`.

### Admission boundary

At each event use the real homogeneous compatible action determinant,
before any rational elimination. If hyperbolic at dt and nonzero on
future timelike covectors, its hyperbolicity cone contains the whole
connected future timelike cone by Gårding's theorem. Either tilted
outcome contradicts that conjunction. Rank loss alone is not a
complex root. Boosting a complex frequency back generally makes
the spatial covector complex too.

The cap needs one smooth pair through a cold point of accumulation,
not a global continuation. A chart only on the active set, a new
constraint changing the compatible symbol, or physical-field
evolution needs its own test. This deduction provides neither a
continuation law nor [physical admission](RELATIVITY.md).
