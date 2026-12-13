# Can slow material creep reach the reference-distortion failure?

## Freeze AT50

Challenge the [AT47 margin counterexample](AMT-ENTROPY-COMMUTATOR-MARGIN.md#4-control-relaxed-b-does-not-bound-a)
with exact timelike prescribed motion from the initially cold state.
Test whether reference distortion can accumulate while elastic shape,
entropy density, heat production and field remain near reference.
Check the local force, compatibility and first failed domain; separate
an interior constitutive history from a compact globally admissible
drive. No simulation.

## Result · an exact local path to failure, with a radial shell obstruction

The incompatible symbol can be approached by arbitrarily slow
radial motion on an annulus starting from cold material. It is
not necessary to prepare a special natural metric. But extending
this particular motion through a regular center forces a large
density change. This distinction matters for a global launch.

### 1. A radial version of the loaded pole

Use [AT47](AMT-ENTROPY-COMMUTATOR.md), `κ≠0`. In the material
rest tetrad take the radial axis first and set

    A=diag(t,t^(−1/2),t^(−1/2)),   B=I,   n=1+h,   K=0,

where K denotes the gauge two-form and h is fixed small positive.
In [the reference-distortion test](AMT-ENTROPY-COMMUTATOR-MARGIN.md#4-control-relaxed-b-does-not-bound-a)
only the difference of the first two eigenvalues enters: the shear
`P₂₁` gives `δB₁₂=P₂₁` and `[δA,I]=0`. Thus with `q=1−h²`
the same physical transverse pencil has determinant

    [(mn+n²)λ²−α n²](λ²/q−q)−κ² h⁴(t−t^(−1/2))².

Pick t greater than one so that the subtracted term equals
`2(mn+n²−α n²)(1/q−q)`. The determinant is strictly negative
at one and positive for large λ. For sufficiently small h the
static determinant is positive. The superluminal root is separated
from one. This failure is open under small changes of the coaxial
data: the negative null direction persists and the kinetic block
is positive. For fixed κ the required t diverges as h decreases.

### 2. Controlled motion on a material annulus

Write r for label radius, R for physical radius in the inertial
bath. Use a slow duration T and a smooth monotone parameter
`p=p(time/T)` from zero to one, constant in endpoint collars.
Choose `d=1/(1+h)` and

    R³=d_p r³−p d(1−t^(−3/4)),     d_p=1+p(d−1).

This is positive on a fixed sufficiently small annulus about r one,
for the chosen finite t, throughout the motion. The lab Jacobian
is `R_r(R/r)²=d_p`. At r one and final rest,
`R=d^(1/3)t^(−1/4)`, `R_r=d^(1/3)t^(1/2)` as required.
The proper density and radial rest stretch are exactly

    s=1/(Γ d_p),     f_r=Γ R_r,     Γ=(1−R_time²)^(−1/2).

The transverse stretches are R/r. Thus A at the terminal event
is exactly the specified shape. For fixed t and annulus the
velocity and projected velocity gradient are bounded by `C/T`,
including the clock terms. Choose T large for timelike motion.
These constants need not be uniform as t grows.

Radial symmetry keeps A and B coaxial everywhere. J vanishes
identically, so K zero solves the gauge equations, including all
boost derivatives. In this sector the shape relaxation is exactly
the [AT36 rate](AMT-ENTROPY-CURRENT.md). In a radial rest basis
write `B=diag(exp(2l),exp(−l),exp(−l))`. With radial and
tangential expansion rates `v_r,v_t` in the projected gradient,

    D l=2(v_r−v_t)/3−(exp(2l)−exp(−l))/(3τ).

The second term has derivative `−1/τ` at zero. In a fixed
neighbourhood its restoring slope has magnitude at least `1/(2τ)`.
Comparison from l zero gives `|l|≤C′/T` throughout for large T.
Then `D log ζ=Q/(nΘ)=O(T⁻²)` from the proper entropy equation,
using `n=sζ`, `Θ=m+n(1+2αΦ)`, `ζ≥1` and s bounded on the
annulus (or bootstrap `ζ≤2`). Hence `ζ=1+O(1/T)` and
`n=1/d_p+O(1/T)`. At final rest n and B approach the specified
values. The strict null violation therefore occurs already at
finite T in the constitutive path.

These estimates are for an imposed path with supporting force
`div T_total` orthogonal to u by the energy projection. The force
is radial and the gauge sector is unsourced. They are not an
unforced trajectory or a uniform small-work theorem. In testing
the candidate one must stop at the first failed cone or regularity
test, which can precede the chosen diagnostic event. The radial
ODEs require no continuation of a failed physical solver.

### 3. Why this is not a compact weak-state construction

At a simultaneous terminal rest with a regular filled center,
the labels inside r one must fit within radius `d^(1/3)t^(−1/4)`.
By volume change their **average** proper density there is
`t^(3/4)/d`. Somewhere n is at least this large since `ζ≥1`.
For large t this already forces `|h_local|≥1` and loss of
positivity of L independently of the skew test. No choice of a
thin radial transition shell fixes the enclosed-volume identity.
A regular radial path with density near one everywhere at return
cannot use this construction. Nonradial volume-preserving creep
needs a separate estimate: A and B need not commute, so imposing
K zero by hand there would discard the very term under test.
Analytic deduction after `626bce7`.
