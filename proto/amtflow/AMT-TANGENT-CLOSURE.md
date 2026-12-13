# Can the seven PP entries advance themselves at cold rest?

**No deterministic load rate for all lifts, even if we replace the
stress.** Nonzero linear induction forces two identical tensor slices
to separate at quadratic order. The contradiction survives single-valued
potentials and zero initial periods. At linear order alone a causal
two-polarization wave survives; there is no independent PP sound branch.
The distinction is between predicting the skew wave and predicting its
effect on the metric.

## Analytic freeze · 2026-12-12

OURS, following the [source distinctions](RELATIVITY.md) and
[admission rules](../../.tasks/task-shatter-relativity.md). Fixed inertial
metric rest frame in Minkowski space, coordinates `(ct,x,y,z)`, no drive.
Classify autonomous real constant-coefficient first-order evolution with
invertible time block, rotations and parity, no extra state. Test positive
local quadratic energy, finite support within the cold light cone, both
divergence constraints and the instantaneous PP load on smooth signed
families. Separate a formal independent scalar from a liftable tangent.

Predictions to challenge by exact identities:

1. Only a scalar–longitudinal and a transverse curl pair propagate. Check
   zero products, reversed signs, unequal speeds and lower-order exchange.
2. Source load removes linear sound. Test raised flat conservation again
   at the first nonzero scalar order, allowing arbitrary skew corrections.
3. Even after replacing that current, induction should distinguish opposite
   constant rotational offsets with identical tensor and split on a periodic
   slice. Test by circulation, allowing unrestricted exact and harmonic
   rates. Check zero induction and uniform slip as controls. State precisely
   which lifts and boundary conditions this costs.

Paper falsifiers only. No campaign or physical admission.

## 1. Which variables can vary?

Use [the pinned TeX and Lean audit](AMT-CHANNELS.md#source-and-assumption-ledger)
at upstream `02617fb`. Scale all four coordinates by `ℓ=c t_p`, dot
means differentiation in `ct/ℓ`. Use the spatial dual in `yz,zx,xy`
order. Define

    s = 1−q,    e = α V/c,    r = α R/c,    b = α t_p Ω = curl r,
    s = (v₀²+|L|²)/c² + (|e|²+|r|²)/α³.

Here `R=λ Dβ` in physical units. Use the channel squares of
[PP 149–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149),
not a division by a vanishing gradient. The
[matrix](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164)
has `A₀ᵢ=−eᵢ`, `Aᵢⱼ=−εᵢⱼₖ bₖ`. The slip is solenoidal; spatial exactness
gives `div b=0`. Assume fixed spatial scales and smooth expansions in
signed amplitude ε through the indicated derivatives. Subscripts denote
coefficients, not derivatives.

At cold rest every velocity channel vanishes. Hence `s₁=0`, while
`s₂` is exactly the displayed sum evaluated on first coefficients.
In fact `s≥0` alone kills any two-sided first variation. A one-sided
load of order ε from speeds of order √ε is a different expansion.
The symmetric tensor first changes by `ε² s₂ diag(1,1,1,1)`.
Changing the rest congruence by order ε cannot change that coefficient
since at q=1 the symmetric part is η independently of u. The frame is
supplied here; cold U alone does not select it.

`b₁` can be nonzero: take `λ=ε f(x)` and fixed `β=y` in a local
chart. If **both** Clebsch gradients start at zero and vary smoothly,
`b₁=0`; preserving that restriction with nonzero induction also requires
`curl e₁=0`. Together with solenoidality this excludes every nonzero
Fourier mode of slip. The classification below allows the larger linear
space, without asserting every superposition has a single-pair lift.

## 2. Exhaustive regular symbol (OURS)

First free s as a formal independent variable. After solving for rates,
the most general system in the freeze is

    ṡ = −a div e − γs s
    ė = −d grad s − p curl b − γe e
    ḃ =  h curl e − γb b.

The three γ's are rates. Under inversion s is even, e polar, b axial.
The only isotropic contractions with one derivative use δ or εᵢⱼₖ;
parity excludes `div b`, same-field curls and an axial gradient of s.
With no derivatives the three inequivalent representations allow only
self terms. The same argument handles the invertible time block.
There is no linear conversion between scalar and transverse waves,
even at coincident speeds. At quadratic order `e·curl b`, `b·curl e`
and squares are scalars; `e·b` is not. A spatially varying coefficient
times a curl need not preserve divergence; a curl of a product does.

For a unit normal n the longitudinal matrix in `∂t + A(n)∂n`
(scaled time) is `[[0,a],[d,0]]`. On transverse vectors let `J=n×`,
`J²=−I`; the block is `[[0,pJ],[−hJ,0]]`. Thus

    det(vI−A) = v (v²−ad) (v²−ph)².

The extra zero is normal b. Each active pair needs positive product
at most one for real subluminal or luminal fronts. Negative gives
growth unbounded with frequency; exactly one nonzero coefficient in
a zero-product pair gives a Jordan block (growth proportional to
frequency times time in the principal evolution). Both zero is regular.

For a local positive quadratic energy one may average a constant
symmetrizer over O(3); this preserves positivity and symmetry. Directly,

    2E = X s² + Y |e|² + Z |b|²,       X,Y,Z > 0
    Xa = Yd,    Yp = Zh
    F = Xa s e − Yp e×b
    Ė + div F = −X γs s² − Y γe |e|² − Z γb |b|².

This checks necessity by symmetry and sufficiency by the product rule.
The rates must vanish for lossless unrestricted evolution (test uniform
data); nonnegative rates remove energy without supplying heat. In
energy-normalized variables `|n·F|≤max(√(ad),√(ph)) E` for regular
pairs by the symmetric Rayleigh bound. Integrating outside an expanding
ball proves the corresponding support bound for compact data, including
bounded rates by Grönwall. This compares fronts with η at rest, not a
loaded optical cone. In a jointly boosted description use `u·∂` and
the projected spatial derivative in the transported tetrad: the branch
equation is `(u·k)²=v²(η⁻¹+u⊗u)(k,k)` with dimensionless speed v.
No drift or nonlinear covariance test follows.

**Checks.** `a=1,d=1/4,p=2,h=1/2` gives speeds `1/2,1` with
`(X,Y,Z)=(1,4,16)`. Flipping h alone fails, flipping both curl
coefficients reverses flux, doubling p alone exceeds light speed.
With `div e=0`, preservation demands `d Δs=0`; arbitrary independent
s then needs `d=0` and a is invisible on the constraint. With the
actual `s₁=0` both scalar couplings drop out. For nonzero wave number
only the two transverse polarizations remain. The matrix identities
give `p=h=1`, zero rates; the printed expanded pair reverses both
[as checked here](AMT-CHANNELS.md#c1--first-order-orientation).
The [work normalization](AMT-WAVE-CURRENT.md) fixes `Y=Z=P_c/α` for
the matrix pair. A positive norm is not by itself a physical stress.

## 3. First nonzero order: two different obstructions

**Flat raised PP current.** Dividing by `P_c`, the density is s, energy
flux `−e`, momentum density e and symmetric spatial flux `H I` with
`H=s/(1−s)`. Thus `ṡ=div e`, `ė=−grad H−curl b`. Freeing the scalar
here gives `ad=−1`, not sound. Even allowing nonsolenoidal corrections,
double divergence kills *any* smooth skew correction:

    ∂t² s + ΔH = 0,       (∂t² + Δ) s₂ = 0.

The latter is Euclidean harmonicity in four variables. A nonnegative
`s₂` zero at one interior event is identically zero on its connected
source-free region by the mean-value property. This excludes a packet
with a cold exterior there. A positive constant passes; a right mover
`s₂=f(x−t)` gives `2f″`, not zero for a bump. This extends the
[solenoidal freeze](AMT-CHANNELS.md#c2--the-symmetric-current-cannot-carry-the-changing-load)
at this order without assuming solenoidality at second order. No
connection terms are included; see the [connection tests](AMT-CONNECTION.md).

**Induction alone, even with a different current.** On a `2π` torus
take initial data, with `m≠0`, unit vector `ŷ` and `f=sin x`,

    e = ε f ŷ,    r± = ±ε m g(y) ŷ,    v₀=L=0,    b=0.

First take `g=1` (angle β with a period, constant λ), then
`g=sin(2y) cos y` (single-valued β=`sin y`, scaled λ=`±m sin(2y)`
at first order, absorbing units in the potentials). In each
comparison **the entire U field and the separate load budgets agree**
exactly: `s=ε²(f²+m²g²)/α³`. The second comparison even has zero
rotational periods since `g dy=d(−2 cos³y/3)`. Slip is divergence-free.
For sufficiently small ε both have positive q.

If the tensor predicts a common rate, the slip contribution to `ṡ₂`
is common. The initially zero channels cannot contribute. Differentiating
the two rotational squares therefore requires

    g(y) (ṙ₁⁺ + ṙ₁⁻)·ŷ = 0.

By continuity the y component of the sum vanishes everywhere, including
the isolated zeros of g along each y circle. But `curl ṙ₁± = h curl e₁`
on this slice, even with b damping. Average the z component around y:

    ∂x ⟨(ṙ₁⁺ + ṙ₁⁻)·ŷ⟩y = 2h f′(x).

At `x=0` this says `0=2h`. No choice of periodic gradient, harmonic
rate or higher-order skew correction changes it. In the constant case
the actual difference of the y-averaged load rates has x derivative
`4mh cos x/α³` for the common slip rate. This is a difference in a
**sourced observable**, unlike the proposed couple in the
[fixed-split ambiguity](AMT-STATE.md). Even spatially nonlocal use of
the identical slice cannot decide it.

**Controls and scope.** For `h=0` or constant f choose both rotational
rates zero. For `g=1` the separate rates `ṙ₁±=h f ŷ` are realizable by
varying λ and keeping β fixed. For the single-valued case write
`r₁=l dβ`, `l=±m sin(2y)`, `C=β′`, `D=l′`, primes here in y.
Choose

    l̇ = 2h f cos y,      β̇ = ±h f/(2m).

The xy coefficient of `d l̇ ∧ dβ + dl ∧ dβ̇` is
`C ∂x l̇ − D ∂x β̇ = h f′(2 cos²y−cos(2y)) = h f′`; all others vanish.
Thus each lift separately
admits smooth induction jets. Choosing constant l with `β=sin y`
instead would fail already at its critical points (both gradients zero).

The circulation proof allows arbitrary smooth rotational vector rates;
restricting them cannot repair the contradiction. It uses PP 151,
not the radius chart requiring `|Dλ|>0`, and permits collinear slip
and rotation as in [C1](AMT-CHANNELS.md#c1--first-order-orientation).
Excluding these data, imposing extra preparation or boundary information,
or replacing instantaneous load by another scalar law changes the
hypotheses. Reachability from a specified drive is open. With all these
lifts retained, `h=0` is necessary and positive energy forces `p=0`:
no propagating skew branch. The minimal propagating linear survivor
keeps the constrained curl pair **only as a tangent**. Advancing the
PP metric additionally requires resolving lift information or changing
the law. Neither material compression, shear memory, spin exchange nor
heat balance is supplied by that pair.
