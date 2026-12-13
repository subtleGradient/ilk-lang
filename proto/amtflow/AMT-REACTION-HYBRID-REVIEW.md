# Independent check of AT161: two transverse branches

## Freeze

Review [AT161](AMT-REACTION-HYBRID.md), working-tree blob
`49fafa72c0e7a8f4faa75356b3720658152b138d`, against the
[AT160 launch](AMT-REACTION-INFRARED.md#1-necessary-work-identity).
Exact algebra only, both coupling signs, all nonzero wavevectors.

* Compute the observation rank through successive time derivatives;
  require a compact witness for any missing data.
* Vary both potentials, check canonical energy, local current and
  propagated constraints. Reverse one coupling sign as a control.
* Test the principal symbol in every direction and support for full
  compact data. Distinguish front and low-frequency speeds.
* Recover poles and pure-slip residues from the initial-value problem.
  Check positivity, uniform dilution bound, decoupling, zero frequency
  and altered carrier stiffness.

Apply the [source distinctions](RELATIVITY.md) and
[admission gate](../../.tasks/task-shatter-relativity.md): a transverse
comparison with changed feedback cannot certify bulk response, loaded
clocks, rotation or a physical run.

## Verdict · pass within the stated linear comparison

The frozen text matches `7d0a5a3`. One transverse vector is missing
from the first jet. The second time derivative resolves it at nonzero
wavevector. The slow pole exists, but its electric residue vanishes
quadratically for a broad pure-slip release.

### Observation rank

Use the [cold expansion](AMT-RECOIL-PULSE.md#1-restore-the-temporal-recoil)
with derivative control: neither symmetric entries nor their rates
contribute at first order in amplitude. Put `C=i ξ×`, `k=|ξ|>0`.
On the transverse plane `C²=k² I`. In the order `e,r,p,h`, the
independent observation rows are triangular:

    e,    b=C r,    e_t=−(1+k²)r+g p,    e_tt=−(k²+1+g²)e−g C h.

Their diagonal blocks are `I,C,gI,−gC`; induction makes all observed
b rates redundant given the preceding e rows. Thus ranks through
orders zero, one and two are 4, 6 and 8 over the complex numbers.
Reality pairs ξ with −ξ, not the two temporal signs at fixed ξ.
This exactly fits four distinct temporal roots on two polarizations.
It is a lower bound on regular linear state for unrestricted histories,
not on data for a prescribed release.

For a compact witness choose `X=curl(φ n)` with n constant and φ a
smooth bump varying across n. Set `r=e=p=0`. Then `curl h=−ΔX`
cannot vanish identically since nonzero compact X is not harmonic.
The first jet agrees with vacuum everywhere but the electric acceleration
does not. The witness costs positive initial energy; it is not free
creation from a saturated empty state.

### Variation, work and support

Curl is formally self-adjoint. After integrating by parts the two
variation coefficients are `−e_t−curl b−r+g p` and
`−∂t(p+g r)−curl h`. The momenta are `e,p+g r`; the Legendre
transform cancels the mixed term. The two half-square energies
for `(r,e,b)` and `(p,h)` have respective time derivatives

    div(e×b)+g e·p,       div(p×h)−g e·p.

Hence the stated negative cross-product flux and `2W−aD=|b|²+|p|²+|h|²`.
Flipping just the second coupling leaves `2g e·p` net work, detectable
even after integration with equal nonzero compact transverse e and p.
The cancellation is gyroscopic; it requires opposite signs.

Both curl constraints have zero time derivative. Writing `d` for
divergence gives `(dr,de,dp)_t=(de,−dr+g dp,−g de)` and constant
`db,dh`. No projection is needed. In `U_t+A(n)∂ₙU=…` each curl pair
has block `[[0,N],[−N,0]]`, `N v=n×v` for unit n. It is symmetric,
its square is the transverse projector on each slot, and r has zero
principal block. Speeds are therefore bounded by one in every direction.
Equivalently `|F|≤W` by the pairwise square bounds. On a ball shrinking
at unit speed the energy derivative is `−∮(W+F·n)≤0`. This proves the
support claim for compact compatible full data, not for a field obtained
by nonlocal inversion of arbitrary compact observations.

### Initial-value poles and residues

Take the time Laplace transform at fixed ξ for the frozen release.
The transformed potentials R and X (zero initial displacements) obey

    (s²+k²+1)R−gsX=f̂,       gsR+(s²+k²)X=0.
    E=sR=s(s²+k²)f̂ / [s⁴+(2k²+M)s²+k²(k²+1)],    M=1+g².

The denominator factors as `(s²+y−)(s²+y+)` with
`y±=k²+(M±Q)/2`, `Q=√(M²+4g²k²)`. Positive sum and product and
the value `−g²k²` at `s²=−k²` give `0<y−<k²<y+`. Neither pole
pair cancels. Partial fractions in `s/(s²+y±)` give cosine weights

    w−=(k²−y−)/Q=2g²k²/[Q(Q+M)],      w+=1−w−.

Since `Q≥M`, the lower weight is at most `g²k²/M²`. Plancherel and
`|cos|≤1` yield the uniform bound `g² L⁻² ‖Δf‖₂/M²` for the slow
electric field of the normalized dilation. This is an amplitude bound,
not a fraction of total carrier energy. At `g=0` the carrier poles
cancel; at `k=0` the response reduces to `s f̂/(s²+M)` and the rank
argument does not apply.

Replacing the second `k²` in the potential equations by `c_X² k²`
gives root product `c_X² k²(1+k²)` and limiting upper root M. Thus
the low-frequency speed is `c_X/√M` for nonnegative carrier speed.
Making it one requires `c_X=√M>1`, already outside the principal
cone. This cost is specific to that family. Jointly transporting the
bath and initial slice preserves cone inclusion; it does not establish
drift invariance. The altered electric equation breaks AT160's free
evolution premise. Neither the new carrier nor its work exchange has
been derived as a seven-channel material law.
