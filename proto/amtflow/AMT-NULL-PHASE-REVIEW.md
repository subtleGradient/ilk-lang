# Independent review of the periodic pump

## Analytic freeze · AT193

Review [AT193](AMT-NULL-PHASE.md) as read (worktree blob
`8d5df53bba24ea3ba9543f3a61f8202c79818955`, base `2fd0336`).
Exact identities and one-sided inequalities on its stated domain only.
This is an OURS action audit under [relativistic admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md), not solver or AMT admission.

1. Localize arbitrary shifts. Check the signed slice charges against
   the scalar and closed-field equations, including the broken direction,
   discrete shifts and a constant coefficient control.
2. Reconstruct the laboratory work from stress and charge with arbitrary
   boost direction. Test the claimed constants including unbounded rapidity,
   vanishing field and equality at fixed charge.
3. Check both orders of release (time and drive), phase-node suppression,
   and what the finite detector inherits.
4. Linearize independently on static tilt. Check the signed exchange,
   constraint, cell boundaries and null space; compare a constant slope.

Any sign mismatch, missing reaction, uncontrolled limit or growing mode
within scope defeats the corresponding claim. No numerical or physical run.

## Result · passes within scope

The frozen blob is the one committed in `21abf48`. The tilt norm controls
derivatives of the relative clock, not its constant value. The energy
floor is relative to the resting exterior at its common charge.

### 1. Which shifts still pay for work?

Use [AT181 conventions](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction).
For a constant direction `r=(p,c,s)` in `(φ,χ,σ)` put `w=s−p`,
`z=c−(p+s)/2`. Localize the shift by multiplying r by a test function.
The coefficient of its exterior derivative (wedged on the left) is

    Q_r = ι_(Σ r_i j_i) vol − p f F∧dY + w f F∧dφ,
    exterior derivative of Q_r = −z f′ F∧dφ∧dY.

Indeed the raw divergence is `f′ F` wedged with
`p dX∧dY − (s−p) dX∧dφ − z dφ∧dY`; closure cancels the first two
terms against the improvements. On a lab slice `F∧du` pulls back to
`−b·∇u` times spatial volume. Thus the common density **adds**
`f b·∇Y`, while `(0,1/2,1)` **subtracts** `f b·∇φ` from its raw density.
The four-form contributes no Hilbert stress. This fixes the minus sign
in the relative energy independently of the tilt calculation.

For a finite translation the target coefficient changes by
`−[f(X+z)−f(X)] dφ∧dY`. Its target derivative must vanish even for
symmetry up to a boundary term (vary the gauge potential). For this sine
that requires `z` an integer multiple of `2πa/|κ|`. A constant coefficient
instead gives only a boundary, and an affine f allows every translation.
The old parity plus χ,σ exchange fails because it changes X generically.
There is still parity combined with a half-period translation: the two
signs cancel. This maps the chosen exterior phase to a different one.

The extra local datum in a gradient formulation is X modulo period,
with spatial compatibility fixed by the three gradients. Its rate equation
propagates that compatibility. The source `f′ J` is conserved because
`J·∂X=0`; all reciprocal forces acquire the same multiplier. No new
propagating principal block or change to [AT181's cone](AMT-NULL-PUMP.md#3-all-principal-modes)
results. This does not derive PP dynamics.

### 2. Exact work for an arbitrary laboratory slice

Write `s` now for a proper rate. From the [matched pressure](AMT-NULL-EXCEPTIONAL.md)
put `m=2P′=1/√(3−2s²)`. Subtracting the unit-rate charge from the
clock energy and removing the rest constant gives

    m sγ(sγ−1) − P(s²) + P(1)
      = ∫₁ˢ (r−1) (r m(r))′ dr + m |g|² [1−1/(s(γ+1))].

The derivative is `3m³>2` and the spatial coefficient is at least
`(1−1/(2√0.9))/√1.2 > 0.43`, including the limit at zero velocity.

In the φ tetrad let the lab time row be `γ(1,vᵀ)`, `u=|v|`,
`P_vec=E×b`. Insert the [field efforts and stress](AMT-NULL-OVERLAP.md)
and [axis current](AMT-NULL-CLOCK.md). After subtracting `(A−C)` times
Maxwell stress the isotropic spatial remainder is
`I+Ct−BJ−(A−C)I=C(I−t)`; the dyadic remainder is `−2C E⊗E`.
The energy remainder is `C(t+2W+I)` and the symmetric flux remainder
is `−2C P_vec`. Contract twice for energy but only once for the
extra current `(0,−2C P_vec/s₁)`. The exact field tangent is

    (A−C) W_lab + C γ² [
      t(1−u²) + 2W + (1+u²)I − 2(v·E)²
      − (4−2/(γ s₁)) v·P_vec ].

This gives a single bound through arbitrarily large rapidity. The three
terms starting at `2W` sum to at least `(1−u²)(2W+I)≥0` since
`|E|²=W+I`. The last costs at most `4uW`. Use
`4u≤(1−u²)+5u²` by `(2u−1)²≥0` and `t≥W`.
The entire loss below the Maxwell multiple is at most

    5 C W γ² u² ≤ 5 |g₁|²/(225·16·0.9) < 0.002 |g₁|²

for nonzero boost, zero loss at rest. No smallness of `W_lab` was used.
For a null field `C=0` and the field tangent is exactly Maxwell.
With `A−C>0.8` this verifies the stated weaker constants. Since
`|∇Y|≤√2 G`, the improvement costs at most `a(W_lab+G²)`.
At zero integrated common charge difference, conservation therefore
bounds actual excess energy on any support size. Equality forces every
rate to one, every spatial gradient and field to zero, leaving offsets
subject to boundary conditions. This comparison neither minimizes at
arbitrary prescribed charge nor keeps evolution inside the domain.

### 3. Mechanical release

For the [rate launch](AMT-NULL-PUMP.md#4-exact-release-from-coincident-clock-slices)
call the profiles U,V and initial phase X₀. Compatibility gives
`X=X₀+δT(U−V/2)+O(T²)`. The repeated background time forms force
`J_sp=−δ²T² ∇U×∇V+O(T³)`. Hence

    E = f′(X₀) δ² T³ ∇U×∇V / 3 + O(T⁴)

at fixed drive: induction delays b one order and the cold electric
inverse is identity. At fixed detector time instead, the smooth
small-data expansion gives `X−X₀=O(δ)` by integrating the rates.
At zero offset the slope correction is quadratic in δ and multiplies
an already quadratic current. Thus the [AT182 detector](AMT-NULL-RADIATION.md#3-return-to-one-finite-nonlinear-detector)
retains its field error `O(|δ|³)` and outward flux error `O(|δ|⁵)`
for fixed a, κ and window. At a cosine zero the quadratic field vanishes;
this does not exclude higher orders. No uniform long-time estimate follows.

### 4. Static tilt

On [AT188's background](AMT-NULL-TILT.md#1-linearize-a-genuine-background)
put `h=f(gx)`. Only the variation of `dY` survives in the gauge wedge
`dφ∧dX∧dY`; only δF survives in the scalar forcing. Thus the additions
to `E_t` and `3y_tt−Δy` are `∇h×∇y` and `−2∇h·b`.
The former is a curl, preserving Gauss. The free quadratic energy
derivative integrates to

    ∫ [ E·curl(h∇y) − y_t ∇h·b ]
      = ∫ h [ b_t·∇y + b·∇y_t ],

using closure. This is exactly the derivative of the subtracted work.
The identity extends by energy completion or cell integration with real
Bloch momentum (take the real Hermitian pairing; opposite faces cancel).
Completing the square leaves

    |E|²/2 + 3|y_t|²/4 + |b−h∇y|²/2 + (1/4−h²/2)|∇y|².

The last coefficient is at least `7/32`. An exponentially growing
mode would have zero norm, hence zero time derivative as well. On a
periodic cell `y=c₀+c₁t` with zero field is allowed: no bound on the
undifferentiated mean is implied. For affine h on the line the square
estimate loses positivity and h is not periodic on a cell; the transverse
constant-slope determinant `k²(k²−2h′²)/3` can indeed be negative.
The exclusion concerns linear growth rates on this static background,
not nonlinear stability or time-dependent tilts.
