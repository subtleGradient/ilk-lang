# Can a different rotation lift the same measured slots?

## Freeze AT102

In [AT98](AMT-ROTATION-DEPOSIT.md) keep d,b and the actual
material axis but allow a different `R′=λ Dβ`, where D projects
spacetime gradients to the moving rest space. Require `R′·d=0`
and `Dλ×Dβ=b`. Test bracket generation by the two measured
spacelike directions for local compact potential drives. Allow
arbitrary temporal derivatives of both potentials and do not
assume integrable rest slices or a fixed load for R′. Compare
an integrable control. Analytic only.

## Result · some moving data have no such local lift, at any load

Even if the original rotational velocity is discarded, a smooth
single-pair replacement perpendicular to the measured slip
need not exist. The obstruction is in **spacetime**, not the
curl of projections taken as if moving rest planes were slices.
This is a test of one reading of [PP 103–122](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L103)
on the proposed [AT98](AMT-ROTATION-DEPOSIT.md) dynamics.

### 1. A necessary first integral

View the measured rest vectors d,b as spacetime vectors
orthogonal to u. If `Dλ×Dβ=b` is nonzero on a patch then
`b(β)=0`. If `λ Dβ·d=0`, also `d(β)=0`: the complement of
`λ=0` is dense there because an open zero set would kill
the wedge. Thus both directions annihilate β and so do their
Lie brackets. Wherever these span all four dimensions, β
is locally constant, impossible. This test uses no temporal
gauge for the potentials. For a C¹ first integral one may
also take the commutator of the two smooth flows: the leading
displacement divided by the squared step gives their bracket,
which therefore annihilates β. Repeat for the next bracket.

### 2. The fourth direction appears one order after the spatial ones

Use [AT101's two force orders](AMT-ROTATION-OBLIQUE.md),
`A=∇φ, P=∇z` locally, modifying φ below. Put

    c₀=α/[10τ(m+1)],   C=c₀ |dev(∇A+A⊗A)|²,
    G=∇C,    U=C A+G/6,    H=G×A.

For positive t use time coordinate `σ=log t`. If a spacelike
rest vector has lab spatial components a, its time component
in these coordinates is `(v/t)·a`. Thus the one-form

    θ=dσ−(v/t)·dx,     v/t=A+t P+O(t²)

annihilates both measured vectors. Rescale d by `7/(k t⁷)`
and b by `−168/(k t⁸)` to obtain vector fields X,Y.
Their lab spatial components are `U+O(t)` and `H+O(t)`:
the transformation of purely spatial components from a
rotation-free rest tetrad changes them relatively at order
`|v|²`. These expansions and the velocity jet hold with the
finite spatial derivatives used below and `∂σ=t∂t`, by
smooth Taylor comparison. Rescaling is only on `t>0`.

Put `Z=[X,Y]`, `W=[Y,Z]`. Their leading spatial components
are `Z₀=[U,H]`, `W₀=[H,Z₀]` with ordinary spatial brackets,
since leading coefficients are independent of σ. Because
both imposed coefficients are gradients,

    dθ=−t dσ∧(P·dx)+O(t²),
    θ(Z)=t L+O(t²),    L=(A·U)(P·H)−(A·H)(P·U).

Also `θ(W)=Y θ(Z)−dθ(Y,Z)=t M+O(t²)`, where

    M=H·∇L+(A·H)L+(A·H)(P·Z₀)−(A·Z₀)(P·H).

In particular M uses at most **first** spatial derivatives
of U,H and of the prescribed A,P. No subleading magnetic
coefficient is needed. This separates the spacetime twist
from the higher spatial derivative in W₀.

### 3. A fifth derivative selects a nonzero determinant

Use the smooth compact potential equal near the origin to

    φ=x+y²/2+y³/6+λ₅ y³ z²/(3! 2!).

Here λ₅ is a drive jet, not a Clebsch variable. At the
origin `A=e_x`, `P=e_z`, `G=g₁ e_y` with `g₁=2c₀/3`,
`C=2c₀/3`, `H=−g₁ e_z`, `U=C e_x+g₁ e_y/6`.
In particular `L=−C g₁≠0`. Varying λ₅ leaves U,H and
their first derivatives unchanged there. The strain at zero
is diagonal `diag(1,1,−2)/3`. Contracting with the new
Hessian gives the cubic change of C per unit λ₅,
`2c₀[(y z²/2)/3−2(y³/6)/3]`. Thus `δC_yzz=2c₀/3` and
`δC_yyy=−4c₀/3`; it drops out because each varying term
in W₀ has at least one z derivative. Write `q₁=δC_yzz`.
At zero the part of W₀ varying with this jet is

    δW₀=H_i U_j ∂ij(δG×A)−H_i H_j ∂ij(δG/6)
        =−g₁ (g₁/6) q₁ e_y−g₁² q₁ e_y/6
        =−g₁² q₁ e_y/3.

Here `∂yz δG=q₁ e_z`, `∂zz δG=q₁ e_y`; products involving
lower variations vanish. This is transverse to the span of
U,H in the sense `det(U,H,δW₀)≠0`.

In the coframe `(θ,dx,dy,dz)` the determinant of X,Y,Z,W is

    t [L det(U,H,W₀)−M det(U,H,Z₀)] + O(t²).

The bracketed coefficient has nonzero slope in λ₅, so all
but at most one choice work. In fact at λ₅ zero the leading
fields are independent of z with U planar and H vertical,
so Z₀ is vertical and W₀ zero. Thus **any nonzero λ₅**
works. Small positive times give an open set with four
independent directions, contradicting §1. This is stable
under small changes of the finite drive jets.

### 4. Scope and control

For constant u, constant spatial d along x and b along z,
`λ=x, β=y` give a valid local orthogonal lift; all measured
brackets vanish. This kinematic control is not a launched
solution. The moving obstruction permits arbitrary hidden
amplitude and cannot be removed by a sign choice, a temporal
extension of β or a different prescribed scalar load. Joint
boosts preserve bracket rank. Dropping `d·R′=0`, changing
the physical rest axis or separating the magnetic slot from
the projected wedge changes the problem. This is not an
exclusion of all readings of the printed spatial split.
Analytic deduction after `62c6f44`.
