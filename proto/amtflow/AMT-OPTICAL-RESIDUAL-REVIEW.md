# AT123 · Independent residual-scale audit

## Freeze

Review [AT123](AMT-OPTICAL-RESIDUAL.md), Git blob
`0868ddd25e5be8f3093c0591086bae4562f1b144` after `39d0885`.
Analytic only, in the fixed inertial bath with positive a and κ.
Use the [source distinctions](RELATIVITY.md) and
[admission boundary](../../.tasks/task-shatter-relativity.md).

Require exact local work and translation balances on compatible
fields, positive symmetrization and an all-direction boundary flux
bound on the stated regular set. Check which constraints propagate
and distinguish the measured cone from the baseline. Reconstruct
the quadratic release from both initial rates, test necessity with
compact solenoidal data, and bound the fixed-time remainder without
assuming smooth dependence in the top norm. Fail any claimed identity
with an uncancelled term, or any universal inequality with a compatible
counterexample. Leave nonlinear load extension to a separate test.

## Result · pass within the stated limits

The local balances, regular-set speed bound, sharp quadratic threshold
and fixed-time error hold. The speed bound is relative to q. Neither
baseline admission nor a sign at a zero of the quadratic difference
follows from these estimates.

### Signed work and translation

Use AT123 notation, `p=∇φ`, `v=gπ/κ`. At fixed p the explicit
φ derivative of H is `−Z`. Thus the scalar terms in the chain rule are

    −Zv + v[Z+κ div(gp)] + κgp·∇v = div(g²πp).

The remaining terms are `gb·curl(gd)−gd·curl(gb)=div(g²d×b)`.
Both contributions give the **negative** sign in the outward flux.

For row divergence, put `B=W I−d⊗d−b⊗b` and
`S=(P−U)I+κp⊗p`. Directly,

    ∂t(−d×b) + div(gB) = −W ∇g,
    ∂t(−πp)  + div(gS) = −Zp − (P+U)∇g.

Indeed each solenoidal vector u contributes `curl(gu)×u`,
which equals `div(g u⊗u)−g∇(|u|²/2)−|u|²∇g`.
In the second line `κ div(g p⊗p)` cancels the divergence
force and leaves `g∇U` by gradient compatibility; `−π∇v`
contributes `−g∇P−2P∇g`. The sum on the right is
`−Z∇(g+φ)=∇(aZ²)`, so **subtract** `aZ² I` from `g(B+S)`.
This stress is symmetric. The energy current is `g²` times the
momentum density, insufficient for a symmetric spacetime tensor
in the baseline coordinates.

### Symmetrizer and cone

For `C_n u=n×u`, the directional matrix multiplying the derivative
of `gX` on the right is

    J_n = [[0,−C_n],[C_n,0]] ⊕ [[0,nᵀ],[n,0]].

It is symmetric; its square projects onto transverse curl entries,
the scalar and the longitudinal gradient. Replace only the explicit
`∇φ` from differentiating g by p. Then `c=p−∇φ` obeys
`c_t=−(π/κ)c`, so compatible data stay compatible. On that manifold
both curl divergences are constant in time and `b−curl r` is constant
for the specified lift. This need not keep `div r=0` beyond leading
order. The rate inversion derivative is at least `(g−4aZ)/κ`.

The X derivative `K=∂X(gX)` has radial value `g−4aZ=1−φ−6aZ`
and tangential value g. On compact subsets of the strict regular
range, `diag(1,K)` is uniformly positive for `(φ,X)`. For a variation
`(h,Y)` the normal principal flux satisfies

    |Yᵀ K J_n K Y| ≤ |K Y|² ≤ g Yᵀ K Y ≤ q (h²+Yᵀ K Y),
    q−g = a(|b|²+π²/κ+κ|p|²).

This is the boundary estimate for a shrinking energy domain with
inward speed at least the local g; smooth coefficient derivatives
and lower-order terms enter the interior Gronwall bound. It controls
support, including zero-speed rows, without a projection. Negative
constant φ at `X=0` gives actual speed `g=q>1` even on transverse
modes. Regularity alone cannot certify the baseline cone.

### Prepared release and sharpness

Initially `π/κ=2a r·d`, so the common factor g gives
`φ_t=2a r·r_t` exactly. Write `F=(d,b)` and let
`F₁=(R_t,curl R)` be the free curl solution with data
`(D₀,curl R₀)`. Integrating its first component from R₀ keeps
`div R=0`; hence `R_tt=−curl curl R=ΔR`. At quadratic order
`π₂=κΦ_t`, `p₂=∇Φ`, and `□Φ=|F₁|²/(2κ)`. In particular
`Φ_t(0)=2a R₀·D₀`. Subtraction gives zero Cauchy data for
`D=Φ−a|R|²` and

    □D = (1/(2κ)−2a)|R_t|² + |curl R|²/(2κ) + 2a|∇R|².

In three free spatial dimensions D integrates the spherical **mean**
of this source at radius `t−s` against `(t−s) ds`, `0≤s≤t`.
Thus `κ≤1/(4a)` suffices. For necessity take `R₀=0` and
`D₀=curl[χ(x)(u×x)/2]` with smooth compact χ equal to one in a
ball about zero and constant `u≠0`. Inside its forward shrinking
ball `R=tu` and `D=(1/(2κ)−2a)|u|²t²/2`. This also exhibits an
entire region of quadratic equality at threshold.

### Independent finite-time estimate

Fix T and the smooth compact profiles. Write `O_m(ε^j)` for a bound
uniform in `H^m(R³)` through T, with constants depending on the fixed
inputs. For integer `s≥10` the symmetric estimate in a small regular
ball bounds the `H^s` norm of `(φ,X)` by `C_T |ε|`: the coefficients
are smooth, the source vanishes at rest, and the ball bounds first
derivatives by embedding. Choose ε small enough that Gronwall keeps
the solution strictly inside the ball through T by continuation.

Let `L` be the constant free curl operator and
`A(π,p)=(κ div p,∇π/κ)`. Both free flows preserve Sobolev norms
with the scalar weights of X. With `Y=(π,p)` the exact compatible
equations read

    Y_t−AY = (Z,0)+A[(g−1)Y],      F_t−LF = L[(g−1)F].

1. The first bound gives `g−1=O_s(ε)` throughout the interval.
   The scalar forcing is `O_{s−1}(ε²)` including the differentiated
   product. Free evolution with quadratic data gives `Y=O_{s−1}(ε²)`;
   integrating v gives the same for φ and hence `g−1`.
2. The curl forcing is now `O_{s−2}(ε³)`. Thus
   `F−εF₁=O_{s−2}(ε³)` and integrating `g d` gives
   `r−εR=O_{s−2}(ε³)`.
3. Consequently `Z−ε²|F₁|²/2=O_{s−2}(ε⁴)` and
   `A[(g−1)Y]=O_{s−2}(ε⁴)`. Subtract the quadratic scalar solution
   with matching initial data and integrate v again:
   `φ−ε²Φ=O_{s−2}(ε⁴)`.

These products use only the Sobolev algebra estimate. Squaring the
lift and embedding gives `sup |φ−a|r|²−ε²D| ≤ C_T |ε|⁴`.
The constant need not be uniform in T or profile frequency. A positive
lower bound for D certifies the exact sign for sufficiently small
nonzero amplitude there; quadratic equality supplies no such margin.
