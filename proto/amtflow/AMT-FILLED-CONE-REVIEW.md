# AT286 · Independent audit of the filled clock

## Freeze

Target: [filled cone](AMT-FILLED-CONE.md), working blob
`98dd92877fab0d3cdd72a0a0d181e3adb6782ed4` read before this freeze.
Exact local analysis, no numerical tolerance. OURS; under
[relativistic admission](../../.tasks/task-shatter-relativity.md)
this tests a scalar comparison only. No physical launch.

1. Reconstruct the scalar flux on fixed-rate shells. Fail rigidity if a
   smooth angular degree of freedom survives in the Hessian, including
   at light speed. Test the charge on an independent boost.
2. Bound the quartic control for all covector directions, checking
   time orientation, polarity, strictness and the zero correction limit.
   Remove the quartic as a negative control.
3. Derive translation balance and test the antisymmetric part on a
   tilted solution. Separate symmetry from conservation and check the
   affine freedom.
4. Reconstruct the partial Legendre transform, relative work balance,
   compatible characteristics and signed recording test. Fail if either
   sign lacks local coercivity or a claimed ambiguity is distinguishable
   by the stipulated metric alone.

## Verdict · pass within the stated local scalar scope

Exact matching and symmetric canonical stress **independently** rule
out a cold, light-at-rest clock paying for arbitrary small active drift.
Containment alone does not. The quartic example conserves translation
momentum; its defect is a **boost** current, not a spatial torque.

### 1. Integrate the flux before the action

Write `x=b^♯`, `F=L_b`. In the material frame the
[AT277 metric](AMT-CONE-DRIFT.md) is `diag(−q,1/q,1/q,1/q)`.
The odd and even parts of `H[(±q,n)] = 0` for every unit n give
`H⁰ⁱ=0`, `Hⁱʲ=−q²H⁰⁰δij`. Thus with positive time sign

    dF = −A dx + B x (x·dx),      A=q²H⁰⁰>0,
    s² B = A(q⁻²−1),             x·dx=−s ds.

On a shell `dF=−A dx`. Commuting two shell derivatives yields
`(∂₁A)∂₂x=(∂₂A)∂₁x`; independent tangents force both coefficients
to vanish. Hence locally `F=−A(s)x+c(s)`. Radially,
`c′=(A′−sB)x`. A fixed vector parallel to every x in a shell patch
must vanish, so `c` is constant and `B=A′/s`. This never divides by
the cone deficit. Integrating `F·db` gives `P′=sA` plus the affine
ambiguity and `sP″/P′=q⁻²`. External parameters stay fixed.

Take `b=(cosh h,−sinh h,0,0)` in the unchanged bath. At `s=1`
the proposed finite charge bound reads `tanh²h≤0`. Every sufficiently
small nonzero h violates it.

### 2. Containment without matching

For `r<1/16`, `|w|≤(16/15)r<1/15`. Inverting the metric directly,
every reciprocal causal covector satisfies (Euclidean norm in bath)

    η⁻¹[ξ] ≤ (q⁻²−1)(u·ξ)²
           ≤ 2(16/15)² (225/224)² (226/224) r² |ξ|²
           < 3 r² |ξ|²                         (r|ξ|>0).

Here `q=1−|w|²` and `|u|²_E=(1+|w|²)/(1−|w|²)`.
Differentiating `2r⁴` twice adds `8r²I+16yyᵀ`, with eigenvalues
between `8r²` and `24r²<1`. The Hessian retains Lorentz signature
and exceeds `5r²|ξ|²` on those nonzero covectors for `r>0`.
Both positive sheets contain `dt`; taking polar cones reverses
inclusion, strictly away from the origin for nonzero r. At r zero
the cones coincide. Without the quartic a nonzero tilt gives
`H[ξ]=−(1−q²)|ξ′_sp|²<0` on nonzero reciprocal null covectors:
the Minkowski signal cone is too wide.

### 3. Which balance fails?

With the positive-energy sign `T^{μν}=Lη^{μν}−F^μ x^ν`,
compatibility cancels the gradient terms in its divergence, leaving
`−(div F)x^ν`. Symmetry requires `F∧x=0`, hence `dL=0` along
shells, after removing any constant affine flux. This gives `P(s)`
even without matching. Its light speed at one persists on the
boosted shell, where charging requires a narrower cone.

For the quartic, every constant gradient solves the equation. At
`b=(1,z)` the difference `T⁰ⁱ−Tⁱ⁰=−8|z|²z_i` is the divergence
of the corresponding orbital boost current. Spatial pairs vanish
because the spatial flux is parallel to z. No constant flux subtraction
can cancel this cubic on an open set. This test concerns the scalar
canonical tensor, not the total stress of a dynamical bath.

### 4. Work, propagation and sign

For the proposed rate law, `F=P′u`, `T=sP′u⊗u+Pη⁻¹`.
Set `v=b₀`, `z=b_sp`, `π=L_v`, `K=πv−L`. Then `K=T⁰⁰`,
`dK=v dπ−L_z·dz`. With `a=L_vv`, `m=L_zv`, `N=L_zz`,

    δ²K = (δπ−m·δz)²/a − δzᵀNδz.

At rest `(a,m,N)=(1,0,−I)`; continuity gives eigenvalues in
`[1/2,3/2]` on a sufficiently small convex chart. Taylor integration
gives the claimed quarter and three-quarter bounds for
`W=K−1−(π−1)`. In particular this is energy **minus charge**
relative to rest. The equations and signed balance are

    π_t=div K_z,    z_t=grad v,    W_t=div((v−1)K_z).

Thus compact perturbations conserve integrated W while smooth.
Each spatial derivative couples π and the matching gradient slot
by a constant symmetric exchange matrix acting on `∇K`; multiplying
by `K″` symmetrizes the system. Curl is frozen. For a nonzero spatial
frequency compatible amplitudes have `δb` proportional to the wave
covector by closure, so the flux equation gives precisely `H[ξ]=0`.
Local smooth evolution applies near rest on both sides, without a
global continuation claim.

At `z=0`, `π=P′` is strictly increasing since `P″=P′/(sq²)>0`;
`P′−1` changes sign and so does P. Yet `1±a` give the same q
and axis, and q one removes the axis from the metric entirely.
The uniform histories establish local loss of information only.
Neither a full velocity lift nor physical admission follows.
