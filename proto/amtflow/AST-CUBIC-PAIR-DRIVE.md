# Can a mechanical drive resolve the pair signal above preparation error?

## Freeze CI4

For [CI1](AST-CUBIC-PAIR.md) and [CI2](AST-CUBIC-PAIR-CORE.md)
target two separated profiles with prescribed phases from cold rest,
using only bounded C3 mechanical control. Test sequential one-sided
inverse paths with exact cross terms. Require arbitrary energy
accuracy at fixed sufficiently small M before holding. Then for each
finite separation and horizon test a common finite τ for all selected
phase controls, including isolated controls, with smooth release and
actual unforced finite differences of center and charge above error.
Separate order of limits from fixed-law asymptotics, and directional
forcing from spontaneous formation. Analytic only.

## CI4 result · yes for a finite comparison at a common law

At each sufficiently large **finite** separation, the engineered
mechanical preparation can resolve the inward and outward center
displacements and both signs of charge transfer. A single positive
relaxation rate suffices for a finite set of comparisons. The proof
does not bound that rate away from zero as separation increases.

### 1. Use time ordering, not internal symmetry of the actuator

Take the [CP4](AST-CUBIC-TARGET.md) scaled variables `z=Mt,y=Mx`,
its profile F and angular frequency Ω. Write L and R for the two
translates of that profile separated by `d=MD`. Both rotations are
positive. Denote the right drive duration by `T=3/Ω`, with its end
at zero. First prepare the left profile alone by CP4 ending at
`−s`, with `s>T` and `−Ωs=θ mod 2π`. One extra whole period as
needed gives a bounded s. The left field then rotates freely as

    U_L=−i exp(iΩ(z+s)) L.

For `−T≤z≤0` prescribe the **auxiliary** path

    U=U_L+U_R,        U_R=(a−ib)R,

where a,b are the shifted CP4 polynomials. At zero both rates are
`iΩ` times their field values. The relative phase right minus left
is θ. Their common phase is immaterial for the free observables,
but no phase symmetry of the driven law was used. An isolated left
or right preparation simply omits the other path.

One cannot just add the drives. Write `P(U)=−|U|²U+8|U|⁴U`.
The source in `∂zz−Δ_y+1` plus P is the CP4 right source plus

    C=P(U_L+U_R)−P(U_L)−P(U_R).

On this slab `|C|≤C₀ LR(L+R)`. The right source has second
component `≤−c₀ R` by CP4. Even near the **left** maximum, where
`C/R` need not vanish with d, its sign must be checked. The
linear term in the right perturbation is `DP(U_L)U_R`, with
eigenvalues `−x+8x²` and `−3x+40x²`, `x=L²`. For `0≤x≤1/8`
the operator norm is at most `1/4`. A sharper path margin than
CP4's coarse bound is needed.

For `t=(z+T)/T` the squared path radius
`r²=t⁴(18−30t+13t²)` is not monotone: its derivative
`6t³(1−t)(12−13t)` changes sign near the end.
Use `0≤r²≤1+16/81`
by CP4. With `x=R²`, the correction to Ω² in the right multiplier
is `x(1−r²)[1−8x(1+r²)]`. For `r²≤1` it is bounded below by
`−r²(1−r²)/8≥−1/32`; for `r²>1` it is at least `−(16/81)/8`.
Since `b″+Ω² b≥Ω²/3`, the second-component magnitude is at least
`(125/384−1/32)R`. Meanwhile

    |DP(U_L)U_R| ≤ √(1+16/81) R/4 < (125/384−1/32)R,
    |C−DP(U_L)U_R| ≤ C₁ LR².

The latter follows by removing all pure terms and all terms linear
in U_R. Since `sup LR→0` this proves strict negativity uniformly
for all phases at large d. Both field components are bounded in
magnitude by `(1+√(1+16/81))/√8 < π/2`. Divide the two negated
real source components by their respective cosines to get desired
averaged coefficients `A,B`, with `|A|≤C R` and `cR≤B≤CR`.

### 2. Realization and error order

Invert the two moments exactly as in [CP4 §2](AST-CUBIC-TARGET.md#2-realize-both-moments-with-a-single-compatible-density)
using `p=(M²R)^(1/4)`, `C₃=A/R`, `C₄=B/R` on the second slab.
The uniform bounds allow one small positive M for all sufficiently
large d and all phases. Use the original left moments on the first
slab and no carrier in between. The envelopes are smooth in space
at every finite point since the profiles are positive. They can
jump at slab boundaries but the auxiliary fields and rates match.
Cut off each carrier smoothly near its own endpoints and outside
large compact boxes before taking the lab carrier wave number large.
The averaged source errors evaluated on the path are dominated
by constants times L or R and tend to zero in `L¹L²` and `L¹L∞`.
The [energy convergence argument](AST-CUBIC-TARGET.md#3-convergence-of-true-fields-including-gradient-energy)
on the combined finite slab now applies, with an ordinary free
interval between drives. It includes the velocity contribution
to proper density and the full gradient energy. Each carrier returns
the labels exactly to identity. The memory and heat are evolved
through both drives and the gap, not initialized twice.

Fix a positive observation length H and one sufficiently large
finite physical window radius as in [CI2](AST-CUBIC-PAIR-CORE.md).
For each D choose the smooth finite preparations to the desired
accuracy **before** choosing ν. At `ν=0` the natural metric stays
identity and the heat stays zero, so once the motion ends there is
no holding force. The reference scalar solution is close to the
prescribed pair on `[0,H]` in energy by the [critical difference
estimate](AST-CUBIC-CONTROL.md#L146) about that smooth solution.
No smallness of the target itself is needed; subdivide for its
finite spacetime norm. The overall phase at time zero remains the
one delivered by the construction.

For each finite preparation there is a final open interval before
zero with identity labels. Taper the residual holding force smoothly
to zero **inside that interval**, resolving the true forced equations
with `f⁰=v·f_sp`. Applying [CP2](AST-CUBIC-RELEASE.md#3-transfer-to-a-finite-positive-relaxation-rate)
at these fixed scales gives `O_data,H(ν)` high-norm error from the
zero-rate reference through taper and the unforced interval. Prior
to taper the prescribed labels give exactly the same scalar forcing
for every rate and smooth ODE dependence of heat and memory. Use
the [corrected hot reduction](AST-CUBIC-DWELL-REVIEW.md) if needed.
One sufficiently small **positive** ν works for the finite list of
controls. The signed work includes retained heat and shear, which
are small at these fixed scales as ν decreases. The actual mechanical
forces need not be small or identical between preparations.

### 3. Compare observables, not accelerations of noisy data

At fixed window and D, the weighted scalar energy, first moment
and charge are locally Lipschitz in energy space on bounded sets
by Sobolev embedding through power six. The denominator of the
center is bounded below by the isolated window energy divided
by two for sufficiently large D and accurate preparation. Thus
the **changes** from zero to H in both observables can be made
accurate to any positive fraction of `l_D=A_tail exp(−κD)/D`
in physical units. This is a choice of analytic approximation
accuracy, not a correction to any measured sample.

For fixed H first choose the window and separation for the
[reviewed asymptotics](AST-CUBIC-PAIR-REVIEW.md). At θ zero and π
the ideal right center changes by
`−2πκ A_tail l_D H² cos θ/E_single` to leading order, and at
`θ=±π/2` the right window charge changes by
`−4π A_tail l_D H sin θ`. Choose the approximation errors and
the isolated-control changes smaller than the corresponding sign
margins. This resolves each sign after actual mechanical switch-off.
It does not require differentiating an energy-space approximation
twice. The finite list can include both isolated controls and
all four phases. No conclusion about a subleading quadrature
acceleration follows.

The information about the two centers and their relative timing
is in the actuator. The result is a reverse reachability test,
not formation from generic loading. In particular CP6's long
single-cycle hold cannot simply be inserted here: during such a
hold the two waves already interact. Analytic result after `31d88f6`.
