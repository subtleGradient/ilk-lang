# Can a cold compact motion store an arbitrarily large reference distortion?

## Freeze AT51

Use [AT47](AMT-ENTROPY-COMMUTATOR.md) with a prescribed smooth
volume-preserving compact spatial flow executed over a long bath
time. Seek arbitrary fixed finite reference distortion on a ball
with all other variables uniformly close to reference. Require
an actual estimate of the forced Maxwell and relaxing shape system
without assuming zero field, handling the derivative in curl J
and the proper clock. Check stress support, energy and the loaded
margin during preparation. Do not assume bounds uniform in the
final distortion. Analytic only.

## Result · large compatible A at arbitrarily small excess work

For **each fixed** compact volume-preserving deformation generated
as below, a sufficiently slow controlled realization remains close
to the reference in velocity, proper entropy density, relaxing shape
and gauge fields. The original material shape can nevertheless be
arbitrarily large. In particular there is no uniform bound on that
shape from these small quantities and net work alone. The terminal
state in this construction need not itself violate the signal cone.

### 1. Geometry and norms

Let `V(σ,x)` be a smooth spatially compact divergence-free velocity
on `0≤σ≤1`, zero near the temporal ends. Prescribe bath velocity
`v(t,x)=ε V(εt,x)` for `0≤t≤1/ε`. This is a particular motion,
not an incompressibility constraint on the equations. Its spatial
map at slow time σ is independent of ε. Take ε positive small so
`Γ=(1−|v|²)^(−1/2)` is regular. The lab Jacobian is one, thus
`s=1/Γ` and `n=sζ` with initial specific entropy ζ one. Use
smooth rotation-free material triads. The physical rest stretch
includes the boost in the direction of motion.

Fix integer `k≥4`. All big-O estimates below are in spatial `H^k`
of deviations on all space unless otherwise stated. Constants can
depend on k, V, the physical coefficients and the entire finite
deformation. Then `s−1=O(ε²)`, `A−I=O(1)` with eigenvalues
bounded away from zero and infinity, and `D₀ A=O(ε)`, where
`D₀=∂t+v·∇` and `D_proper=Γ D₀`. These estimates follow by
differentiating the fixed smooth map and its inverse; its support
is in a fixed ball. The spatial velocity gradient in the material
frame and the triad rotation rate are `O(ε)` as well. No smallness
of A itself is used.

### 2. Remove the apparent loss of a derivative

Use [AT47's full action](AMT-ENTROPY-COMMUTATOR.md) with the motion
prescribed and projected momentum supplied by a force. Write
`X=(d,b)` for the lab displacement and magnetic flux. In the lab
the physical electric and magnetic derivatives are

    (E,H)=M X+j.

This is an affine relation: the action at fixed material state is
quadratic plus linear in the two-form. The electric Legendre map
is invertible near rest, M is the symmetric Hessian of that lab
Legendre transform, and j is a smooth linear image of the boosted
polarization J. The vacuum term is independent of v. With
`C=log B`, `h=n−1`, the coefficient deviations `M−I` vanish
quadratically in `(h,C)` and `j` vanishes cubically, since
`J=κ h² ax[A,B−I]`. This order holds also for smooth bounded A.

Use as field variables the **transported efforts**

    Y=(E−v×b,H+v×d)=S X+j,
    S=M+[0,−v× ; v×,0].

The added block is symmetric. Write
`𝒞(Y)=(−curl Y₂,curl Y₁)` and
`P_v f=(f·∇)v−f div v` on each flux. The exact equations are

    D₀ X=𝒞(Y)+P_v X,
    S⁻¹ D₀ Y=𝒞(Y)+S⁻¹[(D₀ S) X+D₀ j]+P_v X.

These signs follow by expanding `curl(v×f)`. Off constraint
the first row is the lab curl equation with `−v div f` added
to each time derivative; each divergence obeys a homogeneous
continuity equation and remains zero. The second row is simply
the first in Y variables. Crucially the derivatives of S and j
are **material** derivatives. The shape and entropy equations
express them algebraically in the state and prescribed motion;
there is no uncontrolled `∇C` or `∇ζ` on the right. The
principal matrices in the Y row are symmetric with positive
time matrix `S⁻¹` near rest. The other unknowns obey transport
ODEs with no derivatives of Y. This yields a local symmetric
hyperbolic prescribed-motion problem, including nonzero J.

### 3. Close the long interval

Start with `C=0`, `ζ=1`, `Y=0`. Bootstrap bounds
`‖C‖≤M₁ ε`, `‖ζ−1‖≤M₂ ε`, `‖Y‖≤M₃ ε²` with fixed large
constants in that order. Statements with subscript M may depend
on all three. `H^k` products and smooth compositions are bounded
on this range. The inverse gives `X=O_M(ε²)`. From the exact
[mobility and entropy rates](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation)
with the full B derivative of W,

    D₀ C+C/τ = O_V(ε)+O_M(ε²),
    D₀ ζ = O_{V,M₁}(ε²)+O_M(ε³).

Indeed the first kinematic forcing at C zero is twice the
trace-free strain rate. Its C-dependent remainder is `O_M(ε²)`.
The zero-field logarithmic relaxation has linear part `−C/τ`;
the clock correction costs two additional powers. The field
contribution to the shape force is bounded by a constant times
`(‖h‖+‖C‖)F²+‖h‖²F` where `F=‖X‖+‖v‖ ‖J‖=O_M(ε²)`.
The [independent audit](AMT-REFERENCE-PREPARE-REVIEW.md) corrects
the estimate at `60a6f42`: the boost of the polarization offsets
the electric field even at zero lab flux. Production is
quadratic in the resulting deviator, with `s,Θ` bounded away
from zero. Integrating along the prescribed smooth flow, whose
composition operators are uniformly bounded for the fixed slow
interval, the damped convolution has norm bounded by a constant
times τ, while entropy accumulates over `1/ε`. Choose M₁ and
then M₂ strictly larger than twice the respective leading bounds.

Next `D₀ C=O_M(ε)`, `D₀ h=O_M(ε²)` and `D₀ v=O_V(ε²)`.
Consequently

    S−I=O_V(ε)+O_M(ε²),   D₀ S=O_M(ε²),
    D₀ j=O_{V,M₁,M₂}(ε³)+O_M(ε⁴).

For the last line the leading term is at most order `h² D₀ C`
times a bounded coefficient; the leading bound is independent
of M₃. In the symmetric Y energy summed over derivatives through
k, equivalently the norm `N²=Σ∫∂^βY·S⁻¹∂^βY`, one obtains

    dN/dt ≤ [C_V ε+C_M ε²]N + C_{V,M₁,M₂} ε³+C_M ε⁴.

To see the derivative count, differentiate `D₀Y=S𝒞(Y)+...`
and pair with `S⁻¹∂^βY`. The top curl terms cancel by integration
by parts. The commutators are bounded by
`const(‖S−I‖+‖v‖)‖Y‖` using `H^k⊂W^{1,∞}`; the weight
derivative uses `D₀ S`. The `P_v` term has a prescribed smooth
gradient and its inhomogeneous part costs `O_M(ε⁴)`. The norm
inequality can be read in integral form at N zero. Gronwall over
`1/ε` now permits M₃ strictly larger than twice the resulting
leading constant. Taking ε sufficiently small **after** all three
choices improves the bootstrap. Local continuation for the
prescribed system gives smooth evolution through the interval.

This proves `X=O(ε²)`, `B−I,n−1=O(ε)` without setting the
polarization to zero. The support of the fields and induced rates
is finite at each finite time by the symmetric system, with cold
exterior. Nothing here requires bounded spatial support uniform
in ε. The [full frozen cone test](AMT-ENTROPY-COMMUTATOR-MARGIN.md)
is applicable for sufficiently small ε **if** its bounded-A estimate
holds; it is separate from existence with prescribed motion.

### 4. Access and cost

Choose any symmetric trace-free matrix D. Inside a sufficiently
large ball realize `V=g′(σ)D x` with g increasing from zero to
one. For a compact extension take the curl of
`−g′ ζ_cut x×(D x)/3`, cutting off outside that ball. All labels
in a prescribed smaller final ball have their full paths inside
the affine region if the original ball is sufficiently large,
since `exp(gD)` and its inverse are uniformly bounded for fixed D.
At final rest there `A=exp(2D)` exactly. For example take
`D=diag(log t,−log t,0)/2`. No cavity or large density change
is needed. This is a controlled deformation, not a generic launch.

With the supporting force `div T_total`, the time projection
vanishes in the material frame by AT47. At final rest `s=1`;
entropy increment has L¹ norm `O(ε)` by integrating the L²
squared shape-force estimate over the interval and using the
unit lab Jacobian. Shape energy is `O(ε²)` in L¹ and the field
energy and polarization pairing are `O(ε⁴)` or smaller by
Cauchy–Schwarz. The net bath work, equal to the integrated final
energy deviation, is therefore `O(ε)`. Gross effort, preparation
duration and accumulated distortion are not bounded by this cost.
Only the controlled force is supplied; no direct heat or gauge
source is used.

This rules out bounding reference distortion solely by small
net work or the small instantaneous elastic and field amplitudes.
It does not establish uniform causality as D varies, a free
solution after release, or failure under an actual second load.
Analytic deduction after `57337d1`.
