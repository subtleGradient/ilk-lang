# AT55 independent review: translated entropy and stress

## Local freeze

Audit [AT55](AMT-DIRECTION-RETURN.md) at Git blob
`d107828ca71354b46dd45c0494a036b09147d9f4` (working draft over
`66b57c1`). Reconstruct the moving cutoff identities, boost the
constitutive current independently, test the soft velocity direction
including mixed field terms, and check quantifiers on escape and
reference distortion. Analytic only; no campaign or physical admission.

## Verdict

**Pass under the stated hypotheses.** The conclusion concerns exact
periodicity of the currents in a translating chart, including the
exterior, with uniformly small local amplitude. Neither a return of
individual labels nor a bound on their accumulated aspect ratio is
needed. The result is conditional on smooth compatible unforced
[AT54 evolution](AMT-DIRECTION-LOCAL.md) in the proposed model.

### 1. Entropy really supplies the missing flux

Set `y=x−Vt`, `v=|V|`. For any current K the divergence in these
coordinates is `∂t K⁰|y + div_y(K_sp−V K⁰)`. For entropy excess N
the source is `Q/Θ≥0` by the [proper rates](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation).
Integrate over a period against `0≤χ(y/L)≤1`, equal to one on the
unit ball in its argument and zero outside twice that ball. The time
ends cancel and the source integral is bounded by
`const (1+v) ‖N‖₁/L`. Every fixed ball therefore has zero production;
no prior global integrability of Q is required.

Now test each conserved K against `y_i χ(y/L)`. The derivative on χ
costs at most a constant times the L¹ tail of K, since `|y|≤2L` there.
Thus `⟨Kⁱ⟩=V_i⟨K⁰⟩` with AT55's space integral and period mean.
Applying this to N and all columns of the symmetric excess stress J,
and writing `Ē=⟨J⁰⁰⟩`, gives

    ⟨Jⁱʲ⟩=V_i V_j Ē,   ⟨F⟩=V(Ē−w₀𝒩),   ⟨D⟩=v²Ē−3𝒩.

Hence `⟨D−2V·F+v²R⟩=−(3−w₀v²)𝒩`. The coefficient in parentheses
is positive for both masses. Subtracting entropy density in R but
omitting entropy flux in F would change the identity by `−2w₀v²𝒩`
and leave an uncancelled linear momentum term locally.

### 2. Boost and reference-uniform degree count

Use a rotation-free boost, `P=I+wwᵀ/(1+Γ)` with `P²=I+wwᵀ`.
For rest energy e, flux q and stress S the exact lab components obey

    T⁰⁰ = Γ²e + 2Γ w·q + wᵀS w,
    T⁰sp = Γe w + ΓPq + (w·q)w + PS w,
    tr₃ T = tr S + |w|²e + 2Γ w·q + wᵀS w.

The last line also follows from invariance of `tr₃ T−T⁰⁰`.
Use Frobenius norm for C and `Φ=(tr exp C−3)/2`. From the
[material energy](AMT-ENTROPY-EXCHANGE.md#1-metric-clock-and-variations),
`e_m=mn+p`, `p=n²/2+αn²Φ`, `S_m=pI−αn² dev B`, `q_m=0`.
Here `Φ=|C|²/4+O(|C|³)` because `tr C=0`.

Write `z=|h|+|C|+|d|+|b|`, `a=z+|w|`. In the
[rest current](AMT-ENTROPY-COMMUTATOR.md#2-the-required-change-in-work)
use the [unit-line reaction](AMT-REFERENCE-DIRECTION.md#2-uniform-derivatives-and-reciprocal-work).
Since `L−I=O(z²)` and `[M,B]=[M,B−I]`, the polarization is
`O(z³)` and the field energy differs from `W=(|d|²+|b|²)/2`
by `O(z⁴)`. Differentiation in n or tangent B costs at most one
degree. The M derivative of the energy still contains `h²`, b and
`B−I`; both terms of its angular reaction are `O(z⁴)` and their
traces cancel. These estimates use only `‖M‖op≤1`, `|p_line|=1`
and bounded derivatives of log near B identity. In particular no
derivative with respect to a poorly conditioned raw label matrix
is needed. For fixed finite κ, uniformly over invertible references,

    q = −d×b + O(z⁴),
    S−S_m = W I − d⊗d − b⊗b + O(z³).

The field trace is therefore W to second order. In the boost the
kinetic coefficient before entropy subtraction is `e_far+p_far=w₀`
in both energy and trace. In momentum the linearized enthalpy
coefficient is `m+2`, reduced to one by subtracting `w₀ n w`.
Using `N⁰=h+|w|²/2+O(a³)` gives the independent check

    R₂ = h²/2 + w₀|w|²/2 + α|C|²/4 + W,
    F₂ = h w − α Cw − d×b,
    D₂ = 3h²/2 + (m−1/2)|w|² + 3α|C|²/4 + W.

For `k=3+v²`, completing the h square costs `2(V·w)²/k`.
Completing the C square costs `4α|dev sym(V⊗w)|²/k`, at most
`4αv²|w|²/k`. The residual velocity coefficient is at least
`m−1/2 + v²(3/4−(2+4/137)/3)`; the bracket is `121/1644`.
The field bound `(1−v)²W` follows from `|d×b|≤W` and is sharp
for equal orthogonal fields with cross product opposite V. Positive
definiteness and compactness on the unit amplitude sphere now give
uniform absorption of `O(a³)` on compact interior speed ranges.
For m one the same reasoning includes zero speed.

### 3. Degenerate endpoint

At `m=1/2`, `v=0`, put `r=Γ−1`. Before adding shear, the exact
material trace less bath and entropy terms is

    3h²/2 + [2n(m+n)−3n]r + n(m+n)r²
      = 3(h+2nr/3)²/2 + n(m+n/3)r².

On the soft path `n=1/(1+2r/3)` with B identity and zero field,
the first square vanishes and the cost is asymptotic to
`5|w|⁴/24`. This is a pointwise test of the order, not a solution.
Shear adds precisely `αn²[(3+2|w|²)Φ−wᵀ dev B w]`.
For small C, `‖dev B‖op≤4√Φ`; for `r≤1`, `|w|²≤3r`.
The bound `3Φ−12r√Φ≥Φ−18r²` follows by squaring `√Φ−3r`.
The residual r² coefficient at n one is `5/6−18/137>0`.
Since `h²≤2(h+2nr/3)²+8n²r²/9`, this controls h as well.

The exact boost above bounds the field trace error relative to W by
`O(z³+|w|z²+|w|²z²)`. It is absorbed by small a times a constant
times `h²+|C|²+W`, with no pure velocity error. Thus the full
integrand controls `h²+|C|²+W+|w|⁴`. The integral argument needs
no separate integrability assumption on the squared amplitudes:
the controlling combination itself is L¹.

### 4. What would evade this test?

* A nontrivial weak isolated periodic pattern meeting the other
  hypotheses would need **strictly negative** 𝒩. This is necessary,
  not an existence result. For a drive from cold rest preserving
  the stated entropy balance, with no flux lost at infinity, the
  total excess instead equals integrated production. If it returns
  to zero, Q vanished throughout that history, so the mobility
  gives `Z=0` and the natural metric stayed at its initial value.
  With initially equal metrics this enforces `A=B=I` at equality;
  arbitrary invisible reference distortion pertains to general data.
* A finite moving core has boundary fluxes of `K_sp−V K⁰` and their
  moments. It need not obey the isolated identity or inherit the
  total entropy sign. Outgoing tails, approximate returns and
  recurrence only along a sequence of times require separate tests.
* The estimates give no common radius as `v→1`, or via the quadratic
  argument as `v→0` for the smaller mass. The separate quartic proof
  is at zero itself. Uniformity in reference shape concerns local
  current bounds, not gradients, existence times, singular maps or
  access to a state by a particular drive.
