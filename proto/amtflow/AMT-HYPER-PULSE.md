# Does the printed hyperelastic stress rescue the weak pulse?

## Freeze AT5

Extend [AT4](AMT-RECOIL-PULSE.md) to the printed PP invariant
correction at every constant nonnegative C₁. Keep η raising throughout.
Test the [six-radius chord](AMT-RECOIL-PULSE-REVIEW.md) with the
modified density and pressure, including the exceptional zero
coefficient of the load in the density. Do not assume a positive
effective energy or a time-independent load without proof.

## Result · no nonnegative constant rescues these coefficients

Under the smooth compact family, scale, induction, load and four
connection assumptions of [AT4](AMT-RECOIL-PULSE.md), no nonzero
leading packet survives the compatibility test through `7R/c`. For
`0≤8C₁/P_c≤1` already `6R/c` suffices. These are necessary conditions
on Taylor coefficients, not a prediction of physical decay.

### Corrected balance

Apply [PP 235–246](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235)
as written throughout the weak branch with a constant coefficient.
This tests a different reading than switching on the correction
only near saturation. The [modular Lean alternative](AMT-LOCALIZE.md#1-lab-identities-for-moving-candidates-l1)
is not being identified with this invariant. In AT4 notation the
cross contraction of η with the leading symmetric deviation is
`−D+3D=2D` while `A₁:A₁=4Z`. Thus

    I₂−4=4δ²(D+Z)+o(δ²),       h=8C₁/P_c.

The added stress divided by `P_c` contributes `h(D+Z)η` at
second order. Its connection product starts later. Adding this
to the ordinary deviation and the AT4 torsion recoil gives
effective entries

    H=(1−h)D−(1+h)Z,     P=(1+h)(D+Z),
    ∂tt H + ΔP=0,        ∫H dx constant.

The integrated identity uses the first temporal balance including
the second skew divergence. H includes recoil moved into divergence
form; identifying H with the uncorrected PP energy would lose a
term even at h zero. The leading Maxwell evolution is unchanged.

### Noncritical h

Use `c=1` in the bath frame. For `R≤t≤7R` (or through the tested
shorter deadline) [exact equipartition](AMT-RECOIL-PULSE.md#2-exact-equipartition-after-one-radius)
gives `∫Z=0`. Therefore when `h≠1`, `N=∫D` is constant there.
If zero, the free field norm is zero by the slip bound and
equipartition, hence Z vanishes on the full interval from release;
conservation then forces `D=0` throughout. Otherwise write

    s=t/R,   a=α³,   b=(1−h)/(1+h),
    m(s)=∫|x|² H dx / [(1+h)NR²].

Then `m″=−6` and `∫|Z|≤aN`, independent of h. For `0≤h<1`,
`0<b≤1`, so `−a(1+s)²≤m≤(1+a)(1+s)²`; the reviewed AT4
chord at `1,3,6` gives `18−22a≤16+16a`, false at `α=1/137`.

For `h>1` the effective integrated density is **negative**.
Keep that sign: `−(1+a)(1+s)²≤m≤a(1+s)²`. The parabola now
requires

    m(2)=[5m(1)+m(7)]/6+15 ≥ 15−14(1+a),
    m(2)≤9a.

These contradict for `23a<1`. No positivity assumption on H
or bound on the initial moment slope enters.

### At h=1 the temporal load drops out

Here `H=−2Z`. Write `W=∫(|e|²+|b_field|²)/2` for the conserved
free norm (the magnetic vector is distinct from the ratio b).
If positive, set `N=W/a` as a **lower bound**, not a conserved
load. On `[R,6R]`, equipartition and the slip budget give
`∫D≥N`. In the same normalization as above,

    |m(s)|≤a(1+s)²,      m″=−6∫D/N≤−6.

Concavity of `m+3s²` gives `m(3)≥18−22a` but `m(3)≤16a`.
If W vanishes instead, Z vanishes from release and the equation
becomes `ΔD=0` on every slice. Compact support forces D zero.

The calculation does not exclude `A₂` alone, singularly changing
length scales, different inertia or load assignment for radiation,
other stresses, or a different closure of the connection. It rules
out repairing this packet test by tuning the printed nonnegative
constant. Analytic deduction after `97a3f39`.
