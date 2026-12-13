# Independent audit of noncanonical curl work

## Freeze ATR75

Target: [AT75](AMT-ROTATION-FLUX.md), working-tree Git blob
`cb190a6e730834990976fa822f4a6ca343c76d86`, including the inherited
[AT74](AMT-ROTATION-MOMENT.md) normalization and loads. Analytic
falsifier only under [relativistic admission](../../.tasks/task-shatter-relativity.md).
Use exact Taylor coefficients at cold rest and the constrained principal
symbol in the transported material frame. No simulation or tolerance.

Reject the deduction for a work sign error, a forbidden jet variation,
an overlooked trace or conformal current permitting a velocity cubic,
or failure of the proposed magnetic control. Check constraint propagation,
symmetry averaging and locality. Independently derive both polarizations
for arbitrary direction, including compact compatibility, and compare
with both load readings. Reject a cone failure inferred only from phase
speed, unconstrained modes or a nonuniform small-slip estimate.

## Verdict after freeze `fbe00ef`

**Pass for the stated family; the loaded cone fails.** The proof
needs arbitrary compatible initial r as well as d, a stronger data
assumption than AT74's zero-r launches. The result concerns the cubic
force, not uniqueness of the full law or of unsymmetrized currents.

### Work and independent variations

The residual `b−curl r` is constant in time, and `(div r,div d)`
has derivative `(div d,−div r)`. Neither fact uses work. Directly,

    ∂t H₂ = −d·curl F + b·curl d
           = div(d×F) + (b−F)·curl d.

Thus for actual spatial flux J, set `Q=[J+d×F]₄`. Scaling the
entire initial germ by one amplitude gives

    div Q = P_d·curl b + (F₃−P_b)·curl d + P_d·r − P_r·d.

The omitted `P_d·curl F₃` starts at degree six. No lower-order
flux ambiguity enters because spatial differentiation preserves
amplitude degree. Time reversal, inversion and total sign reversal
act on `(d,r,b)` by `−++`, `−−+`, `−−−`. Averaging the conserved
pair with spatial signs `−,−,+` preserves H₂ and leaves P separately
even and Q odd in d,b, even in r. Equivariance gives F signs `+,+,−`
respectively. Averaging requires the equations and data class to
share those symmetries; a symmetry of H₂ alone would not suffice.

At the origin prescribe r with linear part `b₀×x/2+Sx`, S symmetric
trace free. To add `Bx` to b for any trace-free B, add to r

    A − grad(|x|² div A/10),     A=−x×(Bx)/3.

Indeed `curl A=Bx` and `Δ(|x|² div A)=10 div A`. This quadratic
change preserves all lower r jets. Independently take affine d
with trace-free slope. For each homogeneous solenoidal piece v of
degree j in r or d, curl of `−x×v/(j+2)` recovers v; cut off the
potential first. This verifies compact freedom without varying
the skew r gradient independently of b.

### Current and force

In either variable `x=b,d`, the symmetric trace-free slopes annihilate
the right side. Thus `sym D_x Q=fI` with `3f=div_x Q`. Taking a
divergence gives `ΔQ=−grad f`, then `4Δf=0`. Applying Δ to the
original equation gives `−Hess f=0`. Differentiating the original
equation and cycling indices expresses every second derivative of Q
in first derivatives of f, so Q is at most quadratic in x. Separate
oddness kills even the special conformal quadratic. Hence Q has
multidegree `(1,2,1)` in `(d,r,b)`.

Matching arbitrary skew b slopes fixes `P_d=M(r)d` with M symmetric
by Hessian symmetry. The only untested b slope is the trace:

    Q=b×(Md)+b(c·d).

For fixed r, `Q_d=[b×]M+b cᵀ` has trace `b·c`. Its quadratic
form on b equals `|b|²(b·c)`, whereas conformality gives one third
of that. Thus c vanishes. Skewness now requires M to commute with
every cross-product matrix, hence to preserve every axis (its
kernel), giving `M=mI`. The r Jacobian is `(b×d)⊗grad m`; choosing
`b×d` along any nonzero gradient violates the S test. Homogeneous
degree two then forces `m=0`.

The independent curl d fixes `F₃=P_b`; the remaining `P_r·d=0`
forces `P_r=0` since P is independent of d. Isotropy gives exactly
`P=C|b|⁴/4`. Taking `F=b+P_b` cancels the signed residual above
exactly with `J=−d×F`. In contrast, adding `κ|d|²b` to F preserves
both constraints but leaves `−κ|d|² b·curl d` for this energy and
flux; the reduction excludes compensation by any allowed pair.

### Both velocity loads

Use the [two-load convention](AMT-ROTATION-MASS.md#1-assumed-identification-and-canonical-signs)
with fixed `α>0`. Take either `(d,r)=(D,0)` or `(0,R)` constant on
a ball by the potential construction, b zero there. Let s be the
nonzero magnitude. At release `F_d=F_r=0` by b oddness and
`K=F_b=I+O(s⁴)` by the cubic result and total reversal. K is symmetric:
rotations around the single polar vector and reflection in a plane
containing it permit only axial and transverse scalar blocks.

For unit normal n write `L=n×`, `Π=I−nnᵀ`. With phase
`k(n·x−vt)` the leading rows are `−v δb=Lδd`, `v δd=LKδb`.
Thus `v²δb=ΠKΠδb` on the transverse plane: a **compression**,
not necessarily an invariant plane of K. For either eigenvector
take `δr=iLδb/k`; then `ikLδr=δb` and `−ikvδr=δd`.
Cutting off plane potentials inside the patch gives compact
solenoidal probes matching these amplitudes in its interior.
The restoring row contributes only lower order; the background
need not be stationary.

Smoothness bounds `‖K−I‖≤A s⁴` locally independently of n. Both
positive speeds obey `v≥√(1−A s⁴)≥1−A s⁴>1−s²/α³≥q` whenever
`A s⁴<1` and `A s²<1/α³`. Each load separately fails the necessary
characteristic test. Transporting the slice, bath, symbol and cone
together preserves that failure. This is no finite-frequency signal
measurement or admission of a bulk law. Derivative currents, work
exchange with other fields, restricted data or another optical
identification require fresh tests.
