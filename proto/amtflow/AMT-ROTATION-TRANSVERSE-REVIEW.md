# AT72 independent check: transverse slip and loaded speed

## Analytic freeze

Review [AT72](AMT-ROTATION-TRANSVERSE.md), working blob
`54b78f81bc0dd5a323078e63cd45a2c382e26894`. Use exact identities
on smooth compact data in the [AT64 bath](AMT-ROTATION-MASS.md).
No simulation or physical admission.

1. Reconstruct the attainable jets with the curl constraint imposed.
   Try to retain a nonlinear or skew residual. Check the converse
   and distinguish release tangency from propagation.
2. For projected rates, derive a necessary exterior support test
   independently. Check mixed Hessian directions on actual compact
   potentials, order of limits and a radial failure control.
3. Recover the constrained front symbol, compare both signs with
   the loaded cone and test whether zero-order terms matter.
   Check work and frame assumptions. Withhold any conclusion that
   needs stronger support, state or evolution hypotheses.

## Verdict

**Pass the obstruction. Qualify the pressure-work statement.**
The local classification is exact at release. Even requiring only
compact projected rate differences forces the entire transverse
wave block to retain its cold value on uniform rotation patches.
Neither argument requires projected evolution to conserve energy.

### Compatible jets

At the origin realize `r=R+Sx+b₀×x/2+Q`, with S symmetric
trace-free. For arbitrary trace-free B set

    P=−x×(Bx)/3,    Q=P−grad(|x|² div P)/10.

Indeed `curl P=Bx`, and `div P` is linear, so `div Q=0` and
`curl r=b₀+Bx`. Independently take `d=d₀+Ax` for trace-free A.
For each homogeneous solenoidal part v of degree m, cutting off
`−x×v/(m+2)` before taking curl preserves v near zero. Thus the
test uses actual compact starts, with no independent b data.

For `F=H_r`, varying A and B in `div F` kills off-diagonal
entries of each of `F_d,F_b` and equates its diagonals. Each
diagonal can depend only on its own pair of d,b components and
on r; equality removes even that pair. Write `F=Cd+Kb+G` with
coefficients depending on r. The S coefficient is
`d·S∇C+b₀·S∇K+tr(G′S)`. Differences in d and b₀ with a fixed
invertible S force both gradients to vanish. Now varying b₀ also
tests the skew part of G′. Hence `G′=MI` with M constant by
the same diagonal argument; rest removes the additive vector.
Integration gives exactly AT72's H. Conversely
`div F=C div d+M div r` identically for compatible b. With
`M≠0`, a later nonzero `div H_d` can spoil this condition.

### Projected residual

An independent check uses continuity at zero frequency. If both
f and Πf are compact, the directional limits of the Fourier
transform of Πf must agree:

    lim_{s→0+} (Πf)̂(sn) = (I−n⊗n) ∫f,    |n|=1.

Parallel and perpendicular n give incompatible limits unless
the integral vanishes. Compact support of Πf follows from finite
dependence of the measured local d and differentiability at
release, since the curl difference is local. Zero mean alone
does not prove support.

Apply this identity to the difference from the constant patch
for each fixed j in AT72, then differentiate twice at zero
amplitude. The leading D coefficient is `−l×(l×h)=h`; the
double curl gives `−l×(l×k)=k` in the same cosine phase.
Terms with a derivative on the bump and all undifferentiated U
terms contribute `O(1/j)` or less to the integral. The surviving
factor is `∫χ²/2>0`. Every pair h,k has a common normal in
three dimensions, including parallel pairs. Thus the quadratic
form vanishes on **all** six-component vectors, including the
mixed directions. Commuting partials gives constancy of the
field Hessian along R, not a classification off this patch.
For the radial control with U zero the exact residual difference
is `−a ε² R |D|²`; any nontrivial D with `a ε R≠0` forces
noncompact projected response.

### Front and work checks

Write `L=H_(d,b)(d,b)` on the patch. Up to propagation sign the
field symbol is `J_n L`, where `J_n(D,B)=(−n×B,n×D)`.
The r row has no derivatives, so a nonzero-speed root has zero
leading r amplitude. A transverse B is compatible via the
inverse-frequency potential above. Projection of F contributes
order zero only. In the local case the two K terms in `d_t`
add to `−2Kb`, also order zero. Thus L being cold preserves
both Maxwell roots `±1` with two polarizations each. This is a
front test even if the patch immediately accelerates. For any
small nonzero R the excess in speed magnitude is at least
`|R|²/α³` in the stated units.

The canonical flux sign follows from
`div(H_d×H_b)=H_b·curl H_d−H_d·curl H_b`. In the frozen draft,
“by a pressure flux” needs qualification. Projecting only F adds

    H_d·grad p = div(p H_d)−p div H_d,    grad p=(I−Π)F

to the energy rate. For example take
`H=(|d|²+|b|²)/2+|r|⁴/4+d·(|r|²r)` and start at d zero.
Then `H_d=F=|r|²r`, so the integrated correction is
`‖(I−Π)F‖₂²>0` for a compact solenoidal r equal locally to
`ε(1+x,−y,0)` (`div F=2ε³` at zero). A pure flux therefore
needs extra conditions. This control tests work only.

The conclusion concerns the supplied inertial bath, transported
slice and cone under joint boosts, and the stated smooth canonical
law or its force projection. It does not test a different momentum,
restricted releases, or additional dynamical channels. The
[source split](AMT-CHANNELS.md#L68) supplies no such evolution
test by itself. [Physical admission](../../.tasks/task-shatter-relativity.md)
remains open.
