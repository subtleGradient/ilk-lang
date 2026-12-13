# Independent audit of the visible light sector

## Freeze · AT165

Check [AT165](AMT-REACTION-HELICITY.md) against the
[AT164 block assumptions](AMT-REACTION-STANDING.md#1-state-and-observation-assumptions).
Track momentum, time sign and circular weight separately. Bound work
using only later rotation and test sharpness on the measured subspace.
Require a real compact start with nonzero transverse rate, verify its
normalization and late signal, and test whether one helicity can survive
the polynomial constraints. Look for a counterexample when sufficiency
of those constraints is dropped. Analytic only, in the stated bath.

## Verdict · passes under the stated hypotheses

The opposite frequency has the **same** helicity at the original
momentum. The second helicity needs a separate argument. The work
bound needs neither that second helicity nor a price for hidden state.

### Frequency pairing

Use `exp(i p·x−iωt)` and `vσ=x̂+iσŷ` at `p=kẑ`. Then
`i p×vσ=σk vσ` and a z rotation acts by `exp(−iσθ)`.
The corresponding circle projector commutes with evolution at p
and intertwines with R, so some projected positive-frequency lift
reads exactly `vσ` after rescaling. Conjugation takes it to
`(−p,−k,v̄σ)`; the proper half-turn about x takes that to
`(p,−k,vσ)`. Neither step alone suffices.

For these lifts `x±`, take `i h(x+−x−)/(2k)` at release.
Its primitive is `h vσ sin(kt)/k`; its rate starts at `h vσ`.
Choose on one half-shell and extend the **whole state** by conjugation
to the other half. No global smooth polarization frame is needed.
Of the two measurable visibility sets at least one has positive
measure in the half-shell; exhaust it by integer bounds on both lift
norms to obtain a finite-energy packet.

### Work and observation time

Write `f=e(0)`, `r(0)=0`, `‖f‖₂=1`. At `π/(2κ)` the shell
multiplier `sin(kt)/k` is at least `1/κ` by concavity of sine on
`[0,π/2]`. Thus `W(0)≥c/κ²`, even stronger than the stated bound.
For arbitrary such light starts continued indefinitely, averaging
`W≥c‖r‖₂²` over `[0,T]` gives

    W(0) ≥ c ∫ |f̂|²/k² [1/2 − sin(2kT)/(4kT)] dp.

Fatou gives half the inverse-square integral times c in the limit,
without assuming its finiteness. Conversely the oscillator invariant
`∫ (1+k²)(|r̂|²+|ê|²/k²) dp` pays both measured terms and attains
that power. This is sharp for measured work, not an upper bound on
the energy of every lift.

On fixed windows `|sin(kt)/k|≤T`; each positive time derivative of
order n has multiplier bounded by `k^(n−1)`. Spatial derivatives
and curl add powers of k. Hence scaling the packet by κ gives
`O_T(κ)` fixed L² jets and, by the product rule, `O_T(κ²)` L¹ load
jets while retaining work at least c. The late bound uses the longer
linear history, not nonlinear control on that timescale.

### Compact witness

Let M be the full [AT164 stack](AMT-REACTION-STANDING.md#3-compact-instead-of-band-limited)
with `pᵀRA` appended, and `B=−iRA`. On the cone the paired start
shows that stacking B below M increases rank. Choose a point there
of maximal M rank and a nonvanishing pivot minor. Solving for the
pivot variables gives a rational kernel basis there; some column
survives B. Multiplication by the minor gives a polynomial P:
`MP=0` extends identically and `BP≠0` at that point. Reflection
with conjugation preserves the kernel and commutes with B since A
is real odd. At least one real part or imaginary part under this
involution retains nonzero image.

For `Y=BP` of lowest degree j, the unitary rescaling of the normalized
rate is

    L^(−3/2) f̂_L(u/L) = L^j Y(u/L) φ̂(u) / ‖L^j Y(·/L) φ̂‖₂.

The numerator tends to `Y_j φ̂` in every polynomially weighted L²
by finite expansion and rapid decay. Its limiting norm is positive.
Multiplication by bounded `sinc(|u|)` therefore gives the claimed
strictly positive limit of `‖r(L)‖₂²/L²`. Only the **rate** moments
are normalized this way. If P starts in degree d, the state norm
scales as `L^(j−d)`, with `j≥d+1`. Differential preparation preserves
compact support for each L.

### Where the second helicity enters

At `k>0` the two lifts `(P±AP/k)/2` satisfy the constraints and
lie in `ker H₀` by both propagated rows. Their readouts are
`±iY/(2k)`. Thus both signs already see every circular component
of Y. For a nonzero component `Y_s`, purity of either handedness
would imply

    [(i p×Y)_s]² = (p·p) Y_s².

This cannot be a polynomial identity: the irreducible rank-three
quadratic `p·p` has odd multiplicity only on the right. Outside the
proper algebraic equality set both helicities occur, and circle
projection separates them. This generic statement need not include
each exceptional radius.

As a boundary check, restrict the [AT163 light pair](AMT-REACTION-DOUBLET.md#1-two-transverse-sectors)
`l,d` to `i p×z=|p|z` for each Fourier field z. Conjugating and
reversing p preserves the restriction, as do proper rotations and
the curl evolution. Both time signs survive with just one helicity.
This extra nonlocal preparation rule invalidates polynomial
sufficiency. In fact a compact smooth field obeying it must vanish:
its Fourier transform is analytic at zero, and its first nonzero
Taylor term would satisfy the same helicity equation by radial
scaling, contradicting the polynomial test.
