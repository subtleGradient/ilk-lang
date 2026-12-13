# Independent audit of AT168

## Analytic freeze

Target: [AT168](AMT-REACTION-BIDIRECTIONAL.md), working blob
`0d060689d60365b4a694c47afbc5d789e972f157`. Exact necessary conditions
at release in the prescribed inertial bath. No run or physical admission.

1. Reconstruct both cold speeds and the induction load. Test the repeated
   outgoing block against skew mixing, incoming coupling and a merely
   continuous symmetrizer. Check signed mixed jets as well as both axes.
2. Derive the integrated quadratic cross constraint. Count every term in
   the fourth-order work rate without continuing the initial polarization.
   Use asymmetric compact data and their reflection to test the sign.
3. Challenge the scope with chiral work, a compressive mode and restrictions
   on allowable data. Distinguish a gap in the proof from a working law.

## Verdict

**Pass within the frozen transverse pair.** The cone requires
`μC+νA ≥ (μ/3+ν)/a > 0`. Conservation requires zero. Neither a
continued eigenvector nor a closed one-way family is needed.

### Repeated speed

Since `J²=−I`, the inverse is `r=u+v`, `d=J(v−u)`. The cold equations
give `u_t=−u_x`, `v_t=v_x`. Rotation by π negates both fields and both
slopes, so equivariance excludes all even degrees. Launch with
`u=δ s h`, `v=0`, `p=s_x`, and h a fixed transverse unit vector.
Then `r_t=u_t+v_t=−δ p h+O(δ³)`: even a nonzero incoming cubic
rate changes the squared load only at order four or higher.

Write `P=−F_(U_x)=D+δ²M+O(δ⁴)`, `D=diag(I,−I)`. If necessary,
average `Rᵀ H(RU,RU_x) R` over simultaneous rotations R. Equivariance
makes each integrand a positive symmetrizer of the same P. At zero,
symmetry of `H₀D` kills the cross blocks and rotational invariance gives
`H₀=diag(λI,ρI)` with both weights positive.

For any outgoing test vectors w and y, symmetry gives
`yᵀH(P−I)w=wᵀH(P−I)y`. Divide by `δ²` and pass to zero: the outgoing
block of M is symmetric. Thus a net skew speed correction in this
block is already forbidden; a perpendicular **rate** need not vanish.
No derivative of H enters because `(D−I)w=(D−I)y=0`.

The upper characteristic bound gives `H(P−I) ≤ (q−1)H` as quadratic
forms by conjugating P with `H^(1/2)`. Take `w=(h,0)` on both sides,
divide by `δ²` and use the load bound. The incoming part of Mw drops
out against `H₀w=λw`. Differentiating the projected cubic rate
`j s³+A s²p+B s p²+C p³` with respect to p therefore gives

    (A−1/a)s² + 2Bsp + (3C−1/a)p² ≥ 0.

A cutoff of `s₀+p₀x` realizes any signed pair at zero. Hence
`A≥1/a`, `3C≥1/a`, `B²≤(A−1/a)(3C−1/a)`. Reality of speeds alone
would not justify the quadratic-form test.

### Work without mode closure

The quadratic charge is conserved under cold translation by stationarity
at rest and the degree-two conservation identity. Each diagonal term
translates separately. After integration by parts the cross term
`∫u·K(∂x)v dx` has derivative `2∫u·K(∂x)v_x dx`. Arbitrary compact u
forces `K(∂x)∂x v=0` for every compact v. Independent jets then kill
each coefficient, including the constant matrix in K. This uses locality.

At release the linear rate is `−U_x`, even in the empty block. Its
contribution to the full work rate vanishes by translation invariance.
The remaining rate starts at degree three. At fixed compact profile
the first variation starts at degree one, so nonlinear work, including
finite higher jets, cannot enter the fourth coefficient. That coefficient is

    ∫ (μs−νp_x)(j s³+A s²p+B s p²+C p³) dx.

Take half the difference with the reflected profile `s(−x)` at fixed h
and n. This compares two allowed data, without invoking reflection
symmetry. The j and B terms cancel. The integrals of `s³p` and `p³p_x`
vanish by endpoints; `∫s²p p_x dx=−∫s p³ dx`. Thus **without dilation**
the difference divided by two is `(μC+νA)∫s p³ dx`. A smooth unit rise
R flat at both ends followed by its reversed copy stretched to twice
the width gives `¾∫R R′³ dx>0` for a monotone rise. A symmetric pulse
would miss the defect.

### Boundaries

- Adding `κ∫u·J u_x dx` changes the outgoing variation by `2κ p Jh`
  on the unscaled profile. Although the charge term vanishes there,
  a perpendicular cubic rate proportional to `s p² Jh` now contributes
  at exactly the tested weight. The projection argument needs the
  specified quadratic work.
- For a scalar z, `z_t=u·u_x` paired with the z variation of
  `∫z|u_x|² dx` gives `∫s p³ dx` at fourth order. Also a principal
  coupling linear in amplitude can shift speeds at second order:
  the matrix with rows `(1,δb)` and `(δb,c)`, `c<1`, shifts the upper
  root by `δ²b²/(1−c)+O(δ⁴)`. These checks exhibit missing terms,
  not a conservative causal completion.
- The [planar current assumption](AMT-REACTION-STEEPENING.md#3-a-second-independent-zero-crossing-test)
  supplies independent compact data and conservation per transverse
  area. A global finite-energy 3D charge alone, or constrained data
  lacking those jets, would require a separate argument.
