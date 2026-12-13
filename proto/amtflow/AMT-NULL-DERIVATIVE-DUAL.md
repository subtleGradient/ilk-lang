# Does a displacement-dependent derivative shift survive oblique propagation?

## Freeze AT218

After [AT217](AMT-NULL-DERIVATIVE-LOADED.md) test a
covariant parent action with independent antisymmetric
effort, Maxwell closure enforced by a potential, and
an affine K coupling to the effort multiplied by a
function of its rest electric norm and Y. Retain the
matched pressure and overlap via a regular constitutive
Legendre map. Resolve the longitudinal degeneracy,
oblique transverse conversion, constraints and highest
frequencies. Require a signal-support argument, not
just a phase-speed comparison. Analytic only.

## Result · the longitudinal loophole fails at an oblique angle

An effort-dependent shift can pass the entire aligned
electric test: on that sector its coefficient depends
only on the clock rate and a constant of integration.
But its electric derivative on a pure electric load
produces an oblique mode with `ω` of order `k²` and
no finite signal support. Within this affine dual
family causality therefore removes the electric-norm
dependence in a neighborhood of rest.

### 1. Parent law and physical variables

Use the [AT175 effort convention](AMT-NULL-CLOCK.md)
`⟨P,F⟩=P^μν F_μν/2=D·E−H·b` in a laboratory chart,
`P⁰ⁱ=−D_i`, `P^ij=ε_ijk H_k`. Let `L*` be the
**full** local Legendre transform of `I+R/(1−W)`
in all six entries with that pairing. It is a stationary
transform, not a convex supremum: its Hessian at zero
in D,H is `diag(Id,−Id)`. The inverse function theorem
gives a smooth uniform chart for small fields and
near-rest axes. Take the OURS parent density

    P_clock(Y) + ⟨P,F⟩ − L*(P,u) + h(Y,Z) ⟨P,K⟩,
    K=dY∧dφ,    Z=|P·u♭|²_η,

with the matched pressure, unit clock axis u, and
`Z=|D|²` in that frame. The independent effort P is
algebraic in the parent. Variation of A enforces
`∂μ P^μν=0`. Equivalently on a contractible patch one
can impose that identity by a dual potential and
drop the boundary pairing with F. Variation of the
dual potential enforces closure of the reconstructed
`F=∂_P[L*−h⟨P,K⟩]` in pairing notation. These are
the same local equations, including the scalar
variation at fixed P. Neither a fixed external axis
nor an independently propagated second Maxwell field
has been introduced.

For a pure longitudinal electric history, D along
the propagation axis is constant in space and time
by the effort constraint; H zero is consistent by
axial symmetry and the pure electric constitutive
branch. Z is unchanged by a collinear boost. At this
fixed D the coupling is a divergence since
`h(Y,Z) K=d(H₀(Y,Z)dφ)` for `∂Y H₀=h` at constant
Z. The resulting scalar dynamics are unchanged.
This explains why [AT217](AMT-NULL-DERIVATIVE-LOADED.md)
does not by itself exclude this extension.

### 2. Exact quadratic reduction at a tilted wavevector

Take `φ=s t`, `0.9<s²<1.1`, and a small constant
nonzero D₀ with H zero. This is an exact loaded state,
with F given by the ordinary inverse. Use plane
dependence on t and `x=n·x_vec`, where the unit
direction n has both `D_n=n·D₀≠0` and nonzero
transverse projection `D_T`. Let U be the clock
variation. For localized variations in x the effort
constraint reads

    δD_n=0,    δD_T=Q_x,    δH_T=n×Q_t,

with Q a transverse two-vector: `D_t=−curl H`.
The remaining longitudinal H is algebraic in the
dual variation, fixing the longitudinal magnetic
flux change to zero. This is the zero-flux branch
of closure. A spatially constant integration term
cannot change the nonzero-frequency test.

Subtract `h(Y,Z₀)⟨P,K⟩` as a boundary on the
constrained variables, `Z₀=|D₀|²`. The first
variation of Z is exactly `2 D_T·Q_x`: an infinitesimal
boost of a pure electric effort has zero first electric
variation. The linear electric entry of K is
`2s² n U_tx`. Hence the **entire** new quadratic
term is

    (g·Q_x) U_tx,       g=4s² h_Z(s²,Z₀) D_n D_T.

In particular it does not affect elimination of
the longitudinal H. Dependence on temporal clock
rate in the subtracted term and the second variation
of K have not been omitted. The subtraction is exact
even for nonconstant Y because P is divergence-free.

Let `w=(U,Q)`. All remaining quadratic terms involve
only first derivatives with constant coefficients:

    ½ w_tᵀ M w_t + w_tᵀ B w_x − ½ w_xᵀ S w_x.

At zero load `M=diag(M_clock,1,1)` and
`S=diag(m_clock,1,1)` in [AT216 notation](AMT-NULL-DERIVATIVE-RESIDUAL.md).
Eliminating the longitudinal H is regular since
its algebraic Hessian in `−L*` is one at rest. The
exact M,S remain positive for sufficiently small D₀
by continuity, uniformly in n at fixed s. This
retains all axis recoil, including any off-diagonal
first-derivative terms in B. No cold approximation
to those coefficients is needed.

### 3. Fast pair and failure of a finite signal cone

The Fourier evolution along x is

    M w_tt + [i k (B+Bᵀ) + k² J] w_t + k² S w=0,

where J is real skew with first row `(0,gᵀ)` and
first column its negative transpose. This follows by
integrating the new term once in x before varying.
For real k the positive energy of velocities and
gradients is conserved: both velocity multipliers are
skew-Hermitian. The defect is signal propagation,
not an exponentially growing real-frequency root.

Use state `(w_x,w_t)` and generator

    G(k)=[ 0                 i k Id                         ]
         [ i k M⁻¹ S   −M⁻¹(i k(B+Bᵀ)+k² J) ].

For g nonzero the limiting matrix `G(k)/k²` has two
simple eigenvalues `±i γ`, where γ is the nonzero
singular value of `M^(−1/2) J M^(−1/2)`. Its remaining
eigenvalues are semisimple zeros. By analytic perturbation
in `1/k`, the fast exponents are `±iγ k²+O(|k|)`.
In particular their eigenprojectors converge with
error `O(1/|k|)`. The remaining invariant block has
generator norm `O(|k|)` in a bounded basis, by the
analytic projection onto the zero cluster. These
estimates hold also along complex rays and the bounds
depend on the fixed nonzero load and g.

For the signal test choose initial `w_x=0`, arbitrary
smooth compact initial velocity in the **U slot alone**.
These data give compact perturbations of the physical
clock, effort and reconstructed F: at linear order K
uses only the spatial derivative of this velocity.
The eliminated H component is local, and both flux
constraints hold. The U-velocity to U-velocity multiplier
is the corresponding diagonal entry of `exp(t G(k))`.
Its fast coefficients at infinity are nonzero:
the velocity subspace `range(M⁻¹J)` is spanned by
`M⁻¹ e₁` and `M⁻¹(0,g)`. For the M-orthogonal
projection Π onto this plane, `e₁ᵀΠ e₁>0` since
`e₁ᵀΠ=e₁ᵀ` (the complementary kernel of J has
first component zero). The conjugate fast projections
sum to Π there, so each diagonal coefficient has
real part 1/2.

Along `k=ρ exp(iπ/4)` one fast exponent has real
part `γρ²+O(ρ)` and the other `−γρ²+O(ρ)`.
For each fixed positive t the growing projection
therefore forces the modulus of that entire multiplier
above `exp(t γρ²/2)` for sufficiently large ρ. The
other block contributes at most `C exp(C t ρ)`.
If the real-line propagator had finite signal radius
at t, its translation-invariant kernel for this entry
would be a compactly supported distribution (test
against arbitrary compact initial rates, or approach
a delta by compact bumps). Its entire Fourier transform
would obey `C(1+|k|)^m exp(R_t |Im k|)` by the
compact-support Fourier bound, contradicting the
quadratic exponent. The real multiplier is bounded
by the conserved energy, so its distribution kernel
exists. This demonstrates nonlocal response in the
proper clock rate, not merely large phase speed.

The homogeneous loaded optical cone is narrower than
the unit cone and cannot contain this response. The
test uses plane slabs in the clock rest apparatus,
transformed together under observer changes. For every
fixed allowed s, each sufficiently small positive Z
is reached by some pure electric effort. Hence `h_Z`
must vanish there and by smoothness at zero. The remaining
h(Y) term is exactly a boundary in the dual variables,
or the field redefinition in the parent. This conclusion
does not classify magnetic-norm dependence, general
tensor coefficients or compensating higher derivatives.
Analytic deduction after `e8622ce`.
