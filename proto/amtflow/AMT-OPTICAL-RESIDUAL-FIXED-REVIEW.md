# Independent check of the AT130 fixed point

## Freeze

Audit [AT130](AMT-OPTICAL-RESIDUAL-FIXED.md) against the
[AT126 equations](AMT-OPTICAL-RESIDUAL-SPLIT.md) and
[PP split](AMT-CHANNELS.md#L77). Try to retain a fixed vector
through the cutoff or a primitive choice, recompute the first
central scalar term by coefficient matching, and derive the
coverage bound without differentiating an unknown primitive.
Check the quantifiers on releases, background, uniqueness and
observer. Exact local analysis only; no physical admission.

## Verdict · passes under the stated quantifiers

The circle forces a positive source. The second release converts
its spatial curvature into a deficit at a point where no individual
equivariant velocity can carry it. These need not be the same release.

### Coverage without a primitive rate

Use [AT123 units](AMT-OPTICAL-RESIDUAL.md), `a=α⁻³>0`. Let brackets
denote normalized arclength average around the plateau circle. On
each time slice Stokes on the filled disk and integration of the
induction equation from `b(0)=0` give

    ⟨r·e_θ⟩ = ∫₀ᵗ ⟨A d·e_θ⟩ ds = t A₀ ε + o(t).

Thus `⟨φ⟩ ≥ a⟨r·e_θ⟩²`, even if a different smooth spatial primitive
is picked each time. At fixed ε divide by `t²` and let t decrease
to zero. Since initially `π=∇φ=0` everywhere, the left limit is
`−C₀ H_φ/(2κ)` evaluated at `D=ε²/2` with other arguments zero.
Divide by `ε²` and then take ε to zero: `−H_φD(rest)/(4κ) ≥ a`.
No uniform time interval in ε or sufficiency at equality follows.

### Stabilizer and central coefficient

For `S=diag(s,−s,0)`, `s≠0`, every proper rotation preserving the
field must commute with its derivative S at zero. Distinct eigenvalues
leave just the four determinant-one diagonal sign matrices. Conversely
each preserves the full field: the potential transforms as a vector
because χ is radial and cross product and curl commute with proper
rotations. Its curl on the plateau is `(3Sx−x tr S)/3=Sx`.
The group average of the four matrices is zero, so every invariant
spatial vector vanishes. Repeated eigenvalues can enlarge the group
but retain this subgroup. An axis as an unoriented line can survive;
choosing either signed unit vector on it cannot.

Write `λ=−H_φD(rest)/κ`. Near the center the initial acceleration is
`λs²(x²+y²)/2+O(|x|⁴)` with smooth remainder. Taylor expansion in
time through two spatial derivatives gives

    Δφ(t,0) = λs² t² + O(t³).

On the central worldline `D=B=U=0` and `div(G∇φ)=GΔφ` exactly.
Initially `π_t=0`, so `π=O(t²)`, `φ=O(t³)` and `P=O(t⁴)` there.
Consequently `H_φ=O(t³)` and `C,G=1+O(t³)`. Integrate twice:

    π(t,0) = κλs² t³/3 + O(t⁴),
    φ(t,0) = λs² t⁴/12 + O(t⁵).

This agrees with `λ tr(SᵀS)/24` since the two nonzero eigenvalues
contribute equally. For general diagonal S the same Laplacian sums
the three squared eigenvalues. No small-amplitude truncation enters
the fourth-order coefficient.

### Boundary of the result

At the node `q=1−φ` while PP with all velocities zero gives `q=1`.
A uniform nonnegative background cost is already excluded by any
cold exterior event on that slice. A joint boost conjugates the
group and carries the detector rest plane with it; the invariant
time direction supplies no spatial velocity. The conclusion needs
unique individual velocities from the symmetric data. A unique
scalar sum over an unordered set of directions would not imply
that property. Nor does the argument rule out a restricted reachable
set omitting a probe, or a different scalar evolution or load law.
This checks a conditional incompatibility, not formation from rest.
