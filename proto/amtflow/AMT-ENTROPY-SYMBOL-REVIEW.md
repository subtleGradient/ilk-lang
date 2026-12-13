# AT37 independent review · frozen entropy mechanics

## Freeze · 2026-12-13

Target: [AT37](AMT-ENTROPY-SYMBOL.md), draft blob
`76ef02c0de9fc9e8e32020839756d40c50afe350`, against
[AT36](AMT-ENTROPY-CURRENT.md) at `d47c34a`. Analytic, exact, in
the material rest tetrad of η. No physical admission under the
[relativity gate](../../.tasks/task-shatter-relativity.md).

Reconstruct the principal matrices from the current. Reject a missing
boost stress, asymmetric acoustic matrix, lost zero mode, Jordan chain
or nonuniform diagonalization on compact state sets. Check both masses,
the entire reference box, repeated speeds and an out-of-domain control.
Test the obstruction allowing arbitrary positive cross blocks and check
the isotropic exception. Require a local support argument for the original
data including stationary modes and constant local sources; reject a
conclusion from phase speeds alone. Distinguish transformed data from
a new Cauchy problem and frozen coefficients from nonlinear evolution.

## Verdict · pass for the constant tangent

`b57403b` has the frozen blob. All nine principal modes are accounted
for. The anisotropic obstruction and the support result both hold.
The following checks use the reduced state, without a displacement
constraint or an additional conserved label variable.

### Current and cone

Write `h=δ log n`, `U=δB`, `T=tr B`, `p=(1−3α)/2+5αT/6`.
Spatiality gives `δB⁰ⁱ=(Bv)ᵢ` under an infinitesimal boost.
Thus the time-space current varies by `Mv`, while the spatial block
varies by `R`, with

    M/n²=(m/n+1−3α+4αT/3)I−αB,
    R/n²=(2ph+5α tr U/6)I−α(U+2hB).

Dropping the boost of the deviator would give the wrong inertia
whenever `B≠I`. Projected transport and entropy balance give the
principal rate `K(L)=(−d,LB+BLᵀ−2dB/3)` for `d=tr L`; its second
component contracts to zero with `B⁻¹`. For `L=a⊗l`, put `b=Bl`,
`r=l·b`. The shape rate has trace `2a·b−2dT/3`. Substitution gives

    Q_l a/n² = −R(K(L))l/n²
             = αr a + c₀ d l − (5α/3)[(a·b)l+d b],
    c₀=1−3α+20αT/9.

Both mixed coefficients agree, including for oblique normals. This
matches [SC-1](SC1-CONE.md) algebraically. With `|l|=1`, bounding
`|a·b|≤√(Tr)|a|` gives the lower bound

    a·Q_l a/n² ≥ α(√r |a|−5√T |d|/3)² + (1−3α−5αT/9)d².

Here `Tr` denotes the product `T r`. Bounding each term separately
above using `r≤T`, `|b|≤T` gives `Q_l/n²≤(1−3α+59αT/9)I`;
subtract from M to get a gap at least `m/n−56αT/9` in the same
units. For [both masses](SC1-RELAX.md), `α=1/137`, even the closed
box `1/2≤n≤2`, `T≤5` has lower coefficient at least `1181/1233`
and gap at least `1/4−280/1233=113/4932`. Unimodularity gives
`λ_min(B)≥4/T²` by bounding the product of the other two eigenvalues.
Thus this box is compact within the strict test. At identity the
squared speeds are `α/(1+m/n)` twice and `(1+4α/3)/(1+m/n)`
once. Outside the box `n=8` still passes at identity for both masses,
but `n=64, m=1/2` fails since `1/128<4/411`. The test is sufficient,
not a continuation law.

### Multiplicities and uniformity

For the evolution matrix with blocks `K_l` and `−M⁻¹R_l`, the monic
characteristic polynomial by block elimination is
`λ³ det(λ²I−M⁻¹Q_l)` (extend the polynomial identity through zero).
`R_l K_l=−Q_l` gives rank three for each map, so the zero eigenspace
is exactly `(ker R_l,0)` of dimension three. For unit M-orthogonal
polarizations a at squared speed `s²`, the pairs `(±K_l a/s,a)`
span the two traveling eigenspaces, also at a repeated root.

For a basis-free conditioning check put `P=−K_l Q_l⁻¹ R_l`. This
projects onto `im K_l` along `ker R_l`. The positive form

    v·M v + (R_l X)·Q_l⁻¹(R_l X) + |(I−P)X|²

symmetrizes the matrix directly: its cross pairing is `−v·R_l X`.
Continuity and positivity on compact states times the sphere bound
both the form and its inverse. No global polarization frame is needed.

### Independent obstruction using just four gradients

Even with cross blocks, symmetry of the off-diagonal blocks of the
product requires `K(L):G K(L′)=L:D C(L′)` with positive principal
blocks G and A, `D=A M⁻¹`, `C=−R K`. Rank-one gradients suffice.
Use principal axes of B and matrix units `Eij`. Here `Dii>0` since
M is diagonal. For `i≠j`,

    C(Eij)/n²=αβ_j(Eij+Eji).

Exchange `Eij,Eji` in the pairing: `β_i Dii=β_j Djj`. Next exchange
`Eii,Ejj`: since both responses are diagonal,

    Dii(c₀−5αβ_j/3−8αβ_i/3)=Djj(c₀−5αβ_i/3−8αβ_j/3).

Together these imply `(β_j−β_i)[c₀−5α(β_i+β_j)/3]=0`. The bracket
is at least `1−3α+5αT/9>0`. This excludes every unequal pair without
needing surjectivity of R. At identity `v·M v+n²(h²+α U:U/2)`
works: `tr U=0` and the shape rate is `2 dev sym L`. The obstruction
concerns a single positive symmetrizer of the given first-order system.

### Local support for original data

Polarizing AT37's gradient energy gives

    E(L)/n²=c₀d I−(5α/3)[(B:L)I+dB]+αLB,
    (C−E)(L)/n²=α(BLᵀ−dB).

For `L=∇v` the row divergence of the difference vanishes identically:
both terms give `B grad div v` before subtraction. This uses constant
B. With `q=tr(LBLᵀ)`, the energy divided by n² is bounded below by
`α(√q−5√T |d|/3)²+(1−3α−5αT/9)d²`. It is strictly positive for
nonzero L. Hence for `M v_tt=div E(∇v)` the shrinking-ball boundary
integrand is `v_t·E(∇v)l−c_max W≤0`: Cauchy–Schwarz pairs `∇v`
with `v_t⊗l`, whose squared E-norm is `v_t·Q_l v_t≤c_max² v_t·M v_t`.
Here W is half the sum of kinetic and gradient forms as in AT37.

Initial vanishing of X and v on the ball gives `v_t=−M⁻¹div R(X)=0`
there. Zero W throughout the shrinking ball fixes v from its initial
value and then X by time integration, including its stationary part.
For a constant matrix multiplying the unknowns, successive Duhamel
terms retain this cone and converge by the uniform Fourier bound and
the time simplex factor `tᵏ/k!`. An external forcing would contribute
its own support. A joint Lorentz transformation carries the initial
slice and cone together. This proves neither a new tilted-slice
estimate nor support for evolving coefficients, PP optical matching
or invariance of the reference domain.
