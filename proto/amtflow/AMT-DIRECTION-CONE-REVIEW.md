# Independent AT60 review: can the loaded cone contain the emitted modes?

## Freeze

Review [AT60](AMT-DIRECTION-CONE.md) working blob
`b41a251900c33a85a392d483b395d0b5b9de61d7` against the
[relativistic admission criteria](../../.tasks/task-shatter-relativity.md).
Analytic necessary test only. Accept the conditional exclusion only if:

1. A fixed reachable event has a nonzero leading **electric** coefficient
   and sufficiently small material corrections in the same tetrad.
2. The tested PP identification implies a strict cone deficit there
   without a velocity sum or a sign choice for the skew slots.
3. An independent bound forces a physical characteristic outside that
   cone after constraints and material mixing. A trial vector alone
   or a root of the unconstrained extension does not count.

Check cold rest and loss of instantaneous slip load as controls.
Use exact identities and fixed-time remainders; unresolved signs fail
the proof. No campaign.

## Verdict · conditional exclusion confirmed

The [directional law](AMT-REFERENCE-DIRECTION.md) fails the proposed
instantaneous loaded light bound for arbitrarily weak drives. In fact
**both forward field speeds** exceed that bound at the selected event
for every normal. This follows directly from the first-order flux,
independently of tracking roots of the potential pencil.

### Fix the event before taking the amplitude limit

Use the [compact witness](AMT-DIRECTION-EMISSION.md) and the full
late shell interval in [AT58](AMT-DIRECTION-GENERIC.md). If the
fourth-order electric field vanished throughout that region it would
vanish globally on the interval by shell support. Free evolution then
gives zero magnetic curl; zero divergence and compact support force
the magnetic field to vanish too, contradicting positive wave energy.
Fix an interior event and a component nonzero there. Its evaluation is
a continuous quartic in the drive profile. On any line through a profile
parallel to the witness the leading coefficient is nonzero, hence at
most four exceptional parameter values. This gives open density at
that event, with no uniform amplitude threshold over profiles.

Write `s=|ε|`. Mechanical support through degree four and the fixed-time
remainder give `v,h=n−1,C=log B,A−I=O(s⁵)` (each entry separately).
The boost correction to the order-four electric field costs at least
`O(s⁹)` from velocity times magnetic field. Thus `E_rest=ε⁴e₄+O(s⁵)`,
while `L−I=hC−(h²+tr(C²))I=O(s¹⁰)`. These estimates concern the
unmodified law; enforcing a new feedback from q would require a new
reachability and symbol calculation.

### Compare cones in that tetrad

The [velocity ledger](AMT-CHANNELS.md) gives `|e_PP|=α|V|/c` and
charges `|V|²/(αc²)` for slip alone. For fixed positive α, nonnegative
other loads and AT60's conversion, sufficiently small nonzero s gives

    1−q ≥ |e_PP|²/α³ ≥ |κₑ e₄|² s⁸/(4α³).

Neither cancellation in a velocity sum nor the sign of V can reduce
this charge. For `0<q≤1`, the [PP symmetric metric](AST-CONES.md)
on the same axis has inverse `diag(−1/q,q,q,q)`. A characteristic
normal `k=(−λ,l)`, `|l|=1`, with `λ>q` is S-timelike:
`S⁻¹(k,k)=q−λ²/q<0`. This is a front bound, invariant under joint
boosts. It assumes the PP 2151 prescription, not a choice between
all the source's optical conventions.

### Independent constrained speed bound

Use the time and spatial matrices of [AT54 §3](AMT-DIRECTION-LOCAL.md#3-absorb-stationary-gradients-and-bound-the-cone).
With stationary amplitudes zero, take the two-dimensional trial space

    a ⟂ l,   x=(0,e),   e=L a,   y=−T_l x=(0,−l×e).

The electric displacement increment is exactly a: the material
variation is zero and the directional term is linear in the field.
Thus electric Gauss holds, as do magnetic Gauss and gradient
compatibility. Equivalently, prescribing the transverse part of e
determines its longitudinal part uniquely since `l·L⁻¹l>0`. This
recovers AT60's scalar elimination; the mixed material contribution
to Gauss must be retained away from this trial space.

On these vectors `x·V T_l x=0` (V here is AT54's mixed Hessian).
Set `D=e·L⁻¹e`, `G=(l×e)·L(l×e)`. The spatial/time quotient is

    2G/(D+G) = 1 + (G−D)/(D+G) ≥ 1−K s¹⁰,

since both D and G are `|a|²(1+O(s¹⁰))` uniformly in l and a.
The time form is positive. By symmetric min–max the second largest
speed is at least this lower bound, strictly above q for small s.
At rest there are precisely two forward unit speeds and a strict
mechanical gap, so continuity identifies the pair. Reversing l gives
the opposite direction. The [η estimate](AMT-REFERENCE-DIRECTION.md#4-full-weak-frozen-symbol-not-just-the-selected-pole)
still bounds their magnitudes by one.

In particular this count cannot come from extension modes. Every
nonzero-speed eigenvector has zero stationary amplitudes and
`−λy=T_l x`, forcing compatible gradients and magnetic transversality.
Contracting the electric momentum row with l kills the curl and gives
`l·(Ux+Vy)_electric=0` including all boost and material terms.
The coframe correction annihilates rank-one gradients. These are the
original constrained waves, even though the trial vectors themselves
need not solve the material rows.

At unloaded cold rest the quotient and q both equal one. Dropping
instantaneous radiation load removes the order-eight lower bound;
the argument then gives no strict violation without another load.
This review rejects the joint identification only. It supplies no
physical admission or prediction of a first exit time.
