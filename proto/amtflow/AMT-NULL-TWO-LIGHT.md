# Can weak rigid binding hide arbitrarily close to light?

## Freeze AT243

For [AT238](AMT-NULL-TWO-SONIC.md) remove the fixed
speed gap to light in the upper drift range. Test
the constrained moving Maxwell energy against its
null kernel, retaining both clock reactions and the
longitudinal stress. Seek a uniform pointwise threshold
through light speed, including possible exact null
profiles. Check both actions. Finite work, no tail
ansatz. Analytic only.

## Result · no weak finite-work rigid light or near-light core

There is a single weak chart excluding all nonzero
smooth finite-work rigid translates for `3/4≤v≤1`
in both actions. Together with [AT238](AMT-NULL-TWO-SONIC.md)
this covers **every** speed from zero through light
for the original emitter at one pointwise threshold.
No uniform bound on total work or support is needed.

### 1. Use both stationary curls

Adopt AT238 notation: propagation along `n=e₁`,
`a_i=−v l_i`, `g_i=(l_i,t_i)`, `G=(E,b)` and
`F=G−hK`. Set `s²=|l|²+|t|²` and `d=sup |X|`
as there. Write N as a function of G and the clock
gradients after substitution. The optional AT235
subtraction affects neither `D=E+N_E` nor `H=b−N_b`.
The rigid equations are

    curl(E−v n×b)=0,      curl(H+v n×D)=0.

Indeed `curl(n×b)=−∂₁b` by the divergence constraint,
and likewise for D. By L² orthogonality to solenoidal
D and b respectively,

    ∫ (D·E+v n·(D×b))=∫ (b·H+v n·(D×b))=0.

These identities hold even at v one. Define

    P_v=|E|²+|b|²+2v n·(E×b),
    r²=|E−n×b|²+|n·b|²=P₁.

Then `P_v=v r²+(1−v)(|E|²+|b|²)`. A large
transverse null component need not be small relative
to this weight. A bound by an arbitrary small multiple
of total work would therefore be insufficient.

### 2. A second-order zero in the null distance

Put `u=r+s`. The pair `(n×b,b_T)` is exactly null,
and the distance of F to that pair is at most `C u`
since `|K|≤C s`. For `X_F=(I(F),J_F)` the two
quadratic invariants therefore satisfy

    |X_F|≤C d u,    |N|≤C d² u²,    |N_G|≤C d² u.

Here `N=|X_F|²/(1−W)`; the denominator is regular
on a fixed closed weak chart. A crucial additional
bound is

    |E·N_E+b·N_b| ≤ C d² u².

Indeed the G radial derivative of each invariant
is twice that invariant plus its F derivative on
`hK`, so is `O(d u)`. The radial derivative of W
is `O(d²)`. Similarly `|l·N_l|≤C d² u²` with G
held fixed: the wedge variation costs `C s`, and
the axis contribution to W costs `C d² s`. All
constants here are uniform for `3/4≤v≤1`; they can
be taken from the derivative suprema of K, the
quadratic invariants, W and the reciprocal denominator
on the fixed chart.

Adding the two stationary integral identities gives

    ∫ P_v = −∫ [(E−2v n×b)·N_E−b·N_b].

The bracket equals `−(E·N_E+b·N_b)+2(E−v n×b)·N_E`.
Since `|E−v n×b|²≤P_v` and `r²≤4P_v/3`,

    ∫ P_v ≤ C₁ d² ∫(P_v+s²).

This uses cancellation of the tangent derivative
along the null fields, not inversion of the symbol
at speed one.

### 3. Longitudinal stress supplies the complementary bound

In the [AT238 translation integral](AMT-NULL-TWO-SONIC.md#2-two-exact-zero-integrals)
the combination `b·H+v n·(D×b)` integrates to zero.
Also subtract the two stationary identities to get

    ∫ I(G)=−½ ∫ (E·N_E+b·N_b).

Thus the entire gauge contribution from L and its
longitudinal clock derivative is bounded in absolute
integral by `C d² ∫(P_v+s²)`, **before** the explicit
normal terms `−b₁H₁−D₁E₁`. These normal terms are
`−b₁²−E₁²` plus an error bounded by `C d² u²`
since both normal fields are controlled by r.
The optional [subtraction](AMT-NULL-TWO-SUBTRACTION.md)
and its l derivative cost at most `C d² s²` by
quartic vanishing. The pressure part from AT238 is

    (1−3v²)|l|²/2−|t|²/2+O(d s²)
          ≤ −11s²/32+C₂ d s².

Consequently with `C₂ d≤11/64` the exact zero
integral implies

    (11/64) ∫ s² ≤ C₃ d² ∫(P_v+s²).

For `(C₁+64 C₃/11)d²<1` both nonnegative integrals
must vanish. All bounds are on the original state
without replacing any small denominator or varying
the action with the speed.

### 4. The remaining light kernel

For v below one the conclusion is immediate. At one,
the clocks are at rest and `E=n×b`, `b₁=0`. Thus
F=G is null, the overlap efforts vanish, and `D=E`.
The two divergences imply that b is transversely
divergence-free and curl-free. Its Fourier transform
is supported on the longitudinal frequency line,
a set of measure zero, impossible for a nonzero
L² field. This is precisely where infinite transverse
plane waves differ from localized work.

The threshold for the original action is the smaller
of this one and AT238's with `v_*=3/4`. For the
subtracted variant no sonic exclusion is inferred.
Nor does rigid exclusion decide nonrigid high-speed
cores or a strong concentration. Drift is relative
to the bath; joint Lorentz transformations carry
the same rigid history and measurement apparatus.
Analytic deduction after `b4bbb2e`.
