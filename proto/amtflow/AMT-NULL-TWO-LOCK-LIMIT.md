# Does actual broad evolution track the focusing equation?

## Freeze AT257

Use the [AT250 law](AMT-NULL-TWO-LOCK.md) on the
gap time `S=ε²t`. Assume only uniform spatial bounds
on scaled state entries throughout a fixed slow
interval, not periodicity, a residual ansatz, slow
time derivatives or convergence of the mean field.
Test the [AT256 modulation](AMT-NULL-TWO-LOCK-MODULATION.md)
against exact parent histories. Seek a quantified
strong error on the relative mode, resolving acoustic
and fast phase errors on all of space. Identify
which failures of the assumed bounds remain open.
Analytic only.

## Result · conditional strong tracking with an order-ε error

The slow equation controls the actual relative
oscillation on a fixed slow interval **as long as**
the solution stays in a specified broad regularity
class. The argument does not require the acoustic
field to converge strongly, to lack free waves or
to follow the relative amplitude instantaneously.

### 1. State a spatial hypothesis, not an asymptotic expansion

Use [AT250](AMT-NULL-TWO-LOCK.md) in mass units,
`X=εx`, `S=ε²t`, and `θ=S/ε²`. In the canonical
G chart on `0≤S≤S₀` write

    π_χ=1+ε² B+ε J,      π_φ=1+ε² B−ε J,
    z=ε Z,     (g_χ+g_φ)/2=ε² L,     g_χ−g_φ=ε² ∇Z.

Here g are physical spatial clock gradients and
all displayed spatial operators on scaled functions
are in X. Assume a smooth compatible exact solution
with the following sum of spatial norms at most M
uniformly on this interval:

    ‖J‖_H⁶+‖Z‖_H⁷+‖B‖_H⁶+‖L‖_H⁶
          + ε⁻² ‖(D,b_G)‖_H⁶.

Take ε sufficiently small for M. No time regularity
uniform in ε is assumed. Define the actual rotating
amplitude and comparison evolution

    A=e^(iθ)(J−3i Z/2),
    a_S=i Δa/6+(5i/24)|a|²a.

For any smooth a with bounded H⁴ norm there,

    sup ‖A−a‖₂ ≤ C [‖A(0)−a(0)‖₂+ε],

where C depends only on M, S₀, the comparison
bound and the fixed regular law. This is a statement
on the entire three-dimensional slice.

### 2. Exact evolution with uniform remainders

The following dots mean physical mass-unit time
derivatives **on scaled entries** (`ε²∂S`).
As in [AT255](AMT-NULL-TWO-LOCK-CORE.md), the field
inverse gives `F=O(ε²)` in H⁶ and all overlap
efforts are `O(ε⁶)`. The mean inverse rate minus
one is `ε²(B−J²)/3+O(ε³)` by the pressure Taylor
expansion. The mean spatial current is `O(ε²)`;
its divergence gives the B bound below. The
relative spatial current difference is
`−ε²∇Z+O(ε³)`. Thus

    J̇=−3 Z/2+ε² ΔZ/2+O(ε³),
    Ż=2 J/3+ε²(−4 B J/3+14 J³/27)+O(ε³),
    ‖B_S‖_H⁵ ≤ C/ε,
    ∇(B−J²)=3 ε L_S+O(ε).

The last row follows from compatibility of the
common gradient: `ε⁴ L_S` is ε times the spatial
gradient of the mean rate. Each O term is bounded
in H⁵ by the indicated power times a chart constant
depending on M, via smooth composition and one
spatial derivative on the currents. No fast time
derivatives have been taken on a remainder.
Consequently

    A_S=e^(iθ)[ΔZ/2+2i B J−(7i/9)J³]+O_H⁵(ε).

In particular A_S is uniformly bounded in H⁵.

### 3. Remove two different kinds of fast term

Insert the exact identities
`J=Re(e^(−iθ)A)`, `Z=(i/3)(e^(−iθ)A−e^(iθ)Ā)`.
Holding A,B fixed in the algebra, the constant
harmonic in the last equation is

    i ΔA/6 + i B A − (7i/24)|A|² A.

Every other term is `e^(ijθ) C_j` with nonzero
integer j, and finitely many terms. The C_j have
bounded H³ norms and slow derivatives of size
`O(1/ε)` in H³ using §2, including the ΔA term.
Thus each oscillatory term is

    ∂S[ε² e^(ijθ) C_j/(ij)] + O_H³(ε).

This first step must precede any substitution for
B in oscillatory products.

For the remaining unmodulated B define the spatial
operator `P=Δ⁻¹ div` on R³, with the homogeneous
L⁶ representative. Since `‖∇P W‖₂≤‖W‖₂`,
`‖P W‖₆≤C_S ‖W‖₂`. Higher spatial derivatives
of P W of orders one to three are controlled by
`‖W‖_H²`. Applying P to the last compatibility row
gives exactly

    B=J²+3 ε ∂S P L+ε P R,

where R is bounded in H⁵. There is no additive
constant since both sides use the L⁶ representative.
This inverse is used to estimate histories, not to
advance the dynamics. In `i B A`, the product of
`P R` with A is bounded in H² by L⁶ times L³
and spatial product estimates. The derivative term is

    ∂S(3i ε A P L) − 3i ε A_S P L.

The bracket has H² norm `O(ε)` and the last term
does too. Finally `J²=|A|²/2+Re(e^(−2iθ) A²)/2`;
the nonconstant part times A has the same fast
primitive estimate as above. This second averaging
step gives exactly the positive focusing coefficient
`1/2−7/24=5/24`. No neglect of acoustic feedback or
uniform smallness of `B−|A|²/2` was invoked.

### 4. Stability of the corrected amplitude

Collecting the displayed primitives in C gives

    A_S=i ΔA/6+(5i/24)|A|² A+∂S C+E,
    sup (‖C‖_H²+‖E‖₂) ≤ C₀ ε.

For `A−C` the extra Laplacian of C costs `O(ε)`
in L² and the cubic substitution costs the same by
uniform L∞ bounds. The free Schrödinger group is
unitary in L²; the cubic difference on these bounded
states is Lipschitz there with constant bounded by
three times the squared maximum pointwise norm.
Duhamel and Gronwall on `[0,S₀]` prove §1. The
correction C is a proof device, not an extra field.

This controls both relative momentum and relative
value via one complex amplitude. It is not an
existence theorem up to `S₀/ε²` and gives no
uniform high-derivative bound after concentration.
If a parent perturbation leaves this chart, tracking
alone cannot distinguish radiation, gradient failure
or a different scale of motion. The dispersive
equation is an estimate in the stated bath variables,
not the physical front law; only the original local
system supplies the causal cone. Analytic deduction
after `96e7fb4`.
