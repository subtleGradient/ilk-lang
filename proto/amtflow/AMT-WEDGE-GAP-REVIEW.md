# Independent audit of the wedge gap (AT121)

## Freeze

Target: [AT121](AMT-WEDGE-GAP.md), working blob `8e13d1df20f1c05b1bbcb4634a1ae5c6d83944ad`.
Before calculation, require:

1. Reconstruct the finite-flow determinant independently. Check its
   nonvanishing witness, parameter domain and degenerate cases.
2. Trace every weak derivative, pullback, product and limiting step at
   `W^{1,1}` regularity. Distinguish pointwise, almost-everywhere and
   integrated statements, including exceptional sets along trajectories.
3. Check the zero-set argument and chart coverage without dividing at a
   zero or assuming a global chart from local data.
4. Recompute normalization and test whether scaling or a boundary case
   escapes the claimed conclusion.

Pass each implication only on exact justification; reject on counterexample,
mark missing steps unresolved. Mathematical audit only, no physical admission.

## Verdict · pass for smooth competitors with compatible charts

### Finite determinant

Write `A=∇B` along the target path, `S=A+Aᵀ`, `R=(DΦ)⁻¹`.
Then `R′=−RA` and `(RRᵀ)′=−RSRᵀ`. Differentiating at zero gives
`AS+SAᵀ−(B·∇)S` for the second derivative. Restrict in a **fixed**
orthonormal frame of the initial normal plane. For row coordinates
`v=(M₁₁,M₂₂,M₁₂)` the determinant with rows at `0,s,2s` is

    det[v(0); v(s)−v(0); v(2s)−2v(s)+v(0)]
      = s³ det[v(0); v′(0); v″(0)] + O(s⁴).

At the [standing witness](AMT-WEDGE-STANDING.md#3-evaluate-without-any-choice-of-potentials)
the mixed horizontal Hessian entry is `√5/6` (product of the two
gradient components divided by `g²`, times the diagonal difference).
For `B=h B_*` the first rows are `(1,1,0)` and `(−2h cos(z)/3,0,0)`.
The last mixed entry is `2h² cos(z) sin(z) g √5/6`, since the mixed
vertical strain vanishes identically. Thus the leading determinant is
`h³ √5/6`. Both signs work; zero amplitude fails the hypothesis.
After fixing s, project the frame onto nearby normal planes and
orthonormalize locally. Matrix inversion and this frame choice are
continuous near the compact target data, giving a uniform tolerance.

### One path from the integral estimate

`W¹,¹` measures distance here; each flow and its spatial differential
are classical. On the open domain of starts still inside at time u
(with no earlier exit), backward uniqueness gives injectivity and
Liouville gives Jacobian one. For `f=|b−B|+|∇b−∇B|`, Tonelli therefore gives

    ∫_D ∫₀^τ f(Ψ_u x) du dx
      = ∫₀^T ∫_{Ψ_u(D ∩ {τ>u})} f(y) dy du ≤ T ∫_U f.

The endpoint graph has product measure zero even if many paths exit
together. No derivative of a stopped map occurs. Add the initial
value error separately. This avoids taking traces of an arbitrary
integrable function on a prescribed curve.

Through first exit the path error is bounded by `exp(LT)e` using
only the target Lipschitz constant. Strict inequality with d excludes
even an exit at T; compact containment ensures continuation. Along
that surviving path the coefficient difference has integral at most
`δ=e(1+KT exp(LT))` by inserting `∇B(Ψ_u x)`. The competitor
fundamental matrix at u has norm at most `exp(Lu+δ)`. Multiplying
by the target propagator bound `exp(L(t−u))` inside Duhamel's integral
gives `δ exp(LT+δ)` for the difference. Thus sufficiently small e
forces the finite determinant to persist. This argument needs neither
uniform smoothness across competitors nor convergence of all paths.

### Nodes and chart changes

Along a surviving path `b(Ψ_u x)=DΨ_u(x)b(x)` by the variational
equation. Invertibility excludes every magnetic node from a path
starting nonzero, regardless of nodes elsewhere. Each local first
integral pulls back to itself for short flow segments, so its
differential transports by inverse transpose. A finite subdivision
subordinate to the path cover composes these transports up to
rescaling and exchange if the unordered lines agree on overlaps.
For common `r=λ dβ`, the nonzero r locus is dense in each regular
overlap: an open zero would make `dr` vanish there. On that dense
set r fixes one line and orthogonality the other; continuous line
projectors extend equality. This uses no division at a velocity zero.

Consequently the initial independent p,q would give a nonzero column
`(p₁q₁,p₂q₂,p₁q₂+p₂q₁)` killed by all three rows, impossible.
Unrelated local choices for b alone lack this transport guarantee.
Hence every start has `e>e₀`, yielding `c=e₀|D|/(1+T)` as claimed.

### Normalization

Fix `B=sin(√2 t) B_*/√2` at a nonzero phase, independent of ε.
Replacing λ by `λ/ε` scales both r and its spatial curl by `1/ε`
and preserves orthogonality and line compatibility. Homogeneity gives
the `c|ε|` bound for either sign; on bounded U the usual quadratic
H¹ norm gives at least `c|ε|/√(2|U|)` by Cauchy–Schwarz.
The admissible class is itself closed under nonzero constant scaling,
so one can also use the gap for `B_*` times the absolute full magnetic
amplitude. This supplies no phase-independent positive multiple of
`|ε|` near a temporal node, no L²-only estimate and no evolution law.
