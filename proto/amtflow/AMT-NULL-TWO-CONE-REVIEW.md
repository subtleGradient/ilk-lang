# Independent audit of the two-clock loaded cone

## Freeze · AT229

Review [AT229](AMT-NULL-TWO-CONE.md), Git blob
`41b734e9918dfe406ef98ae5c10927fea9387757`, on its full stated
domain. Reconstruct the lower-entry signs, both reactions, symmetric
work and constraints. Differentiate the axis and wedge twice; check
each quoted margin separately from the conclusion. Require positive
Legendre energy and exclusion of both signs of speed outside the
**F** cone for the coupled system, including drifting χ, oblique
polarizations, exact and approaching null fields, and zero-speed
constraints. Require a flux-to-ray argument. Reject any unsupported
step or exhibit a replacement bound with explicit slack.

Analytic OURS comparison only under [relativistic admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md). No solver, PP
identification, emission or physical admission test.

## Verdict · pass on the stated local domain

The bounds survive jointly. The generic Hessian perturbation suffices
for the Legendre test but would lose the transverse margin as `R→0`.
The plane restriction restores the missing factor of `1−1/v²`.
The result is containment, not equality with the fastest ray.

### 1. Signed variation and work

Use signature `−+++` and [AT181 entries](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction).
Write `p=(s₀,a), r=(w,d)` as lower components. Then

    E_G=E−h(s₀d−wa),    b_G=b−h a×d.

`I(G)=−G_μν G^μν/4` gives `M=−G` with both indices raised.
With `I=(E²−b²)/2, J=E·b, X=(I,J), t=1−W`,
`A=1+2I/t, B=2J/t, C=|X|²/t²`, the first variation of N is
`2X·δX/t+C δW`. At φ rest (`s₀=s=√(−p²)`, future branch),

    D=E_G+(A−1+C)E+B b,     H=b_G+(A−1−C)b−B E,
    N_p=(0,−2C E×b/s).

The wedge variation contracts to `h M^μν(δp_μ r_ν−δr_μ p_ν)`.
Thus the two currents are `−m_p p^♯+N_p+h M r` and
`−m_r r^♯−h M p`, with `m_l=(3+2l²)^(−1/2)` from the
[matched pressure](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics).
In particular their wedge densities are `−h E_G·d,+h E_G·a`.
Writing `f^ν=∂μ N_F^μν`, the divergences **without** the wedge
terms must equal `+h f·r,−h f·p` respectively: symmetric gradient
derivatives drop out and `div M=−f`. At N identically switched
off these sources vanish.

The gauge tensor has entries `−D_i, ε_ijk H_k`, hence
`D_t=−curl H, b_t=curl E`. These preserve both zero divergences;
`a_t=∇s₀, d_t=∇w` preserve both zero curls and imply closure of K.
With `l=p,r`, the improved translation tensor is

    T^μ_ν=δ^μ_ν L−Σ j_l^μ l_ν−(M+N_F)^μα F_να.

Closure and the divergence equations cancel its divergence by
the product rule. The M terms combine to `−M^μα G_να`, giving
exactly Maxwell stress with `I(G)`; each pure pressure contributes
`Pη+m_l l^♯⊗l^♯` with raised slots. The remaining N part is the
metric variation of a scalar; explicitly in φ rest its energy flux
is `−(A−1−C)E×b−2C E×b`, equal to its momentum, and the B
cross terms in spatial stress cancel. Thus total flux
`Σ l₀ j_l,sp−E×H` equals `−Σ j_l⁰ l_sp−D×b`. Energy is
`Σ l₀ j_l⁰+D·E−L`; at unit aligned field-free rest its tangent
is the sum of the two charge differentials. Subtracting that
tangent and the rest value gives the claimed local relative energy.

### 2. Full second differential and kinetic margins

For straight variations `δp=(ρ,g), δr=(σ,k), δF=(e,y)`, let
`z=−g/s, S=E×b, T_M=W Id−EEᵀ−bbᵀ`. Axis velocity `−a/s₀`
has derivatives `z,−2ρz/s` at rest. Expanding the boosted energy
`(W+2S·V+T_M[V])/(1−V²)` gives

    W′=E·e+b·y+2S·z,
    W″=e²+y²+4(e×b+E×y)·z−4ρ S·z/s+2(W Id+T_M)[z].

Here `X′=(E·e−b·y,b·e+E·y)`. Differentiating N again and
completing its square gives the complete form

    Σ m_l[−δl·δl+2m_l²(l·δl)²]
    + A(e²−y²)+2B e·y+C W″+2|tX′+X W′|²/t³
    + 2h Q(δF,δK)+h² Q(δK,δK)+h Q(G,δ²K),

where clock dots are Minkowski and `Q` is electric minus magnetic
pairing. `δK=δp∧r+p∧δr, δ²K=2δp∧δr`. No axis derivative
acts on the Maxwell square of G.

`R=W²−|S|²` implies `C≤1/225, A≥13/15`. Before the Q correction
the time block exceeds `0.8 Id` since `g=k=y=0`, `m_l>0.9`.
For the spatial block `e=ρ=σ=0`:

* `|d|²<1.1/63`, hence the χ cost retained is at least
  `0.9(1−2·1.12²·0.14²)>0.85` per `|k|²`.
* `|tX′+X W′|≤(t+W)√(2W)|y|+2W²|z|`.
  Thus the square costs at most `4(2W|y|²+4W⁴|g|²/0.9)/t³`,
  below the quoted `0.61,0.001` coefficients.
* `4|E||z|≤2|g|` and `2(W Id+T_M)[z]≤0.5|g|²`.
  Splitting `2|y||g|` gives the other losses `2C,1.5C`.
  Retained coefficients exceed `0.247` magnetic and `0.892` for φ.

Euclidean `|r|²<1.1·65/63`, `|p|²<1.1`, so both norms are
below 1.1. With `L_c²=|δp|²+|δr|²` Euclidean, the wedge norms
are bounded by `√2·1.1 L_c` and `L_c²`; `|G|≤√(1/8)+1.21/128<0.38`.
Splitting the mixed Q term equally costs at most `1.6/128`
on each block of variations, plus `2.56/128²+0.38/128` on
the clocks, total coefficient below `0.016`. Thus even the
quoted `0.02` leaves time and negative spatial margins `0.78,0.18`.
For time and space variables x and y (now whole blocks), `π=L_x`,
the Hamiltonian Hessian evaluates to
`|δπ−L_xy δy|²_(L_xx⁻¹)−L_yy[δy]`. This proves local positivity
without assuming small mixed time-space derivatives.

### 3. Coupled symbol and actual ray support

For phase `n·x−v time`, `|n|=1`, nonzero v forces
`(g,k,y)=−(nρ,nσ,n×e)/v`. Also `v δD=n×δH` and
`v δj⁰=n·δj_sp` for each clock, so the Hessian contraction
`e·δD−y·δH+Σ δl·δj_l` vanishes on a mode. The divergence
and gradient constraints follow automatically. Take either sign
`|v|>q=√(1−R(F))≥√(255/256)`.

* φ retains `0.9(5/2−256/255)>1.34`. For χ the worst projection
  satisfies `|r·δr|≥|w|(1−1/(8q))|σ|`. The coefficient
  `0.9[−1/255+2·0.9³(1−1/(8q))²]` exceeds `0.99`.
* The two indefinite axis terms divided formally by their common
  factor C have magnitude bounded by coefficients
  `4√((1+256/255)/8)/√0.9<3` on `|eρ|` and
  `4/(16·0.9q)<0.51` on `ρ²`. The remaining axis quadratic
  is nonnegative. Young's inequality gives the stated
  `C(|e|²/2+5.01ρ²)` loss, valid also at C zero.
* `e·y=0`. Reserve `C|e|²` from the gauge block. The remaining
  longitudinal coefficient is A and transverse is
  `[A(v²−1)+C]/v²`. For `v²<1` it is nonnegative because
  `At²≤1−W²` and `1−v²<R`. Otherwise it dominates
  `0.8 a_v` for `a_v=1−1/v²`. This leaves `0.8 P_e` with
  `P_e=e_L²+max(a_v,0)|e_T|²`.
* Both varied clock covectors are parallel, so `δ²K=0` and
  `hδK=(u₁,−n×u₁/v)` in field entries. Its electric norm
  is bounded by `1.6√(1+256/255)|h|Z<3|h|Z` for nonzero
  `Z=√(ρ²+σ²)`. Thus the Maxwell increment is the change of
  `e_L²+a_v|e_T|²` under `e→e+u₁`. Positive weights at most
  one lose at most `0.4P_e+2.5|u₁|²`. For negative weight
  `|a_v|≤R/q²≤2C`; use `4|e||u₁|≤|e|²/4+16|u₁|²`,
  adding `2|u₁|²` inside the C factor for the square.

Together these give `0.4P_e+C|e|²/4+0.926 Z²` as a lower
bound (`0.95−5.01/225−9(2.5+18/225)/128²>0.926`).
At exact nullity, including F zero with G nonzero, `|v|>1`
makes both weights positive. There is no uniform transverse gap
claimed at equality. A nonzero mode outside q is impossible.

Finally in Hamiltonian variables U the evolution has form
`U_t+B^i ∂i H_U=0`. Curl blocks have opposite signs and
antisymmetric directional matrices; scalar blocks are matching
negative divergence and gradient. Thus `B(n)` is symmetric.
With `S_H=H_UU>0` the symmetric pencil is
`(S_H B(n) S_H,S_H)`. Every eigenvalue, including reduction
zeros, lies in `[−q,q]`. Hence every perturbation has normal
quadratic flux bounded in magnitude by q times its quadratic
energy **for every n**. Intersecting those half-spaces gives
the ray ball; the local energy estimate applies also at multiple
roots. This transports under joint boosts of the state and
observer. It neither guarantees continued residence in the
domain nor identifies either independent clock with PP motion.
