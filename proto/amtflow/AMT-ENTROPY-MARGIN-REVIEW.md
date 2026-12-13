# Independent audit of the coupled optical margin

## Freeze

Target: [coupled action and control](AMT-ENTROPY-MARGIN.md) at
`ba57d67`, both material masses, physical Minkowski metric, `c=1`.
Exact analytic checks only. No campaign or nonlinear admission.

1. Reconstruct the reference material gaps and the field Hessian in
   fixed inertial components. Require a single **positive field radius**
   for all small strains, all orientations and both null signs. Reject
   an uncontrolled mixed term or a radius tending to zero as strain
   vanishes; distinguish an inconclusive estimate from a physical root.
2. Determine the entire null kernel, including longitudinal electric
   data, and the equality conditions for normal energy flux. Check the
   scalar multiplier control on the constrained speed pencil.
3. Recover a local support argument on original compact data. Check
   signs, Gauss propagation, stationary offsets and absence of a zero
   Jordan chain on the reduced symbol. A direction-dependent change
   of variables alone cannot establish support.

## Verdict after `63178a2` · pass on a small closed neighbourhood

The field radius is uniform. The speed gap from light is **not**
uniform. At reference there are exactly two luminal polarizations
per sign. A separate zero-speed test below shows why checking just
the null boundary would be insufficient at larger fields.

### Material and mixed variations

At `n=1, B=I`, the inverse label gradient on a spatial rank-one
increment is `I−t p⊗l`. Its determinant is `1−t p·l`; pure velocity
instead gives proper density `√(1−t²|v|²)`. The shape has no linear
velocity term. Since `tr exp C=3+tr C²/2+O(|C|³)` for traceless C,
putting `J=P+Pᵀ−2 tr(P)I/3` gives

    M=(m+1)I,    p·Q_l p=(p·l)²+α tr J²/2
                          =α|p|²+(1+α/3)(p·l)².

Thus the smallest null gap is `m−4α/3>0` for
[both masses](SC1-CONE.md). A positive spatial representative at
reference is `α|P|²+(1+α/3)(tr P)²`. Keep its difference from the
actual reference spatial Hessian as a constant correction nearby:
its rank-one symbol is identically zero, and positivity is open.

Write `F=(E,b)`, `w=(e,g)` and R for the boost congruence of
`diag(L⁻¹−I,I−L)` acting on fixed tetrad fields. The vacuum scalar
has no material derivatives. Along a label increment z the remaining
second variation is exactly

    wᵀR w + 2 wᵀR′[z] F + FᵀR″[z,z] F/2.

At reference `R=R′=0` and the last term is the sum over `a=E,b` of

    aᵀ[((tr P)²+tr J²)I+(tr P)J]a.

In particular it changes stiffness, not inertia. On a transverse
unit shear `P=p⊗l`, this adds `2|F|²` to the **action**, so the
transverse restoring coefficient is `α−2|F|²`. For `b=0, E∥l`
axial symmetry decouples shear and this gives a genuine zero speed
at `|F|²=α/2`. This is outside a sufficiently small pass domain.

### Uniformity and equality

For `r>0` set `(h,C)=r(s,K)` with `s²+tr K²=1`, and use
`q=r e` on the null slice `P=σv⊗l, g=−σl×e`. Subtract the
nonnegative vacuum term `(l·e)²`. The remaining form in `(v,q)`
extends continuously to the compact set of approach directions:

    W=I−sK ≥ I/2,
    (I−L)/r²=W,    (L⁻¹−I)/r²=(I−r²W)⁻¹W.

Indeed `R′/r` extends by integrating its smooth radial derivative
from zero (the derivative of the boost contributes only order r
after division). `R″` needs no rescaling. At zero background field
the extended form dominates `μ|v|²+|q|²/2` for small closed r,
with μ half the smaller reference gap. Compactness therefore gives
one positive field radius retaining at least half this bound for
both signs and every orientation. Intersect it with the open
positivity bounds for the time and spatial blocks. This proof
never identifies different electric data at zero strain: there
the direct unscaled calculation gives kernel `v=0, e⊥l`, since
the reference correction above is nonnegative. These modes obey
both Gauss laws and solve the decoupled Maxwell equations.

### Local support and stationary data

Use [the target's block notation](AMT-ENTROPY-MARGIN.md#3-why-this-controls-signals).
For `T_l=diag(v↦v⊗l,e↦−l×e)` the electric adjoint is `+l×`.
Hence `y_t=T_i ∂i x` and `(Ax+Dy)_t=T_iᵀ ∂i(Hy−Dᵀx)`
give opposite curl signs, propagating both divergences. After
substitution the spatial matrix on the right has blocks

    [ −D T_l−T_lᵀDᵀ    T_lᵀH ]
    [ H T_l              0    ].

Subtract σ times this matrix from `diag(A,H)`. Its Schur complement
in H is exactly the null Hessian at `y=σ T_l x`. Thus saturation
requires both that graph relation and the null kernel above.
Every future timelike normal gives a positive time form; the
absolute normal work is bounded by energy. This is an η-cone
statement with the whole state transformed, not a speed comparison
between different material backgrounds.

For reduced data choose `P(0)=0` and retain initial strain as a
static offset. Only P gets the spatial correction. Differentiate
the system in time: offset gradients disappear, and initial time
derivatives are local by invertibility of A. On any initially empty
ball the differentiated energy starts at zero and cannot increase
on balls shrinking at unit speed. Integrating back recovers zero
original perturbations there, including strain. No Fourier projector
or potential with noncompact tails enters this argument.

In a single direction the moving space has `y∈im T_l` (five
coordinates) and six x coordinates less one electric Gauss condition.
At speed zero, `T_l x=0` makes x purely longitudinal electric;
Gauss gives `x·(Ax+Dy)=0`. The other row gives
`y·(Hy−Dᵀx)=0`. Their sum is positive except at the origin.
The restricted symmetric evolution thus has a bounded inverse
uniformly by compactness. The strain map on p has rank three
at reference by the density and J formulas, hence nearby. Split
off its orthogonal complement Z using electric displacement as
the Gauss coordinate. The resulting symbol `(Bu+CZ,0)` becomes
`(Bu′,0)` in `u′=u+B⁻¹CZ`. This leaves exactly three semisimple
stationary modes in the reduced 13 variables; no common reduced
symmetrizer is needed.

### Negative control

For the scalar multiplier, set `E⊥l`, `b=0`, `a=|E|>0`.
Use longitudinal displacement and parallel electric potential
polarization with unit spatial frequency and speed λ. The density
second derivative is `−|v|²` on this rank-one wave. The two-mode
determinant is

    [(m+1−a²/2)λ²−(1+4α/3)](λ²−1)−a²λ².

The displacement variation of electric induction is transverse,
so Gauss removes neither amplitude. The determinant is negative
at one and positive at large λ for weak a: a physical superluminal
root, not merely a lost estimate. All conclusions concern frozen
principal equations of the proposed action only.
