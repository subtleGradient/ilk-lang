# SC-1 natural memory: where the lost shear energy goes

2026-12-12 · **PROPOSED R1** · [Freeze `aea792b`](SC1-RELAX-PREREG.md) ·
[Exact checks](shatter/sc1_relax_check.py) · [Primary frozen tangent](SC1-TANGENT.md)

**Both 1a and 1b admit a local Maxwell relaxation under H-M.** Use the
deviatoric elastic strain to drive the natural metric on CM's shear
clock. Carry the lost energy in **one comoving scalar**. It contributes
inertia even if it contributes no rest pressure. At fixed deformation
and memory this can only lower the frozen wave speeds where the cold
symbol is positive. The relaxed material is generally hotter than the
initial material.

The cold law alone cannot do this: a homogeneous sheared parcel held at
rest loses energy as it relaxes, with nowhere for that energy to go.
Nor can one just retain the frozen Euler–Lagrange equations in a spatially
varying memory. Below, total momentum conservation supplies the missing
force. This is a conditional material law for smooth, intact matter.

## 1. Inputs and choices

Pinned [AMT `02617fb`](https://github.com/lilalittle/asymmetric-tensor/tree/02617fb634d5f106eee3da2daedf8ab296c72378).

* [CM 826–831](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L826)
  and [949–962](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L949)
  give `τ=t_r=η_visc/μ=r_e/c=αℏ/(m_e c²)`, Maxwell stress and both
  dynamic moduli. Read this as a **deviatoric** law, consistent with
  [CM 142–155](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142)
  and the [sheet's shear derivation](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1826).
  Applying it to the trace too would relax the bulk stress, inconsistent
  with a unimodular memory and SC-1's retained pressure.
* Carry the same `τ` in **proper time** throughout, so `η_visc(s)=μ(s)τ`
  with the [loaded modulus](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1143).
  This extension away from reference is ours. Neither the [PP vorticity
  scale](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L177)
  `t_p` nor the [Lean geometric Deborah ratio](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3636)
  is a second material relaxation rate.
* **Our costs:** an isotropic quadratic dissipation potential in the
  natural metric's own frame; full local conversion to stored heat;
  no conduction, thermal pressure, thermal softening or independent
  heat velocity. The energy and mechanical equations close without a
  numerical temperature scale. Entropy and temperature magnitudes require
  calorimetry. These choices are not unique consequences of AMT.

## 2. State and algebraic rates

Use the [primary `Φ_N` extension](SC1-TANGENT-PREREG.md#model-family-e-ours-labelled)
and [energy normalizations](SC1-ENERGY.md): `c=ρ_τ=n₀=1`, `P_c=½`,
`m=½` for 1a or `1` for 1b. Work in signature `−+++` with a fixed
spacetime metric `g` and its Levi-Civita derivative (flat for the tangent
and checks). The body map has three independent spacelike gradients
`Ψ^A_μ=∂_μψ^A`, with positive definite `h=Ψ g⁻¹ Ψᵀ`. Let `u` be the
future unit normal, `Ψu=0`, and `D=u·∇`. In unit reference volume
coordinates `s=√det h>0`. The dual of the closed three-form
`dψ¹∧dψ²∧dψ³` is `s u` with the chosen orientation, hence `∇·(s u)=0`.

`γ` is a positive definite symmetric body metric of determinant one.
`χ≥0` is thermal energy per conserved label above the reference isentrope.
Use only one thermal variable. Write `dev A=A−I tr(A)/3` and

    C = s^(2/3) h⁻¹,      Y = γ⁻¹ C = X̂⁻¹,      Φ = (tr Y−3)/2,
    p = s²/2,             μ = α s²,              b = p + μ Φ,
    e = (m+χ)s + b.

The use of `s=√det h` also in memory variations is valid **on** the
unit-determinant manifold. `C` has determinant one. `Y` need not be
symmetric but is similar to `γ^(-1/2) C γ^(-1/2)>0`, so `Φ≥0`.

**R1.** Evolve the body by projected momentum balance (§3), and use

    τ Dγ = C − (tr Y/3) γ,          Q = μ tr[(dev Y)²]/(2τ),
    s Dχ = Q.

Here `Q` is power per current proper volume. The rates are algebraic in
the current state, without deformation-rate or spatial-gradient inputs.
The operator in `Q` is a matrix square, **not** `dev Y : dev Y` in
arbitrary body coordinates.

**Why this rate?** Put `L=γ⁻¹ Dγ`, trace-free and self-adjoint in `γ`.
At fixed `h,χ`, `e_γ[Dγ]=−(μ/2) tr(Y L)`. Minimize the sum of this
energy rate and `μτ tr(L²)/4` on that tangent space. Completing the
square in the orthonormal memory frame gives `τ L=dev Y` uniquely.
The coefficient is fixed by the linear Maxwell time (§4); the quadratic
form at finite strain is proposed. Then `−e_γ[Dγ]=Q≥0`, with equality
exactly at `Y=I` or `γ=C`. No second viscous stress is added.

**Metric and objectivity.** `Dγ` is symmetric and `D log det γ=tr L=0`.
While positive definite, `Dγ ≤ C/τ` in quadratic-form order. On any
finite interval of regular deformation this bounds the largest eigenvalue;
unit determinant then bounds the smallest away from zero. This proves
preservation without projecting a time step. For a volume-preserving
change of labels of Jacobian `R(ψ)`, `DR=0`, `h→RhRᵀ`, both `C,γ`
transform by `R⁻ᵀ(·)R⁻¹`, and `Y,L` by similarity. Spacetime rotations
and boosts preserve `h`; rates are taken on body components along the
worldline, not on components in an uncorrected rotating spatial frame.

**Held strain.** With `h` fixed, `Z=C^(-1/2)γ C^(-1/2)` obeys
`τ DZ=I−(tr Z⁻¹/3)Z`. Its eigenvalue differences decay at least as fast
as `exp(−Δproper_time/τ)` since `tr Z⁻¹/3≥1`. Unit determinant forces
`Z→I`. Exactly, `s(χ−χ_initial)=μ(Φ_initial−Φ)`; at full relaxation
all the initial shear energy has become heat. The same equality does
**not** hold under general deformation, where strain also does work.

## 3. A conserved current, not just a heat counter

Define `H=h⁻¹`, `W=2∂e/∂h` at fixed `γ,χ`, and `Π_A^μ=∂e/∂Ψ^A_μ`.
Differentiating `s` and `C` gives

    W = H {[(m+χ)s + 2b] I − μ dev Y},       Π = W Ψ g⁻¹,
    T^μ_ν = Π_A^μ Ψ^A_ν − e δ^μ_ν,           T = T_cold + sχ u⊗u  (upper).

`H Y` is symmetric. The thermal term follows from
`Ψᵀ H Ψ = g + u♭⊗u♭`. In the instantaneous rest frame put `P=Ψ_spatial`,
`F=P⁻¹`, `B=s^(2/3) F γ⁻¹ Fᵀ` (similar to `Y`). Then

    T⁰⁰=e,   T⁰ⁱ=0,   Tⁱʲ=S_ij,   S=b I−μ dev B,
    σ′=−dev S=μ dev B,             Q=σ′:σ′/(2μτ).

`σ′` is tensile-positive Cauchy shear. The mean momentum flux is **b**,
not just `p`: the `μ(s)` derivative matters. Consequently `s≤1` bounds
the volumetric reserve, not the full mean stress (at `s=1`, any `Φ>0`
gives `b>P_c`). At elastic isotropy `S=pI` even with nonidentity memory;
at `s=1,χ=0` the rest energies are `1, 3/2` and enthalpies `3/2, 2`.

For smooth gradients the exact product rule is

    ∇_μ T^μ_ν = Ψ^A_ν ∇_μ Π_A^μ − f_ν,
    f_ν = e_γ[∂_νγ] + s ∂_νχ,
    u^ν ∇_μ T^μ_ν = Q − s Dχ = 0.

Mixed derivatives of each `ψ^A` commute. **Use the three spatial
projections** `(δ_λ^ν+u_λ u^ν)∇_μ T^μ_ν=0` for the body equations.
Together with the rates, these imply full `∇_μ T^μ_ν=0`. Equivalently
`∇_μ Π_A^μ=H_AB Ψ^{Bν} f_ν`. The frozen homogeneous equation
`∇_μ Π_A^μ=0` would leave `−f_ν` even when `u·f=0`. Dropping the
thermal store would instead leave `u·∇·T_cold=Q`. The comoving form
of the first law is `De+e ∇·u+S:∇u=0` with `S` extended spatially.
For example `∇_μ(sχ u^μu^ν)=Q u^ν+sχ Du^ν`: **acceleration of stored
heat costs momentum**.

**Entropy.** Take any specific entropy `ζ` with `χ=χ(ζ)` zero at the
reference isentrope, `Θ=χ′>0`, `χ″>0` (specific heat `Θ/χ″>0`).
Then `∇_μ(sζ u^μ)=Q/Θ≥0`. Equivalently integrate `dζ=dχ/Θ(χ)` on
this branch. `χ=0` denotes no *added* heat, not absolute zero.
If the thermal energy introduces no shear response or pressure, its
dependence on `s` is forced: `s∂_s e_th−e_th=0` gives `e_th=sχ(ζ)`.
This is the minimal local store with those restrictions. It raises the
energy per dilute hot label, not the conserved cold mass `m`.

There is a source cost even at isotropy. The [sheet 1541–1567](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1541),
[modular Lean](../../repos/asymmetric-tensor/AsymmetricTensor/FutureTargets.lean#L374)
and [standalone v6.1](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L5794)
use `e+p=Θ × entropy density` in the vacuum argument. Imposing that
unchanged here would require `Θ(ζ)ζ=m+χ(ζ)+s` at every relaxed density,
impossible on an interval at fixed `ζ`. R1 has an independent conserved
number, hence a chemical-potential term `s(m+χ+s−Θζ)` in that Euler
identity. Neither a temperature curve for this material nor a sink for
its heat follows from that vacuum argument.

## 4. Linear stress, modes and characteristics

Linearize about any uniform relaxed rest state, choosing body axes with
`γ=I`. For small spatial displacement strain `ε` and memory `γ=I+2Z`,
`tr Z=0`, `C=I+2ε′` to first order. Thus

    τ DZ = ε′−Z,     σ′ = 2μ(ε′−Z),      τ Dσ′+σ′ = 2μτ Dε′.

The heat source starts at second order. `δb=−K tr ε`, `K=s²`; no
bulk relaxation. At proper frequency `ω` with `exp(+iωt)` and `d=ωτ`,
`σ′=2G* ε′` gives `G*=μ(d²+i d)/(1+d²)`, including the sign of CM's
loss modulus. In a moving frame `D` is a proper-time derivative.

For a rest-frame Fourier mode `exp(λt+i k·x)`, write `k=|k|`,
`w=s(m+χ+s)`, `a²=K/w`, `c_T²=μ/w`, `c_L²=a²+4c_T²/3`. Combining
momentum with `Dδp=−K div v` and the Maxwell equation gives

    transverse velocity:  λ² + λ/τ + c_T² k² = 0,
    longitudinal:         λ³ + λ²/τ + c_L² k² λ + a² k²/τ = 0.

For `k>0` both transverse polarizations decay. The cubic has
positive coefficients and `c_L² k²/τ > a² k²/τ`, so its roots have
negative real part by Routh–Hurwitz. Unforced stress components relax
at `−1/τ`; heat and compatible static relabellings may be neutral.
At `k=0` uniform velocities and conserved densities need not decay.
These are equilibrium modes, not extra front velocities.

**Principal part away from equilibrium.** Use compatible variations of
`Ψ` (curl constraints imposed). The source `f` contains only first
derivatives of the internal variables, not derivatives of `Ψ`. The five
memory variables and one thermal variable obey transport equations with
algebraic right sides. Their principal block is `(u·ξ)I₆`, with coupling
into momentum but none back at principal order. For `u·ξ≠0` the elastic
symbol is therefore frozen at the **current** `γ,χ`. On the compatible
rest-frame subspace a positive acoustic matrix makes the elastic block
invertible at zero speed; the off-diagonal coupling then adds no Jordan
chain to the material modes.

In physical rest-frame displacement coordinates `M=eI+S` is the
inertia and `A(n)` the frozen acoustic stiffness for a unit direction
`n` (`A v = λ_speed² M v` for polarization `v`). Relative to the cold state
at the same `h,γ`:

    M_hot = M_cold + sχ I,          A_hot(n) = A_cold(n).

Indeed the thermal current has `δT⁰ⁱ=sχ δv_i` and `δTⁱʲ=0` at rest.
For any direction with `0<A_cold≤M_cold` and positive cold inertia,
the Rayleigh quotient for every polarization stays positive and cannot
increase; the ordered squared speeds likewise cannot increase. At
isotropy both [squared speeds](SC1-ENERGY.md#3-speeds-and-the-load-ledger)
are multiplied by `(m+s)/(m+χ+s)`. Thus a fully relaxed state recovers
the spectrum at its own density **and heat**, not the unheated spectrum.
Heat is advected, not diffused. This transfers a cold directional result
for either variant; it does not turn the [sampled tangent](SC1-TANGENT.md#capacity-scan)
into a bound along unknown trajectories. No thermal pressure or heat
flux may be appended while retaining this argument.

**Energy flux is a separate test.** In the rest principal axes the
dominant energy condition is `e ≥ |S_i|` for each principal pressure.
Since `b≥0`, it suffices that `μ max|y_i−tr Y/3| ≤ (m+χ)s`, where
`y_i` are the eigenvalues of `Y`. Throughout the preregistered strain
range `|log X̂|≤2` (principal logarithms), `0<s≤1`, the left side is
at most `αs² exp(2)<s/2` for AMT's `α`. Both variants therefore pass
this local current test there. It does not bound wave speeds.

## 5. Exact controls and decision

```sh
tools/ilk-remote --lane amt-sc1-relax --no-merge cake -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B -O proto/amtflow/shatter/sc1_relax_check.py
```

2026-12-12, cake, single thread: **6/6 groups OK on the first run**.
[Rational first variations](shatter/sc1_relax_check.py) with eight blob
pins, `α=1/137`, `τ=3` in test units, both masses, `s=1,1/8`, `χ=0,1/7`.
Independent simple shears give nonsymmetric `Y`. The tests cover the
metric constraint, power, held-strain endpoint, relabelling, rotation,
boost, Maxwell response (`d=5/4`) and all twelve body-gradient variations
for the thermal symbol.

The conservation test sets a compressive velocity gradient, nonuniform
memory and heat, and obtains acceleration from the spatial `B` stress.
It differentiates the full `Ψ,γ,χ` current on this manufactured jet in
two frames. Label and four-momentum divergences vanish, `Θ∇·(sζu)=Q`,
and `f≠0`. Omitting heat production gives residual `−Q u`; the reversed
rate, missing trace projection and unchanged-inertia controls also fail
as required. No time integration.

**Pass for the proposed material subsystem under the stated assumptions.**
No deduction of AMT field feedback, a surface law, or a unique thermal
equation of state.
