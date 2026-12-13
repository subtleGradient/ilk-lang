# Independent audit of the AT137 launch estimate

## Analytic freeze

Check [AT137](AMT-CONE-LAUNCH.md) against the [raised current](AMT-CHANNELS.md)
and [AT136](AMT-CONE-RESIDENCE.md). Recompute the launch sign and slot,
test the cutoff on both signs of radial mass and a central atom, and
justify removal without global skew control. Track both positive terms
through the moving Hessian, time errors and ordered limits. Check the
curl, load and negative variation of the proposed tail. Reject any
inference from slice data to existence. Analytic only.

## Verdict · pass under the stated hypotheses

Reviewed launch blob `7d1885a` after freeze `d9ab736`. Neither bound
needs a future integral of either mixed slot separately. The tail
distinguishes absolute variation from cancellation.

### Launch sign and cutoff

In units `c=1`, integration by parts on the future half-space gives
the lower endpoint `−J⁰ν ψ_ν`. With `ψ_ν=∂νΦ` there is no metric
sign on the time derivative. Only in the interior does the Hessian
combine `J⁰ⁱ+Jⁱ⁰=2m_i`. In the [rest convention](AMT-CHANNELS.md#force-energy-and-moving-faces)
the two entries are respectively `+P_c α V_i` and `−P_c α V_i`.

Write `r=|x−c(0)|`, `n=n₀`, `b=c′`, and use cutoff scale D.
At zero the boundary functional is

    ∫ ζ f′(r) b(0)·n dρ₀ − ∫ a_D d(n·j₀),
    a_D = ζ f′(r) + F(r) ζ′(r/D)/D.

The stationary cutoff contributes no time derivative. Since both F
and ζ′ are nonpositive, `0≤a_D≤1+3L‖ζ′‖∞/D`. An outward atom
subtracts, an inward atom costs at most this factor times its mass,
and both derivatives vanish at the center. This proves the upper
bound without subtracting two potentially infinite integrals.

At fixed D extend the smooth path locally across zero for smoothing
the test alone. Uniform convergence of first derivatives on compact
support handles the measures; bounded Hessians converging almost
everywhere suffice against local L¹ coefficients. Then at fixed R,L
the symmetric contraction is dominated uniformly for large D by
`C(R,L,c)(ρ+p)` on `[0,2L]`. Thus the bulk limit is at most
`vE+B_in`; no boundary limit theorem for the full momentum is needed.

### Independent budget check

Let `g=∇F`, `H=∇²F`, `h=tr H`. Differentiating twice gives the bulk

    χ H:N + 2χ′ g·(m−ρb) + χ″ Fρ − χρ g·b′,
    N = pI + K − m⊗b − b⊗m + ρ b⊗b.

Inside R, `|m|≤ρ+p/2` and `e≤p` give
`tr N≥(1−v)²ρ+p`. Between R and L the tangential projector on
`p(I−b⊗b)` alone gives at least `ph/2`; the remaining square
is positive semidefinite. Outside L, `‖H‖≤3h`, `tr K≤ρ` and
`|m|≤ρ+√(ρp)` give `H:N≥h(p−12ρ−6√(ρp))≥h(p/2−30ρ)`.
Here `h≤1/(2L)`. Thus reserving `ph/6` still leaves the claimed
core coefficient `(1−v)²/(8R)` on both densities, less `15ρ/L`.

The mixed error costs at most
`χph/12 + 4|χ′|ρ + 24L(χ′²/χ)ρ` by `|g|²/h≤2L` and Young's
inequality. The squared bump makes the quotient bounded by four
times the squared derivative of the underlying bump. The negative
tail costs at most `30E`; the remaining cutoff costs are bounded by
`E∫(4|χ′|+24Lχ′²/χ+3L|χ″|)dt=O(E)`. Acceleration costs `EV`.

Consequently on `[0,L]` the core term plus `∫ph/12` costs at most
`CE(1+V)+B_in`. Restrict pressure to `s≤L` and replace h there by
`1/max(R,s)` **before** increasing L. Monotone convergence gives
the full future core bound at fixed R. Drop the core and decrease R
to zero for `∫p/s`; the center curve has zero spacetime volume.
Only solving for the core incurs the inverse squared speed margin.

### Tail check

Center the launch at zero and take slip `ε curl[κ(r)(e_z×x)/r²]`
with κ zero near zero and one outside a ball. The curl ensures zero
divergence through the transition. Outside, differentiating `r⁻²`
cancels the `2e_z/r²` term except for `2x z/r⁴`. With other loads
zero, small positive ε keeps `q=1−|V|²/α` uniformly positive.
The energy tail costs `O(ε²)∫dr/r²`, whereas incoming momentum costs
`2π P_c α ε ∫dr` from the southern hemisphere alone. The net radial
flux on each sphere vanishes, so this example fails the variation
test even though radial tests cancel. It proves neither necessity
of that test nor existence of a conserved future extension.
