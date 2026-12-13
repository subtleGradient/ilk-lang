# Can infinitely many spatially localized harmonics survive a stationary clock?

## Freeze AT87

Use [AT86](AMT-ROTATION-CLOCK.md) for a smooth finite-energy
periodic state. Check the spatial operator of each harmonic
above the free mass gap. Seek a reduction to a short-range
matrix Schrödinger equation and verify the scope of [Koch and
Tataru](https://arxiv.org/abs/math-ph/0508052) including vector
entries, derivatives and far-field decay. Allow a stated uniform
second spatial derivative bound. Treat the threshold separately.
No campaign.

## Result · no periodic finite-energy transverse object in this class

Combine the [stationary clock](AMT-ROTATION-CLOCK.md) with
absence of positive embedded eigenvalues in three dimensions.
For the [AT65 comparison](AMT-ROTATION-RECOIL.md), assume
smooth periodic motion on all space, finite field energy,
`2/3<g≤1`, `p=0`, and unforced stationary cold mechanics.
Require bounded second spatial derivatives of `X=(r,d,b)` on
one time slice. Then the field vanishes. No upper number of
harmonics, pointwise power-law tail or small-amplitude hypothesis
is needed. The sheet control has infinite total energy.

### 1. A potential estimate from one slice

By AT86 the coefficient g is stationary, and on the regular
branch `H=(1+g)|X|²/4`. Hence on the chosen slice X is bounded
and in L². The derivative hypothesis gives bounded first
derivatives by the one-dimensional Taylor formula on lines.
Thus X tends uniformly to zero at spatial infinity, since
separated peaks would cost a fixed amount of squared norm.
In particular g tends to one.

For any scalar component u of X, `∇u∈L⁴`. To see this, apply
integration by parts to `∫|∇v|⁴` for a compact cutoff v of u.
The result is bounded by `c‖v‖₂ ‖∇²v‖∞ ‖∇v‖₄²`. Smooth
cutoffs on balls of increasing radius have these first two
norms uniformly bounded. Pass by Fatou. Differentiating
`g=1−a|X|²` now gives

    g−1, ∇g, ∇²g ∈ L² ∩ L∞.

In particular `∇²g` uses both `X ∇²X` and `∇X ∇X`; a
pointwise second derivative bound alone on g would not justify
this step. For `l=log g` its Hessian and `|∇l|²` also belong
to `L²∩L∞`. No inverse field amplitude occurs.

### 2. The spatial operator of each nonzero harmonic

With period T take any Fourier coefficient Z of r at
`ω=2πj/T`, j nonzero. Finite energy and periodicity give
Z in spatial L², and smoothness gives local H¹. As in
[AT85 §3](AMT-ROTATION-BAND.md#3-the-highest-surviving-mode-on-the-regular-set),

    curl(g curl Z)=(ω²/g−g) Z,     div Z=0,     ∇l·Z=0.

The last two identities remove a potentially important
first-order matrix term. In components

    (∇l×curl Z)_i = (∂j l) ∂i Z_j − (∂j l) ∂j Z_i
                   = −(Hess l Z)_i − (∇l·∇) Z_i.

Divide by g and set `Y=√g Z`. The gradient drift cancels
under conjugation, leaving the diagonal principal operator

    (−Δ−λ)Y = W Y,      λ=ω²−1,
    W=Hess l + [ω²(g⁻²−1)−Δl/2−|∇l|²/4] I.

For every **fixed** j the real symmetric matrix W has L²
and bounded entries. The transformed Y is in L² and local
H¹ (indeed global H² by the displayed equation). There is
no claim of uniform spectral constants at high frequency.

### 3. Why the scalar absence estimate applies

Use Koch and Tataru, [Carleman estimates and absence of
embedded eigenvalues, arXiv v1, Theorem 3 and Proposition 4](https://arxiv.org/html/math-ph/0508052),
also [published version](https://doi.org/10.1007/s00220-006-0060-y).
The cited theorem is stated for a scalar potential. Here is
the finite-system step rather than an assumption that the
potential can be diagonalized by a constant basis.

For `λ>0` the long-range V of their equation (3) is the
constant λ, satisfying A1 with `τ₀=0`. Take `τ₁=1/2` so
the weighted hypothesis is just L². Apply the **same scalar**
estimate (7) of Proposition 4 to every real component of the
cutoff Y (real and imaginary parts separately), adding the
finitely many inequalities. The short-range part uses `W₂=0`
in A2 and all entries in `W₁`. For dimension three, on each
annulus the multiplication estimate is simply

    ‖W_ij f‖_{W^(−1/4,4/3)} ≤ c ‖W_ij‖₂ ‖f‖_{W^(1/4,4)}.

Indeed L⁴ times L² gives L^(4/3), and the Sobolev norms
on either side only weaken that requirement. One can extend
f in the defining restriction norm and extend the restricted
coefficient by zero. The scalar exponential weight commutes
with W. The supremum of the finitely many tail L² norms tends
to zero, so the summed matrix terms absorb in the same dyadic
square-summed left side for a sufficiently large fixed radius.
No derivative of W or change of basis is involved.

The only remaining terms are the compact annular cutoff
commutators of the scalar Laplacian. As in steps 1–2 of their
Theorem 3 proof, removing the weight flattening and sending
the large parameter to infinity forces compact support, by
the strict weight gap beyond the commutator annulus. For
step 3 the same estimate around a translated center shrinks
a hypothetical outermost support cap: the L² norm of every
entry on the cap tends to zero with its volume. Apply a
cutoff rising just inside the outermost radius, absorb on
the small cap, and take the weight parameter large to remove
an outer layer. The center can be chosen so the enclosing
ball touches the support in just one point (translate away
from a farthest point along its radius) and the cap lies
outside the unit ball. This contradicts outermost support.
These are the scalar proof's only potential estimates; finite
matrix size changes only the absorption constant. Thus Y and
Z vanish for every `|ω|>1`.

### 4. Close the periodic test

The threshold `|ω|=1` has λ zero; **no** positive-energy
absence theorem was used there. All frequencies with
`|2πj/T|≤1`, including the threshold and zero, constitute
a finite set. Fourier uniqueness therefore puts r in the
finite family excluded by [AT85](AMT-ROTATION-BAND.md).
This also handles a period shorter than the gap period,
where only the static term remains. With r zero, b and d
vanish by the field equations.

This argument uses the material proper period and the
corresponding spatial slices, carried together under boosts.
It excludes periodic confinement under the given stationary
material and transverse assumptions, not a moving pattern
relative to the bath, longitudinal excitation, nonperiodic
concentration, or a different constitutive law. Analytic
deduction after `bedc5b4`.
