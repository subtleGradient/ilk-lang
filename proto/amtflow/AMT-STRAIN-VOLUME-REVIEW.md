# Independent audit of AT297 · strain volume

## Freeze

Check [AT297](AMT-STRAIN-VOLUME.md) against the supplied Master
extraction §§12, 49, 219 and local condensed TeX. Reconstruct the
translation energy with each density and check what the conserved
sum actually implies. Independently test the two initial data sets
against the constraints and work density. Recover the sign, coefficient
and error of the release balance from the filled law and previously
reviewed bounds, or identify the first unsupported step. Analytic
source audit and mathematical control only; no physical admission.

## Verdict · pass at `9001d5e`

The mismatch survives differentiation. The filled comparison also
gives two distinct failures of the proposed identification: equal
compliance snapshots need not have equal work, and the integrated
deficit increases between launch and sufficiently late slices.

### What the printed sum conserves

In the [Master Reference](https://zenodo.org/records/20368016)
§12 (31–32) and §49 (138–140), put `B=ρ_τ c²`, `A=V_added`.
Then `mc²=BA`, `E_wave=B V_wave`. Equal energies imply
`V_wave=A=V_τ/2` for the sphere. The last equality uses the
spherical added mass assumption; the energy match alone supplies
neither that geometry nor a local displacement current.

Write `T=(γ−1)mc²` and `J` for the integral in §219 (576),
positive for work stored against the force. Equations (574–576)
give `V_kin=T/B` and `V_pot=2J/B`. Thus the multiplier `B/2`
after (575) returns `T/2`. More directly, the printed sum (1505)
and exchange (577) imply, for constant B and fixed rest mass,

    B V_total = mc² + T + 2J,       ΔT = −2ΔJ.

Losing T on stopping would store only T/2. A constant rest offset
cannot repair this. If F denotes the restoring force on the body,
stored work instead needs `−∫F·dx`; the sign convention cannot
remove the factor of two.

In [condensed TeX](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3065)
the three volumes are `V_τ`, `(γ−1)V_τ`, `J/(C_m B)`. With
[fixed added mass coefficient](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2555)
their sum times `C_m B` gives `mc²+T+J`. Equivalently multiply
all three volumes by `C_m` and use B. This checks normalization
for a fixed species, not conservation across changes of coefficient.

### Two controls and one trajectory

From the [filled action](AMT-FILLED-OVERLAP.md), at `p=dt` the
filled momentum drops out of the relative Legendre transform:
`e=r₀ j_χ⁰+E·D−(L−L₀)`. For either preparation `E=r_sp=0`,
so `D=0`, `Q=a²`. The spatial clock gradients vanish on the
slice; a variable initial rate is allowed. The toroidal field has
divergence `∂_φ a/R=0` at cylindrical radius R off axis and
vanishes near the axis. Small amplitude keeps both in the chart.

| Data | `r₀ j_χ⁰` | `L−L₀` | `e` |
|---|---:|---:|---:|
| Relative rate | `a²+8a⁴` | `a²/2+2a⁴` | `a²/2+6a⁴` |
| Azimuthal field | `0` | `−a²/2+2a⁴` | `a²/2−2a⁴` |

The gap `8∫a⁴` rules out any common map from the entire q slice
to work. For the rate launch `a=δf`, the first row gives exactly
`4W−S(0)=24δ⁴∫f⁴` for `S=2∫Q`.

To check what survives propagation, use the [bath variables](AMT-FILLED-ESCAPE.md)
and [reviewed estimates](AMT-FILLED-ESCAPE-REVIEW.md). The linear
part of `s−1` is `j_φ⁰−1`; the spatial filled gradient enters s
only at second order. Boost corrections to the other slots multiply
two perturbations. Since the canonical inverse first changes at cubic
order, subtraction of the two quadratic forms gives

    4e−2Q = 2|∇φ|² − 4κ D·∇χ + O(|U|³).

The mixed integral vanishes by `div D=0` and compact support.
The filled block starts at zero and its free evolution is decoupled.
Integrating the L² forcing bound `C_f |δ|³/(1+t)²` by free
unitarity gives `‖∇φ‖₂≤C_f |δ|³` uniformly. The integrated
remainder costs at most `C ‖U‖∞ ‖U‖₂²`. Hence

    S(t)−S(0) = 24δ⁴∫f⁴ + O_f(|δ|⁶ + |δ|³/(1+t)).

For example at `t=|δ|⁻²` the error is `O_f(|δ|⁵)`, strictly
smaller than the positive leading term for sufficiently small
nonzero δ and fixed nonzero f. This requires neither monotonicity
nor transverse emission. It rejects the deficit integral in the
comparison law, not an independently defined source volume.
