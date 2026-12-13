# Which perpendicularity still permits a compact radiating pulse?

## Freeze AT10

Replace [AT8](AMT-RADIATION-LIFT.md)'s strong slip–rotation
perpendicularity by the [PP 365](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L365)
slip–vorticity condition. Seek a compact leading free family in 3D
with bounded integrated instantaneous load, orthogonal Clebsch
gradients, exact induction and a reconstruction of rotational
velocity from the wedge without evolving a new physical variable.
Address the axis, chart periods, signal support and the distinction
between spatial inversion and a causal law. No physical admission.

## Result · a bounded wave returns, but a local load rate does not

The distinction is experimentally material to the model. Under
`e·b=0` a compact free packet can carry bounded integrated load
even when `e·r` is far from zero. In this family the entire spatial
wedge slice determines r. Nevertheless, even **identical open
patches** of the seven entries can have different immediate load
rates. Global reconstruction and a local Cauchy law are different
requirements.

### 1. A wave with no imposed rotational velocity at release

Use the [free pair, units and inertial bath of AT7](AMT-COMPACT-LIFT.md).
This is a constructed polarization control, not a discovery launch.
Fix a unit axis a and take smooth compact axisymmetric initial data

    r(0,x)=0,     e(0,x)=(a×x) F(|a×x|²,a·x),    b(0,x)=0,

with F nontrivial. Solve the ordinary vector wave for r with initial
rate e, and put `e=ṙ`, `b=curl r`. Initial divergence and its rate
vanish, so `div r=0` and the matched free pair follows exactly:
`ė=Δr=−curl b`, `ḃ=curl e`. All fields stay within the initial
support enlarged by light travel; in the chosen bath coordinates
the wave cone is η's. Joint boosts transport the axis, tetrad,
derivatives, slice and data. No nonlinear loaded cone is inferred.

Axial symmetry and odd reflection in a meridian plane preserve
the azimuthal polarization. In cylindrical coordinates `(ρ,θ,z)`
about a, for `ρ>0` write

    r=g θ̂,    e=g_t θ̂,    b=−g_z ρ̂ + (g_ρ+g/ρ) a,
    g_tt=g_ρρ+g_ρ/ρ+g_zz−g/ρ².

Thus slip is perpendicular to vorticity exactly. Slip is **not**
perpendicular to rotational velocity: at a point of nonzero
initial slip `e·r=t |e(0)|²+O(t³)`. In fact the same start
is excluded by [AT7's integrated condition](AMT-COMPACT-LIFT-REVIEW.md)
if velocity perpendicularity is maintained. This is a direct
discriminator between those readings, not a claim that the
[determinant calculation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L365)
imposes a universal dynamical constraint.

The local Clebsch representation is `l=ρg`, `β=θ`,
`r=l grad β`, with `grad l·grad β=0`. The angle has period
`2π`; no globally single-valued regular real β is asserted.
At the axis smooth azimuthal fields have `g=ρ G(ρ²,z,t)` by
rotational symmetry and smoothness. Thus the vector and its curl
extend smoothly, and circulation `2πρg` tends to zero. There is
no axial delta or excised physical material. This is a chart
limitation, and the velocity form of the [load ledger](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
is used even at critical points of l.

With zero other velocity channels the load coefficient is
`D=(|e|²+|r|²)/α³`. Its integral stays bounded for all time:
the free Maxwell norm controls e and the spherical means formula
for r bounds its magnitude by `C/t` on a shell of volume `O(t²)`
at late times, with zero elsewhere. Constants depend on the fixed
initial profile. This is boundedness, not constancy: at release

    α³ (∫D)″ = 2∫(|e(0)|²−|grad e(0)|²).

This follows by twice differentiating, using `ė(0)=r(0)=0`
and integrating by parts. Rescaling the initial spatial width
changes the sign. Maxwell conservation alone therefore does not
identify this load with the packet's conserved energy.

### 2. Whole-slice recovery versus local prediction

The axial component of b fixes g by

    ρ g(ρ,z,t) = ∫₀^ρ ρ′ b_z(ρ′,z,t) dρ′.

The integration constant is fixed by smoothness at the axis.
Equivalently this is Stokes' circulation identity. It is an
on-read reconstruction, not instantaneous radial transmission.
The wave solution itself is causal from the lifted data.

To test local prediction, now allow general compact initial r
of the same polarization. Take smooth axisymmetric cutoffs away
from the axis with a common annular plateau, and prescribe there

    g_±=±C/ρ,      g_t=H(ρ,z),      C≠0,

with common nonzero H on a smaller patch. Taper both data smoothly
to zero outside. Both signs are legitimate initial data for the
same free wave with the same orientation. In the plateau `b=0`,
so e,b,D and all their spatial derivatives agree. But

    α³ (Ḋ₊−Ḋ₋)=4 C H/ρ

there. Different circulation enclosed by that annulus is encoded
in b elsewhere, not in the local wedge. No rule using just the
seven leading entries on arbitrarily small neighbourhoods can
give both rates. The complete slices differ and this comparison
does not prove ambiguity for complete initial data.

**Both signs are reachable from the zero-r launches of §1.**
Fix T positive and choose a radial plateau away from the axis
with margin greater than T about the observation annulus. Launch
`g=0`, `g_t=f_±(z)/ρ` there, cutting off smoothly in ρ beyond
that margin. The radial operator on `1/ρ` vanishes, so by finite
propagation the observation patch has exactly

    g(T)= (1/(2ρ)) ∫_{z−T}^{z+T} f_±(w) dw,
    g_t(T)= [f_±(z−T)+f_±(z+T)]/(2ρ).

Choose a smooth compact F₀ equal to a nonzero constant h on
`[−2T,2T]` and a smooth bump B of unit integral supported in
`(−T/2,T/2)`. Set `f_±=F₀+(±2C−2Th)B`. For `|z|<T/2`
this gives the two signs and common `H=h/ρ` exactly. The
forcing history is not being fitted to a particle; these are
two manufactured rate controls. The histories differed inside
the backward light cone. If the leading snapshot were itself
complete local Cauchy data, the forward difference immediately
inside an identical patch would contradict local dependence.

With `r(0)=0` known, the signed r at a fixed point can instead be
recovered causally by integrating e in time. That uses history.
A solver retaining only a snapshot would need to prove how it
recovers the sign, carries independent rate data or restricts the
reachable family. The angular plateau uses a degenerate multiplier
gradient; it is not a counterexample on a regular nonzero-radius
chart. No extra field has been shown necessary. Nothing here supplies
the absent mechanical reaction, conserved joint stress or particle
formation. Analytic deduction after `3afd40b`.
