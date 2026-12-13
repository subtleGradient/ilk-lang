# AT174 · independent null-overlap audit

## Freeze

Analytic only. Target: [AT174](AMT-NULL-OVERLAP.md), working-tree Git
blob `e468143dceb0e98761035d9ec55c575666edd550`, following the question
in `10f4c31`. Use its bath coordinates, signs, positive q and open
`W<1/16` domain. Apply the [source distinctions](RELATIVITY.md) and
[admission gate](../../.tasks/task-shatter-relativity.md).

Reject the comparison for a missing denominator derivative, failed
Legendre bound, missing constrained mode, escaping ray, wrong local
balance or collision argument requiring free evolution after contact.
Check the constant-denominator mutant, a nonzero null background and
a loaded crossed field. Require compact constrained data and local
causal isolation. Judge physical closure separately from these identities.

## Verdict

**Pass for the local two-form comparison. Physical admission remains
blocked.** The bath derivative both narrows the upper cone and separates
momentum from energy flux. Undepleted does not mean transparent to probes.
The collision proves occurrence arbitrarily soon, with no lower bound on
the signal size or duration.

### Constitutive reconstruction

Write `α=A+C`, `β=A−C`. For increments `(e,h)` of `(E,b)` put

    i=E·e−b·h, j=b·e+E·h, w=E·e+b·h,
    Y=(i,j)+X w/t.

Then `δt=−w`, `δR=2(I i+J j)` and

    δL=A i+B j+C w,       (δA,δB)=2Y/t,
    δC=2X·Y/t²,           δq=(C δA−A δC)/(q α²),
    δD=α e+B h+E(δA+δC)+b δB,
    δH=β h−B e+b(δA−δC)−E δB.

In particular `D=αE+B b`, `H=βb−B E`. To check every block, define
two-row maps `M e=(E·e,b·e)+X(E·e)/t` and
`N h=(−b·h,E·h)+X(b·h)/t`. With `Id` the spatial identity,

    K=L_EE=α Id+2MᵀM/t,       G=L_Eb=B Id+2MᵀN/t,
    Z=L_bb=−β Id+2NᵀN/t,      L_bE=Gᵀ.

Thus `e·δD−h·δH=α|e|²−β|h|²+2B e·h+2|Y|²/t`.
The plus sign inside Y matters even though t decreases. Since
`|X|≤W`, `α≥13/15`, `β≥194/225`, `‖N‖≤√(2W)/t`,
we have `−Z≥(194/225−1024/3375) Id=(1886/3375) Id`.
For fixed b the E ball is convex, so integrating K on segments gives
injectivity. The local inverse has `e=K⁻¹(d−G h)` for `d=δD`.
Consequently the Hessian Q of `U=D·E−L` acts by
`(d,h)↦(e,−Gᵀe−Z h)` and is positive by completing the square.
No extension of the inverse beyond the image is needed.

The load is `1−q=2C/[α(1+q)]`, leading term R in field degree four.
For any smooth nonnegative load vanishing on null lines through zero,
the origin is a minimum. Each such direction lies in the kernel of
the positive semidefinite Hessian. Pairs `(E,±b)` with equal lengths
and orthogonal slots span both pure slots by sums and differences.
Hence the Hessian vanishes; an odd cubic leading term violates the
minimum. This excludes a positive quadratic PP speed charge here.

### Signed constrained spectrum and rays

For `Nₙ u=n×u` define `Jₙ=[[0,Nₙ],[−Nₙ,0]]`. The speed matrix
`Jₙ Q` is similar to the symmetric `Q½ Jₙ Q½`, which by congruence
has two positive, two negative and two zero eigenvalues for unit n.
Its original nonzero modes lie in `n·d=n·h=0` by the curl rows.
They span that entire four-plane. Alternatively a constrained zero
mode would have longitudinal efforts and zero Q norm. Divergence of
each evolution equation preserves the constraints.

For either sign, `v h=−Nₙ e`, `v d=Nₙ δH` imply
`e·d=h·δH`. With `e∥=n·e` the resulting equality is

    (β−α v²)|e|²=β e∥²+(2v²/t)|Y|².

If e vanished so would h and d. Thus all four speeds obey `|v|≤q`,
with equality requiring both terms on the right to vanish. For any
unit vector m, the symmetric symbol in direction m therefore lies
between `−q Id` and `q Id` as quadratic forms. Its expectation on a
normalized wave eigenvector gives the m component of a simple group
ray by differentiation. The same bounds on the normal energy flux
hold at crossings without choosing eigenvectors continuously. This
gives the dual cone `|dx|≤q dτ` of S in bath time τ, and the uniform
outer speed one for smooth local dependence.

Two checks distinguish the mechanisms:

* Replace t in L by one. Now `C=0` identically and the square depends
  only on `(i,j)`. At the [AT61 normal](AMT-DIRECTION-NULL.md#2-the-direction-can-be-found-without-a-special-field-frame)
  both vanish for transverse e at `v=1`. The remaining constant A,B
  terms solve both curl rows and Gauss. This mutant really loses strict
  slowing at positive R.
* Take `E=a ŷ`, `b=−a ẑ`, `n=x̂`. Here `W=a²`, `q=1`, but the
  susceptibility square survives. Gauss sets `e∥=0`; on both transverse
  polarizations `|Y|²=W(1−1/v)²|e|²`. The speed equation factors as
  `(v−1)[v+1+(2W/t)(v−1)]=0`. The forward speed is one and the
  backward speed is `−(1−2W/t)/(1+2W/t)`. Each occurs twice by the
  signed count. Exact null transport is weaker than a free tangent.

### Signed balances

`dU=E·dD+H·db` gives `U̇=H·curl E−E·curl H=div(E×H)`.
Expanding `U=α(W+I)+BJ−I−R/t` gives
`U−βW=R/t+C(2W+I)≥0`, so `F=−β E×b` obeys `|F|≤U`.
For `P=−D×b` the time derivative is

    Ṗ=(b·∇)H+(D·∇)E−∇(L+b·H),

since the scalar gradient contracts `D·∂j E+b·∂j H` in component j.
Both divergences are needed to put this in flux form. The flux with
first index spatial transport is
`T=(L+b·H) Id−α E⊗E−β b⊗b`; the mixed B terms cancel.
Symmetry kills the internal torque in the orbital balance. In contrast

    ∂τ(x_j U−τ P_j)+∂i(x_j F_i−τ T_ij)=F_j−P_j=2C(E×b)_j.

For `E=a ŷ`, `b=2a ẑ`, `0<a²<1/40`, the x source is
`9a⁶/t²>0`. Parallel loaded fields are a zero-source exception.
Jointly transforming a prescribed axis does not supply its reaction.
These balances concern the displayed translation currents, not a
no-go theorem for added material degrees of freedom.

### Collision and domain of dependence

At contact take small smooth profiles supported respectively on the
left and right, flat at zero and positive immediately inside. Set
`D_y=f+g`, `b_z=−f+g`; pointwise nullity gives `E=D`, `H=b`.
The free translates have `∂τ b_z=∂x E_y`, `∂τ E_y=∂x b_z`,
both divergences zero and `I(0,τ)=2f(−τ)g(τ)>0` for small positive τ.
This last value is for the free comparison only.

Explicit compact data are curls of the following potentials after
multiplying each by the same smooth compact cutoff equal to one on a
ball of radius r about the origin:

    A_D=−ẑ ∫₀ˣ(f+g)(s) ds,      A_b=ŷ ∫₀ˣ(−f+g)(s) ds.

With cutoff fixed, scaling both profiles scales the curls uniformly,
so the inverse near zero puts even the taper strictly inside the domain.
Local smooth existence holds in both time directions. In
`|x⃗|+|τ|<r` within that lifetime, the negative-time disjoint translates
are exact by uniqueness and the unit speed bound. If the actual field
were null throughout any initial positive-time portion of that cone,
the efforts there would reduce to Maxwell's. Free uniqueness from the
base would contradict the positive free I at the center. Thus some open
region has `R>0` in every such interval, without locating it at the
center or assuming global nullity of the taper. Flat contact makes a
finite time-jet test at the edge insufficient.

This is prepared skew data, not generation from mechanical rest.
The D constraint, nonlinear effort equation, quartic deficit and fixed
bath replace source assumptions; neither a pressure evolution for bulk
matter nor compensating bath dynamics follows. No physical run or
continuation beyond the smooth weak domain is certified.
