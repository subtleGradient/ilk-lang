# Independent review of AT17: can the two curl fields set the cone?

## Analytic freeze · 2026-12-13

Review the [AT17 freeze](AMT-OPTICAL-HESSIAN.md#freeze-at17) at
`016e511` and its working proof. Test the centered pair of signed speeds
in the supplied η-rest frame, with both transverse polarizations, positive
Hessian and fixed canonical curl bracket. Check the exact result by a
plane inverse identity and the quartic result by linearizing that identity,
independently of the selected probes. Challenge disconnected domains,
normalization of the conserved flux and slip load, and the interpretation
of the TeX and Lean optical statements. A variable speed passing these
hypotheses or a surviving nonzero quartic would overturn the corresponding
claim. Exact algebra only; [physical admission](../../.tasks/task-shatter-relativity.md)
remains separate.

## Verdict

**The exact obstruction and quartic test pass.** Two qualifications to
the [proof](AMT-OPTICAL-HESSIAN.md) (reviewed blob `69c45a1`): parity
need only kill constant mixing on a reflection-invariant component, and
the pure-slip load in canonical coordinates is a leading coefficient.
Neither qualification changes the cold-rest conclusion.

### Exact test by inversion

With phase `n·x−λt`, the curl signs give `λ X=J M_n X` in AT17's
notation. The two divergence constraints remove longitudinal variations;
the cross products remove longitudinal responses. Positivity makes this
operator similar to `M_n^(1/2) J M_n^(1/2)`, of inertia `(2,2)`.
Hence the centered double cone is equivalent to

    q² M_n⁻¹ = J M_n J = [ adj B    C−tr(C)I ;
                            Cᵀ−tr(C)I   adj A ].

Here `adj` is the two-dimensional adjugate. Invert the bottom-right
block of the inverse to get the Schur complement, and compare the
top-right blocks:

    B−CᵀA⁻¹C = q² A/det A,
    −A⁻¹ C adj A = C−tr(C)I.

In an oriented eigenbasis `A=diag(s,t)`, the second equation kills
both off-diagonal entries (`−C₁₂=C₁₂`, likewise for `C₂₁`) and gives
`t C₁₁=s C₂₂`. Thus `C` and `B` are multiples of `A`. Ratios on a
common line agree between planes; every ordered pair of spatial vectors
lies in some plane, so this identifies the full bilinear forms. Since
`q²>0` is direction independent, the first equation fixes `det A` across
planes. Comparing the three principal planes of the full electric block
forces it to be scalar. Conversely the resulting scalar blocks give
`(J M_n)²=(a b₀−h²)I` directly.

Write the full Hessian as `M_{pi,rj}=K_{pr} δij`, with p,r field
labels. For `i≠j`, `∂_{sj} K_{pr}=∂_{pi} M_{sj,ri}=0`. This requires
an open six-dimensional set at fixed external parameters. Reflection
maps `h` to `−h`; it can exchange components. For example
`H=(|d|²+|b|²)/2+κ|d·b|`, `0<κ<1`, is parity even and smooth on
`d·b≠0`, with `h=±κ` there. It is no cold-rest counterexample.

### Quartic test without selecting eigenvectors

Put `M_n=I+ε²T+o(ε²)`, `T=[P R; Rᵀ Q]`. Spectral errors `o(ε²)`
give the same order of matrix error in the inverse identity by the
symmetric similarity above, uniformly conditioned near identity. Thus

    T+J T J=2σ I,   P+adj Q=2σ I,   2R=tr(R)I.

Since `adj Q=tr(Q)I−Q`, the planar difference `P−Q` is scalar.
Its full spatial form is scalar too, so `tr Q` is the same on every
plane for fixed background. This makes the full magnetic block scalar
and hence the electric block scalar. The mixed block is scalar by the
plane argument above. Applied to `H₄″`, the same derivative test now
forces a constant Hessian, zero by homogeneity. This proof uses all
backgrounds; AT17's shorter probe test needs fewer.

As a separate coefficient check, `(v,−Nv)` has squared norm two.
The positive-branch Rayleigh quotient on pure unit d is
`2A₄+C₄+4A₄(v·d)²+F₄(Nv·d)²`. Scalar splitting requires equality
for every v, even when a chosen v is not an eigenvector. Exchanging
fields gives the magnetic test. On the crossed pair the surviving
mixed term gives `−2C₄` and `6C₄` for the two directions. All four
coefficients therefore vanish even with just the stated backgrounds.

### Normalization and source boundary

* The curl pair gives `H_t=div(H_d×H_b)` for autonomous H. At fixed
  `q₀`, flux magnitude `q₀²|d×b|≤q₀ H` agrees with speed `q₀`.
  This control changes the quadratic normalization unless `q₀=1`.
  Prescribing `q(x,t)` leaves the stated explicit work; varying a
  field-dependent q inside H also differentiates its field dependence.
* [PP shear normalization](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
  gives `1−q=|V|²/(α c²)` for slip alone. The
  [rest split](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164)
  gives `e=α V/c`. For canonical `d=ε d₁` and `e=d+o(ε)` this means
  `1−q=ε²|d₁|²/α³+o(ε²)`. No identification of the rotational velocity
  with its curl enters this check.
* In η units `S=diag(−q,1/q,1/q,1/q)` gives speed q, consistent with
  [PP's coordinate phase statement](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L984).
  But the [printed optical addition](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L974)
  to U gives squared null speed `q(q²+q−1)`, since skew drops out.
  [Lean](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L1018)
  substitutes the assumed index only. Neither establishes the common
  probe characteristic imposed here. The result rules out that target
  for this bracket and state, not a coupled material law.
