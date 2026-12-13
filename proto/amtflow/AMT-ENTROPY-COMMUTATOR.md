# Can two material shapes create the first skew curl without a fixed bath?

## Freeze AT47

Use [AT45](AMT-ENTROPY-EXCHANGE.md) with the relaxed elastic shape
and a second isochoric shape relative to the initial material metric.
Test an invariant coupling of their commutator to the spatial
two-form. Require timelike compact motion from rest, a nonzero curl
source from signed potential drives, correct shape work and no
external direction. Check exact reconstruction costs, relabeling
symmetry, and zero-field controls including a single principal
basis. Separate principal-cone requirements from an onset witness.

## Result · a signed curl from successive potential motions

With a physical reference metric as well as the relaxing metric,
a mechanical history can generate a skew field from zero without a
second time axis. In the control below the central magnetic entry
starts at order **t¹²**. Both imposed velocity profiles are gradients.
They do not prescribe a circulation or a magnetic seed. This is
an onset calculation for a proposed extension, not validation of
the PP identification or an observation of free radiation.

### 1. What is added and what is recoverable

Keep [AT45 notation](AMT-ENTROPY-EXCHANGE.md). On the initial
rest labels choose the Euclidean reference metric γ₀ and write

    A=s^(2/3) F γ₀⁻¹ Fᵀ,      B=s^(2/3) F γ⁻¹ Fᵀ.

A uses the original shape; B uses the changing natural metric.
Both are unimodular in initial unit-volume coordinates. They
coincide initially. Each obeys the same projected kinematic rate
`V X+X Vᵀ−2θ X/3`, with V the material spatial velocity gradient
and θ its trace. Only B has the extra relaxation Z. Thus A is
recoverable from the signed motion history and initial reference
as in [AT31](AMT-MEMORY-PATH.md), but no longer drops out of the
local dynamics. The reference is a physical assumption: passive
relabeling must transform γ₀ too. Resetting it to identity after
an arbitrary volume-preserving relabeling would change the law.
This costs a second shape in a local restart unless regenerated;
no separate per-time shape archive is required.

Let `ax X=(X₂₃,X₃₁,X₁₂)` for a skew spatial matrix, and
`[A,B]=A B−B A`. With `h=n−1` use

    J=κ h² ax[A,B],       W=(d·L d+b·L b)/2+J·b,
    ℒ_w=(E·L⁻¹ E−b·L b)/2−J·b.

Here L is the AT45 mixed coefficient and κ a new signed constant.
The scalar contraction of the two spatial two-forms needs no
external direction and is parity even. The factor h² is a choice
so that both J and its first material derivative vanish at n one,
even if the two shapes differ. It is not a source coefficient.
The rest derivatives are `E=L d`, `H=L b+J`. In particular
`d=b=0` no longer solves the field equations if `curl J≠0`
in a stationary material frame.

### 2. The required change in work

Use `e=e₀+W`, `Θ=e_n`, `G_X=e_X` for each of A,B, at fixed
rest flux vectors. The [AT45 metric variation](AMT-ENTROPY-EXCHANGE.md#2-all-components-of-the-hilbert-current)
now gives

    T⁰⁰=e,    T⁰ⁱ=−(E×H)_i,
    S=(nΘ−e+d·E+b·H)I−sym(d⊗E+b⊗H)
      −2 dev sym(G_A A+G_B B).

In fact `ℒ_w=d·E−W`; the linear term invalidates use of
quadratic homogeneity for W. Both shape gradients are determined
by `δJ=2κ h δn ax[A,B]+κ h² ax([δA,B]+[A,δB])`. There is
no entropy production from A, which is purely transported.
In the [AT45 mobility](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation)
use the full G_B only, so `Q=−G_B:Z≥0`, `s Θ Dζ=Q`. The
time projection remains `−s Θ Dζ−G_B:Z=0` because `Dγ₀=0`.
With projected momentum balance the total symmetric current
therefore accounts for work and orbital torque. For a prescribed
motion the supporting force is its divergence, not necessarily a
potential force. The term linear in b has no definite sign alone;
the weak-field test is about the full energy and requires L
positive and Θ positive. No global lower bound is asserted.

### 3. Exact early-time shape jets

In an inertial initial rest chart, c one, prescribe the Eulerian
three-velocity for small right times

    v=t a+t² c₂,       a=grad φ,       c₂=grad ψ.

Use smooth spatial cutoffs on the potentials, and a smooth time
cutoff after the test. The resulting compact flow is timelike
and invertible for sufficiently small amplitudes on a fixed short
interval. Start from unit n, both shapes identity and zero field.
All expansions below are right derivatives on a smooth solution
with the imposed motion. Transform data and tetrad jointly for
other observers.

In a rotation-free rest triad,

    A=I+t² S+t³ T+O(t⁴),
    S=dev(∇a+a⊗a),     T=dev(2∇c₂/3+a⊗c₂+c₂⊗a),
    h=−t² H₀/2+O(t³),     H₀=div a+|a|².

Indeed the lab deformation gradient starts with `I+t²∇a/2+
t³∇c₂/3`, and converting to rest lengths multiplies on the
left by `I+v⊗v/2+O(t⁴)`. Determinant normalization removes the
trace. Label versus Eulerian evaluation changes these expressions
only from order four. The density formula is the proper one in
[AT46](AMT-ENTROPY-ONSET.md); shape production starts at order
four. Neither Lorentz correction has been dropped.

Through order four in the shape difference the unforced R1 rate
suffices:

    B−A=−t³ S/(3τ)+t⁴ [S/(12τ²)−T/(4τ)]+O(t⁵),
    [A,B]=t⁶ [S,T]/(12τ)+O(t⁷).

To check this, the common kinematic operator is order t on a
shape difference, transport of that difference likewise, and
the clock correction is order t². The linear relaxation is
`−(B−I)/τ` to order three in its rate. The first commutator
`[S,S]` vanishes and the next combines `1/3−1/4`. There is no
circular field assumption: initially `h=O(t²)`, `A−I,B−I=O(t²)`
so J is at least order eight. With zero initial field the
homogeneous principal curls driven by this polarization have no
lower-order field jets; the field terms in G_B cannot enter the
displayed shape rates. Equivalently one can determine the jets
recursively in time. Thus

    J=t¹⁰ J₁₀+O(t¹¹),     J₁₀=κ H₀² ax[S,T]/(48τ).

### 4. The central magnetic coefficient

Choose smooth compact potentials equal near the origin to

    φ=ε x²,        ψ=δ x³ y

with independent signed nonzero amplitudes. Then near zero
`H₀=2ε+O(|x_vec|²)`, `S₁₁−S₂₂=2ε+O(|x_vec|²)`, S is diagonal
and `T₁₂=2δ x²+O(|x_vec|⁴)`. Therefore

    J₁₀=κ ε³ δ x² ẑ/(3τ)+O(|x_vec|⁴).

Use lab fluxes for the curls. The vacuum part of the action is
frame independent and `L−I=O(t⁴)`. To leading boost order
`b_rest=b_lab+v×E_lab+O(|v|² |K|)`, so the added lab electric
displacement is `−J×v` to first order in v. Consequently

    H_lab=t¹⁰ J₁₀+O(t¹¹),
    d_lab=−t¹¹ curl J₁₀/11+O(t¹²),
    E_lab=t¹¹(−curl J₁₀/11+J₁₀×a)+O(t¹²).

These follow successively from `d_lab,t=−curl H_lab` and
`b_lab,t=curl E_lab` with no incoming field. Terms from the
boosted polarization have been kept even though the curl of
`J₁₀×a` vanishes at zero, since that product is cubic in position.
At the central worldline the material remains at rest. Thus

    b(t,0)=κ ε³ δ t¹² ẑ/(198τ)+O(t¹³).

The sign follows from `−curl curl(x² ẑ)=2 ẑ`. Reversing either
profile separately reverses the leading coefficient. κ zero
gives the homogeneous law. If the shapes remain diagonal in
one basis through the history then J is identically zero and
the zero field solves the curls. A local one-dimensional velocity
history along a fixed axis gives this latter control. The witness
measures curl generation, not a longitudinal displacement or a
prescribed magnetic entry.

### 5. Outstanding gates

The mixed finite-field estimate for [the previous action](AMT-ENTROPY-MARGIN.md)
does not automatically cover the two-shape polarization, including
its material Hessian and the altered constraints. This derivation
assumes smooth right jets; it gives no existence proof for the
new coupled equations. Generation of K still needs a physical
velocity and Clebsch lift to count as PP slip and rotation. There
is no assertion of a spontaneous localized object, natural
capture, source normalization or admissible campaign. Analytic
deduction after `d9c9d24`.
