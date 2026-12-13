# Independent audit of compact radiation and the single-pair test

## AT69 analytic freeze

Review [AT69](AMT-WEDGE-RADIATION.md), draft blob `de517c4`, on
oriented inertial slices of whole space. Try pure electric data,
vanishing moments and a purely decaying transform. Reconstruct both
signs with proper rotations alone and retain the self terms. Reject
if the inner translations can exhaust either signed moment, or if
the outer support argument needs the potential inside the original
field support. Check the luminal endpoint. Require a fixed-time
nonlinear estimate, gauge-independent comparison with the proposed
velocity, and a separate account of what actually stays separated
in [AT68](AMT-DIRECTION-HELICITY.md). Analytic only; no campaign.

## Verdict · free theorem passes; qualify the transfer

The two signs are signs of the **cross term**. One always gives
nonzero total helicity. The nonlinear conclusion holds for the
compact AT68 histories with separation understood at the source
coefficient level. Separation of every exact mechanical disturbance
or external reaction is not established.

### No invisible compact data

For a fixed real unit n write F(s), G(s) for the initial moments
of b and curl E with weight `exp(s n·x)`. Integration by parts
gives `G=−s n×Ê` in the same transform convention. The solenoidal
wave equation gives exponents `±|s|`. If no growing branch exists,
`G+sF` vanishes for positive s and `G−sF` for negative s. Both
are entire, so subtraction gives F identically zero and then G
zero. Vary n and use imaginary s: Fourier inversion kills b and
curl E. Divergence kills the remaining longitudinal electric mode
away from frequency zero and continuity settles zero. This catches
pure electric data too. Without the electric constraint a compact
gradient with b zero would defeat the claim. No finite list of
multipoles or analyticity of the spatial profiles was assumed.

### Sign and support checks

Take the oriented basis `e₁=P/|P|, e₂=n×e₁, e₃=n`. For `h=±1`
use `Q(e₁,e₂,e₃)=(h e₂,h e₁,−e₃)`. The plane swap and normal
flip give determinant +1. Write `B=B₁e₁+B₂e₂` at the selected
positive σ. In the translation integral set `z=x−Qy`; the weight
becomes `exp(σ n·x) exp(σ n·y)`. Since the transverse potential
moment is `n×B/σ`, the exact weighted cross integral is

    h (B₁²−B₂²)/σ.

Here `B₁=|P| exp(σt)+O(exp(−σt))` and `B₂=O(exp(−σt))`.
It is the leading direction, not the full moment at every time,
that the rotation exchanges. Proper rotations preserve self
helicity H. Curl reciprocity gives `2(H+C)` for the pair; choose
the sign of H if nonzero. No conservation of H is needed.

The cutoff potential can extend outside the original support.
Nonetheless `C=0` for `|z|>2(R+t)`: finite propagation confines
each b to its own radius `R+t` ball. On the second ball the first
potential is a gradient, whose integral against the second b
vanishes by solenoidality (enlarge the ball slightly). This uses
separating balls, not merely disjoint field sets, which could link.
It also proves the sharp failure at v=1.

For the inner ball, integrating E in time from a compact initial
potential costs at most linear growth in L² by energy conservation.
Thus the absolute weighted contribution divided by `exp(2σt)` is
`O_R((1+t)⁴ exp(−2σ(1−v)t))` at fixed σ. It tends to zero.
Both signs therefore occur in the allowed shell for each sufficiently
late t, generally at different translations. The quantifier is
each fixed speed bound below one, not simultaneous separation for
all speeds approaching one. Inner translations are mathematical
correlations only.

### What must survive in the actual solution

Fix the geometry and finite observation time before taking the
amplitude limit. For the **combined** preparation require the sum
at order j, no earlier field, and L² little-o errors at that order
in b and a potential. Cauchy–Schwarz then makes both mixed errors
and the error product `o(|ε|^(2j))`. Induction from zero suffices
if the electric error is `o(|ε|^j)` in time-L¹ spatial-L², not
just pointwise small at each time. No uniform late-time series or
derivatives of the individual Clebsch labels are needed.

The potential estimate matters. Dilate a smooth compact pair
`curl a=f` of nonzero helicity to `a_L=L⁻¹a(x/L)` and
`f_L=L⁻²f(x/L)`. Helicity stays fixed while `‖f_L‖₂` tends to
zero. A fixed common support ball excludes this failure and the
local inverse-curl bound in AT69 suffices there.

Also distinguish estimating helicity in one gauge from testing
every velocity with that curl. For compact actual b the difference
of potentials is a gradient on whole space and integration by parts
costs no boundary term. For noncompact actual b require vanishing
boundary pairing or, for example, both potentials in L² (Fourier
orthogonality of gradients and solenoidal fields). An L² expansion
of **one** potential alone does not justify dropping a surface term
for an unrestricted second velocity. With gauge equivalence and
the spatial identification, `R=λ dβ` gives `R∧dR=0` even chartwise
if R agrees on overlaps. A rotating projection alone supplies no
such spatial identity.

### AT68 scope

Restart the coefficient clock at drive end T, enlarging R to
include the emitted data and earlier preparation. The local fourth
order source uses disjoint first variations; the free pair then
adds. [AT57 §4](AMT-DIRECTION-EMISSION.md#4-what-holds-for-the-coupled-solution)
gives order-five errors at fixed time, hence order-nine helicity
error against a nonzero eighth-order term. The gradient launch
tests the bath curl. The [supported protocol](AMT-DIRECTION-STILL.md)
gives exact simultaneous rest and the projected test, but computes
the reaction from the combined trajectory. Its force need not be
the sum of two independently localized forces. Radiation can also
source higher-order material response outside the linear cones.
Neither fact changes the fourth-order calculation. Neither protocol
establishes a freely stationary receiver, observer-independent
spatial helicity, an admitted law or a persistent object.
