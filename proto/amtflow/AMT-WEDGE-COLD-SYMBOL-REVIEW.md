# Independent check of the cold symbol obstruction

## Freeze · AT116

Review [AT116](AMT-WEDGE-COLD-SYMBOL.md), working blob
`045360bda84928ff3454317d5f091761276eb342`, against the χ=1
[AT110 action](AMT-WEDGE-ACTION.md). Analytic falsifier only under
[relativistic admission](../../.tasks/task-shatter-relativity.md);
flat bath, signature −+++, c=1. No material or solver admission.

Reject the witness if either scalar residual survives on the proposed
background or linearized wave, the kinetic form degenerates at positive
amplitude, the wave is invisible, or varying its speed also varies
the apparatus normal. Check the massive lower-order terms exactly.
Challenge characteristic transfer with derivative cancellations and
constraints; identify what must converge and what fails for a singular
pencil. Use exact identities, no numerical tolerance.

## Verdict · passes for a regular, mode-preserving replacement

### Check via the one-form residual

Write `J^a=∂_b F^{ba}−μ²R^a`. Varying `R=λ dβ` tests J against
`dβ` and tests the divergence of `λJ`. For `β=εy, λ=f(x)` the
only possible component is `J^y=ε(f″−μ²f)`. Both `ε(1+x)` at
μ=0 and `ε exp(μx)` at fixed μ>0 therefore give exact solutions,
even of J=0. The scalar velocity Hessian is
`diag(ε²,D)`, `D=f′²+μ²f²>0` for ε>0, from the electric square
and temporal mass. `B_z=εf′`, `r_y=εf`, E=0. Every fixed finite
jet of R,F is O(ε²) on the bounded ball; the potential jets are
O(ε). This alone says nothing about normalized auxiliary directions.

Now `δβ=ψ(t,x,z), δλ=0` gives `δR=f dψ`. Direct differentiation
with `□=−∂tt+∂xx+∂zz` gives

    δJ^y = 0,
    δJ^x = f′(ψ_tt−ψ_zz)−μ² f ψ_x,
    ∂_a δJ^a = −μ²(f′ ψ_x+f □ψ).

The last line uses antisymmetry. Thus the first scalar variation
vanishes and the second is

    f′ δJ^x + f ∂_a δJ^a
      = D(ψ_tt−ψ_zz) − ∂x(μ² f² ψ_x).

The stronger equation δJ=0 is unnecessary. In fact `δE_x=−f′ψ_t`
is visible and generally has nonzero divergence for oblique waves.
An extra Gauss constraint could discard the witness. Closure and
simplicity instead follow identically from the perturbed pair.

### Frequencies at one detector

For μ=0 the equation reduces to `ψ_tt=ψ_zz` with arbitrary x
dependence. For μ>0, `D=2μ²f²`; the normalized x operator is
`−∂xx/2−μ∂x`. Conjugating by `exp(−μx)` gives `−∂xx/2+μ²/2`.
Hence for phase `k n·X−Ωt` (unit n, `n_y=0`), using the conjugating
envelope in the massive case, the exact squared frequencies are

    k² n_z²,                 k²(n_z²+n_x²/2)+μ²/2.

Rotate the gradients' x axis about a fixed y perpendicular to the
apparatus n. As `0<|n_z|<1` varies, the positive limits of Ω/k fill
`(0,1)` and `(1/√2,1)` respectively. These are normal characteristic
speeds, not ray magnitudes or a proof of compact signal support.
For either fixed interior speed v the AT110 target exceeds v when
`α⁻³ ε² f² < 1−v`, possible uniformly on the ball, not uniformly
over orientations approaching v=1.

### Why a derivative change cannot hide this family

Fix ε and orientation first. Assume local linearized solution transfer
and local recovery of δF by finite differential operators with smooth
enough coefficients on this patch, in the same spacetime coordinates.
No uniform bound on these operators as ε→0 is needed. Applied to the
exact complex wave, the forward operator gives the same oscillatory
factor times a finite sum of powers of k and Ω with smooth coefficients.
After extracting the highest possible power of k this is analytic in
1/k near zero, since v>0.

If the replacement symbol at `(v,n)` were invertible at the event,
it would be invertible on a neighborhood. In the linearized evolution
the highest power of k tests the top amplitude against this symbol.
That amplitude must vanish **throughout the neighborhood**, so its
derivatives vanish too. Descend through the expansion: every coefficient
vanishes, contradicting recovery of the nonzero electric wave. This
handles cancellations of the leading differential map, even when the
inverse takes derivatives. Mere agreement on background values or
nonlinear solutions without tangent transfer does not suffice.

Consequently each v is a root at every positive ε for its background.
At the same event require convergence of **all principal coefficients**
to one common limit, including any dependence on auxiliary state or jets.
Continuity then puts every v in the cold determinant. For N square
first-order evolution rows its leading coefficient is `det A⁰≠0`,
so at most N distinct roots are possible. Additional constraints can
only reduce this set. For higher order the argument needs a regular
principal pencil at this normal, not merely a nonzero full dispersion
polynomial with lower-order terms.

As a negative control, the undivided scalar wave row above has all
principal coefficients tending to zero. Its cold polynomial vanishes
identically; dividing by D instead retains the rotated axes. Neither
provides the hypothesized common regular symbol. The contradiction
excludes that class of reformulations for each action separately,
without assuming a differentiable inverse at vacuum or deciding
which preparations a different material law admits.
