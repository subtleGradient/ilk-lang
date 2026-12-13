# Can a positive scalar area energy lose its wave cone?

## WC1 freeze · analytic only

**OURS**, following the [one-field gradient test](AST-SCALAR-GRADIENT.md).
Fix flat physical rods, clocks and light `η=diag(−1,1,1,1)`, `c=1`,
two unconstrained real fields `u=(φ,ψ)` and exactly

    L = −(dφ·dφ+dψ·dψ)/2 − κ Fμν F^μν/4,
    F = dφ ∧ dψ,     κ > 0.

Predict a light sheet and a second sheet causal and strongly hyperbolic
precisely for `I+κ(du·duᵀ)>0` (field Gram matrix with spacetime
contraction). Test the physical gradient constraints, coincident roots,
zero, dependent, null and mixed gradients, arbitrary inertial slices,
the singular boundary and beyond. Require uniform diagonalization or a
coercive estimate, ray support and an explicit failure mechanism; real
roots alone do not pass. Controls: canonical limit, static gradients,
one active field. Try to falsify forward invariance from smooth compact
data with arbitrarily weak initial first derivatives. Require an exact
solution to first contact, not just a bad jet. Exact signs, no repairs.

Scope: scalar derivative sector only. Independent scalar data are not
the mechanical cold launch. Bulk coupling, stationary binding and
[source gaps](RELATIVITY.md) remain separate; no [relativistic
admission](../../.tasks/task-shatter-relativity.md) or run.

## WC1 result · freeze `df5093a`

**The cone condition holds exactly, but it is not forward invariant.**
The failing mode can be transverse in field space even where `F=0`.
The time kinetic matrix stays positive through failure.

### Physical pencil

Write `U` for the two rows `∂μu`, `G=Uη⁻¹Uᵀ`, `M=I+κG`,
`D=det M`, `J(a,b)=(−b,a)`. Then `−2L=tr G+κ det G`.
For nonzero spacetime covector `k`, the curl constraints force each
gradient jump to be proportional to k: `δU=a kᵀ`. Equivalently use
the second-order scalar equations directly. There is no independent
two-form polarization. With `q=k·k`, `z=Uη⁻¹k`, the second variation
of `−L` along this jump is `aᵀP(k)a`:

    δF = k ∧ (a₁ dψ − a₂ dφ),      δ²F = 0,
    P = J (q M − κ z zᵀ) Jᵀ,
    det P = q Q,      Q = D q − κ zᵀ adj(M) z.

These are polynomial identities even at singular M. For `k=(−ω,p)`,
set `v=∂t u`, `B=∇u` (two rows), `S=I+κBBᵀ`. Then

    M=S−κvvᵀ,    D=det S · δ,    δ=1−κ vᵀS⁻¹v,
    −P(dt)=J S Jᵀ > 0.

Thus there are four frequency roots counted with multiplicity, and
`D>0 ⇔ M>0`. The positive conserved energy density for this isolated
law is `( |v|²+tr BBᵀ+κ∑ᵢ F₀ᵢ²+κ∑ᵢ<ⱼ Fᵢⱼ² )/2` by the Legendre
transform. Neither this density nor inertia tests the spatial stiffness.

### Two cones and the strong estimate

For `D>0` the second covector metric and its inverse are

    Q/D = kᵀh⁻¹k = q − κ zᵀM⁻¹z,     h = η + κ UᵀU.

Indeed with `H=I+κBᵀB`, `b=κH⁻¹Bᵀv`, completing the square gives

    h(dx,dx) = −δ dt² + (dx_space+b dt)ᵀ H (dx_space+b dt),
    Q = det S [δ pᵀH⁻¹p − (ω+b·p)²].

The last line extends by continuity to all states. The frequencies
are `±|p|` and `−b·p ± √(δ pᵀH⁻¹p)` in the good domain. The latter
rays have velocities `−b ± √δ H⁻¹p/√(pᵀH⁻¹p)`. Every h-causal tangent
X satisfies `η(X,X)≤−κ|UX|²≤0`. This bounds the actual rays and
normal speeds in every inertial frame, including tilted cones. The
outer physical front is light. At a light root with `z≠0` take `a∥z`;
at a distinct second root take `a∥J M⁻¹z`. Coincidence requires
`q=0,z=0`, where P vanishes and both polarizations are available.

For a uniform estimate choose `T=(1,−b)`, timelike for both metrics.
Use a spatial coordinate shift along T at the frozen point; the new
frequency is `λ=ω+b·p`. For unit p write

    P = −A λ² + 2 C λ + K,     A=J S Jᵀ,     C=Cᵀ.

At `λ=0` the nonzero covector annihilates T so `q,Q>0`. Thus `det K>0`
and K is positive on the line perpendicular to `Jz` by the pencil,
hence `K>0`. The companion on `(a,λa)` is

    [ 0       I      ]       symmetrizer   [ K  0 ]
    [ A⁻¹K    2A⁻¹C ]                     [ 0  A ] .

Their product is symmetric with the symmetrizer on the left. This
smooth positive symmetrizer is uniformly coercive on the direction
sphere and compact state subsets of `D>0`; the frequency shift is a
bounded change of reduced variables there. It controls the constrained
first derivatives even at crossings. No extra curl or reduction speeds
enter. For smooth solutions the standard local uniqueness/domain of
dependence argument applies: every η-spacelike cut admits this same
strong estimate in adapted inertial frames. Sweep spacelike caps
inside a backward light cone from its initial disk (approach the null
side by strictly spacelike cuts). Two solutions agreeing on the disk
agree inside by local Cauchy uniqueness across each cap, then on the
boundary by continuity. This uses original scalar data, not compact
support of a Fourier reduction; it presupposes smooth evolution in
the open domain.

Checks: `κ=0` or `U=0` gives two ordinary waves. Static data have
`δ=1,b=0` and squared second speed `pᵀH⁻¹p` for unit p. For rank one
rotate fields to rows `(w,0)`; P becomes diagonal with entries
`q,(1+κ w²)q−κ(w·k)²`. Even null w changes the second cone. Rank two
with singular Gram (a null radical) has `G≥0`, so is regular too.
No inverse of G or rest frame of the gradients was used.

### Exit and an exact compact witness

At `δ=0`, `Q=−det S (ω+b·p)²`. Here T is h-null and strictly
η-timelike (otherwise `UT=0` and `hT=ηT` could not vanish).
At the double root `q>0`; M has rank one and `z` lies in its range
by Q. In fact P has rank one: rotate the rows to orthogonal covectors
`w,y` with `w²=−1/κ`, `y²≥0`. The root imposes `w·k=0`; on the
Euclidean complement of w,
`q(1+κ y²)−κ(y·k)²≥q>0`. Thus only one eigenvector survives for
the double root, a Jordan defect. For `δ<0` every nonzero p gives a
complex pair with growth rate proportional to `|p|`. Already for
`φ=at, ψ=0` the ψ speed squared is `1−κa²`.

Now choose smooth compact `f` on the line and take

    ψ=0,    φ(t,r)=[f(t+r)−f(t−r)]/r = ∫₋₁¹ f′(t+σr) dσ.

This is smooth through the origin, solves the free radial wave
equation and hence both exact equations (the area variation vanishes).
For support in `[−R,R]`, data at `−T`, `T>R`, live in the shell
`T−R≤r≤T+R`. Both first derivatives are bounded by
`‖f′‖∞/(T−R)+‖f‖∞/(T−R)²` there. Yet at `(0,0)` the spatial
gradient vanishes and `φ_t=2f″(0)`. Choose `4κ f″(0)²>1`.
Then `D=1+κ(|∇φ|²−φ_t²)` starts uniformly positive for large T
and ends negative at the center. By continuity on the compact swept
support there is a first zero before time zero. The explicit solution
is regular up to it; stop the two-field prediction there. Its special
free continuation does not cure the transverse defect.

For an exact timed touch instead take `f` proportional to
`∫g(s)g(s+t) ds` for any nonzero real smooth compact g. Integration
by parts and strict Cauchy–Schwarz for nontrivial translates of g′
give `|f″(t)|<|f″(0)|` for `t≠0`. Normalize `2|f″(0)|=1/√κ`.
The integral formula gives `|φ_t|<1/√κ` everywhere except `(0,0)`,
so that event is the first defect. Pointwise weakness at launch
does not require small total energy or small high Sobolev norms.

These are independent incoming scalar data for the displayed L.
They disprove unrestricted propagation inside the good domain for
all time, not reachability from uniform rest by a specified bulk drive.
For a restricted launch one still needs control of `D>0` throughout
the swept spacetime region, including between samples; no gradient
cap, discarded polarization or equality tolerance supplies it.
