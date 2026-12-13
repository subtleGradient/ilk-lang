# Which translation stress gives sound on the reciprocal cone?

## Freeze AT282

Change the hypothesis of [AT281](AMT-CONE-LOADED-SOUND.md).
Keep the exact enthalpy, cold normalization and
reciprocal metric; require longitudinal sound at
its light speed. Derive the isotropic stress,
check its distinction from raising with another
metric and seek an irrotational action with no
new dimensional coefficient. Test the timelike
sector after finite-work localized release, including
both time orientations, without presuming a cold
axis. OURS, analytic comparison only.

## Result · the inverse stress fixes the speed, but a scalar release must leave the PP sector

The unique isotropic repair under the freeze is
`η⁻¹−g⁻¹` in units `P_c=1`. It swaps the two
rest entries, has an exact scalar action and
puts its characteristics on the required cone.
Yet **no nonzero flat-potential finite-work launch
can stay on its causal-gradient branch forever**
in three spatial dimensions. This includes data
of changing sign. The obstruction is a finite-time
bound, not a claim of singular evolution of the
larger scalar theory.

### 1. What is fixed, what is changed

Keep [the PP symmetric metric](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
`g=η/q+(1/q−q)u♭⊗u♭`. For isotropic rest energy
E(q), pressure P(q) and `d=E+P=1/q−q`, impose
`P′=q² E′` from the [AT281 longitudinal pair](AMT-CONE-LOADED-SOUND.md#1-a-protected-longitudinal-pair-in-the-principal-equations).
Then `(1+q²) E′=−1−1/q²`, and cold zero fixes

    E=1/q−1,       P=1−q,       S_new=η⁻¹−g⁻¹.

Indeed `g⁻¹=qη⁻¹−d u⊗u`. This is **OURS**:
the original flat symmetric current is
`η⁻¹(g−η)η⁻¹`. Raising both indices of the
deviation with g instead gives rest entries
`(1−q)/q²` and `q(1−q)`, different again. The
new minus old difference is `−(q+1/q−2)η⁻¹`,
quadratic in deficit to leading order but decisive
for loaded wave speed. No new independent dimensional
coefficient is added. The exchange law changes;
this does not derive a connection or skew dynamics.

### 2. A scalar realization and its exact continuation boundary

Take a scalar φ with gradient b, `X=−η⁻¹(b,b)`
and `q=√(1−X)`. Use the action density `1−q`.
Its Euler equation, translation stress and
principal tensor are

    ∂μ(b^μ/q)=0,
    T=b^♯⊗b^♯/q+(1−q)η⁻¹,
    H^μν=(η^μν−b^μ b^ν/q²)/q.

These follow by first variation and differentiation
of the flux. For `0<X<1` use either time orientation
to normalize b to the axis. Then T is S_new and
`g=(η+b⊗b)/q`, `H=g⁻¹/q²` by the rank-one inverse.
At b zero there is no axis to choose. Locally on
timelike load the symmetric metric and q determine
`b⊗b`, not a choice of sign across disconnected
pieces. This is an irrotational comparison without
independent slip or rotational activation.

For every `q>0`, even at spacelike b, `η+b⊗b`
is Lorentzian by the determinant lemma and continuous
deformation from zero. Its causal vectors are
baseline causal since `η(v,v)≤−b(v)²`. But a
nonzero null b gives `q=1` with nonzero stress,
not a cold PP state, and spacelike b gives `q>1`
without the timelike rest interpretation. The
scalar continuation is not a free extension of
the PP velocity ledger. Below we even **allow**
null b to strengthen the test.

### 3. A monotone observable for releases of either sign

Assume smooth evolution on a forward interval in
all space, spatially flat initial φ, nonzero initial
rate, `0≤X<1` and conserved finite work

    W=∫ T⁰⁰ dx,        T⁰⁰=(1+|∇φ|²)/q−1.

Compact smooth data with no flux at infinity
suffice for the conservation assumption. The
following uses only an upper bound W throughout.
On this branch `T⁰⁰≥|∇φ|²` and also
`T⁰⁰≥φ_t²/2` since `1/q−1=X/[q(1+q)]`.

Define the test observable

    Ψ(t,x)=∫₀ᵗ |φ_t(s,x)| ds.

This is not a new state variable. The one-form
`sign(φ_t) dφ` is closed here. More explicitly,
where `φ_t=0` all spatial derivatives of φ vanish
by the causal-gradient condition. On each time
line `sign(φ_t) ∂i φ` is locally Lipschitz:
on intervals of fixed sign its derivative is
bounded on compact sets, and it extends by zero
on the separating zero set. Its derivative almost
everywhere is `sign(φ_t) ∂i φ_t`, using vanishing
of the derivative on a level set. This is also
the weak spatial derivative of `|φ_t|`. Integrate
from launch, where `∂iφ=0`, to obtain

    ∇Ψ=sign(φ_t) ∇φ,       Ψ_t=|φ_t|≥|∇Ψ|.

The derivatives have continuous representatives
also at zeros. Thus Ψ cannot decrease on any
future baseline causal path. In particular if
`Ψ(t₀,x₀)=A>0`, as occurs for some small positive
t₀ by the nonzero rate, then at t later

    Ψ(t,x)≥A   throughout |x−x₀|≤t−t₀.

The expanding ball here is a consequence of the
gradient inequality, not the assumed propagation
speed of a fluid parcel.

### 4. The work cannot pay for an expanding plateau

At each finite time `‖Ψ‖₂≤t√(2W)` and
`∫|∇Ψ|²≤W`. For almost every ray from x₀ the
function therefore has a subsequence tending to
zero at spatial infinity. From radius `R=t−t₀`
onward, Cauchy–Schwarz with weights r² and r⁻²
gives

    A² ≤ (1/R) ∫_R^∞ |∂r Ψ|² r² dr.

Integrating over solid angle forces

    4π A² (t−t₀) ≤ W.

All times refer to the launch bath and the entire
experiment is jointly transformed under boosts.
This bound holds for any observed A, without
an amplitude expansion or a fitted length scale.
Beyond that deadline smooth finite-work evolution
must already have failed or left the tested
gradient domain. It does not identify which event
happens first. In particular it gives no reason
to clip q or to introduce a chosen axis on the
null boundary. Analytic deduction after `482f235`.
