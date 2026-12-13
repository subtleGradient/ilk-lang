# Is the rotating sheet an energy minimum at fixed phase charge?

## Analytic freeze

Use [AT82](AMT-ROTATION-SLAB.md), positive frequency on its entire
open branch, fixed `a=α⁻³`, and [AT64](AMT-ROTATION-MASS.md) in the
given inertial bath. Allow arbitrary transverse `(r,d)` depending on
`(t,z)` only, `b=curl r`, `p=0`, decaying at infinity. No additional
polarization constraint on perturbations. Work per unit area.

Derive the signed rotation generator and conserved charge Q. Test the
second variation of `E−ωQ` before and after imposing `δQ=0`, removing
only translation and phase. Count negative and neutral directions,
check the vacuum gap, and determine `dQ/dω` from the exact quadrature.
Require strict constrained coercivity in `H¹ × L²` for an energetic
pass. Report zeros or uncontrolled signs separately; a negative test
direction alone does not prove dynamical growth. Check the near-gap
limit independently against the slope sign. State the regularity and
domain needed to pass from the Hessian to evolution.

Exact analysis only. This is a mathematical test of OURS under the
[admission rule](../../.tasks/task-shatter-relativity.md), with the
[source distinctions](RELATIVITY.md) intact. No physical launch,
mechanical perturbations, longitudinal or transverse spatial modulation,
or finite-total-energy extension.

## Result · constrained minimum throughout `20/27 < ω² < 1`

There is one downhill direction in the rotating frame. Fixing charge
removes it. The only zero modes left are the location of the sheet
and the angle of its polarization. This gives a uniform-in-time
energy bound for linearized motion modulo those modes, and a conditional
nonlinear bound. It does not prove global smooth evolution.

### The charge is already in the canonical pair

Write `Jv=ẑ×v` in the transverse plane, prime for `∂z`. The sector
is invariant: `b=Jr′`, `p=0`, and the equations reduce exactly to

    r_t=g d,     d_t=(g r′)′−g r,      g=1−a(|r|²+|r′|²+|d|²).
    E=∫ (1−g²)/(4a) dz,                Q=∫ d·Jr dz.

The canonical vector field of Q is `(Jr,Jd)`; directly,
`∂t(d·Jr)=(g r′·Jr)′`. Energy and charge are conserved with no
end flux. Rotating both variables back by `exp(−ωtJ)` gives Hamiltonian
`S=E−ωQ`. Its critical point is `U=(R e₁,D e₂)` from AT82, `e₂=Je₁`.
This symmetry acts on the physical transverse components. No extra
material charge or independent phase field was assumed.

### Count before imposing charge

Set `δr=(u,v)`, `δd=(s,h)`. The full second derivative (no half)
splits into two forms:

    L₊ = ∫ g(u′²+u²+h²)−2a(Ru+R′u′+Dh)²−2ωuh dz,
    L₋ = ∫ g(v′²+v²+s²)+2ωvs dz.

In the minus block complete the square `g(s+ωv/g)²`. The remaining
scalar operator is `−∂z g ∂z + g−ω²/g`; it annihilates the positive
R. In the plus block put `B=g−2aD²`, `T=Ru+R′u′`. The square is
`B[h−(ωu+2aDT)/B]²`, leaving

    ∫ g(u′²+u²)−2aT²−(ωu+2aDT)²/B dz.

Here `B≥3g_*−2>0` by the AT64 density Hessian. The scalar leading
coefficient `g−2agR′²/B` has the same lower bound by minimization
over h with `u=0`. Integrate the mixed `uu′` term by parts. Translation
of the critical point shows that `R′` solves this scalar zero equation
with minimizing `h=D′`. It has precisely one node.

Both scalar operators approach `−∂z²+1−ω²` exponentially at infinity;
the essential threshold is strictly positive (equivalently bracket
the two tails by constant forms and use compactness on the interior).
One-dimensional Sturm oscillation therefore gives zero negatives
in the minus block and one in the plus, each with simple zero.
The square completions are bounded invertible triangular changes on
`H¹ × L²`. Hence the full Hessian L has index one and kernel
`span{U′,JU}`. Off the negative and null spaces there is an energy
norm gap: the scalar positive spectral gap controls `L²`, ellipticity
then controls the derivative, and the squares control the shifted
momenta. Equivalently L as a form in the energy Hilbert metric is
positive coercive up to finite rank.

### Charge slope without differencing a moving turning point

Put `y=ω²`, `k=√(1−y)`. From AT82, `W/Y=(f(g)−y)/g²`. Both halves
of the sheet give

    Q=ω∫[g_*,1] (−Y′(g))/√(f(g)−y) dg
     =ω I(y)/(8a),    I(y)=∫[y,1] H(x)/√(x−y) dx,
    x=f(g),           H(x)=(3g−1)²/g³.

Here H denotes a quadrature weight only. It increases to 4:

    H′(x)=3(1−g)(3g−1)³/[2g⁵(3g²−1)].

Translate the integration variable by y before differentiating:

    I ≤ 8k,     I′=−4/k+2k∫[0,1] H′(y+k²t²) dt,
    8a k dQ/dω = k I + 2y k I′.

The positive integral matters. To bound it put `δ=1−x≤7/27`.
On the entire interval,

    H′(x) ≤ (729/64) δ/(14/9−5δ).

An algebraic certificate: substitute `g=(2+w)/(3+w)`, `w≥0`.
Multiply `(729/64)δ−(14/9−5δ)H′` by
`192(3+w)²(3+2w)(2+w)⁵(3+6w+2w²)`. The coefficients in ascending
powers of w are

    0, 524880, 1714608, 2443608, 2049462, 1154979,
    461934, 127188, 21228, 1580.

The majorant increases with δ. Taking `δ≤(7/27)(1−t²)` bounds
the integral by

    (729/64) ∫[0,1] (1−t²)/(1+5t²) dt
      = (729/64)[(6/5) atan(√5)/√5−1/5] < 5.

For the last step use `atan(√5)=π/2−atan(1/√5)`,
`atan u > u−u³/3` for positive u and `π/(2√5)<5/7`.
Consequently

    8a k dQ/dω < 8(1−y)−8y+20y(1−y)
               = 8+4y−20y² ≤ −8/729 < 0.

As a separate endpoint check, rescale `R= k A(kz)/√(2a)`.
The first integral gives `A_peak→1` and `A_ξ²→A²(1−A²)`
at leading order (`ξ=kz`), hence the limiting profile is `sech ξ`.
More explicitly, writing `u=R/R_peak` on the decreasing half,
`R′²/R²=k²(1−u²)[1+O(k²)]` uniformly by factoring the simple
zero of `f(g)−f(g_*)` and using smooth invertibility of Y near 1.
Thus `Q∼(k/a)∫[0,1] u/√(1−u²) du=k/a`. The factored correction
is smooth in `k²` up to both ends, giving `dQ/dω∼−ω/(ak)`.

### What the slope buys

Differentiate the critical point along the branch at fixed a:

    L ∂ωU = Q′(U),      L[∂ωU,∂ωU] = dQ/dω < 0.

The derivative is in the energy space by smooth peak inversion and
the exponential tail (differentiation costs at most a linear factor
in distance locally in ω). The charge tangent
`∫(Du+Rh) dz=0` is exactly the L-orthogonal complement of this
negative line. Splitting off that line exhausts the index and leaves
only the original kernel. The finite-codimension restriction retains
the gap modulo the kernel. This proves the frozen coercivity test.

For perturbations of either charge, add `C(Q−Q(U))²/2` to S with
`C>−1/(dQ/dω)`. This is a conserved comparison functional, not a
change to the equations. Its Hessian is positive modulo the same
two modes by the line splitting above. The linearized flow conserves
that quadratic form since it conserves both the S Hessian and the
linear charge. Thus distance to the kernel stays bounded by a fixed
multiple of its initial value; phase drift itself need not be bounded.

For smooth nonlinear solutions choose the nearby translated and
rotated U by orthogonality to its two independent modes. In that
slice, with `η=(δr,δd)` and `X=(δr,δr′,δd)`, the energy Taylor
remainder is bounded by
`const (‖X‖∞+‖X‖∞²) ‖η‖²_{H¹ × L²}` by the polynomial density.
The charge penalty contributes only cubic and quartic remainders in
the energy norm. Consequently the conserved difference controls
squared distance to the orbit while the solution remains in a
sufficiently small pointwise tube in X. Constants depend on the
member of the branch. Energy distance alone does not keep `r′` or d
pointwise small or ensure continuation in `g>2/3`. Neither global
nonlinear regularity nor stability against perturbations outside
this sector follows. Analytic deduction after `021eda2`.
