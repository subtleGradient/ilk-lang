# Can independent electric and magnetic responses pay the circular load?

## Freeze AT126

After [AT125](AMT-OPTICAL-RESIDUAL-RADIAL.md) allow any
smooth density of φ and four independent squared norms of
d,b,π and ∇φ with the same cold normalization. Test saturated
circles with simultaneous slip, both parallel and perpendicular
to rotation. Vary curvature and slip derivatives independently,
matching the initial load rate. Compare the resulting cold
Hessian conditions with actual transverse characteristics.
Distinguish alignment-dependent energies and restrictions on
the release class. Analytic falsifier only, fixed rest bath.

## Result · a split survives the release and speed tests

Circulation forces the magnetic coefficient to be independent
of pure slip at the cold scalar state. But it does **not**
force the electric coefficient to be constant. Slowing the
two momentum variables together instead of all four entries
passes the second-time-derivative test for every sufficiently
weak transverse saturated release, with no derivative cutoff.
This is not yet preservation of the inequality.

### 1. Separate responses

In [AT123 units](AMT-OPTICAL-RESIDUAL.md) write

    D=|d|²/2, B=|b|²/2, P=π²/(2κ), U=κ|∇φ|²/2,
    (A,M,C,G)=(H_D,H_B,H_P,H_U),    H=H(φ,D,B,P,U).

All four derivatives are one at rest; `H_φ=0` there. Keep
`e=d`, `q=1−φ−2aD`, `a=α⁻³`. The canonical equations are

    r_t=A d,   b=curl r,   d_t=−curl(M b),
    φ_t=C π/κ,             π_t=−H_φ+κ div(G ∇φ).

The primitive is used to calculate circulation and need not be
stored if its initial choice and history are available. The
energy flux is `−AM d×b−CG π∇φ` by direct differentiation.
The normalized principal Hessian remains positive near zero,
so smooth small-entry data give local solutions as in AT123.
At release set `φ=a|r|²` and solve `Cπ/κ=2aA r·d` smoothly
near zero by the implicit function theorem.

### 2. Necessary identities on the pure slip axis

Use the [filled circle](AMT-OPTICAL-RESIDUAL-SIGN.md#4-why-a-gradient-cannot-pay-this-deficit)
at radius one, with `r=f(ρ)e_θ` near it, `f=F>0,f′=0,f″=K`.
Set `d=u(ρ)e_z` or `u(ρ)e_θ` there. Both are solenoidal;
the axial profile can be extended compactly by cutting off a
local azimuthal vector potential with radial primitive
`ρ⁻¹∫₁^ρ s u(s) ds` before taking curl. The azimuthal case
requires only an axisymmetric cutoff away from the axis.
Arbitrary finite K and `u′` at fixed values are available
by narrowing the perturbations as in AT124. The necessary
circle inequality is `φ≥a r_θ²` by Stokes even if r develops
other components. Equality and its first rate hold initially.
Thus the coefficient of each unrestricted signed jet in
`φ_tt−2a[(r_θ,t)²+F r_θ,tt]` must vanish.

For axial slip, π vanishes locally at release. At the circle
`∇φ=0`, so `φ_tt` contains no `u′`. But
`d_θ,t=∂ρ(M b_z)` there, with `b_z=F`. The coefficient
of `u′` in the inequality is `−2a F² A M_D u`. Hence
`M_D=0` for nonzero u there. Taking F to zero gives
`M(0,D,0,0,0)=1` for all small D. The coefficient of K
in the same inequality divided by `2aF` gives

    CG=A(M+F² M_B).

Indeed `φ_ρρ=2aF K` and `∂ρ b_z=K−F`. Thus `CG=AM`
on the pure slip axis.

For azimuthal slip `π=2aκ F A u/C`. Denote coefficients
of K by brackets. At fixed small u as F tends to zero,

    [π_t]=2aκ F G,       [d_θ,t]=M+O(F²),
    [B_t]=O(F²),   [U_t]=0,   [P_t]=O(F²).

Here `∇U=0`, but `∂ρ B=F(K−F)` can contribute to
`b_t=curl(A d)` through A and π. Thus `[b_t]=O(F)`
and contraction with b gains another F. The π derivative in space follows from
the smooth implicit equation. In particular
`[C_t]=C_D u M+O(F²)` and likewise for A. Dividing the
circle acceleration by `2aF` and taking the limit gives

    CG+(A/C) C_D u² M=(A+u² A_D)M.

Together the identities imply `A_D/A=C_D/C`, hence
`C=A` and `G=M=1` on this axis. Omitting the time
derivative of C would incorrectly exclude electric slowing.
For a normal parallel to d the transverse modes have speed
`√(AM)` and the scalar wave speed is `√(CG)`. These are
compatible modes of the canonical equations. The bound
requires `A≤(1−2aD)²`, hence `A_D≤−4a` at zero.

### 3. An explicit reciprocal control (OURS)

Put `Y=D+P`, `Z=Y+B+U` and take

    H=(1−φ)Z−2aY²,    M=G=1−φ,    A=C=M−4aY.

In the normalized momentum variables `(d,π/√κ)` the
Hessian is `A I−4a v⊗v` with v that same momentum vector.
In `(b,√κ ∇φ)` it is `M I`, with zero mixed block.
Require `M>12aY`. The symmetric principal matrix after
conjugation by the square root of this Hessian has only
off-diagonal blocks coupling the two groups (apart from the
zero φ row). The unit-normal curl and gradient maps have
norm at most one. Thus every speed satisfies

    |speed|≤√(AM)≤(A+M)/2=M−2aY≤q.

Baseline causality still needs `q≤1`. This is a rest-frame
support bound with the supplied axis and data boosted together,
not a derivation of recoil or of optical equality.

For `W=φ−a|r|²`, `L=∂t(A⁻¹∂t)−div(M∇)` the exact identity is

    LW=Z/κ−2aA|d|²+2aM|∇r|²
       +2aM r·∇div r−2a ((r·∇)r)·∇φ.

At any initially solenoidal saturated release with matched
rate, `W=W_t=0`, `|∇φ|≤2a|r||∇r|`, and therefore

    W_tt/A ≥ (1/(2κ)−2aA)|d|²
             +2a(1−3φ)|∇r|²+(B+P+U)/κ.

This is nonnegative for `κ≤1/(4a)` and `φ<1/3` in the
regular range, independently of curvature or slip derivatives.
It pays even the full chosen primitive at this order. The
bound does not settle nodes with zero acceleration. More
importantly `∂t div r=d·∇A` generally creates divergence.
No projection is licensed. The next test is whether the
nonlinear sign survives in a sector where this term vanishes
identically. Analytic deduction after `35cfbe5`.
