# Independent audit of the AT150 cold edge

## Freeze

Test the [exact edge argument](AMT-RECOIL-EDGE.md) against the
[connection conventions](AMT-CONNECTION.md#two-completions-and-the-free-case).
Reconstruct all four implicit solves, both traces, the sign of recoil
and the Maxwell remainder. Attack uniformity at interior zeros near
the exposed set, a pure magnetic field parallel to the cap normal,
frame tilt and cutoff leakage at both open ends. Reject any reliance
on a bound of curl by rotation speed, a derivative bound relative to
skew amplitude, or promotion of leading closure to exact closure.
Analytic review only.

## Verdict · pass under the stated edge hypotheses

Reviewed blob `47c024d` after freeze `03d8c78`. All four choices force
`D=A=0` on the slab. The essential gain is in the **contracted**
connection. The full connection need not be small compared with `√D+|A|`.

### Cold limit and implicit connection

Use `η=diag(−1,1,1,1)` for the unit axis, its dual and both current
raises. In its inertial rest tetrad `S=diag(−q,1/q,1/q,1/q)`, so
`B=diag(D,D/q,D/q,D/q)` and `det S=−q⁻²`. Differentiate in the fixed
bath chart, not in a varying tetrad. With `w=√D+|A|`, bounded boosts
and `|e|²≤aD`, `0≤a=α³<1`, give `w² ≍ D+|b|²`.

At the compact exposed set the open zero side supplies vanishing
Hessian of D and first derivatives of A by continuity. For any `h>0`
take a tube with `‖∂²D‖≤h`, then a smaller tube where a step of length
`√(2D/h)` stays inside the first. Taylor expansion against the gradient
and `D≥0` give `|∂D|≤√(2hD)`; at any interior zero the gradient is zero.
Thus `∂S,∂B=O(|∂D|+D|∂u|)=o(w)` uniformly. Only `∂A=o(1)` follows
from this argument, including near nodes where `A=0` but `∂A≠0`.

Let `L_A Γ` denote the sum of the two connection actions subtracted
from `∂A`. With `C=LC(S)` the actual inverse needed is

    (I + K G L_A) Γ = C + K G ∂A.

For PP-eta `G=η`; for PP-S `G=η+O(D)`. Half uses `K=T/2`; metric
uses `2K_rij=T_rij+T_jri−T_ijr` with S lowering and undoing the
first index. Both maps stay bounded. In all four cases the perturbation
norm is `O(|A|)<1/2` sufficiently close, so the inverse norm is at
most two. Hence `Γ=o(1)` and `T−η∂A=O(D|∂A|+|A||Γ|)=o(w)`.
No invertibility at high load is needed.

With derivative slot first among the lower pair, put `t_λ=T^μ_μλ`.
The traces `Γ^μ_μλ, Γ^μ_λμ` are respectively
`−∂λ log q + (t_λ,0)` for metric (the second trace of K vanishes)
and `−∂λ log q + (t_λ/2,−t_λ/2)` for half, adding the scalar to
each entry. First use **both** connection terms crudely in conservation:
`j=div A^♯=−div B+O(|Γ||J|)=o(w)`. Then `t=j♭+o(w)` and the first
trace times J is `o(w²)`. This avoids circular use of a small trace.
At a joint zero conservation itself gives `j=0`.

### Maxwell sign and possible loss of control

The free-index contraction on B costs `o(D)`; on skew it is
`T^ν_μλ A^μλ/2 = ∂^ν Z + o(w²)` with `Z=A_μλ A^μλ/4`.
In particular the time derivative enters with a minus. Check the
combined correction directly:

    N^μν = M^μν + Z η^μν = A^μλ A^ν_λ,
    ∂μ N^μν = j^λ A^ν_λ + ∂^ν Z.

Indeed contraction of `dA=0` with `A^μλ` makes the two differentiated
cross terms equal, giving `2 A^μλ ∂μ A_ρλ = A^μλ ∂ρ A_μλ`.
Thus the gradient cancels in `div(B+N+A^♯)` and the remaining Maxwell
term is `o(w²)`. Leading closure alone leaves an uncontrolled contraction
of A with `dA`. Neither exact closure nor the rest-frame slip inequality
is inferred here from [packet matching](AMT-CONNECTION.md#orientation-time-slots-and-the-lean-hypothesis).

For `A₀ᵢ=−eᵢ`, `Aᵢⱼ=−εᵢⱼₖ bₖ`, the mixed row of N is `−e×b`.
Squaring the covector contraction in the rest frame gives exactly

    (B+N)[τ,z] = Dτ² + (D/q)|z|² − (e·z)² + |τe + z×b|².

This retains `cD` times the squared Euclidean bath covector norm by
bounded inverse boosts. For `D=e=0`, `z` parallel to b, the square
vanishes. The cap Hessian instead gives `2|b|²` there at alignment.
As a check on the exterior assumption, a transverse boost of speed v
would change this pure magnetic contraction to
`[2+(1−2K₀)γ²v²]|b|²`, potentially negative. Fixing `K₀` **before**
shrinking the cap makes the tilt error uniformly `o(D+|b|²)` because
u returns to bath rest. The aligned load terms
`3D/q−|e|²−2K₀(D+|e|²)` cost at most `C D` from below.

### Localization and strictness

Take a closed time interval of radius r about a nonzero event inside
the slab. With y strictly outside the support ball, choose `K₀r²`
larger than the range of `|x−y|²/2` on that ball. Both outer time
strips then lie strictly below the event level on support. The maximum
H is attained inside; `|∇ₓ f|≥m>0` exposes every maximizer to `f>H`.
Compactness forces all occupied thin caps into any neighborhood of
this set. Put time cutoff derivatives in the strips and spatial ones
outside the ball. There is no flux through either cutoff.

For `g=f−H+δ`, `g₊^k` is `C²` for integer `k≥3`, sufficient by
integration by parts (or smoothing). The skew Hessian pairing is zero.
Write `|df|≤L` on support in the cap and `|F|≤ε(D+|b|²)`. Choose
`εL≤1/2`, then `δ(C+1/2)≤(k−1)cm²/2`. Since `0<g≤δ` there, the
integrand after division by `k g^(k−2)` is bounded below by

    (k−1)cm² D/2 + g |b|²/2.

Every cap intersects the open nonzero set by the definition of support;
the slip bound excludes a purely electric exception. This contradicts
the zero integral even for an arbitrarily flat edge. The test supplies
no evolution law or exclusion of tails, surface sources or other
connection completions.
