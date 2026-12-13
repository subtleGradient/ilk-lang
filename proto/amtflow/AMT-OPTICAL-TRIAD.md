# Are three orthogonality-preserving probes enough to test the cone?

## Freeze AT25

Reduce [AT24](AMT-OPTICAL-COMMON.md) to perpendicular d,B at
fixed Q, with only one skew polarization in each of three principal
directions and no demand on scalar speed. Require tangent probes,
both propagation signs and explicit distinction from constrained
Clebsch perturbations. Test for variable speed despite the missing
open set, identify the minimal signed comparisons and check which
background data can be represented kinematically. No campaigns.

## Result · for the shifted target, even two directions suffice

On a two-parameter family of mutually perpendicular skew vectors
the tested Hamiltonian cannot give the shifted speed `Q−|d|²/α³`
even if the scalar wave may be slower. Require both signed speeds
for **one** polarization along the normal to the two vectors,
and the positive speed for one polarization along d. Adding the
third direction removes even a possible dependence on |B|.
The probes preserve `d·B=0` to first order. A separate lift law
can still forbid some probes.

### 1. Three invariant two-dimensional subspaces

Keep the primary parity and time-reversal convention of
[AT24](AMT-OPTICAL-COMMON.md#1-hamiltonian-and-discrete-symmetries).
At `P=grad Q=0` it separates the scalar principal block from the
skew block. No scalar speed equality is used. Use a right-handed
orthonormal spatial triad i,j,k in the bath and set

    d=x i,     B=y j,     x,y>0,     h(x,y)=H(Q,0,0,x i,y j).

The target is a coordinate speed in units of c on this rest
slice. Directions and probes transform jointly with the bath.
Work on an open rectangle of magnitudes at fixed Q; d,B need
not vary off the perpendicular set. Isotropy and parity allow
dependence on the two squared lengths and the square of their
dot product. Locally this follows by rotating to the two-vector
Gram data, then reflecting to reverse the pseudoscalar. At zero
dot product, the latter dependence contributes to the Hessian
only through the square of its first variation, annihilating
every tangent probe below.

For each normal the following pair of amplitude directions is
transverse to the normal and closed under the frozen projected
principal symbol. The entries of the column pair are the
directions of `δd,δB` respectively:

| normal | pair | Hessian on pair | signed speeds |
|---|---|---|---|
| k | i,j | `[[h_xx,h_xy],[h_xy,h_yy]]` | `−h_xy ± √(h_xx h_yy)` |
| i | k,j | `diag(h_x/x,h_yy)` | `±√[(h_x/x) h_yy]` |
| j | i,k | `diag(h_xx,h_y/y)` | `±√[h_xx (h_y/y)]` |

Indeed the length derivatives give radial second derivatives
and transverse curvatures `h_x/x,h_y/y`. The radial mixed
dyad acts only on the first pair. For normal k the signed curl
matrix on the two amplitudes swaps them with minus signs because
`k×j=−i`, `−k×i=−j`; the other two normals swap them with plus
signs. This checks the orientation in [AT17](AMT-OPTICAL-HESSIAN.md).
All three pairs have `δd·B+d·δB=0`, independently of the
amplitude ratio. Assume positive restricted Hessian on the pairs.

### 2. What each comparison measures

Matching the two k speeds to `±v(x,y)` requires `h_xy=0`,
so `h=f(x)+g(y)` on the rectangle. Matching the positive i
speed then requires `f″=f′/x`, since `g″>0`. Thus `f′=a x`
for a positive constant a and `v²=a g″(y)` is independent of
x. This already contradicts `v=Q−x²/α³>0` on any interval
of positive x. A common positive j speed gives `g′=b y` too,
leaving only a constant speed at fixed Q. No derivatives off
the perpendicular family were taken in that deduction.

The distinction between the two in-plane directions is real.
For the shifted target choose `g=y²/2`, `f′(0)=0`,
`f″(x)=(Q−x²/α³)²` on the positive-speed interval starting at
zero. This defines a smooth isotropic energy in the lengths.
It passes k and j, both signs, whereas the i speed squared
is the average of `f″` from zero to x, strictly above the
target. Conversely i alone can be matched by `g=y²/2`,
`f′=x(Q−x²/α³)²` near zero where `f″>0`. The signed k test
separates an off-diagonal drift from a speed change. This
establishes the sufficiency of the indicated comparisons, not
a minimum among all conceivable experiments.

### 3. Kinematic access is not dynamical admission

For the identification `e=d`, `b=B` on an initial `P=0`
slice with no other velocities, one can attain independent x,y
at fixed `Q=1−|r|²/α³`. On a cylindrical patch away from its
axis set

    r=m θ̂,    l=mρ,    β=θ,    B=(m/ρ) ẑ,
    d=(C/ρ) ρ̂,     q=1−(m²+|d|²)/α³.

Take `m>0` fixed, `m²<α³`, choose the radius and C to set
the two magnitudes with `q>0`. Both vectors are solenoidal.
The gradients of l and β are orthogonal and d is perpendicular
to both r and B. In the canonical shift B=b when P vanishes
on the slice. These are spatial data only: if physical slip
is the variational electric field instead, a new matching
test is required. No scale rate or global history is inferred.

Even these initial values do not imply freedom of every
perturbation. For example, impose also fixed rotational norm,
`B=curl r` on the perturbation and no other loads. On this
particular lift `r` is parallel to k. For a plane perturbation
along i, producing `δB` along j requires a k component of δr
in the frozen curl symbol, contrary to `r·δr=0`. The full shift
can also contribute through `grad δP` if the scalar is perturbed.
Thus the probe result tests a specific two-polarization optical
capability of the canonical system. Rejecting the probes means
specifying which constraints replace that capability and how
they propagate. This is not a no-go for every restricted lift.
Analytic deduction after `2ddc985`.
