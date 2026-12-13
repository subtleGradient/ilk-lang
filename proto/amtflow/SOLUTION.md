# How does one continuum make matter?

**We can advance two transverse polarizations on the GPU. The coupled update remains open.** The clearest failure is [two synthetic pulses meeting](report/cm-front3/FREE-OVERLAP.md). All 96 sampled tensors followed the predicted shifts. Total divergence, skew divergence and cyclic closure passed on all 80 spacetime cells. At step 4, site 8, the mixed entries added while the spatial skew cancelled. Slip alone cost 1 against an available ½. We stopped there. This rules out relying on those checks alone to preserve the pressure budget. It establishes neither admissible initial rotational load nor cavitation.

**What can propagate?** In our [linear calculation](sources/TENSOR-SYMBOL.md), only transverse skew modes propagate, two per direction at speed `c`. [120 independent exact checks](report/cm-front3/SYMBOL.md) agreed at four loaded rest states. With [total conservation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435), cyclic closure and zero linear incompatibility, symmetric and skew changes can cancel. Even with divergence-free slip, the spatial mean of `Uᵢ₀` can vary. The [separate skew equation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873) removes that freedom. At unloaded rest the three frame variations already drop out.

**Can a finite pulse leave the drive?** Our strongest constraint concerns the unforced region *around* the drive. On the regular linear branch, [exact partial or Levi-Civita balance](sources/TENSOR-COLD-BALL.md) with locally bounded boosts propagates `q=1` from an open spacetime patch throughout its connected domain. This leaves skew undetermined. The [full torsion test](sources/TENSOR-COLD-COMBINED.md) instead propagates `U=η` from open **full rest** with a strict rest-slip margin, bounded boosts, either tested affine completion and a bound on the contracted cyclic defect. These are conditional mathematical results. [Weak transverse closure](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1859) does not by itself justify the bound at a mixed front.

**Why distinguish a slice?** With regular full torsion and the cyclic bound, a [flat initial ball](sources/TENSOR-COLD-SLICE.md) stays flat inside its unforced cone of dependence, even without a boost bound. A [null front](sources/TENSOR-COLD-SLICE-CHECK.md#attempt-to-break-continuation) limits that subsystem result but fails the slip budget. A [smooth tensor with diverging boost](sources/TENSOR-COLD-STRESS.md#why-smooth-entries-alone-are-different) and a [noncyclic turn-on](sources/TENSOR-COLD-TORSION.md#exact-control-without-cyclic-closure) show why the stronger hypotheses matter.

**Which term changes at the leading edge?** The [recording reader](report/cm-front3/COLD-RESIDUAL.md) separates total divergence, both connection terms and the cyclic defect. A manufactured rotation passes partial and Levi-Civita balance but fails all four full affine choices. Keeping the [near-saturation correction](sources/TENSOR-COLD-HYPER.md) down to weak load is a sensitivity test. For fixed `|2C₁/Pc|<1/4` it still permits the combined obstruction, even where the unmodified symmetric stress loses positivity. A physical launch needs an independently specified coupling and a source-based explanation of which premise changes.

**Which compatibility test?** The [4D double dual](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380) uses the full ordered tensor. It [can vanish](sources/TENSOR-OPERATOR-BRIDGE.md) while the [spatial strain test](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L715-L726) fails.

**Can a wave pay its [squared slip cost](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L203)?** If we [extend the linear zero condition](sources/TENSOR-SECOND-VARIATION.md) unchanged through quadratic amplitude, the leading deficit must be harmonic, hence zero for a regular localized disturbance against cold rest. That conflicts with charged slip. A proposed correction must cancel the symmetric residual and pass the [covariant stress test](sources/TENSOR-MIXED-ORDER.md). For a null plane wave with zero connection trace, the latter requires a co-travelling deficit `D` to satisfy `2D″=0`, excluding a localized profile in that family.

**Does nonlinear curvature supply the response?** We tested one [metric-compatible continuation](sources/TENSOR-CURVATURE-BRIDGE.md) of the linear contraction. For [counterpropagating waves](sources/TENSOR-CURVATURE-CROSS.md) it gives a transverse correction proportional to the dot product of the two profile slopes. If nonzero, no scalar deficit and second-order skew can cancel its directional part. For orthogonal polarizations the contraction vanishes even when curvature survives. An [independent exact calculation](report/cm-front3/CURVATURE-JET.md#independent-counterpropagating-basis) found eight nonzero curvature responses in 36 basis pairs; only two survived contraction. This tests our choice of contraction. A [two-time boundary solution](sources/TENSOR-MIXED-SLAB-CHECK.md#three-slices-versus-cauchy-data) also cannot serve as a stable forward update.

**Can we identify the compression in Lecture 1?** The [initial signed strain](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L181) has a negative axial entry. For `0<q≤1` the [symmetric packing readout](sources/TENSOR-AXIAL-READING.md) has nonnegative normal strain in every direction, even when extended to a boosted frame. A [magnitude-only comparison](report/cm-front3/AXIAL.md#comparison) would accept opposite signs. The strain that precedes sliding remains to be identified.

**What can the history recover?** On the [drift fixture](sources/TENSOR-AXIAL-RATE.md) the frame’s signed transverse rate is `p`. Both [packing rates](report/cm-front3/AXIAL-HISTORY.md) give zero, and a [spatial connection component](sources/TENSOR-CONNECTION-JET.md) gives at most order `g³p` at small drift `g`. [Transporting both tensor axes](sources/TENSOR-LIE-RATE.md) recovers `p` **because the operator already contains the frame gradient**. All [136 exact comparisons](report/cm-front3/LIE-RATE.md) passed. The [sampled discrepancy](report/cm-front3/LIE-HISTORY.md) fell about fourfold per halving. This measures the chosen frame, not accumulated material shortening.

**Can compression generate the first slip?** A [spatially compatible compression profile](sources/TENSOR-JET-ADMISSION.md) need not satisfy temporal conservation. With one velocity assumed for the boost, longitudinal motion and envelope transport, the [three rate tests](sources/TENSOR-CONTINUITY.md) disagree even at leading order. [Including Levi-Civita](sources/TENSOR-COVARIANT-JET.md) preserves the discrepancy on that shear-free jet.

**Allowing the frame and pressure to change independently** solves the two stress rows for the [test profile](sources/TENSOR-RATE-SPLIT.md) with no skew growth. But under compression both `q` and the squared boost speed decrease, whereas `q=1−|W|²` would require opposite signs. The q rate also disagrees with the assumed envelope continuity. [Exact rational checks](report/cm-front3/RATE-JET.md) confirm the mismatch for both drift directions. [Equal speeds on one slice](sources/TENSOR-TRANSPORT.md) do not establish equal rates. No slip source follows from this failure.

**What if the gradient is arbitrary?** [99 exact derivative controls](report/cm-front3/COMPRESSION-PATCH.md) confirm that the envelope adds a constraint to stress at the tested nonzero speeds. Enforcing both exactly over a [smooth shear-free patch](sources/TENSOR-COMPRESSION-PATCH.md) with a single gradient velocity forces constant motion. Stress alone permits compression at a point.

**What survives without the envelope?** For regular weak families on [two time scales](report/cm-front3/WEAK-PATCH.md), stress through cubic order excludes leading compression on the slow scale but admits a [compressing acoustic example](sources/TENSOR-ACOUSTIC-CHECK.md). Two tests exclude that example independently:

- [Stress through fourth order](sources/TENSOR-WEAK-PATCH.md#does-the-acoustic-example-extend-one-more-order) requires the leading velocity to be constant on the acoustic patch.
- [Background compatibility through cubic order](sources/TENSOR-ACOUSTIC-INC.md) suffices with cubic stress. At one event `4 Inc⁰⁰=0` yet `4 Inc⁰ˣ=4` and `4 Incˣʸ=−4` in the [independent contraction](report/cm-front3/ACOUSTIC-INC.md). Checking one entry on a single slice would miss this.

These constraints concern a fixed smooth neighborhood, linear stress and one identification of the moving frame. They do not settle mixed shear, shrinking layers or higher-order compression.

[Accelerator tasks](../../.tasks/task-shatter-accelerator.md) · [Pressure bound](../../.tasks/task-tensor-reserve.md) · [Tensor guide](sources/wiki/tensor.md)

**[How much slip is unavoidable?](sources/TENSOR-RESERVE.md)** From one lower skew sample in a Minkowski orthonormal frame, take half the [signed contraction](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701) `I` and the [squared Pfaffian](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2298) `J²`. For fixed `α > 0`, the slip deduction across timelike frames has infimum `L = (√(I² + 4J²) − I)/(2α³)`. Thus `q = P_static/P_c ≤ α_g² − L`. For a **nonzero null** sample, `I = J = 0` but every timelike frame pays positive slip: `q < α_g²`.

An independently supplied [observer limit](sources/TENSOR-RESERVE-RAPIDITY.md) can raise the minimum. In one comoving patch, [signed flux through a loop](sources/TENSOR-ROTATION-BOUND.md) constrains rotational cost on its rim. Six entries alone select neither the frame, actual `q`, nor the next tensor.

**What changes with all ten entries?** At `0<q<1` the symmetric sector selects a frame. The original reader reversed the sign of the available margin in both directions on extreme boosts. Resolving the [timelike gap](report/cm-front3/FRAME-CHART.md) alone did not fix cancellation in the projected slip. The [corrected reference](report/cm-front3/FRAME-CHARGE.md#correction--evaluate-the-projection-before-rounding) rounds the charge and signed margin independently from the represented coordinates. All four adversarial cases now pass. At `q=1` the frame remains unresolved.

**[Seed 41: the grid exaggerated the peak](report/cm-front3/PEAK-SPACE.md).** At `(42,20,37)` and `ct=33.6`, exact time evolution gave 7.126× the mean on the 48³ stencil and 3.152× for one Fourier extension of frame zero. Whole-grid relative L2 errors were 0.131% for time stepping against the exact stencil and 95.88% for that stencil against the Fourier limit. The [independent check](shatter/amt_peak_oracle.py) reproduced 3.152×; projecting out the longitudinal component changed it to 3.175×. This changes the start and tests sensitivity only. Different maxima establish no trajectory.

**[Watch the comparison](https://tosh.tailb4944b.ts.net/amtflow/amt-peak-space.html).** The replay shows the actual 48³ recording (7.127×) alongside the Fourier limit. In [resident GPU runs](report/cm-front3/PEAK-GPU.md) the same marked location reached 3.146× on D4 144³ and 3.148× on D6 96³. Across 61 common-grid saves, worst relative field errors were 0.4965% and 0.2485% respectively. These include partial cancellation between spatial and time errors.

**The brightest sample did not require the most slip.** This held in [all three original recordings](report/cm-front3/RESERVE.md#archive-comparison--2026-12-13). For the transverse start the [Fourier limit and both refined split calculations](report/cm-front3/PEAK-RESERVE.md#results) agreed on new locations and times. The highest concentration was 6.728× in the limit at `(43,29,21)`, `ct=30.4`. Its slip floor was `1.85e−8`; the largest floor was `7.82e−7` at `(43,20,37)`, `ct=32`. Neither measures pressure. These are maxima on the saved common nodes only.

**[Four fresh starts](report/cm-front3/TRANSIT-HOLDOUT.md#results).** At D6 96³, the worst field error was 0.249% and the worst per-frame peak-value error was 0.188% over 244 saves. All four overall peaks agreed in time and location. Two individual frames selected different sites. In [one](report/cm-front3/transit-holdout.jsonl#L240), a 0.0734% difference in value separated `(18,2,14)` from `(17,10,33)`.

**[Original random starts, eight seeds](report/cm-front3/RANDOM.md).** In a signed six-entry wave control, roughly one third of raw noise’s squared norm was frozen at initialization. Removing stationary modes still gave transient peaks up to 7.13× the spatial mean on the original stencil. A nearby bright spot was a poor match for the original signed patch. [Watch the time-refined replay](https://tosh.tailb4944b.ts.net/amtflow/amt-random-fine.html).

**[Wave load](report/cm-front3/STEP.md#wave-load).** Linear residuals halve with amplitude, while the conditional comoving slip cost falls fourfold. The [pressure reading](sources/TENSOR-WAVE-LOAD.md) does not determine a complete symmetric update.

**[Compatibility check](report/cm-front3/STEP.md#compatibility-and-grid-parity).** Neither proposed future passes the full centered weak compatibility test. On a separate 5³ fixture, alternating tensor signs escaped both centered checks at every interior node. The [midpoint check](report/cm-front3/STEP.md#edge-check) detects that pattern without extra state.

**[First tensor-only transverse step](report/cm-front3/STEP.md).** We can propagate the six skew entries in a manufactured weak transverse control. The indexed and printed sign readings agree on wave speed but differ on a signed plane. Full stress divergence alone did not select a unique next tensor in the [local algebra check](../../.tasks/task-tensor-mixed.md).

**[Tensor-only state](report/cm-front3/TENSOR.md).** Ten coordinates describe the tested common-frame family; seven require a known comoving frame. The [old binary64 round trip](report/cm-front3/FRAME-PRECISION.md) could erase the smaller symmetric or skew contribution even on accepted imports.

**[Native 3D control](report/cm-front3/BACKEND.md).** The CPU backend matches the reference throughout three 81-state histories on both hosts. Compression dominates recording. The finite-step work balance checks the integrator, not the physical law at yield.

**[First driven 3D replay](report/cm-front3/README.md).** With Lecture 1’s linear displacement operator, the offset pair agrees with the sum of the separate drives to `4.34e-18` in sampled velocity on tosh. Curl appears near the drive by step 2. This supplies a negative control for attributing rotation to the encounter.

**Accelerator question.** [Lecture 1](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L175-L188) describes the opposing velocities of sliding fronts. Our old G5 control prescribed a velocity gradient. Its roll-up could not establish the origin of that gradient. The [accelerator handoff](ACCELERATOR.md) separates this question from the [existing-vortex impact scaling](sources/wiki/accelerator.md). No new simulation result is claimed.

**Campaign restarted · 2026-12-13.** The [3D linear control](../../.tasks/task-front3-control.md) exercises finite boundary loading, propagation and shutoff. It cannot establish nonlinear roll-up, yield or survival. [Physical admission](../../.tasks/task-shatter-relativity.md) and [reconciliation](sources/WORK.md) remain open.

In [Lecture 3](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L327-L355), Binyamin distinguishes the hollow coordinate volume from the exterior displaced strain volume. He writes the same rest energy as `P_c V_τ` and `ρ_τ c² V_added`. In [Lecture 5](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L558-L576), he follows an existing wall and the energy it sheds into the wake. Our question about formation from an intact medium has a different starting state.

## Archived answer before the source reset

[Previous research graph](../../.tasks/task-shatter.md) · [Discovery panels](#the-three-discovery-panels)

Give us one law, its universal constants and a seed. Starting from an intact medium at rest, we should be able to show you what forms, follow it after the disturbance ends, predict how it responds to a second disturbance, and compare the prediction with nature. The law never receives a particle name, shape or desired answer.

**We can predict when a disturbance must leak, and we can generate a field from mechanical motion. We have not shown that an ordinary disturbance makes a persistent object.** Those two predictions come from different laws. No single law has passed the [intact-law](../../.tasks/task-shatter-law.md) and [relativity](../../.tasks/task-shatter-relativity.md) tests needed for a discovery run.

All three [discovery panels](#the-three-discovery-panels) still show the original synthetic noise. **A** needs a measured energy history from an admitted law. **B** needs a naturally formed object we can follow. **C** needs two such objects and a prediction made before they meet. The results below are mathematical predictions and deliberately prepared controls.

The [overnight 3D runs](COMPRESSIBILITY-RETRO.md) tested projected incompressible models, including the elastic variant. The projection removed longitudinal forcing. Those runs cannot tell us how compression would change the outcome. Later compressible models require separate judgments: [MEET](MEET-CAUSAL.md), for example, had a longitudinal mode but it was too fast.

## 1. What we can predict today

### How long can the whole disturbance stay together?

Draw a ball of radius R around a disturbance and move it at constant speed v relative to the bath. Suppose we take the preprint (PP) tensor with a moving axis, raise both indices with the flat background and conserve that current alone, with no extra surface storage or connection force. Then the entire disturbance can remain in the ball for at most `2R/(c−v)` for `v<c`. This is a conditional test of our reading of the equations.

| Ball speed | Maximum duration in units of one light crossing, `2R/c` |
|---|---:|
| Stationary | 1 |
| 0.5c | 2 |
| 0.75c | 4 |
| 0.9c | 10 |

This is a [proved upper bound](AMT-CONE-WIDTH.md), [independently checked](AMT-CONE-WIDTH-REVIEW.md), not a measured lifetime. Beyond it, the [leakage calculation](AMT-CONE-LEAKAGE.md) gives a [positive lower bound](AMT-CONE-LEAKAGE-REVIEW.md) on the fraction outside, averaged over the observation window, for constant finite energy and integrable pressure. **A leaking core could still exist at that deadline.** For a global release with the [stated launch and pressure bounds](AMT-CONE-INTERIOR.md), even the energy inside any slower-than-light expanding ball [eventually tends to zero](AMT-CONE-INTERIOR-REVIEW.md). That rules out keeping a fixed share in a slow core indefinitely in this model.

### A disturbance front is not a material wall

**The material shear limit is `v_s=√α c`, about `0.085c` for `α=1/137`.** As Binyamin [clarified](https://github.com/lilalittle/asymmetric-tensor/issues/117#issuecomment-7656022835), the phase can travel at c. The [pressure ledger](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L150) gives `v_perp²+v_circ² ≤ v_s²[1−(v₀²+v_parallel²)/c²]` for nonnegative compliance. Saturation means `α_s²→0` from above. No continuation through saturation is assumed.

An initially undisturbed ball stays undisturbed inside its [inward light cone](AMT-CONE-DETERMINANT-REVIEW.md) under the two cold launch conditions. In our [local planar example](AMT-CONE-SOLENOIDAL-REVIEW.md) the edge of nonzero disturbance moves at c. There `α_s²→1`, **not zero**. Its independent, uncharged frame axis approaches c, so it fails any interpretation bounding that drift by the material shear limit. It is not a cavitation wall or an admissible material launch.

**How much shear would a linked pattern need?** For a [constructed round Hopf texture](AMT-DIRECTOR-CAP.md) of scale L, assigning its curvature directly to a global material velocity forces peak speed at least `(3√3/4)|Γ|/(2πL)`, where Γ is the circulation around the central fibre. A smooth velocity attains this bound. [Independent review](AMT-DIRECTOR-CAP-REVIEW.md) confirms the tightest circle is at radius `L/√3`, not L. The [general loop criterion](AMT-DIRECTOR-LOOPS.md) tests arbitrary compact curvature. These test a proposed phase-to-material identification, not spontaneous formation or a universal particle radius.

Now send a small compression **through already loaded material**. Along the rotation axis the same flat balances with projected solenoidal slip give speed `c/q` if the longitudinal mode is allowed. The proposed metric gives light speed `cq`. At `q=0.8` that means **1.25c for sound versus 0.8c for light** in the same frame. An [exact traveling wave](AMT-CONE-LOADED-SOUND.md) and [independent derivation](AMT-CONE-LOADED-SOUND-REVIEW.md) confirm the conflict. A repair must change the balance or explain the missing longitudinal response. This finding does not cover every connection-dependent AMT law.

### What has worked, and what it cost

| Question | Best positive result | Remaining obstacle |
|---|---|---|
| Can motion generate a field from zero? | In [our two-clock comparison](AMT-NULL-TWO-ESCAPE-REVIEW.md), one compact rate disturbance emits a wave that carries energy away permanently. | Emission is not binding. The comparison changes the PP load rule. |
| Can a filled medium contain a localized object? | [A prepared charged cycle](AST-CHARGE.md) stays localized on a special branch. Two prepared cycles [attract or repel at leading order](AST-CUBIC-PAIR-REVIEW.md) depending on phase. | We supplied extra fields, a binding potential and the objects. Their [masses vary continuously](AST-CUBIC-SPECIES.md). |
| Can adding a universal scale select a stable core? | A [relative-phase restoring force](AMT-NULL-TWO-LOCK-COMPACT-REVIEW.md) allows a tiny modulation to trigger a fixed response in a prepared wave. | The preparation costs unbounded work in that limit. [Slightly compressed broad profiles](AMT-NULL-TWO-LOCK-BASIN-REVIEW.md) must leave the tested regular regime or lose smoothness. |

**Latest result.** Simply [swapping the pressure and energy laws](AMT-INVERSE-STRESS.md) fixes sound speed but [fails immediately at a regular compact edge](AMT-INVERSE-COLLAR-REVIEW.md) under the stated curl condition. Our [filled-medium comparison](AMT-FILLED-OVERLAP.md) instead keeps inertia at rest and lets relative motion change wave speeds. [Independent review](AMT-FILLED-OVERLAP-REVIEW.md) confirms that in its weak-load range the coupled signals stay inside the proposed cone, the work is locally positive, and energy and momentum balance.

It also makes a [testable prediction](AMT-FILLED-OVERLAP-REVIEW.md#4-magnetic-jet-from-compatible-data): start with zero field and disturb one mechanical rate. For the specified asymmetric profile, doubling a sufficiently small disturbance gives **eight times the leading magnetic amplitude** at a fixed early time. Reversing the disturbance reverses that response. A radial control gives zero at this order. This comparison uses two scalar gradients and a changed load rule.

**The field carries energy away permanently in our comparison.** The [escape calculation](AMT-FILLED-ESCAPE.md) and [independent review](AMT-FILLED-ESCAPE-REVIEW.md) predict that doubling a sufficiently small launch gives **64 times the leading outgoing field energy** for generic smooth profiles of fixed support. A radial launch gives none. Total work is conserved: energy leaves a region by transport, not dissipation. The mechanical wave travels just as fast in the cold limit, so the calculation separates them by field components, not arrival time. The emptying of fixed-radius detectors rules out weak particle formation from those launches only in this model. [Pressure feedback](AMT-BUOYANCY-LAUNCH.md) requires a separate check.

**Does the pressure depression pull the strain together?** In the [launch calculation](AMT-BUOYANCY-LAUNCH.md), a stationary test body following the proposed metric would accelerate toward the peak. But the actual total pressure in our comparison rises there and the strain energy starts flowing outward, even for a spherical launch with no transverse emission. [Independent review](AMT-BUOYANCY-LAUNCH-REVIEW.md) confirms that the interaction slows the initial spreading without reversing it. This identifies a missing test of Binyamin's buoyancy mechanism, not a refutation of it.

**Which volume carries energy?** [Master §49](https://zenodo.org/records/20368016) uses `E_wave=ρ_τ c² V_wave`. At equal energy this is the added volume of a resting defect, half `V_τ` for the spherical assignment. The volume occupied by a spreading wave can grow while its total displaced volume stays constant. Our [volume check](AMT-STRAIN-VOLUME.md) finds that the integrated cone deficit in the comparison changes even when energy is conserved. We still need an independent geometric measure of strain volume.

**Could a core simply dodge the detector?** Even for broad disturbances outside that scattering test, [a detector allowed to turn](AMT-FILLED-TRACK-REVIEW.md) cannot follow a fixed share of the work indefinitely if its speed stays uniformly below light and the whole state stays smooth and sufficiently weak for that speed. This holds even if we choose the track after seeing the motion. It bounds the time average, so brief returns remain possible.

<details>
<summary>Detailed derivations and independent checks, from the tensor channels to the latest comparisons</summary>

[Can scale strain start rotation?](AMT-FIRST-TURN.md) In a fixed
inertial rest frame with exact transverse slip and PP induction,
no smooth isotropic reflection-symmetric local law using only scale
and its first spatial gradient can start the skew sector. This
includes oblique scalar collisions. A moving tensor frame changes
the inputs; resolving stress on an inclined plane alone does not.
The [independent check](AMT-FIRST-TURN-REVIEW.md) also gives a cubic
exception to the quadratic equal-wavelength cancellation.

[Frame recovery](AMT-FRAME-RECOVERY.md) works from the full tensor at
positive load. At zero load a nonzero wedge can still fix the frame
through curvature of the symmetric entries, but an open unloaded region
does not select a frame. [A different ambiguity](AMT-TANGENT-CLOSURE.md)
survives even with the frame fixed: identical tensor slices can require
different scale rates if all tested rotational lifts and nonzero induction
are retained. Restricting the lifts or allowing independent initial
rates changes this test.

A [compact causal release bound](AMT-CONE-TRACE.md),
[independently checked](AMT-CONE-TRACE-REVIEW.md), limits nonperiodic
trapping with the unmodified flat PP current. Even with unbounded
frame boosts, the energy in any strictly sublight expanding ball must
decay for a global compact causal release. With torsion included,
[a separate calculation](AMT-RECOIL-PULSE.md) finds that four specific
connection choices still fail a compact weak-wave test. [Independent
review](AMT-RECOIL-PULSE-REVIEW.md) sharpens the contradiction to six
initial radii of light travel. It tests the leading coefficients, not
a measured pulse lifetime or a purely second-order skew correction.
[Including the printed hyperelastic correction](AMT-HYPER-PULSE.md)
still gives a contradiction within seven radii for every nonnegative
constant coefficient under the same packet assumptions, as confirmed
by [independent review](AMT-HYPER-PULSE-REVIEW.md).

[Classifying the stress instead](AMT-PACKET-STRESS.md) leaves a
Maxwell multiple as the only separately conserved symmetric quadratic
current in the tested algebraic class for all free lifts. An unrestricted
skew correction permits unequal energy and momentum weights but still
cannot keep the scale load. A transverse correction restores equality.
The surviving stress carries waves without supplying a scale equation.
[A local rate audit](AMT-LIFT-RATE-REVIEW.md) finds that even two
orthogonality requirements leave a rotational rate undetermined on
regular patches. [The finite-derivative test](AMT-PACKET-JETS.md)
uses that freedom to exclude an algebraic load term even when regular
derivative stresses are allowed. [Independent review](AMT-PACKET-JETS-REVIEW.md)
extends the algebraic classification to regular orthogonal patches
admitting the review's probes. A law restricting those probes changes
the test.

[Compact packets](AMT-COMPACT-LIFT.md) expose the price of imposing
pointwise perpendicular slip and rotational velocity: the free fields
must start with equal integrated wave energies, and setting the
curl-free part of the rotational rate to zero forbids a nonzero
packet from escaping its initial support. The missing rate needs an
evolution or a different source interpretation.

[Periodic controls](AMT-PERIODIC-LIFT.md) also exclude a zero-wedge
start with nonzero mean-free slip under both orthogonality conditions.
[An outgoing-shell test](AMT-RADIATION-LIFT.md) shows that even
allowing the full potential rate, a nonzero compact free wave needs
integrated rotational load growing at least quadratically in bath
time under the strong perpendicularity reading. Independent checks
of [the compact lift](AMT-COMPACT-LIFT-REVIEW.md) and [the shell
estimate](AMT-RADIATION-LIFT-REVIEW.md) confirm this leading-order
bound. It does not equate load with conserved energy. [A local
twist test](AMT-FLUX-TWIST.md) also finds initially compatible data
whose free evolution loses the orthogonal representation at second
order in time; this example permits slip along the wedge axis.
[Independent review](AMT-FLUX-TWIST-REVIEW.md) adds a cubic example
with slip perpendicular to the wedge initially and to first order.

[Changing which vectors are perpendicular](AMT-ORTHOGONAL-RADIATION.md)
restores a compact free-wave control with bounded integrated load.
If slip is perpendicular to vorticity, two pulses starting with
zero rotational velocity can reach identical local leading tensor
data with opposite scale rates. [Independent review](AMT-ORTHOGONAL-RADIATION-REVIEW.md)
confirms that their surrounding fields and histories differ.
This tests local snapshot sufficiency, not
the necessity of a new physical field.

[One scale rate suffices](AMT-SCALE-RATE.md) for causal local
prediction in that known axial polarization. The squared rotational
velocity obeys a wave equation driven by the difference of squared
slip and wedge entries. Its sign ambiguity never needs a square
root. On a full compatible slice the rate can instead be reconstructed
from circulation. This is a one-way leading-order reduction, not a
reciprocal tensor law.
[Independent review](AMT-SCALE-RATE-REVIEW.md) confirms the axial
reduction and exhibits locally admissible rates that cannot belong
to one global lift. On complete compatible axial slices neither
scale nor its rate needs redundant storage in this zero-other-load test.

[Withholding the axis](AMT-NONAXIAL-RATE.md) still permits local
prediction within that class. For general spatial Clebsch lifts,
even perpendicular slip and wedge admit identical local entries
and first rates with different scale accelerations. The planar
counterexample [passed review](AMT-NONAXIAL-RATE-REVIEW.md) but
does not cover orthogonal Clebsch gradients. [A separate calculation](AMT-PLANAR-GRADIENT.md)
and [independent review](AMT-PLANAR-GRADIENT-REVIEW.md) show that
enforcing gradient orthogonality through second time order forces
distinct compatible lifts on a regular planar patch with nonzero
wedge into a common light-speed traveling family. The load is
unique even though the lift is not. Initial orthogonality alone
does not suffice.
[The zero-wedge extension](AMT-PLANAR-ZERO.md) and its
[review](AMT-PLANAR-ZERO-REVIEW.md) use fourth-order compatibility
to cover a whole initial disk including zeros. Third order can fail.
This is agreement given two compatible solutions, not existence for
arbitrary disturbances.

[The source audit](AMT-ORTHOGONAL-SOURCE.md) finds that gradient
orthogonality is required for the regular radius conversion but is
not proven to propagate. Without imposing it, [a planar jet test](AMT-PLANAR-RATES.md)
and [independent review](AMT-PLANAR-RATES-REVIEW.md) find that equal
scale derivatives through order three suffice on compatible open
disks; order two suffices with nonzero initial wedge. [A stability
test](AMT-RATE-STABILITY.md) finds that no finite number of derivatives
gives a uniform Lipschitz prediction bound near rest on this class.
[Independent review](AMT-RATE-STABILITY-REVIEW.md) confirms the
instability for pairs of nearby states, not comparison directly
against rest. [A weaker continuity estimate](AMT-RATE-CONTINUITY.md)
uses bounded smoothness and an interior observation cone. [Review](AMT-RATE-CONTINUITY-REVIEW.md)
strengthens the modulus and repairs the lift in the two-rate
counterexample.

[A known finite angular band](AMT-ANGULAR-RECOVERY.md) permits
local recovery of signed rotational velocity from the wedge alone,
even for a nonaxisymmetric example. The formula needs a supplied
center and spectral restriction. [Independent review](AMT-ANGULAR-RECOVERY-REVIEW.md)
confirms the inversion but shows that even degree one need not
preserve perpendicularity. The formula does not explain the
origin of a center or spectral restriction.

[Three-dimensional lift tests](AMT-3D-LIFT.md) exclude some harmonic
differences but leave general 3D prediction open. A separate
[optical stress test](AMT-OPTICAL-HESSIAN.md) finds that a local
canonical energy of just the two skew vectors cannot give both
polarizations the variable isotropic speed `c q` on an open set.
[Independent review](AMT-OPTICAL-HESSIAN-REVIEW.md) confirms the
obstruction. [Evolving q itself](AMT-OPTICAL-SCALE.md) gives a
comparison with a common cone and reciprocal work. It fails the
instantaneous load rule, can exhaust q at finite time, and cannot
initiate skew from a purely scalar disturbance.
[Review](AMT-OPTICAL-SCALE-REVIEW.md) confirms this rejection.
[A restoring potential](AMT-OPTICAL-WORK.md) can instead stabilize
a uniform slip equilibrium, but its energy slope cannot meet both
the printed deviation and the linear traction work on that branch.
[A traveling probe](AMT-OPTICAL-TRAVEL.md) tests the same family
without requiring either energy normalization or a static slip
branch. With the full rotational rate set equal to slip, even a
constant-slope part of the pulse requires two different potential
curvatures at rest. [Independent review](AMT-OPTICAL-TRAVEL-REVIEW.md)
confirms the contradiction for either matched curl convention.
[The equilibrium audit](AMT-OPTICAL-WORK-REVIEW.md) also identifies
a matched start that overspends the available load. [A nodal annulus](AMT-OPTICAL-NODE.md)
tests the pure shear branch with arbitrary curl-free rotational
rate. Even that freedom cannot supply the required scale acceleration
everywhere on the annulus. [Independent review](AMT-OPTICAL-NODE-REVIEW.md)
gives a nonzero minimum mismatch on three radii.
[A second test](AMT-OPTICAL-CENTER.md) uses three half-turns to
prevent any signed velocity from filling the deficit at the center.
There the shear gradient is nonzero even though the velocity,
divergence and curl are zero. A compensating gradient term would
need its own work and signal-speed tests.
[Completing the scale gradient square](AMT-OPTICAL-GRADIENT.md)
passes that center test, but the reciprocal term with the unchanged
canonical variables fails a finite-signal test on a loaded background.
[Review](AMT-OPTICAL-GRADIENT-REVIEW.md) confirms the support
failure with compact 3D data. Dropping the reaction is not an
energy-conserving fix.
[Independent center review](AMT-OPTICAL-CENTER-REVIEW.md) shows
two half-turns suffice. [Shifting the conjugate variables together](AMT-OPTICAL-TRANSFORM.md)
restores finite support in a comparison model, but its speed
follows the shifted scale, not the measured tensor entry.
[The common-cone test](AMT-OPTICAL-COMMON.md) finds that smooth
canonical mixing with a scalar cannot repair that discrepancy
on an open set under the stated symmetries. [Independent review](AMT-OPTICAL-COMMON-REVIEW.md)
confirms that slowing just the scalar does not restore the skew
cone under the primary time parities.
[Review of the shift](AMT-OPTICAL-TRANSFORM-REVIEW.md) corrects
a missed rate term that makes the compact load mismatch worse.
[A reduced optical test](AMT-OPTICAL-TRIAD.md) needs only two
directions if the specified transverse probes are allowed, even
with perpendicular backgrounds and no scalar speed requirement.
[The signed probe audit](AMT-OPTICAL-TRIAD-REVIEW.md) rules out a
purely radial fixed-norm lift with no angular variation. [A spatial
lift test](AMT-OPTICAL-LIFT.md) uses a radial phase with a slowly
varying angular amplitude instead. Requiring orthogonal Clebsch
gradients on the perturbed slice removes both regular probes.
[Independent review](AMT-OPTICAL-LIFT-REVIEW.md) verifies that
distinction. [A time derivative test](AMT-OPTICAL-TANGENCY.md)
finds that the canonical equations already fail to preserve the
whole modulated family under the tested velocity constraints.
[Independent review](AMT-OPTICAL-TANGENCY-REVIEW.md) confirms the
first-rate mismatch even without a specified rotational rate.

[A returned shear](AMT-SHEAR-RETURN.md) can leave a signed Maxwell
stress when a potential motion has returned to rest. The tested
longitudinal tensor assignment misses its linear response. With
the signed velocity history, one decaying displacement integral
does recover the compatible linear stress. A [nonlinear curvature
test](AMT-MEMORY-CURVATURE.md) asks whether that reduction survives
finite deformation.
[Independent review](AMT-SHEAR-RETURN-REVIEW.md) verifies the
signed return and the energy supplied by traction across the
patch boundary. [At a symmetry center](AMT-MEMORY-CENTER.md),
even the complete pointwise tensor history can be identical for
opposite traction contrasts under the proposed R1 law. This does
not settle what spatial derivatives recover.
[Spatial recovery](AMT-MEMORY-JETS.md) succeeds at that center if
the metric axis transports matter and load controls its speed.
Third spatial derivatives suffice and can be necessary. [Curvature
review](AMT-MEMORY-CURVATURE-REVIEW.md) confirms that the recovered
nonlinear memory need not be a displacement metric even after
rescaling, for a controlled history that exceeds unit proper density
somewhere.
[A compact curl drive](AMT-MEMORY-ISOCHORIC.md) removes that
density excess but still exceeds a separate ceiling on mean stress.
[The central audit](AMT-MEMORY-CENTER-REVIEW.md) confirms the signed
traction contrast for forced histories. [Moving-path replay](AMT-MEMORY-PATH.md)
uses the same material-axis assumption as the spatial test. With
bounded second spatial derivatives of velocity, continuous tensor
values on a past light cone determine R1 stress with a sharp
sixth-root error bound in the tested class.
[The spatial audit](AMT-MEMORY-JETS-REVIEW.md) and [moving-path audit](AMT-MEMORY-PATH-REVIEW.md)
confirm both inverse estimates. [Removing support](AMT-MEMORY-RELEASE.md)
after a controlled return can produce opposite free accelerations
despite identical terminal tensor values and first rates under the
specified reader.
[AT32 review](AMT-MEMORY-RELEASE-REVIEW.md) confirms the free
acceleration. [A radial construction](AMT-MEMORY-RADIAL.md)
matches even the second rates across the whole slice with opposite
accelerations in one shell on a purely longitudinal branch.
[Independent review](AMT-MEMORY-RADIAL-REVIEW.md) confirms the
matching for compressible motion. [A two-pulse return](AMT-MEMORY-HEAT.md)
can also leave just retained heat. Equal net work and identical
tensor records throughout an arbitrarily long quiet interval then
permit unequal acceleration under the same new force, if heat
contributes inertia but no pressure or tensor load.
[Review](AMT-MEMORY-HEAT-REVIEW.md) verifies this preparation.
[Assigning pressure to heat](AMT-MEMORY-PRESSURE.md) instead makes
the same return accelerate immediately wherever its thermal pressure
has a gradient. The cold modulus alone does not choose between them.
[The vacuum Euler test](AMT-ENTROPY-CURRENT.md) gives a third
prediction if extended to a material equation of state: at equal
relaxed pressure the inertial contrast vanishes. A proposed
reciprocal law then evolves entropy density, material velocity and
elastic shape without separately advancing label density and heat.
It still lacks a derivation of the PP skew dynamics.
[The pressure audit](AMT-MEMORY-PRESSURE-REVIEW.md) specifies equal
force per volume for the contrast. [The loaded entropy symbol](AMT-ENTROPY-SYMBOL.md)
has six sublight and three stationary modes on a bounded open
domain. The frozen support proof uses differentiated velocity
because the nine original variables lack a common first-order
energy on anisotropic backgrounds.
[AT36 review](AMT-ENTROPY-CURRENT-REVIEW.md) confirms the conditional
reduction. [A moving-frame estimate](AMT-ENTROPY-DEPENDENCE.md)
extends finite baseline dependence to differences of smooth solutions
while they stay in the regular domain.
[Frozen-symbol review](AMT-ENTROPY-SYMBOL-REVIEW.md) confirms
all nine modes. [A transported coframe](AMT-ENTROPY-LOCAL.md)
gives a short-time existence argument using auxiliary label
gradients, without specifying new physical initial data.
[Independent review](AMT-ENTROPY-LOCAL-REVIEW.md) verifies local
existence and uniqueness, using the difference estimate to avoid
assuming extra smoothness of a reconstructed coframe.
[The moving-frame audit](AMT-ENTROPY-DEPENDENCE-REVIEW.md) verifies
the support bound. [The persistence test](AMT-ENTROPY-DECAY.md)
finds uniform decay for global solutions with finite initial relative
energy, compact regular state range and uniformly bounded first
derivatives. This excludes a smooth survivor under those assumptions,
even without a period or a fixed center. It does not establish global
regularity.
[Independent review](AMT-ENTROPY-DECAY-REVIEW.md) confirms this
conditional decay result. [Adding reversible skew pressure](AMT-ENTROPY-SKEW.md)
changes the force balance. For the tested quadratic flux energies,
a weak isolated bath-periodic object still fails a pressure and
momentum test. The moving coupled law remains open.
[The pressure review](AMT-ENTROPY-SKEW-REVIEW.md) confirms the
periodic exclusion. [A moving detector test](AMT-ENTROPY-AVERAGE.md)
extends it to nonperiodic time averages under explicit uniform
energy, production and regularity bounds. It does not by itself
exclude isolated late pulses.
[Review](AMT-ENTROPY-AVERAGE-REVIEW.md) confirms the moving
average bound. [An instantaneous momentum test](AMT-ENTROPY-PULSE.md)
also excludes isolated nonvanishing late pulses if the stated
rest energy flux is complete, except when the cold wave speed
is light speed and its entropy-density derivative vanishes.
[Pulse review](AMT-ENTROPY-PULSE-REVIEW.md) confirms that exception.
[The anisotropy test](AMT-ENTROPY-ANISOTROPY.md) shows why it matters:
if both polarizations already reach the baseline speed at rest,
requiring causality for both signs of a small density change forces
that speed derivative to vanish. A mixed density and elastic-shape
coupling survives the zero-field test.
[AT44 review](AMT-ENTROPY-ANISOTROPY-REVIEW.md) verifies that
qualification. [The mixed moving current](AMT-ENTROPY-EXCHANGE.md)
ties the stress and relaxation force to the same energy. It can
shift the relaxed shape in an existing field, but starting with
zero skew leaves it zero under purely mechanical forcing.
[The finite-field margin](AMT-ENTROPY-MARGIN.md) tests the frozen
coupled cone near reference. [A first-wave test](AMT-ENTROPY-ONSET.md)
shows that one symmetric shape cannot orient an algebraic skew source.
A separate bath permits a higher-order curl under potential forcing,
but its recoil and loaded cone are unresolved.
[AT45 review](AMT-ENTROPY-EXCHANGE-REVIEW.md) and [the margin audit](AMT-ENTROPY-MARGIN-REVIEW.md)
confirm exchange and weak frozen support before adding a source.
[The bath review](AMT-ENTROPY-ONSET-REVIEW.md) finds a large-drift
failure. [A two-shape test](AMT-ENTROPY-COMMUTATOR.md) instead
uses the original and relaxing material metrics. Their misalignment
can generate a magnetic curl in a controlled potential motion.
[The velocity-sum test](AMT-ENTROPY-VELOCITY.md) rejects identifying
that field with the PP wedge if the PP velocity sum is material
motion. The free mechanical and skew spectra also disagree under
this identification.
[The curl audit](AMT-ENTROPY-COMMUTATOR-REVIEW.md) and [velocity
audit](AMT-ENTROPY-VELOCITY-REVIEW.md) confirm both results.
[The two-shape cone](AMT-ENTROPY-COMMUTATOR-MARGIN.md) passes a
weak frozen test for bounded reference distortion but fails uniformly
over arbitrary distortion. [A separate inertia test](AMT-ROTATION-INERTIA.md)
finds unbounded rotational energy demand across dilated massless
packets. A restoring square controls it at the cost of a frequency gap.
[AT49 review](AMT-ROTATION-INERTIA-REVIEW.md) confirms the
inertia conflict. [Slow radial creep](AMT-REFERENCE-CREEP.md)
can expose the two-shape cone failure on an annulus, but extending
that drive to a filled center forces large compression.
[A compact slow deformation](AMT-REFERENCE-PREPARE.md) instead
accumulates large reference distortion at small net work while
the other fields stay small. [A periodic helical test](AMT-REFERENCE-HELIX.md)
finds an outside-light mode after creep and heating. Both use
controlled motion, not spontaneous formation.
[Compact review](AMT-REFERENCE-PREPARE-REVIEW.md) includes the
moving polarization offset. [Helix review](AMT-REFERENCE-HELIX-REVIEW.md)
confirms the violation for a prescribed spatial force, with power
determined by the material velocity.
[A second compact load](AMT-REFERENCE-EXIT.md) exposes a faster-than-light
mode after slow preparation. This rejects the raw commutator coupling
as a uniform weak-state law without a restriction on reference
distortion. Its first failed event blocks physical continuation.
[Independent review](AMT-REFERENCE-EXIT-REVIEW.md) confirms the
negative margin for the actual prepared profile. [Weighting original
directions equally](AMT-REFERENCE-DIRECTION.md) instead of by squared
stretch retains the first curl with one fifth its coefficient and
removes that dependence on accumulated distortion in the frozen test.
[The directional review](AMT-REFERENCE-DIRECTION-REVIEW.md) confirms
the estimate. [A local evolution argument](AMT-DIRECTION-LOCAL.md)
includes the moving gauge constraints and the mechanical equations.
This remains an alternative with extra material structure, not
an identification of the PP velocity channels.
[Local evolution review](AMT-DIRECTION-LOCAL-REVIEW.md) confirms
the theorem with a one-sided start. [A moving virial](AMT-DIRECTION-RETURN.md)
excludes sufficiently weak whole-state recurrence at each fixed
sublight speed for nonnegative net entropy excess. A separate
core with an outgoing tail is not covered.
[The return audit](AMT-DIRECTION-RETURN-REVIEW.md) confirms that
scope. [A smooth gradient force](AMT-DIRECTION-FORCE.md) generates
a signed magnetic signal that remains after forcing ends, with
zero net spatial impulse and torque. [A separated radiation test](AMT-DIRECTION-EMISSION.md)
finds an outgoing field of fourth amplitude order and energy of
eighth order after a linear mechanical return. This is a controlled
wave in the proposed law, not a localized survivor.
[AT56 review](AMT-DIRECTION-FORCE-REVIEW.md) verifies the signed
post-force signal. [A profile-space test](AMT-DIRECTION-GENERIC.md)
finds that the leading outgoing response and a failure of the
material velocity sum occur together on an open dense set of
smooth potential drives in the stated cylinder.
[Emission review](AMT-DIRECTION-EMISSION-REVIEW.md) confirms the
outgoing wave. [Crossing two emitted waves](AMT-DIRECTION-CROSSING.md)
can give either sign of the invariant electric–magnetic product.
The orthogonal determinant calculation does not cover these events.
[The profile audit](AMT-DIRECTION-GENERIC-REVIEW.md) confirms the
velocity conflict. Even without that identification, [the loaded
cone test](AMT-DIRECTION-CONE.md) fails: the proposed law lets
signals outrun the symmetric metric if its electric entry pays
the instantaneous slip load. The baseline light bound still holds.
[Crossing review](AMT-DIRECTION-CROSSING-REVIEW.md) also locates the
general determinant term in the preprint. [Intrinsic nonlinear
response](AMT-DIRECTION-NULL.md) leaves a direction where both
polarizations escape the required narrowing. An explicit rest-axis
response can change that particular test.
[The loaded-cone audit](AMT-DIRECTION-CONE-REVIEW.md) finds both
forward field modes too fast. [Dilated emissions](AMT-DIRECTION-LONG.md)
also defeat smooth local quartic material responses when rotation
is charged by velocity and its curl supplies the wedge. The curl
of a projected potential requires a separate temporal check.
[Invariant-action review](AMT-DIRECTION-NULL-REVIEW.md) confirms
the escaping ray. [A supported receiver](AMT-DIRECTION-STILL.md)
removes the temporal ambiguity on an exactly stationary slice.
The next question is whether making rotation itself dynamical
can supply the missing optical response.
[Long-wave review](AMT-DIRECTION-LONG-REVIEW.md) and [receiver
review](AMT-DIRECTION-STILL-REVIEW.md) confirm the controlled
exclusions. [An explicit rotation oscillator](AMT-ROTATION-MASS.md)
does bound all three signals by the two-load speed in a fixed
bath. Its free frequency gap and extra longitudinal response
conflict with the printed transverse system.
[The fixed-bath review](AMT-ROTATION-MASS-REVIEW.md) confirms
the sharp speed. [Allowing material recoil](AMT-ROTATION-RECOIL.md)
breaks that sharp bound. Stronger slowing passes locally, but
the zero-field state is still invariant.
[The leading recoil cost](AMT-ROTATION-THRESHOLD.md) is sixth
order in field amplitude at the sharp quadratic coefficient.
The worst surviving coupling is transverse. This only bounds
speeds; it does not ensure the rotational wedge stays liftable.
[Moving-axis review](AMT-ROTATION-RECOIL-REVIEW.md) confirms the
recoil conflict. [Two disjoint slip packets](AMT-ROTATION-HELICITY.md)
can generate nonzero integrated wedge helicity for either free
dispersion. No smooth single-pair velocity can then supply that curl.
[The recoil threshold audit](AMT-ROTATION-THRESHOLD-REVIEW.md)
confirms the strict coefficient. [Cold mechanical emission](AMT-DIRECTION-HELICITY.md)
also gives nonzero integrated helicity. A supported return to
simultaneous rest removes the ambiguity about which slice to use.
[Slip audit](AMT-ROTATION-HELICITY-REVIEW.md) and [mechanical
audit](AMT-DIRECTION-HELICITY-REVIEW.md) confirm both collisions.
[A general wave argument](AMT-WEDGE-RADIATION.md) extends the
conflict to any compact free leading Maxwell pulse admitting
separated rotated copies, even before slower material fronts meet.
[The general audit](AMT-WEDGE-RADIATION-REVIEW.md) restricts
that separation to the leading sources. [A quantitative bound](AMT-WEDGE-ERROR.md)
requires a leading-order change in the incoming data or evolution,
even allowing fine scales at bounded energy on fixed causal domains.
[Weak-error review](AMT-WEDGE-ERROR-REVIEW.md) confirms the bound.
[Cold chart rank](AMT-WEDGE-RANK.md) shows that three pairs can
represent arbitrary rotation as coordinates of one velocity,
whereas two lose a polarization in the stated regularity class.
This drops a source restriction and leaves transverse slip unresolved.
[Chart review](AMT-WEDGE-RANK-REVIEW.md) confirms the count.
[A transverse tangency test](AMT-ROTATION-TRANSVERSE.md) finds
that keeping the canonical slip divergence-free removes the
required response to uniform rotation. Projecting the tested
radial force instead gives instantaneous tails.
[Projection review](AMT-ROTATION-TRANSVERSE-REVIEW.md) also finds
an energy defect. [A nonlinear divergence constraint](AMT-ROTATION-CONSTRAINT.md)
restores work balance for the radial law but changes the electric
acceleration and load outside the light domain.
[The tail audit](AMT-ROTATION-CONSTRAINT-REVIEW.md) confirms the
effect. [A nonradial test](AMT-ROTATION-MOMENT.md) leaves only
the magnetic fourth power in the specified constrained energy,
insufficient to slow waves on a pure slip patch.
[Nonradial review](AMT-ROTATION-MOMENT-REVIEW.md) corrects the
intermediate ratios without changing the conclusion. Even
[allowing an independent curl force](AMT-ROTATION-FLUX.md)
leaves the same obstruction under the stated local work law.
[Flux review](AMT-ROTATION-FLUX-REVIEW.md) confirms both loads.
[A sharper exterior argument](AMT-DIRECTION-EXTERIOR.md) shows
that the original directional medium stays exactly at rest beyond
its slower front. Two gradient drives alone exclude a continuous
weak single-pair lift there, with no receiver support.
[A simple magnetic zero](AMT-DIRECTION-NULLPOINT.md) can even
exclude a smooth chart in a small ball. A singular angular chart
can sometimes carry a smooth velocity through such a zero.
[Null review](AMT-DIRECTION-NULLPOINT-REVIEW.md) confirms that
distinction. [A closed magnetic line with nonzero spanning flux](AMT-DIRECTION-LOOP.md)
instead rules out even a smooth physical single-pair velocity on
one cold ball. The line is a snapshot, not a surviving object.
[Loop review](AMT-DIRECTION-LOOP-REVIEW.md) confirms the local
contradiction. Returning to survival, [a spacetime estimate](AMT-DIRECTION-DECAY.md)
excludes even nonperiodic weak mechanical concentration under
uniform regularity and energy bounds. Its limiting free field
need not vanish by that argument alone.
[Mechanical review](AMT-DIRECTION-DECAY-REVIEW.md) confirms the
estimate with controlled triads. [A scattering argument](AMT-DIRECTION-SCATTER.md)
also gives uniform decay of the actual gauge field under sufficiently
weak global regularity bounds. Energy may still escape as radiation.
[A reference-independent estimate](AMT-DIRECTION-CREEP-DECAY.md)
removes uniform bounds on the original shape and its gradients
for this decay result. Strong energy scattering also needs control
of the high-frequency tail.
[The creep review](AMT-DIRECTION-CREEP-DECAY-REVIEW.md) also
obtains uniform decay of K without uniform continuity of the
reference coefficients.
[Scattering review](AMT-DIRECTION-SCATTER-REVIEW.md) confirms
the negative-norm result. In the separate gapped comparison,
[a rotating sheet](AMT-ROTATION-SLAB.md) traps a below-gap
oscillation with finite energy per area. Its total energy in
three dimensions is infinite.
[The sheet audit](AMT-ROTATION-SLAB-REVIEW.md) finds that at
minimal slowing each peak fails the coupled loaded bound.
[Curving the polarization](AMT-ROTATION-CURVED.md) cannot close
the sheet at finite energy with circular motion and zero axis reaction.
[The one-dimensional stability test](AMT-ROTATION-SLAB-STABILITY.md)
passes at fixed charge. [Curvature review](AMT-ROTATION-CURVED-REVIEW.md)
confirms the closure obstruction. [General harmonic polarization](AMT-ROTATION-HARMONIC.md)
still fails for a decaying transverse profile with stationary slowing
and cold stationary mechanics, even allowing steady field momentum.
[Harmonic review](AMT-ROTATION-HARMONIC-REVIEW.md) confirms
the level geometry. [A finite spectrum of rotation](AMT-ROTATION-BAND.md)
also fails: the material equation and energy balance force the
slowing factor to be stationary even if beats are allowed.
[Finite-spectrum review](AMT-ROTATION-BAND-REVIEW.md) confirms
the argument. [The mean energy flux](AMT-ROTATION-CLOCK.md)
also freezes the clock for smooth finite-energy periodic motion
without a frequency cutoff.
[Clock review](AMT-ROTATION-CLOCK-REVIEW.md) confirms this.
[The spatial spectrum](AMT-ROTATION-SPECTRUM.md) then excludes
all periodic finite-energy transverse cycles on cold stationary
material with the stated spatial regularity. Harmonics above
the gap cannot localize, leaving only finitely many to test.
[A whole-state return](AMT-ROTATION-RETURN.md) forces the
material to rest. Nonzero translation then fails even with a
longitudinal mode. At zero translation the longitudinal spectrum
still needs its own test.
[Spectral review](AMT-ROTATION-SPECTRUM-REVIEW.md) and
[return review](AMT-ROTATION-RETURN-REVIEW.md) confirm the
two exclusions. [The full longitudinal reduction](AMT-ROTATION-LONGITUDINAL.md)
leaves only finitely many subgap or threshold modes, with
nontrivial spatial curl required at the highest frequency.
[Longitudinal review](AMT-ROTATION-LONGITUDINAL-REVIEW.md)
also excludes a fixed real polarization at the top. [A dilation
test](AMT-ROTATION-DILATION.md) rules out a three-dimensional
fixed-bath energy minimum at fixed canonical spin. The material
angular momentum uses a different weight.
[Dilation review](AMT-ROTATION-DILATION-REVIEW.md) confirms
the negative direction. [Remote material variations](AMT-ROTATION-COMPENSATE.md)
can also fix the six physical momenta and spatial angular momenta
at arbitrarily small quadratic cost. This is not a growth theorem.
[Physical charge review](AMT-ROTATION-COMPENSATE-REVIEW.md)
confirms the compensation. [The energy bound](AMT-ROTATION-ENERGY.md)
requires total energy to diverge if the peak of a nonzero
three-dimensional periodic return tends to zero at fixed law.
[Energy review](AMT-ROTATION-ENERGY-REVIEW.md) strengthens the
constant. [The angular tail test](AMT-ROTATION-TAIL.md) rules
out a nonzero analytic Yukawa amplitude for the mixed top mode
under the stated far-field hypotheses.
[Angular review](AMT-ROTATION-TAIL-REVIEW.md) confirms the
winding obstruction. [The forced tail](AMT-ROTATION-YUKAWA.md)
then leaves only an exact gap-edge highest frequency for a
nonzero periodic return with AT89 regularity.
[Threshold polarization](AMT-ROTATION-EDGE.md) excludes even
that endpoint if the highest mode has a nonzero leading
harmonic multipole.
[Subgap review](AMT-ROTATION-YUKAWA-REVIEW.md) and
[endpoint review](AMT-ROTATION-EDGE-REVIEW.md) verify those
steps. [The Newton moment test](AMT-ROTATION-MOMENTS.md)
derives the endpoint tail or forces zero. Taken together these
calculations exclude smooth finite-energy whole-state periodic
returns with AT88–89 bounds for this proposed law. They do not
exclude a core that radiates into an exterior that never repeats.
[A neutral temporal source](AMT-ROTATION-SOURCE.md) depending
only on entropy density and one shape fails the longitudinal
light test with the unchanged zero-field quadratic block.
[Threshold decay review](AMT-ROTATION-MOMENTS-REVIEW.md)
confirms the periodic exclusion for the original law.
[Source review](AMT-ROTATION-SOURCE-REVIEW.md) confirms the
reduced-state obstruction. [A deposited entropy current](AMT-ROTATION-DEPOSIT.md)
changes the law: distinguishing label density from entropy
density permits shear heating to generate both electric and
magnetic entries within the weak two-load cone. The resulting
slip is not perpendicular to rotational velocity.
[Screened static data](AMT-ROTATION-SCREEN.md) can retain a
continuous family of entropy records. Each nonzero equilibrium
has a net material deficit, so a compact drive would need a
compensating exterior.
[Onset review](AMT-ROTATION-DEPOSIT-REVIEW.md) and
[screening review](AMT-ROTATION-SCREEN-REVIEW.md) confirm both
tests. [The work identity](AMT-ROTATION-POWER.md) shows that
enforcing slip perpendicular to rotation prevents this entire
comoving-current mechanism from generating the two-form.
[Oblique forcing](AMT-ROTATION-OBLIQUE.md) also breaks
perpendicularity to the magnetic vector and the simultaneous
identification of the model's rotation and curl with one
spatial Clebsch pair.
[Power review](AMT-ROTATION-POWER-REVIEW.md) and
[oblique review](AMT-ROTATION-OBLIQUE-REVIEW.md) confirm the
two distinct failures. [A spacetime bracket test](AMT-ROTATION-BRACKETS.md)
also excludes replacement single-pair rotations perpendicular
to slip for an open set of drives.
[Bracket review](AMT-ROTATION-BRACKETS-REVIEW.md) confirms
the obstruction. [A twisting-plane test](AMT-ROTATION-TWIST.md)
also rejects the projected wedge alone for a locally rotational
drive with zero total torque.
[Twist review](AMT-ROTATION-TWIST-REVIEW.md) confirms that
example. [Tensor wedge transport](AMT-WEDGE-TRANSPORT.md)
gives a local test independent of the evolution law. On a
full-rank patch the turning rest planes determine the missing
temporal components of a candidate single-pair area form.
[Repeated load measurements](AMT-WEDGE-LOAD.md) can then
fix its rotational velocity if the other loads are resolved.
The full-rank case excludes the extra orthogonal-gradient
condition used for the radius conversion.
[Transport review](AMT-WEDGE-TRANSPORT-REVIEW.md) verifies
the corrected volume factors. [Load review](AMT-WEDGE-LOAD-REVIEW.md)
distinguishes sampling several events from differentiating
at one. [Rank-two geometry](AMT-WEDGE-ORTHOGONAL.md) permits
both orthogonal gradients and a unique rotational velocity
when the projected area density separates and the speed is known.
[Rank-two review](AMT-WEDGE-ORTHOGONAL-REVIEW.md) confirms
this. [The total-load test](AMT-WEDGE-SPLIT.md) finds a
continuous ambiguity if the longitudinal gradient is free,
but separates both speeds for pairwise perpendicular velocities
with nonzero slip along the magnetic axis. Its longitudinal
sign still needs independent information.
[Split review](AMT-WEDGE-SPLIT-REVIEW.md) verifies the
integrability test. [A common spacetime pair](AMT-WEDGE-POWER.md)
would force localized solenoidal slip to vanish under the
stated global chart and flux conditions.
[Common-pair review](AMT-WEDGE-POWER-REVIEW.md) confirms
the scope. [The spatial induction test](AMT-WEDGE-START.md)
blocks cold onset even without a temporal pair if slip is
solenoidal and perpendicular to rotational velocity on the
specified rest slices. Perpendicularity to vorticity instead
does not imply this result.
[Induction review](AMT-WEDGE-START-REVIEW.md) confirms the
slice test. [Directly varying the pair](AMT-WEDGE-ACTION.md)
enforces slip perpendicular to vorticity, but the quadratic
actions tested admit nonreal front frequencies at arbitrarily
weak fields. The spatial-only rotation cost also gives a
superluminal mode.
[Action review](AMT-WEDGE-ACTION-REVIEW.md) confirms the
quadratic failures. [The scaled pencil](AMT-WEDGE-PENCIL.md)
retains the nonreal mode under smooth constitutive changes
with the stated isotropic cold block and regular recoil.
[A regular-value argument](AMT-WEDGE-BIRTH.md) shows why
restricting the pair to magnetic dominance is not enough:
a compact birth from zero wedge must encounter nonzero electric
field with zero magnetic field in the launch frame.
[Pencil review](AMT-WEDGE-PENCIL-REVIEW.md) verifies the
weak-data result. [Birth review](AMT-WEDGE-BIRTH-REVIEW.md)
confirms the role of bounded spacetime support. [The massive
birth test](AMT-WEDGE-MASS-BIRTH.md) forces a singular kinetic
matrix or nonreal frequency even with finite rotation inertia.
[Extremum review](AMT-WEDGE-MASS-BIRTH-REVIEW.md) confirms
that alternative. [The nonlinear birth pencil](AMT-WEDGE-FAST.md)
extends it to bounded constitutive responses with a uniformly
positive temporal block, including material recoil.
[Nonlinear review](AMT-WEDGE-FAST-REVIEW.md) verifies the
scaled roots. [Local chart birth](AMT-WEDGE-ATLAS.md) shows
that a regular chart through a first onset suffices for the
obstruction, even without global potentials.
[Atlas review](AMT-WEDGE-ATLAS-REVIEW.md) confirms the
tilted-frame argument. [Cold characteristic limits](AMT-WEDGE-COLD-SYMBOL.md)
test whether a change to physical variables can preserve
all regular magnetic modes at a single smooth vacuum.
[Cold symbol review](AMT-WEDGE-COLD-SYMBOL-REVIEW.md) confirms
that obstruction. [The two rate equations](AMT-WEDGE-RATES.md)
exclude compact electric response inside a regular real chart
for a common pair with orthogonal gradients and solenoidal
slip in a fixed bath.
[Rate review](AMT-WEDGE-RATES-REVIEW.md) confirms the
regular-chart restriction. [A spatial pulse](AMT-WEDGE-SPATIAL.md)
can destroy every local orthogonal chart at a receiver even
with the weaker slip–vorticity condition and an ordinary
wedge available throughout.
[Pulse review](AMT-WEDGE-SPATIAL-REVIEW.md) confirms the
receiver test. [A periodic standing wave](AMT-WEDGE-STANDING.md)
loses the orthogonal option immediately from zero initial
wedge while retaining perpendicular slip and vorticity.
[Standing-wave review](AMT-WEDGE-STANDING-REVIEW.md) confirms
the spatial determinant. [Horizontal shell classification](AMT-WEDGE-SHELL.md)
leaves just one unoriented horizontal frequency direction
for an orthogonal chart in this separated wave family.
[Shell review](AMT-WEDGE-SHELL-REVIEW.md) verifies this
classification. [A finite line test](AMT-WEDGE-GAP.md)
gives a positive first-derivative repair cost for orthogonal
charts representing a common physical rotation.
[Repair review](AMT-WEDGE-GAP-REVIEW.md) confirms the bound.
[A magnetic node](AMT-OPTICAL-MAGNETIC-NODE.md) forces an
immediate shortfall in the canonical scale even if it need
only cover measured slip. Unknown positive loads cannot help.
[Magnetic-node review](AMT-OPTICAL-MAGNETIC-NODE-REVIEW.md)
confirms the sign. [A residual-scale comparison](AMT-OPTICAL-RESIDUAL.md)
puts slip into the measured scale algebraically. It bounds
signal speeds by q and covers the remaining rotational cost
at quadratic order for the specified transverse releases.
[Residual review](AMT-OPTICAL-RESIDUAL-REVIEW.md) verifies
the weak estimate. [The nonlinear sign test](AMT-OPTICAL-RESIDUAL-SIGN.md)
proves exact coverage in planar symmetry, but a smooth
three-dimensional release with a steep clock gradient
defeats every regular lift by circulation.
[Sign review](AMT-OPTICAL-RESIDUAL-SIGN-REVIEW.md) confirms
the filled-disk obstruction. [Common radial clocks](AMT-OPTICAL-RESIDUAL-RADIAL.md)
require incompatible cold slopes for circulation coverage
and pure-slip slowing.
[Radial review](AMT-OPTICAL-RESIDUAL-RADIAL-REVIEW.md)
confirms the contradiction. [Splitting the response](AMT-OPTICAL-RESIDUAL-SPLIT.md)
between momenta and spatial derivatives gives a reciprocal
control with speeds bounded by q and nonnegative initial
load acceleration for weak solenoidal saturated releases.
[Split review](AMT-OPTICAL-RESIDUAL-SPLIT-REVIEW.md) confirms
the test. [Circular coverage](AMT-OPTICAL-RESIDUAL-RING.md)
extends the inequality to a short smooth interval for compact
azimuthal releases, including zero nodes.
[Circular review](AMT-OPTICAL-RESIDUAL-RING-REVIEW.md) confirms
the local sign. [The carrier test](AMT-OPTICAL-RESIDUAL-CARRIER.md)
finds that even a positive excess need not be the squared
speed of any smooth global longitudinal potential.
[Carrier review](AMT-OPTICAL-RESIDUAL-CARRIER-REVIEW.md)
confirms this obstruction. [Exact pure-slip matching](AMT-OPTICAL-RESIDUAL-TUNED.md)
can defer the failure to fourth order in time for the
canonical lift.
[Matching review](AMT-OPTICAL-RESIDUAL-TUNED-REVIEW.md) verifies
the fourth order. [A symmetry-fixed node](AMT-OPTICAL-RESIDUAL-FIXED.md)
tests the full four-norm family without selecting a rotation:
the scalar deficit propagates to a point where symmetry
annihilates every uniquely predicted vector velocity.
[Fixed-point review](AMT-OPTICAL-RESIDUAL-FIXED-REVIEW.md)
confirms the coefficient. [Finite-jet forcing](AMT-OPTICAL-RESIDUAL-JET.md)
cannot repair this class of scalar waves: on the affine
probe the missing cancellation tracks accumulated shear,
even though every local free skew derivative is stationary.
[Jet review](AMT-OPTICAL-RESIDUAL-JET-REVIEW.md) verifies the
conditional exclusion. [A gapless primitive](AMT-ROTATION-GAPLESS.md)
supplies the missing history, but its two tested gradient
energies leak transverse slip and lose characteristic
stiffness at positive q on a uniform release.
[Restoring work](AMT-ROTATION-RESTORING.md) separates that
failure from the absence of a linear frequency gap. A quartic
potential permits exact weak uniform returns with frequency
tending to zero, without restoring general transversality.
[Gapless review](AMT-ROTATION-GAPLESS-REVIEW.md) and
[restoring review](AMT-ROTATION-RESTORING-REVIEW.md) confirm
the distinction. [Transverse modulation](AMT-ROTATION-MODULATION.md)
finds an open long-wave instability band for the exact weak
uniform quartic orbit.
[Modulation review](AMT-ROTATION-MODULATION-REVIEW.md) confirms
the band. [A moving-core virial](AMT-ROTATION-GAPLESS-CORE.md)
bounds the mean energy on a tracked ball by a negative
power of elapsed time under a global weak-load margin.
[Moving-core review](AMT-ROTATION-GAPLESS-CORE-REVIEW.md)
checks the constants. For the flat PP current itself a
[residence estimate](AMT-CONE-RESIDENCE.md) needs no compact
exterior or bounded rapidity. It gives finite total residence
on an eternal straight tube and at most logarithmic growth
for a future-only history under the stated integrability.
[Residence review](AMT-CONE-RESIDENCE-REVIEW.md) confirms
the logarithmic bound concerns energy alone from release.
[A one-sided launch trace](AMT-CONE-LAUNCH.md) restores
finite total future residence using only the initial
incoming radial momentum budget.
[Launch review](AMT-CONE-LAUNCH-REVIEW.md) confirms the
one-sided estimate. [Sparse peaks](AMT-CONE-PEAKS.md)
then disappear uniformly on fixed-radius balls anywhere
inside a strictly sublight cone.
[Peak review](AMT-CONE-PEAKS-REVIEW.md) confirms the trace
argument. [Expanding interior](AMT-CONE-INTERIOR.md) extends
the decay to **all** energy inside that cone by a weighted
spacetime estimate without an assumed outer support limit.
[Interior review](AMT-CONE-INTERIOR-REVIEW.md) confirms
the weighted estimate and the all-time trace limit.
[Relative shells](AMT-CONE-SHELL.md) also control the far
exterior through a later energy trace: all initial energy
asymptotically lies at radius/time one under those hypotheses.
[Shell review](AMT-CONE-SHELL-REVIEW.md) confirms this and
derives a radial launch bound. [Angular convergence](AMT-CONE-ANGLES.md)
gives a unique limiting energy distribution on the sphere.
[Angular review](AMT-CONE-ANGLES-REVIEW.md) verifies convergence.
[The spacetime stress limit](AMT-CONE-NULL.md) is a measure
of null rays. Its angular first moment is fixed by an
integrable initial momentum modulo a solenoidal part.
[Null review](AMT-CONE-NULL-REVIEW.md) verifies the boost
law on interior energy traces. [Null plane flux](AMT-CONE-PLANES.md)
recovers a finite-time outer energy cone from compact launch
traces, as a necessary condition on a global solution.
[Plane review](AMT-CONE-PLANES-REVIEW.md) verifies the
cutoff at angular atoms. [Directional support](AMT-CONE-ANGULAR-SUPPORT.md)
relates earlier spreading to the convex hull of the final
ray directions and bounds pressure integrated across slabs.
[An exposed-cap test](AMT-CONE-EDGE.md) requires a
nonintegrable loss of normal stiffness near a compact pulse
edge, even on a finite slab without assuming global evolution.
[Edge review](AMT-CONE-EDGE-REVIEW.md) verifies the growth
test. [A timelike cap](AMT-CONE-HOLE.md) propagates a cold
initial patch inside its inner light cone when q stays
locally away from zero, without a rapidity bound.
[Vacuum review](AMT-CONE-HOLE-REVIEW.md) also proves a
weaker speed bound from relative pressure alone.
**The later [determinant test](AMT-CONE-DETERMINANT.md)
closes this gap:** local integrability through launch
and the two cold trace conditions suffice for the
full open inner light cone. The following intermediate
tests identify how singular fronts would have to behave.
[Support tangency](AMT-CONE-TANGENCY.md) requires
material velocities approaching a lightlike tangent
at exposed edges, even without a pressure bound.
[Determinant review](AMT-CONE-DETERMINANT-REVIEW.md)
and [tangency review](AMT-CONE-TANGENCY-REVIEW.md)
verify the full cold domain and edge direction.
[Tube width](AMT-CONE-WIDTH.md) bounds the time
the entire support can fit inside a moving ball.
[Width review](AMT-CONE-WIDTH-REVIEW.md) verifies
the diameter deadline. [Leakage](AMT-CONE-LEAKAGE.md)
tests the minimum outside energy beyond it.
[Leakage review](AMT-CONE-LEAKAGE-REVIEW.md)
confirms a positive fraction at strict slack.
[Drift ledger](AMT-CONE-DRIFT.md) tests whether
the PP velocity split can pay for the high boosts.
[Drift review](AMT-CONE-DRIFT-REVIEW.md) verifies the
cost. [Smooth null front](AMT-CONE-NULL-BIRTH.md)
constructs a local smooth tensor with a singular
axis and conserved current. Its projected slip
divergence fails despite a passing pointwise budget.
[Front review](AMT-CONE-NULL-BIRTH-REVIEW.md) verifies
both results. [Parcel balance](AMT-CONE-PARCEL.md)
tests the source required for charged drift when
the projected slip divergence does vanish.
[Parcel review](AMT-CONE-PARCEL-REVIEW.md) verifies
the sink requirement. [Solenoidal front](AMT-CONE-SOLENOIDAL.md)
gives a local exact family with projected slip and
a singular independent axis, of arbitrarily high
finite matching order but without rotation.
[Solenoidal review](AMT-CONE-SOLENOIDAL-REVIEW.md)
confirms the local lift and failure of the free
skew wave equation. [Loaded sound](AMT-CONE-LOADED-SOUND.md)
finds a longitudinal speed `1/q` along the wedge
axis, faster than both baseline light and the
reciprocal cone for every loaded q.
[Sound review](AMT-CONE-LOADED-SOUND-REVIEW.md)
confirms both the symbol and a finite traveling
control. [Inverse stress](AMT-INVERSE-STRESS.md)
derives a speed-matched comparison but bounds
the lifetime of its scalar causal-gradient branch.
[Inverse review](AMT-INVERSE-STRESS-REVIEW.md)
verifies the finite bound. [Outer edge](AMT-INVERSE-EDGE.md)
tests immediate scalar departure for compact rates.
[Edge review](AMT-INVERSE-EDGE-REVIEW.md) confirms
immediate exit. [Kelvin transport](AMT-INVERSE-KELVIN.md)
tests whether freeing the material axis at vacuum
can avoid it for the symmetric inverse stress.
[Kelvin review](AMT-INVERSE-KELVIN-REVIEW.md)
confirms the free-axis exclusion from rest.
[Bilateral collar test](AMT-INVERSE-COLLAR.md)
tests incoming motion and other isotropic laws
with the same cold sound speed.
[Collar review](AMT-INVERSE-COLLAR-REVIEW.md)
verifies the bilateral obstruction. [Filled cone](AMT-FILLED-CONE.md)
tests nonzero background enthalpy: matching the
normalized-gradient cone with one scalar forces
the rest sound speed to depend on proper rate alone.
[Filled-clock review](AMT-FILLED-CONE-REVIEW.md)
verifies the restriction. [Filled overlap](AMT-FILLED-OVERLAP.md)
tests a second gradient with variable optical stiffness.
[Overlap review](AMT-FILLED-OVERLAP-REVIEW.md) confirms
the coupled cone and derives the local cubic response.
[Escape](AMT-FILLED-ESCAPE.md) separates transverse
work from mechanical radiation at equal cold speeds.
[Residence](AMT-FILLED-RESIDENCE.md) gives a second
test outside the small smooth data regime: even for
broad disturbances, if the state stays sufficiently
weak and smooth, a ball translating at fixed sublight
speed v retains at most `C_v √(R/T)` of the work
on average over time T in bath units. The weakness
threshold depends on v. [Independent review](AMT-FILLED-RESIDENCE-REVIEW.md)
confirms the bound without an initial spatial moment.
[Turning tracks](AMT-FILLED-TRACK.md) gives a slower
decay estimate for trajectories chosen after observation,
provided speed stays uniformly below light and the state
stays sufficiently weak. [Turning-track review](AMT-FILLED-TRACK-REVIEW.md)
confirms the estimate without an acceleration bound.
The [strong magnetic test](AMT-FILLED-MAGNETIC.md)
finds a loss of predictivity before the magnetic
stress can reverse the dilation trace on the pure
magnetic branch. [Magnetic review](AMT-FILLED-MAGNETIC-REVIEW.md)
confirms breakdown at `B²=1/24` before the trace
vanishes at `1/20`.
[Mixed loads](AMT-FILLED-MIXED.md) give a positive
trace bound for arbitrary field orientations under
full work convexity when the filled axis is at bath
rest. [Independent review](AMT-FILLED-MIXED-REVIEW.md)
confirms this local inequality,
not a bound for drifting material.
[Single-profile launch](AMT-BUOYANCY-RAY.md) and
[independent review](AMT-BUOYANCY-RAY-REVIEW.md) relate
initial mean-square spreading to the constrained sound
speeds for a whole class of positive-kinetic actions.
They do not rule out later binding.
[Concentration test](AMT-CONE-CONCENTRATION.md)
recovers light speed under a local exponential
pressure moment even when q approaches zero.
[Concentration review](AMT-CONE-CONCENTRATION-REVIEW.md)
verifies the estimate. [Pressure quantiles](AMT-CONE-QUANTILE.md)
remove the relative pressure bound by ordering
the layers with energy plus pressure.
[Quantile review](AMT-CONE-QUANTILE-REVIEW.md) confirms
the logarithmic test. [Curvature caps](AMT-CONE-CURVATURE.md)
test spatially thin singularities with no tail hypothesis.
[Curvature review](AMT-CONE-CURVATURE-REVIEW.md) confirms
the graph argument. [Moving sheets](AMT-CONE-SHEETS.md)
tests pressure concentrated on causal surfaces.
[Sheet review](AMT-CONE-SHEETS-REVIEW.md) confirms
the causal case. [Arrival test](AMT-CONE-ARRIVAL.md)
tests spacelike support sheets with one-sided thickness.
[Arrival review](AMT-CONE-ARRIVAL-REVIEW.md) confirms
the sheet argument. [Tilt convexity](AMT-CONE-TILTS.md)
tests rough first arrivals without a graph assumption.
[Tilt review](AMT-CONE-TILTS-REVIEW.md) verifies positive
contact volume and the lower limit of the average.
[Fiber test](AMT-CONE-FIBERS.md) finds that a fast
incursion would require q to swing arbitrarily close
to both zero and one on individual bath lines.
[Fiber review](AMT-CONE-FIBERS-REVIEW.md) confirms
that both extremes are required on the same lines.
[Pressure impulse](AMT-CONE-DUTY.md) bounds the
cumulative pressure needed for brief excursions.
[Impulse review](AMT-CONE-DUTY-REVIEW.md) verifies
the threshold. [Moving parcels](AMT-CONE-MATERIAL.md)
tests the swings in proper time and constrains
expansion and vorticity at a regular first contact.
[Material review](AMT-CONE-MATERIAL-REVIEW.md)
verifies the moving-line test. [Normal-flow
regularity](AMT-CONE-STEKLOV.md) derives continuous
parcel histories from weak conservation for a smooth
normal flow with locally square-integrable pressure.
[Rotating flow](AMT-CONE-ROTATING.md) derives local
square-integrability of all first scale derivatives
without assuming the rest planes form a foliation.
[Normal-flow review](AMT-CONE-STEKLOV-REVIEW.md)
confirms the orthogonal argument. [Cold sets](AMT-CONE-COLD-SET.md)
tests whether positive-volume cold and loaded regions
can coexist under the rotating-flow hypotheses.
[Rotating-flow review](AMT-CONE-ROTATING-REVIEW.md)
and [cold-set review](AMT-CONE-COLD-SET-REVIEW.md)
verify regularity and the connected-domain exclusion.
[Leading torsion recoil](AMT-RECOIL-SLAB.md) fails on
every positive-duration compact slab under AT4's coefficient
assumptions, by adding a zero double divergence from the
free Maxwell stress.
[Recoil review](AMT-RECOIL-SLAB-REVIEW.md) confirms this
test. [The critical coefficient](AMT-RECOIL-CRITICAL.md)
still fails immediately. Above it the reduced balances
allow a superlight compact control.
[Critical review](AMT-RECOIL-CRITICAL-REVIEW.md) confirms
the distinction. [Supercritical edges](AMT-RECOIL-FRONT.md)
must pay a superlight support cost in at least one time
direction under the stated endpoint assumptions.
[Front review](AMT-RECOIL-FRONT-REVIEW.md) checks the
boundary sign and corrects the inward-shell comparison.
[A nonlinear torsion edge test](AMT-RECOIL-EDGE.md) uses
the actual implicit connection near a smooth cold exterior,
not a small-amplitude expansion of the interior. It excludes
compact support under its closure and rest-frame assumptions.
[Edge review](AMT-RECOIL-EDGE-REVIEW.md) confirms the
implicit torsion estimates. [Constitutive switching](AMT-RECOIL-SWITCH.md)
shows why a correction confined to the strong interior
cannot repair that cold boundary.
[Switch review](AMT-RECOIL-SWITCH-REVIEW.md) confirms both
index lifts. [A separate Maxwell test](AMT-RECOIL-REFLECTION.md)
removes the resting-exterior assumption below the critical
coefficient when the material frame extends regularly.
[Reflection review](AMT-RECOIL-REFLECTION-REVIEW.md)
confirms the multiplier. [Fixed-observer testing](AMT-RECOIL-FRAMELESS.md)
removes the need to differentiate the time axis at zero
load under tensor regularity and a local rapidity bound.
[Fixed-frame review](AMT-RECOIL-FRAMELESS-REVIEW.md)
confirms the tensor-only formulation. At the critical
coefficient, [rest-plane invariance](AMT-RECOIL-REST-PLANES.md)
rules out a cold boundary at a point of nonzero twist
for a smooth axis.
[Rest-plane review](AMT-RECOIL-REST-PLANES-REVIEW.md)
verifies the path bound. [Causal edge retreat](AMT-RECOIL-CAUSAL.md)
requires a superlight retreat of compact support under
forward containment from each slice for any finite critical
or supercritical exterior coefficient.
[Causal review](AMT-RECOIL-CAUSAL-REVIEW.md) corrected
the electric square without changing the slope bound.
[Local causal completion](AMT-RECOIL-COMPLETION.md) tests a
stronger obstruction: the normals allowed by tensor balance
and by a same-support causal energy estimate are disjoint.
[Completion review](AMT-RECOIL-COMPLETION-REVIEW.md) verifies
the support qualification. [A reaction bound](AMT-RECOIL-REACTION.md)
quantifies the extra tension needed at a sublight edge
if the added stress has nonnegative null contraction.
[Reaction review](AMT-RECOIL-REACTION-REVIEW.md) checks the
bound. [Threshold longitudinal control](AMT-REACTION-LONGITUDINAL.md)
allows compact load in a changed skew-free law, with
vanishing cold sound speed and doubled leading work density.
[Longitudinal review](AMT-REACTION-LONGITUDINAL-REVIEW.md)
confirms the prepared control. [Free shear release](AMT-REACTION-SHEAR.md)
outruns the threshold load for coincident compact launch radii.
[Shear review](AMT-REACTION-SHEAR-REVIEW.md) confirms the cap.
[Launch-time work](AMT-REACTION-INFRARED.md) tests arbitrary
signed local skew corrections without waiting a wavelength.
[Launch review](AMT-REACTION-INFRARED-REVIEW.md) also rejects
diagonal equality at fourth order. [Two coupled branches](AMT-REACTION-HYBRID.md)
pay rotation but require extra data and slow the gapless mode.
[Hybrid review](AMT-REACTION-HYBRID-REVIEW.md) confirms the
state count and inverse-square launch suppression.
[Light-slope rigidity](AMT-REACTION-LIGHT.md) forces a passive
completion's limiting light branch into exact transport,
but constrained primitive rates leave an escape.
[Light review](AMT-REACTION-LIGHT-REVIEW.md) verifies the
distinction between the extension and its constraints.
[Isotropic constrained control](AMT-REACTION-DOUBLET.md)
restores a light branch at the cost of independently
prepared energy invisible on a local cold patch.
[Carrier review](AMT-REACTION-DOUBLET-REVIEW.md) verifies
the instability. [Standing packets](AMT-REACTION-STANDING.md)
hide order-one extension energy even on fixed observation
windows, including compact data under polynomial constraints.
[Standing review](AMT-REACTION-STANDING-REVIEW.md) verifies
the compact construction. [One visible helicity](AMT-REACTION-HELICITY.md)
already forces inverse-square cost from later rotational
load, independently of any energy assigned to silent modes.
[Helicity review](AMT-REACTION-HELICITY-REVIEW.md) sharpens
the cost. [Primitive steepening](AMT-REACTION-STEEPENING.md)
conflicts with conserved derivative work on smooth planar
simple waves; the slip charge also narrows the cone at a node.
[Steepening review](AMT-REACTION-STEEPENING-REVIEW.md)
confirms the local-current qualification.
[Gradient-dependent speed](AMT-REACTION-GRADIENT-SPEED.md)
still fails on a closed scalar branch: work requires opposite
signs for the two corrections needed to slow the wave.
[Gradient review](AMT-REACTION-GRADIENT-SPEED-REVIEW.md)
verifies the cubic identity. [Two-way release](AMT-REACTION-BIDIRECTIONAL.md)
tests conversion to the opposite direction and polarization
without assuming scalar invariance.
[Two-way review](AMT-REACTION-BIDIRECTIONAL-REVIEW.md)
confirms the transverse result, excluding chiral work.
[Pressure response](AMT-REACTION-COMPRESSION.md) includes
the speed shift from longitudinal coupling by preparing
co-moving pressure at quadratic order.
[Pressure review](AMT-REACTION-COMPRESSION-REVIEW.md)
confirms the mixing calculation. [General scalar production](AMT-REACTION-PRODUCTION.md)
adds a nonnegative work cost for freely preparable gapless
scalar modes with positive quadratic work.
[Turning polarization](AMT-REACTION-TWIST.md) tests handed
first-derivative work at its least expensive pitch.
[Twist review](AMT-REACTION-TWIST-REVIEW.md) confirms the
rotation test. [Higher derivative symbols](AMT-REACTION-SYMBOL.md)
fail by their highest weight. For gradient-free work a
resonant scalar source leaves a distinct unresolved term.
[Symbol review](AMT-REACTION-SYMBOL-REVIEW.md) verifies
the higher-order exclusion. [One resonant scalar](AMT-REACTION-RESONANCE.md)
cannot pay that missing term on a closed two-amplitude
branch without accelerating the scalar beyond light.
[Resonance review](AMT-REACTION-RESONANCE-REVIEW.md)
confirms that restricted result. [Null-wave overlap](AMT-NULL-OVERLAP.md)
changes the ledger: null pulses leave static pressure
intact, overlap can lower q and both polarizations slow.
The fixed bath leaves momentum unequal to energy flux.
[Overlap review](AMT-NULL-OVERLAP-REVIEW.md) confirms the
fixed-axis result. [A reciprocal scalar clock](AMT-NULL-CLOCK.md)
supplies the missing momentum. Mixing defeats the original
cone, but the weaker invariant cone survives in the tested
domain. Zero skew is still invariant.
[Clock review](AMT-NULL-CLOCK-REVIEW.md) checks the recoil
and both cones. [Coupled residence](AMT-NULL-RESIDENCE.md)
tests the time spent in a weak core below the acoustic
speed, allowing finite exterior radiation.
[Residence review](AMT-NULL-RESIDENCE-REVIEW.md) verifies
the estimate. [Acoustic emission](AMT-NULL-SOUND.md)
predicts a signed sixth-order compression pulse from
asymmetric collisions, in a detector region already free
of skew.
[Clock breakdown](AMT-NULL-BREAK.md) predicts finite-time
gradient failure of this plane history and excludes a
two-state clock shock preserving compatibility, shift
flux and stress.
[Breakdown review](AMT-NULL-BREAK-REVIEW.md) confirms
the planar timing and jump obstruction.
[Emission review](AMT-NULL-SOUND-REVIEW.md) checks both
sound directions. [A matched square-root clock](AMT-NULL-EXCEPTIONAL.md)
keeps the same leading emission but gives global smooth
separation in the weak planar test.
[Exceptional review](AMT-NULL-EXCEPTIONAL-REVIEW.md) checks
the matched law. [Three-dimensional small-data decay](AMT-NULL-DECAY.md)
tests dispersion and scattering for the constrained system,
not only the special plane polarization.
[Decay review](AMT-NULL-DECAY-REVIEW.md) verifies the
scattering estimate. [Three-gradient onset](AMT-NULL-PUMP.md)
starts the closed skew from distinct mechanical rates
at the cost of two extra clocks and modified Gauss.
[Pump review](AMT-NULL-PUMP-REVIEW.md) verifies onset
and the unchanged principal cone.
[A finite radiation detector](AMT-NULL-RADIATION.md) sees
outgoing field energy beyond the primary acoustic cone,
with a signed second-order amplitude for compact rate data.
[Radiation review](AMT-NULL-RADIATION-REVIEW.md) confirms
the detector. [Pump dispersion](AMT-NULL-PUMP-DECAY.md)
extends the constrained small-data argument to mechanical
emission and identifies the finite common shift work.
[Pump decay review](AMT-NULL-PUMP-DECAY-REVIEW.md) confirms
the estimate. [Permanent radiation](AMT-NULL-ESCAPE.md)
tests whether the emitted energy escapes even at infinite
time for the three-clock comparison.
[Escape review](AMT-NULL-ESCAPE-REVIEW.md) confirms nonzero
asymptotic field energy. [Stationary pump test](AMT-NULL-STATIC.md)
uses the full coupling and all three clock gradients to
test static localization without a small total norm.
[Static review](AMT-NULL-STATIC-REVIEW.md) confirms the
exclusion over the stated domain. [Rigid drift](AMT-NULL-DRIFT.md)
uses a directional dilation to test every sublight speed,
including the acoustic threshold, at weak amplitude.
[Drift review](AMT-NULL-DRIFT-REVIEW.md) verifies all
speeds. [Differential clock motion](AMT-NULL-PUMP-CORE.md)
constrains nonrigid subacoustic residence through a
spatial L³ norm, without high derivative smallness.
[Pump core review](AMT-NULL-PUMP-CORE-REVIEW.md) verifies
the tilt and tail estimates.
[Tilt instability](AMT-NULL-TILT.md) finds an open
long-wave band on a prepared two-direction clock
background, accessible from a mechanical rate seed.
[Tilt review](AMT-NULL-TILT-REVIEW.md) verifies the
fastest scale and its dependence on the preparation.
[Nonlinear tilt growth](AMT-NULL-TILT-GROWTH.md) tests
departure to a fixed small load over logarithmic time
on the prepared periodic profile.
[Growth review](AMT-NULL-TILT-GROWTH-REVIEW.md) checks
the logarithmic interval. [Compact tilt packet](AMT-NULL-TILT-PACKET.md)
tests frequency selection by a fixed smooth localized
seed with no carrier wave.
[Packet review](AMT-NULL-TILT-PACKET-REVIEW.md) checks
the growing circle, nonlinear error and compact gluing.
[Staged preparation](AMT-NULL-TILT-PREP.md) uses a broad
rate contrast to make the tilt and a later smooth clock
pulse to seed growth. It is not a one-shot discovery.
[Preparation review](AMT-NULL-TILT-PREP-REVIEW.md) verifies
the patch and the growing preparation cost.
[Fixed-charge ground test](AMT-NULL-GROUND.md) finds a
serious cost: the three-clock pump permits arbitrarily
negative energy relative to uniform rest at the same
charges and momenta, even at weak local gradients.
[Ground review](AMT-NULL-GROUND-REVIEW.md) verifies the
failure. [Periodic phase coupling](AMT-NULL-PHASE.md)
tests a different action with a coercive relative work
and the same leading emission, but no growing tilt mode
in its sufficient small-coefficient range.
[Periodic tilt threshold](AMT-NULL-PHASE-BAND.md) locates
linear exponential growth only above unit sine amplitude,
including the oblique Bloch tests.
[Band review](AMT-NULL-PHASE-BAND-REVIEW.md) confirms
the threshold; the trial interval is only sufficient.
[Phase review](AMT-NULL-PHASE-REVIEW.md) verifies the
bounded action. [Layered ground test](AMT-NULL-PHASE-GROUND.md)
places loss of the weak-gradient energy floor at `1/√2`,
before the static tilt can amplify.
[Layer review](AMT-NULL-PHASE-GROUND-REVIEW.md) confirms
the endpoint failure, including the negative quartic work.
[Traveling phase](AMT-NULL-PHASE-TRAVEL.md) changes that
conclusion for a moving reservoir: opposite laboratory
frequency signs can give linear growth even inside the
positive-work range. The background is prepared.
[Compact seed test](AMT-NULL-PHASE-SEED.md) bounds
peak magnetic gain for a rate bump with zero initial
field, without a seed-independent final amplitude.
[Travel review](AMT-NULL-PHASE-TRAVEL-REVIEW.md) verifies
the resonance. [Sonic test](AMT-NULL-PHASE-SONIC.md)
places the subsonic growth boundary at `1−3v²=a²`
and finds growth at sound itself for small a.
[Sonic review](AMT-NULL-PHASE-SONIC-REVIEW.md) extends
the sonic growth proof through `a=1/4`.
[Seed review](AMT-NULL-PHASE-SEED-REVIEW.md) confirms
finite gain. [One sound front](AMT-NULL-PHASE-FRONT.md)
replaces the periodic train by a single phase step
and tests a mode bound along propagation.
[Front review](AMT-NULL-PHASE-FRONT-REVIEW.md) verifies
the growth slope independently by matching tails.
[Returning pulse](AMT-NULL-PHASE-PULSE.md) predicts
slower `k^(3/2)` growth with no phase jump. Transverse
extent and nonlinear persistence remain unresolved.
[Pulse review](AMT-NULL-PHASE-PULSE-REVIEW.md) confirms
the growth coefficient by independent shooting.
[Mechanical pulse seed](AMT-NULL-PHASE-PULSE-SEED.md)
tests magnetic gain in the layer itself on compact data.
[Pulse seed review](AMT-NULL-PHASE-PULSE-SEED-REVIEW.md)
verifies finite gain. [Simultaneous release](AMT-NULL-PHASE-RELEASE.md)
tests both rate changes on one initially flat slice,
including the second sound pulse in the evolution.
[Release review](AMT-NULL-PHASE-RELEASE-REVIEW.md)
confirms one-shot gain despite the second pulse.
[Invariant control](AMT-NULL-PHASE-LOAD.md) uses a second
rate bump selected by a linear event to test growth
of the metric response itself.
[Paired control review](AMT-NULL-PHASE-LOAD-REVIEW.md)
verifies the signed field test.
[Flux extremum](AMT-NULL-PHASE-FLUX.md) tests a fixed
single bump without restricting the detector to the
sound layer. The large response is electric there.
[Flux review](AMT-NULL-PHASE-FLUX-REVIEW.md) confirms
the single fixed seed and the finite-window qualification.
[Static phase test](AMT-NULL-PHASE-STATIC.md) excludes
a stationary remnant in the regular domain by varying
only the unbroken clock difference and gauge potentials.
[Static phase review](AMT-NULL-PHASE-STATIC-REVIEW.md)
confirms the exclusion and extends finite-work control
on the stationary slice through `a=1/2`.
[Rigid phase drift](AMT-NULL-PHASE-DRIFT.md) bounds weak
translation below and above sound with explicit velocity
gaps near sound and light.
[Drift review](AMT-NULL-PHASE-DRIFT-REVIEW.md) verifies
both ranges. [Quiet tails](AMT-NULL-PHASE-TAIL.md) tests
compact and faster-than-Gaussian ends away from exact sound.
[Tail review](AMT-NULL-PHASE-TAIL-REVIEW.md) confirms
the exclusions up to uniform clock offsets.
[Sonic edge](AMT-NULL-PHASE-EDGE.md) tests a transverse
quiet half-space using the exact exceptional cancellation.
[Edge review](AMT-NULL-PHASE-EDGE-REVIEW.md) confirms
the missing sonic case. Together the edge tests exclude
smooth compact rigid profiles at all sublight speeds.
[Contrast cost](AMT-NULL-PHASE-SIZE.md) tests weak
profiles without any support assumption.
[Contrast review](AMT-NULL-PHASE-SIZE-REVIEW.md) strengthens
the necessary bound to `Λ≥√(1−V²)/4`.
[Phase residence](AMT-NULL-PHASE-RESIDENCE.md) tests
deforming slow cores via the excursion from exterior X.
[Residence review](AMT-NULL-PHASE-RESIDENCE-REVIEW.md)
confirms the bound and `∫Z≤2𝓔`.
[Phase occupation](AMT-NULL-PHASE-OCCUPATION.md) tests
the signed work required on each phase arc, without
assuming excursions stay within one period.
[Occupation review](AMT-NULL-PHASE-OCCUPATION-REVIEW.md)
verifies the signed arc test; uniform occupation is not
excluded by that inequality.
[Phase capacity](AMT-NULL-PHASE-CAPACITY.md) bounds
excursion by conserved launch work and maximal tilt;
even near-minimal preparations can remain skew-free.
[Capacity review](AMT-NULL-PHASE-CAPACITY-REVIEW.md)
confirms the sharp scalar constant.
[Label collision](AMT-NULL-PHASE-LABEL.md) tests whether
the visible metric, axis, field and total stress history
predict a collision without the mechanical assignments.
[Label review](AMT-NULL-PHASE-LABEL-REVIEW.md) verifies
the ambiguity. [Preparation inverse](AMT-NULL-PHASE-INVERSE.md)
counts the hidden assignments and tests whole-slice
recovery with two additional local currents and a
known exterior phase.
[Inverse review](AMT-NULL-PHASE-INVERSE-REVIEW.md)
confirms the reconstruction. [Single-clock derivative
shift](AMT-NULL-DERIVATIVE.md) tests whether a local
skew readout actually supplies an independent light pulse.
[Shift review](AMT-NULL-DERIVATIVE-REVIEW.md) confirms
the equivalence and the unshifted cone failure.
[Cold residual](AMT-NULL-DERIVATIVE-RESIDUAL.md) forces
completion of the Maxwell square in the tested sector:
one sign gives immediate tails, the other singular growth.
[Residual review](AMT-NULL-DERIVATIVE-RESIDUAL-REVIEW.md)
confirms both signs. [Loaded test](AMT-NULL-DERIVATIVE-LOADED.md)
tests separate Maxwell and nonlinear shifts in an exact
electric sector.
[Loaded review](AMT-NULL-DERIVATIVE-LOADED-REVIEW.md)
confirms equal shifts are necessary. [Oblique dual test](AMT-NULL-DERIVATIVE-DUAL.md)
tests the apparent freedom to vary the shift with
electric displacement.
[Oblique review](AMT-NULL-DERIVATIVE-DUAL-REVIEW.md)
confirms loss of physical signal support.
[Affine vector test](AMT-NULL-DERIVATIVE-VECTOR.md)
extends the obstruction to arbitrary local effort
vectors multiplying `dY∧dφ` in the dual action.
[Vector review](AMT-NULL-DERIVATIVE-VECTOR-REVIEW.md)
confirms the affine classification.
[Two-flux test](AMT-NULL-DERIVATIVE-FLUX.md) examines
quadratic counterterms in the electric Legendre chart,
using compact support and positive linear energy.
[Two-flux review](AMT-NULL-DERIVATIVE-FLUX-REVIEW.md)
verifies the necessary jet condition.
[All-slice degeneracy](AMT-NULL-DERIVATIVE-BOOST.md)
tests the full nonlinear remainder by tilting the
initial cut at a fixed physical jet.
[Boost review](AMT-NULL-DERIVATIVE-BOOST-REVIEW.md)
confirms the full acceleration-sector necessity result.
[Full Hessian test](AMT-NULL-HESSIAN.md) finds that a
manifestly second-order gauge source at zero field is
only a boundary for a single clock.
[Hessian review](AMT-NULL-HESSIAN-REVIEW.md) confirms
the classification. [Directional cost](AMT-NULL-HESSIAN-COST.md)
tests the obstruction without assuming manifest order
of the coupled gauge equation.
[Cost review](AMT-NULL-HESSIAN-COST-REVIEW.md) confirms
the directional necessity. [Quadratic Hessian test](AMT-NULL-HESSIAN-QUADRATIC.md)
finds a fourth-derivative symmetry obstruction even
when scalar counterterms are allowed.
[Quadratic review](AMT-NULL-HESSIAN-QUADRATIC-REVIEW.md)
checks the exchange obstruction. [Smooth source test](AMT-NULL-HESSIAN-SMOOTH.md)
uses nearby field loads to constrain cubic, higher and
flat remainders after the linear source is removed.
[Smooth review](AMT-NULL-HESSIAN-SMOOTH-REVIEW.md)
verifies that exclusion. [General rate launch](AMT-NULL-HESSIAN-RELEASE.md)
combines it with an exact field shift, the initial Gauss
test and homogeneous propagation on the actual clock history.
[Launch review](AMT-NULL-HESSIAN-RELEASE-REVIEW.md)
confirms that no independent light pulse is emitted
from a compatible flat launch in that sector.
[Cold optics](AMT-NULL-HESSIAN-OPTICS.md) tests the
same obstruction with arbitrary positive isotropic
electric and magnetic stiffness and an axion pairing.
[Optics review](AMT-NULL-HESSIAN-OPTICS-REVIEW.md) confirms
the obstruction at all positive isotropic cold speeds.
[Two-clock null test](AMT-NULL-TWO-CLOCK.md) permits
only constant linear wedge coefficients when the
Maxwell block saturates light at every cold pair.
[Two-clock review](AMT-NULL-TWO-CLOCK-REVIEW.md)
verifies necessity. [Loaded two-clock cone](AMT-NULL-TWO-CONE.md)
keeps the constant wedge inside the Maxwell square
but uses the unshifted field in nonlinear feedback.
[Two-clock emission](AMT-NULL-TWO-EMISSION.md) tests a
signed cubic field and sixth-order outgoing flux beyond
the primary sound cone from one compact rate disturbance.
[Cone review](AMT-NULL-TWO-CONE-REVIEW.md) confirms
the loaded bound. [Emission review](AMT-NULL-TWO-EMISSION-REVIEW.md)
verifies the cubic signal. [Two-clock escape](AMT-NULL-TWO-ESCAPE.md)
tests permanent energy allocation and small-data decay.
[Escape review](AMT-NULL-TWO-ESCAPE-REVIEW.md) verifies
nonzero permanent light energy and the acoustic readout.
[Longitudinal steepening](AMT-NULL-TWO-STEEP.md) tests
a different regime: a weak planar simple wave at
unequal clock rates, with no continuation past crossing.
[Steepening review](AMT-NULL-TWO-STEEP-REVIEW.md)
confirms the unequal-rate failure and its timescale.
[Coincident-rate test](AMT-NULL-TWO-RESONANT.md) resolves
the repeated outgoing speed using a differential branch.
[Resonant review](AMT-NULL-TWO-RESONANT-REVIEW.md)
confirms breakdown at equal rates. [Local shock test](AMT-NULL-TWO-JUMP.md)
prices the energy and momentum defect of a nearby jump.
[Jump review](AMT-NULL-TWO-JUMP-REVIEW.md) confirms that
compression loses work. [Mechanical subtraction](AMT-NULL-TWO-SUBTRACTION.md)
restores longitudinal decoupling at zero displacement
but tests its failure under weak bias.
[Subtraction review](AMT-NULL-TWO-SUBTRACTION-REVIEW.md)
confirms steepening at either sign of small bias.
[Moving dilation bound](AMT-NULL-TWO-VIRIAL.md) tests
broad weak histories without a small global norm.
Flat launches have zero perturbation momentum, forcing
some work outside every bounded-speed moving aperture
on time average.
[Weighted residence](AMT-NULL-TWO-RESIDENCE.md) tests
even partial retention below sound speed, without
assuming small total work.
[Dilation review](AMT-NULL-TWO-VIRIAL-REVIEW.md) and
[residence review](AMT-NULL-TWO-RESIDENCE-REVIEW.md)
confirm these distinct restrictions. [Sonic translator](AMT-NULL-TWO-SONIC.md)
tests rigid profiles at and above sound in the original
emitter, away from the light endpoint.
[Sonic review](AMT-NULL-TWO-SONIC-REVIEW.md) confirms
the weak rigid exclusion. [Slice inverse](AMT-NULL-TWO-INVERSE.md)
tests clock reconstruction with the first axis supplied:
whole-slice uniqueness can coexist with locally different
next field accelerations.
[Invisible collision](AMT-NULL-TWO-INVISIBLE.md) tests
the loss of the axis at zero optical load with two
compact releases of equal total charges.
[Inverse review](AMT-NULL-TWO-INVERSE-REVIEW.md) confirms
the distinction between local prediction and global
recovery. [Collision review](AMT-NULL-TWO-INVISIBLE-REVIEW.md)
confirms that the optical movie can miss common sound.
[Energy inverse](AMT-NULL-TWO-ENERGY-INVERSE.md) tests
one signed scalar observation instead of the axis.
[Optical reassignment](AMT-NULL-TWO-READOUT.md) separates
cone shape from an independent conformal scale.
[Energy review](AMT-NULL-TWO-ENERGY-INVERSE-REVIEW.md)
and [readout review](AMT-NULL-TWO-READOUT-REVIEW.md)
confirm the conditional encoding and cone obstruction.
[Light endpoint](AMT-NULL-TWO-LIGHT.md) tests the
remaining rigid speed range by keeping the moving
Maxwell energy rather than dividing by its speed gap.
[Light review](AMT-NULL-TWO-LIGHT-REVIEW.md) verifies
the endpoint. Together with the sonic result this
excludes weak finite-work rigid translation at every
speed through light for the original action.
[Sonic orbit test](AMT-NULL-TWO-SONIC-ORBIT.md) finds
a frequency cost for deforming sonic localization.
[Light detector](AMT-NULL-TWO-LIGHT-ORBIT.md) tests
partial returns to a moving light ray with a uniform
longitudinal frequency tail.
[Sonic orbit review](AMT-NULL-TWO-SONIC-ORBIT-REVIEW.md)
corrects an energy sign; the independent Maxwell test
preserves the obstruction and the frequency cost passes.
[Light detector review](AMT-NULL-TWO-LIGHT-ORBIT-REVIEW.md)
confirms pointwise escape with longitudinal tail control.
[Tube estimate](AMT-NULL-TWO-TUBE.md) tests partial
residence along any fixed line, including changing speeds.
[Moving band test](AMT-NULL-TWO-BAND.md) separates
the two propagation speeds from intermediate drift.
[Tube review](AMT-NULL-TWO-TUBE-REVIEW.md) and
[band review](AMT-NULL-TWO-BAND-REVIEW.md) confirm
the global frequency costs. [Infinite cylinder](AMT-NULL-TWO-CYLINDER.md)
uses the separate clock coordinates to test the
derivative cost even at the propagation speeds.
[Cylinder review](AMT-NULL-TWO-CYLINDER-REVIEW.md)
confirms the frequency moment. [Absolute scale](AMT-NULL-TWO-SCALE.md)
tests whether even a successful survivor could select
a discrete mass on an open launch basin.
[Scale review](AMT-NULL-TWO-SCALE-REVIEW.md) confirms
the obstruction. [Relative phase law](AMT-NULL-TWO-LOCK.md)
adds one universal restoring scale and tests the
uniform oscillator at fixed common charge.
[Lock review](AMT-NULL-TWO-LOCK-REVIEW.md) confirms
uniform hardening. [Sideband calculation](AMT-NULL-TWO-SIDEBAND.md)
finds a long-wave instability when the common
acoustic momentum responds dynamically.
[Sideband review](AMT-NULL-TWO-SIDEBAND-REVIEW.md)
confirms the growing band `0<K²<5/2` and peak
leading growth `5m A²/24`. [Flat locked release](AMT-NULL-TWO-LOCK-RELEASE.md)
tests arbitrary finite gain with compact rate data.
[Nonlinear exit](AMT-NULL-TWO-LOCK-EXIT.md) tests
whether vanishing periodic modulations can reach a
fixed nonzero optical load before gradient failure.
[Flat release review](AMT-NULL-TWO-LOCK-RELEASE-REVIEW.md)
and [nonlinear exit review](AMT-NULL-TWO-LOCK-EXIT-REVIEW.md)
verify the finite compact gain and fixed periodic
threshold respectively. [Compact nonlinear test](AMT-NULL-TWO-LOCK-COMPACT.md)
tests transfer with a globally vanishing seed and
an expanding, increasingly expensive pump.
[Near-gap core](AMT-NULL-TWO-LOCK-CORE.md) derives
a necessary focusing envelope and negative size
variation for a putative broad periodic family.
[Compact review](AMT-NULL-TWO-LOCK-COMPACT-REVIEW.md)
confirms the compact threshold and vanishing seed
cost. [Dynamical envelope](AMT-NULL-TWO-LOCK-MODULATION.md)
tests a real growing mode in the slow problem.
[Core review](AMT-NULL-TWO-LOCK-CORE-REVIEW.md)
and [modulation review](AMT-NULL-TWO-LOCK-MODULATION-REVIEW.md)
verify the necessary profile and envelope instability.
[Exact tracking](AMT-NULL-TWO-LOCK-LIMIT.md) tests
conditional slow-time control along actual histories.
[Compressed basin](AMT-NULL-TWO-LOCK-BASIN.md) tests
a finite slow-time exit at matched charge and work.
[Tracking review](AMT-NULL-TWO-LOCK-LIMIT-REVIEW.md)
and [basin review](AMT-NULL-TWO-LOCK-BASIN-REVIEW.md)
verify the conditional error and exit; radial symmetry
excludes independent Maxwell radiation in that test.
[Hidden work](AMT-NULL-TWO-LOCK-HIDDEN.md) tests the
recording cost of a physical relative phase.
[Movie review](AMT-NULL-TWO-LOCK-HIDDEN-REVIEW.md)
verifies the fixed-order loss and distinguishes a
single quarter-cycle from a time interval. [Locked
inverse](AMT-NULL-TWO-LOCK-INVERSE.md) tests recovery
using the longitudinal electric value and rate in
the homogeneous inverse-derivative norm.
[Locked inverse review](AMT-NULL-TWO-LOCK-INVERSE-REVIEW.md)
confirms the two-sided estimate on compatible slices.

</details>

### The three discovery panels

Imagine watching the same experiment three times. First you see where the disturbance goes. Then you see whether anything stays together. Finally you see what happens when two survivors meet. These are the three figures the finished answer must explain.

```text
                  earlier ───────────────────► later
A  localization   ▃▄▇▇▁▄▆▄▂▆█▆▂▂▁▁▄▅▇▃▄▂▅▇▆▆▇▇█▅▃▄
B  continuity     ▆▇▁█▃▃█▄▄▇▃▃▂▁▄▆▅▆▇▃▃▆▇▇▃▅▂▇▇█▄▄
C  interaction    ▆▁▅▁▇▁▁▂▄▄▄▇▂▇█▅▄▂▂▇▆▃▄▄▁▇▄█▃▄▁▁
                  N0 · synthetic noise in all three panels
```

**N0 is our starting answer.** These marks carry no information about matter. Each strip is reproducible: take the 32 bytes of SHA-256 of the UTF-8 string `continuum:N0:i` for `i = 0, 1, 2` respectively. Map the top three bits of each byte to `▁▂▃▄▅▆▇█`. Keep this edition as a comparison. Replace each panel independently with a linked, replayable figure, including uncertainty and the strongest failed control.

| Panel | What earns the space | Best evidence so far |
|---|---|---|
| A | A time series of localized excess energy or another justified observable after the drive ends, with outward flux, background and unforced control. Search occupied and unoccupied regions alike. | **N0.** [Random 3D starts](ENSEMBLE3.md) reproduce across hosts. The [first opening](MEET-MESH-RESULTS.md) depends on the mesh and its [law fails causality](MEET-CAUSAL.md). |
| B | Continuity through motion, signed perturbations and possible replacement. Name what persists and show what observation would break the identification. | **N0.** [Identical snapshots](DETECT3-D2.md) can hide replacement. With complete boundary motion, [manufactured mesh tests](DETECT3-D3.md) tracked openings even without endpoint overlap and flagged temporary venting as a break in enclosure. No natural survivor certified. |
| C | A prediction made before an encounter, followed by the observed outgoing structures, radiation and conservation residuals. | **N0.** No qualified incoming pair. A predicted absence of survivors would itself be informative; it would leave this experiment inapplicable for that law. |

**A–B · What stayed put?** In [manufactured fully occupied fields](FIELDS-F2.md), a compact pattern stayed in place while all the material inside it passed through. The trackers distinguished compact profiles from dispersal, but removing one observation made continuous motion, splitting and replacement look identical. Both trackers then withheld every verdict. Physical use still needs a verified energy balance and enough spatial and temporal resolution to detect interruptions.

[Replaying every saved state exactly](DETECT3-D4.md) can still miss a closure between observations. For one historical MEET opening, specifying straight motion between **each regenerated step** certified continuous enclosure across 31 steps. In [manufactured openings with two passages](DETECT3-D5.md), a touch split the opening only when it closed the last passage. Sampling the endpoints and midpoint missed all eight instantaneous splits. These tests certify geometry under specified motion, not collision dynamics.

Spatial sampling matters too. In [eight manufactured penetrations](DETECT3-D6.md), every original vertex stayed clear for the entire step. The surfaces crossed between vertices. Exact arithmetic on recorded coordinates cannot resolve distinctions already lost to rounding.

The same bits can answer different questions. [Whole occupied cubes](STRANDS.md) certified all ten requested strand signatures at 96³ and 128³ without supplied centerlines. At 64³ three cases remained unresolved. If the bits describe only the centers, a small knot or crossing change can fit between samples on every tested grid. Even the whole-cube signatures do not uniquely identify a knot.

The strips are placeholders, not a statistical score or physical initial condition. For a real comparison, freeze the observable, units, noise distribution, simpler competing predictor, loss, uncertainty and independent test seeds **before** seeing outcomes. Compare at equal information and search cost. Report improvement over both baselines, including misses and abstentions. An honest null result can replace noise. A picture selected because it looks familiar cannot.

The [synthetic dry run](SHATTER-NOISE.md) separated useful forecasts from chance and flagged panels with no eligible observations. It also caught a forecaster reading hidden answers. In panel B, a forecast beat both baselines on probability error yet missed 48% of planted replacements at a 50% decision threshold. Better forecasts alone cannot certify identity.

## 2. What exists and how it evolves

**Working premise.** One continuum, the same laws everywhere, no primitive particle objects. This defines the project; it is not a discovery about nature. Reality is a hard constraint. Among viable accounts prefer fidelity to [Binyamin's pinned AMT sources](AMT-CHANNELS.md), then fewer independent assumptions, functions and constants. Distinguish what the sources say from every proposal of ours.

Here is the smallest specification a second investigator would need to build the same universe.

| Part of the answer | Current specification | What is missing |
|---|---|---|
| Physical state | The AMT tensor reader takes `q = α_s²`, three transverse slip components and three rotation components in a specified frame. [Field definitions](AMT-CHANNELS.md) | Is this a complete state, a projection or a constitutive response? An instantaneous tensor need not determine future motion. |
| Intact mechanics | **PROPOSED SC-1:** in normalized units, proper density ratio `s`, pressure `p = s²/2`, cold isotropic energy `e = ms + s²/2`. The [two normalizations](SC1-ENERGY.md) give `m = ½` or `1`. | Which energy normalization, if either, follows from independent physics? How does the material respond to the AMT channels? |
| Propagation | [SC-1 rest longitudinal speeds](SC1-TANGENT.md) are `0.820459c` and `0.710538c`. The [analytic bound](SC1-CONE.md) covers every direction of the frozen mechanical block for both variants at `α=1/137`, `½<s<2`, elastic shape trace `<5` and nonnegative heat. | This sufficient domain need not be invariant. At `s=8` an anisotropic SC-1a example is superluminal despite causal isotropic speeds. Check the full coupled law and reachable states. |
| Memory and heat | **PROPOSED R1:** [relaxation](SC1-RELAX.md) transfers shear energy to a comoving thermal scalar. | Test the thermal assumptions. Store history only where independent histories with the same observable tensor have different futures. |
| Exchange and motion | One total energy, momentum and angular momentum balance, including flux across moving boundaries. [Joint-current audit](AMT-JOINT-CURRENT.md) | No accepted law for reciprocal feedback, spin transport or formation of new surfaces. No external reaction force may be silently supplied. |
| Limits and constants | State units, frame, symmetries, source revision, independent scales and where the equations cease to apply. [Numerical rules](AGENTS.md) | For every reachable limit, derive continuation or stop unresolved with the last valid state. Publish the final count of inputs versus predictions. |

**Read these rows as conditional results.** A passing test of each part in isolation does not imply that the parts can coexist. No candidate may borrow a result from a different law without checking the assumptions again.

## 3. The remaining solution space

“Superposition” here means **all answers still consistent with what we know**, not a quantum state or an equal probability assigned to each row. A solution, if one exists within our premises, must survive all applicable constraints at once. The list of examples is deliberately incomplete. Keep an unclassified branch and the possibility that no such continuum fits reality.

For each unknown ask first whether it exists independently. Then ask its type, symmetries, units, domain, dynamics and observable consequences. Zero, a range, an identity and “the question used the wrong variables” are different answers.

| ID · unknown | Possibilities still worth distinguishing | Constraint already earned → next discriminating observation |
|---|---|---|
| **U1 · What is the state?** | Tensor alone; tensor plus memory; independent orientation; several observables of one deeper field. | In [R1’s matched histories](AMT-STATE.md#5-history-h1-under-proposed-r1), a relaxed parcel and a cold one have equal density and stress but different energy and wave speeds. One continuous isotropic q cannot encode both density and retained heat. |
| **U2 · What is q?** | Projected load fraction; derived response; independent field; validity boundary of a description. | [Compression](SC1-DOMAIN.md) rules out `q = p/P_c = s²` near rest. At [equal PP q and equal disturbance energy](SC1-RESPONSE.md#signed-response-before-testing-propagation), SC-1 compression, shear and [retained heat](SC1-E4.md) give three different pressures and bulk stiffnesses. |
| **U3 · What exchanges momentum?** | A common action; kinematic constraint; independent sectors with reciprocal flux; an effective law after averaging. | [E1](SC1-E1.md) exposes missing reaction. Coupling q to [the full reserve](SC1-EXCHANGE.md) or [just the deformation energy](SC1-RESPONSE.md) fails for either sign in the tested plane mode. Even arbitrarily small compression exposes the latter failure. |
| **U4 · What is physically equivalent?** | Frame choice; true gauge; distinct underlying states with identical tensor U. | [Exact comparisons](AMT-SPIN-FLUX.md#same-a-same-u-same-stored-state) give different proposed face powers and spin torques at the same U when the load split can vary. JC-1's symmetric flux is unchanged. Does a physical law fix the split or make the distinction unobservable? |
| **U5 · What happens at a core?** | Full occupancy with changed order; material separation; phase transition; singular description; inaccessible limit. | [The limit q → 0](OPENING-TRACTION.md) does not supply a free surface. Under SC-1's p = s²/2, separation means vacuum, reached only as s → 0. In planar 1D, continuity requires a non-integrable expansion for vacuum in finite time; that is excluded for classical solutions while the Riemann-invariant ranges do not cross. A release from rest needs 0.94–0.98c per side ([softening](OPENING-SOFTENING.md), proof under stated assumptions). Measure occupancy, order, proper distance and stress independently. Next: kinematic depletion at finite density and multi-D focusing. |
| **U6 · What selects size?** | Conserved integral; competing gradient energies; nonlinear geometry; dynamical localization; no selected radius. | [Flat PP support tangency](AMT-CONE-TANGENCY-REVIEW.md) excludes even short compact pulses with locally bounded boosts, without a q margin. [Dilation symmetry](AMT-NULL-TWO-SCALE-REVIEW.md) prevents isolated mass selection on an open dilation-compatible basin of the tested first-gradient laws. A new scale must also pass a stability test. |
| **U7 · What persists?** | Material region; propagating pattern; conserved charge; topological defect; long-lived transient; nothing. | [Tensor winding](AMT-TOPOLOGY.md) does not protect a regular texture. [SC-1 + R1](AMT-LOCALIZE.md) permits static heat spots of arbitrary shape because heat adds inertia without pressure or conduction. No restoring force selects their shape. In panel A report stored heat separately from total excess energy. |
| **U8 · What makes a species?** | Discrete attractors; families indexed by a conserved quantity; continuous debris; selection artifact. | [The first classifier failed](SHATTER-NULL.md). Recalibrate the entire search against continuous and injected populations before naming anything. |

**How to read an exclusion.** Could a smooth nonlinear response switch on gently enough to work? [The same function gets two opposite tests](SC1-RESPONSE.md#can-an-arbitrarily-flat-interaction-escape). For independent AC-W2 plane modes with positive kinetic energy and the original free wave cone, causal propagation requires the interaction energy correction to be nonpositive along the rate test. A static energy minimum requires it to be nonnegative at the same load. If the correction depends only on that load at fixed material state, it must vanish locally. A shared state could forbid one of the tests. A separate gradient response could change the speed test. A strained medium that orders spontaneously could fail the minimum test; that alone would not establish ordering.

### U2–U3 · Could extra work become strain instead of excess speed?

[Source correction](AST-ISOCHORIC.md): the preprint also asserts zero divergence for the continuous velocity in its spherical exterior calculation. That is stronger than the core condition. Neither skew conservation nor the Lean boundary calculation derives it as universal dynamics. The same conserved tensor admits opposite velocity divergences. A candidate must say which velocity is constrained, where, and how longitudinal waves survive.

[Does the exterior work give the whole rest mass?](AST-BOUNDARY-MASS.md) In a static flat-background completion taking the printed pressure as radial traction, the exterior alone has the wrong boosted momentum for either sign of traction. Compensating stress is compulsory. If its **excess** energy dominates its stress, it costs at least another third of the exterior energy, incompatible with assigning the full rest energy to that exterior. Absolute positivity in a pressurized medium does not imply this excess bound.

[Changing the core alone cannot rescue the printed exterior](AST-BOUNDARY-MASS.md#b2-result--a-core-alone-cannot-fix-this-exterior). With flat momentum conservation, the stated nonnegative stress coefficients and finite integrated spatial stress, no stationary or periodic loaded annulus survives outside even an arbitrary core. With a uniform square-integrable momentum bound, mean load there tends to zero even without repetition. A positive radial stress falling as `r⁻⁴` needs tangential tension; the tested printed current supplies pressure in every direction.

[Independent review](AST-BOUNDARY-REVIEW.md) confirms the stress signs and extends the exclusion to a core moving at any constant sublight speed. All four conservation equations enter. Bounded local endpoint momentum and energy plus sufficiently small mean radial stress on distant shells suffice. The preprint treats flat conservation as an approximation, so the connection terms need their own test.

[Keeping the exact symmetric connection](AST-BOUNDARY-CURVED.md) still excludes the stationary inverse-fourth-power load for zero skew, with either index convention tested. A radial drift fails conserved energy flux; at rest the pressure gradient fails hydrostatic balance. For more general tails the annular estimate survives when the connection force is quantitatively smaller than the tangential stress term. Weak amplitude alone is insufficient.

[A canonical scalar gradient has exactly the required exterior stress](AST-SCALAR-TAIL.md). The preprint’s longitudinal potential does not supply that stress or a stationary source. For a regular center and localized derivative coupling, conserved shift current forces the static monopole to vanish. A radiated pulse is different from a sustained tail.

[A new scalar coupled to the bulk modulus](AST-SCALAR-BULK.md) can turn on from zero under either sign of mechanical drive. Its source is squared density change, and the scalar feeds back into pressure and inertia. The cold compressible equations have a local causal domain. At unforced static rest, density readjustment removes the very source that made the pulse. More generally the same relaxed susceptibility controls both long-wave instability and screening of a static tail. This proposed extra field is not a source identification or a complete law.

[Independent stability analysis](AST-SCALAR-MODE.md) shows that a nonuniform static solution of the more general cold bulk plus scalar model would have a growing linear mode under the stated interior and stable-bath assumptions. A compact displacement preserves total labels, even for a scalar profile with a `1/r` tail. The unstable mode is not inferred from a formal rescaling alone.

[Finite shear memory does not stabilize this static branch](AST-SCALAR-RELAX.md). At sufficiently slow growth rates the shear has time to relax, leaving a negative stiffness direction. A real growing mode follows even for spatially varying finite relaxation times under the stated bounds. No rate uniform in arbitrarily long relaxation time follows. A permanent spring changes this test.

[Nonlinear stiffness of one scalar](AST-SCALAR-GRADIENT.md) fails for a different reason. At a static spacelike gradient, positive inertia and sublight propagation require the energy to be concave or linear in the squared gradient. This leaves a strictly negative dilation direction. A squared area formed by two independent gradients scales differently and needs a separate causal test.

[One longitudinal drive can generate two independent spatial gradients](AST-WEDGE-BIRTH.md) in a proposed two-field extension. The first gradients align; their different responses to a changing drive produce a nonzero area at order `t¹⁵`, including in the local material frame of the test. A different observer can still remove that spatial area at early times. Density readjustment and the static field equations exclude a resting localized solution on the tested branch.

[Two compact mechanical drives](AST-WEDGE-MAGNETIC.md) can instead produce a magnetic-dominated region after switch-off, conditional on smooth small-drive response. This is an analytic construction, not spontaneous persistence. [The field cone](AST-WEDGE-CONE.md) remains causal while the smallest eigenvalue of the dimensionless spacetime gradient matrix exceeds `−1`. Compact incoming fields can focus to that boundary, independently of mechanical preparation. For [an exact periodic return](AST-WEDGE-RETURN.md) under the stated relaxation and isolation assumptions, the infimum of this eigenvalue must be `≤−2/5`. A weak field or a purely magnetic configuration cannot do it. The gap to the causal boundary remains open.

[Uniform internal rotation](AST-WEDGE-ROTOR.md) fails for the massless pair throughout that window for finite-energy real profiles and for complex profiles with bounded gradients, including phase winding. The far-field equation precludes a localized oscillatory tail. This does not resolve general time dependence.

**Constructed positive control:** [a frequency gap plus nonlinear attraction and repulsion](AST-CHARGE.md) gives an exact finite-energy localized cycle with a sublight traveling family. The material stays filled, relaxed and at rest while the field passes; its sound speed changes. The cycle has internal charge but zero spatial spin. It costs two extra fields and a self-binding potential, not derived from AMT. The energy can lie below free radiation at equal charge, but mechanical coupling can change that charge. No formation, full stability or discrete species follows.

[A compact mechanical drive can generate signed internal charge](AST-CHARGE-DRIVE.md) from zero fields. Reversing a weak drive reverses the leading charge. The charge can keep changing after switch-off. [Acoustic resonance](AST-CHARGE-SOUND.md) also gives a competing loss mechanism: a spatially uniform rotating field can amplify sound even with R1 relaxation. That calculation alone cannot decide whether sound escapes a finite core before it grows.

[Finite profiles can amplify sound by arbitrarily large factors](AST-CHARGE-GAIN.md) across the constructed family at fixed law. The amplification draws down internal charge at second order and deposits energy in sound and heat. Larger guaranteed gains use increasingly large, energetic profiles. This does not establish unlimited growth for any one finite object.

[Independent review](AST-CHARGE-REVIEW.md) establishes orbital stability of the **set of scalar energy minimizers** at binding charges when the material stays exactly at rest. [The large-charge minimizers themselves](AST-CHARGE-GAIN.md#does-this-also-affect-the-scalar-minimizers) admit arbitrarily large acoustic gain across the family. These conclusions concern different perturbations. The scalar stability norm does not even control the pointwise material sound speed.

[Exact nonlinear focusing](AST-CHARGE-FOCUS.md) breaks the original coupling's material cone even at zero charge. Compact incoming scalar data can have arbitrarily small energy, values and first derivatives and still push the local longitudinal speed above light. Positive bulk modulus survives. The pulse may be remote from a stable scalar core; this is not a core instability or a mechanical launch.

[A separate mechanical construction](AST-CHARGE-MECH-EXIT.md) reaches the same failure from neutral rest for an open range of original couplings, for both masses and either drive sign. A broad timed pulse pushes the field negative; its rebound crosses the acoustic limit. This does not prove access for every potential or with a small work budget.

[Higher-order coupling](AST-CUBIC.md) separates generation from linear amplification. Mechanical loading still creates signed charge from zero, now at order `t¹⁷` instead of `t¹³`. The cycle modulates the **quadratic** pressure response but no longer pumps infinitesimal sound. With an additional bounded constitutive response the frozen acoustic cone stays causal for every scalar value in the stated material neighbourhood. Neither the interaction nor the added field scale is derived from AMT. Nonlinear charge exchange remains.

[Independent exact checks](AST-CUBIC-REVIEW.md) passed six tests on cake, including anisotropic strains, a joint oblique boost, work reciprocity, the pressure probe and signed charging. They verify the coefficients and the frozen cone margin, not persistence of the material domain.

[Charging is not binding](AST-CHARGE-COST.md). In this model a strictly positive minimum charge and energy are necessary to beat free radiation at equal charge. For the bounded higher-order interaction, even a sufficient work budget cannot transfer energy instantly: a separate bound uses the time integral of squared proper density change. These are necessary conditions, not a selected mass or a formation result.

[Conditional charge retention](AST-CUBIC-LOSS.md) holds for the polynomial higher-order coupling near a resting scalar minimizing set. On smooth intervals with the stated small material and interaction bounds, accumulated absolute charge drift is bounded independently of duration. Heat can remain; the proof does not propagate the assumed regularity or prove capture.

[Moving minimizing cycles also have a conditional stability estimate](AST-CUBIC-TRAVEL.md) for the bounded higher-order coupling. The stability comparison uses the phase gradient on a lab slice and keeps the bath at rest. Small material gradients and the stated heat and memory controls suffice to bound momentum and charge drift independently of duration. Stronger spatial regularity also bounds total absolute work. The result controls distance to a family, not the path of one center. Proving that the required regularity lasts remains open.

[Small total releases behave differently](AST-CUBIC-SCATTER.md) under the same continuation assumptions. Scalar energy disperses from bounded regions like free massive waves; mechanical perturbations decay globally in L². Retained heat converges along the material, not necessarily at fixed positions. This is small energy above the empty-of-fields bath, not small error around a bound cycle.

[A continuous energy track](AST-CUBIC-TRACK.md) follows from the moving-set estimate. At any fixed sublight reference velocity, sufficiently small perturbations within the regularity assumptions leave most of the energy in a fixed-radius moving ball. Its center velocity stays within any prescribed positive tolerance of the reference, with radius and initial error chosen accordingly. If those assumptions persist forever, mechanical perturbations decay even while the field stays concentrated. This is conditional persistence of a prepared cycle, not birth.

[Independent review](AST-CUBIC-TRACK-REVIEW.md) upheld the conditional track and rejected a separate square-root rate for the unweighted cubic density estimate. The repaired exponent is `2/5`. [Acoustic focusing](AST-CUBIC-REGULARITY.md) can make the density gradient arbitrarily large in arbitrarily short time despite small initial energy and first derivatives. The fields and material speeds can stay regular throughout. This defeats automatic propagation of the gradient hypothesis, not the existence of the energy core.

[Brief focusing is compatible with tracking](AST-CUBIC-SPIKES.md). A finite time integral of density slope above a small background suffices instead of a uniform slope bound. The same estimate needs no small maximum velocity gradient and retains an L³ bound on the spatial gradient of the memory shape. The focusing example can meet these conditions through the peak. Sustained steepening, breakdown of smoothness and neutral formation remain open.

[A train of widely separated sound pulses](AST-CUBIC-TRAIN.md) defeats a uniform bound on that integral. Each pulse focuses at a different time, so the spatial maximum visits many independent regions. The initial disturbance energy and first gradients can tend to zero. This is a family with growing support, not a singularity or evidence of damage to one core.

[Independent review](AST-CUBIC-TRAIN-REVIEW.md) confirmed the fixed-interval construction. Bounded initial support also suffices on shrinking time intervals. The bounded-support version does not prove smooth continuation through later overlap on a common fixed interval.

[A spatial overlap test](AST-CUBIC-OVERLAP.md) tolerates this train. It bounds momentum exchange where compression and scalar gradients actually coincide instead of integrating the largest density slope anywhere. Small local L⁶ density gradients and bounded local L⁶ field gradients suffice with the other stated material controls. This trades one continuation assumption for another; scalar energy alone does not bound those gradients.

[With only L³ gradient control](AST-CUBIC-CRITICAL.md), mechanical dissipation still admits an estimate but an instantaneous bound on momentum and charge exchange fails. The resulting orbital estimate can grow with time. This does not establish actual loss of the core.

[Mechanical preparation can cross the scalar binding threshold](AST-CUBIC-PREP.md) in the bounded law. Two harmonics of a deliberately engineered density wave produce the required phase difference from zero fields, with no direct field actuator. At release the scalar energy is less than the free-radiation cost at the same charge. The field occupies a large box; the proof does not identify one localized remnant. Heat, residual shear and later charge exchange must be counted separately.

[Independent review](AST-CUBIC-PREP-REVIEW.md) confirms the strict scalar inequality. A single harmonic can also produce a small charge at finite wavelength but fails the binding comparison in the reviewed regime. [The actuator calculation](AST-CUBIC-ACTUATOR.md) distinguishes net work from the large forces required and residual stress from a true release.

[Including material and heat](AST-CUBIC-RELEASE.md), a sufficiently long but finite relaxation time keeps the full excess energy below the free scalar cost at the instantaneous charge for any preassigned finite observation interval. Some bounded region must then contain nonzero scalar energy on every slice. The required relaxation time can depend on the requested duration. The proof neither tracks one core nor gives indefinite persistence at a fixed law.

[A fixed-law version](AST-CUBIC-HOLD.md) is conditional. Holding the labels still after loading lets memory relax at zero additional lab work. Once released, the available mechanical error excludes already deposited heat, while the total work comparison still includes it. Under the stated small material bounds, including control of how rapidly the density gradient varies in space, later charge loss cannot exhaust the prepared gap. No part of the controlled hold counts as persistence.

[Independent CP2 review](AST-CUBIC-RELEASE-REVIEW.md) confirms the finite-horizon bound on signed work. Gross input can exceed the radiation threshold. [Inverse control of a standing cycle](AST-CUBIC-TARGET.md) goes further at a different, fixed small field mass: a prescribed mechanical waveform can approach one chosen scalar minimizer before holding and the minimizing set at smooth release. This uses the desired profile as input. It tests reachability, not selection from noise.

[Tracking with deposited heat](AST-CUBIC-HEAT-TRACK.md) separates the energy carried by the core from heat carried by material parcels. The center velocity includes a correction for ongoing heat production. At fixed law, pre-existing heat need not limit the conditional accuracy of this measurement, even though it still counts toward total work.

[A tilted drive](AST-CUBIC-CONTROL.md) extends manufactured targeting to a moving minimizer. The timing varies across the bath; the bath itself is not boosted. Finite propagation controls the central region and the total field four-momentum bounds the missed tails. This prepares the phase gradient as well as the contracted envelope.

[Independent standing-target review](AST-CUBIC-TARGET-REVIEW.md) confirms the construction and a positive retained heat cost. [The longer-hold argument](AST-CUBIC-DWELL.md) gives fixed-law tracking for any specified finite unforced interval by letting residual shear decay faster than derivative estimates grow. [Independent review](AST-CUBIC-DWELL-REVIEW.md) found and repaired a failure of the auxiliary energy for hot material using an exact label identity. Preparation time can depend on duration; one release lasting forever is not established.

[Two constructed cycles exchange momentum and internal charge](AST-CUBIC-PAIR.md). At large separation the impulse into the right half points inward for equal phases and outward for opposite phases. [Localized energy centers](AST-CUBIC-PAIR-CORE.md) accelerate in those directions with the same leading force divided by isolated energy. At a quarter cycle apart the leading acceleration vanishes but charge transfer and initial center drift remain. This finite-time result uses already overlapping tails; it does not predict the eventual collision.

[Holding charge fixed](AST-CUBIC-PAIR-WORK.md) recovers the leading force from the pair energy. Comparing energies at fixed initial frequency instead gives the wrong sign because overlap changes the charge. Even the fixed-charge comparison fails as an exact potential: at a quarter cycle it predicts inward force while the initial midpoint pressure points outward.

[Independent energy review](AST-CUBIC-PAIR-WORK-REVIEW.md) finds nonzero total momentum at a quarter cycle. Using invariant mass strengthens the mismatch. More generally the measured pressure and charge flux cannot both be derivatives of one potential in separation and relative phase for either reviewed preparation.

[Independent pair review](AST-CUBIC-PAIR-REVIEW.md) confirms the leading transfer and center motion. [Sequential mechanical preparation](AST-CUBIC-PAIR-DRIVE.md) can in principle resolve these signs from cold rest for a finite set of phase controls at one sufficiently slow relaxation rate. [Its audit](AST-CUBIC-PAIR-DRIVE-REVIEW.md) confirms the finite comparison. The drive compensates for the nonlinear overlap and specifies both centers. The required accuracy tightens exponentially with separation.

[Preparing zero total momentum](AST-CUBIC-PAIR-REST.md) changes both subleading signs at a quarter cycle: the energy derivative now predicts outward force and the midpoint pressure points inward. The leading interaction survives. Both local centers can initially drift in the same direction, balanced by momentum outside the cores.

[Minimizing energy does not select equal masses](AST-CUBIC-SPECIES.md). At the first binding charge a localized minimizer ties the free-radiation infimum. Above that edge the invariant masses vary continuously, and larger minimizing cycles have lower proper frequencies. Even at fixed total charge and zero momentum, slightly unequal sharing between two widely separated equal cycles lowers the trial energy. This does not establish a dynamical instability.

[Independent onset review](AST-CUBIC-SPECIES-REVIEW.md) confirms the edge and proves orbital stability of its localized minimizing set on the scalar branch. A barrier in gradient energy separates that set from equally cheap spreading sequences.

[Stable localized sets also exist just below the binding edge](AST-CUBIC-SUBEDGE.md) on the isolated scalar branch. Their rest energy is higher than free radiation at the same charge, but nearby states cannot cross the gradient-energy barrier. The free-radiation comparison cannot serve as a necessary survival test. The lower endpoint of stability is unknown.

[Independent review](AST-CUBIC-SUBEDGE-REVIEW.md) confirms compactness at fixed subedge charge and stability under scalar perturbations that can change the initial charge. These are local minima **at fixed charge**, not unrestricted energy minima or a proof of material stability.

[The moving barrier](AST-CUBIC-BARRIER.md) gives a finite net charge and momentum exchange cost for leaving this localized regime when recoverable material energy is small. At rest, momentum transfer alone cannot pay it. The fixed-law finite-duration preparation argument extends to these targets, still with deliberately prescribed loading.

[Unequal cycles exchange charge reversibly at leading order](AST-CUBIC-BEAT.md). Starting in phase, charge and energy first cross the midpoint toward the larger cycle. Opposite phase reverses the flow. Over a full beat the leading transfer cancels, and moving the dividing plane changes its amplitude. This does not show net growth of the larger core.

[A direct core test](AST-CUBIC-ABSORB.md) finds zero leading retained energy or charge at the larger core throughout a fixed beat when separation tends to infinity before the window grows. The smaller core's partial-beat coefficient depends on the window. Its full-beat cancellation is established when the faster tail exponent is at most three times the slower one.

[The unequal-pair audit](AST-CUBIC-ABSORB-REVIEW.md) bounds that ratio strictly below 2.9 for global minimizers. Both cores therefore have zero leading full-beat change in the stated limits. This bound does not automatically extend to arbitrary excited profiles.

[Dilute mechanical releases](AST-CUBIC-DILUTE.md) can be excluded from persistent scalar capture even at large total energy if material amplitudes stay sufficiently small for that budget and the stated gradient and regularity bounds hold. This is a condition on the full evolution, not a test on initial density alone.

[A local work test](AST-CUBIC-APERTURE.md) bounds the field energy that can reach a chosen ball by a chosen time. On the certified small-strain domain, only recoverable energy and supplied work in its backward light cone count, and the cubic coupling limits the conversion rate. A large total budget elsewhere cannot rescue a failed local comparison.

Independent audits confirm the [dilution estimate](AST-CUBIC-DILUTE-REVIEW.md) and [causal work bound](AST-CUBIC-APERTURE-REVIEW.md). The latter adds a time-resolved test: from rest, a force with bounded spatial L² norm acting only for the final h units of time can supply at most order h⁴ scalar energy in the target ball.

[Acoustic ringdown](AST-CUBIC-RINGDOWN.md) produces signed charge after a brief two-harmonic mechanical launch. Oppositely traveling sound components supply frequency without net wave vector. The computed charge survives acoustic decay at leading perturbative order; the nonlinear result is for finite observation times and does not meet the binding comparison.

[Independent review](AST-CUBIC-RINGDOWN-REVIEW.md) confirms the resonance coefficients and corrects edge curl by cutting off the forcing potential before taking its gradient.

[One acoustic harmonic can supply its own second harmonic](AST-CUBIC-SELF-HARMONIC.md). Relativistic inertia and nonlinear stress generate the missing mode. In the tuned standing-wave control the resulting bulk charge is eighth order and keeps its sign when the launch is reversed. A compact edge can mask this effect at seventh order, so the test uses an interior measurement or a paired reversal.

[Independent review](AST-CUBIC-SELF-HARMONIC-REVIEW.md) confirms this sign and extends the coefficient through acoustic decay. Its growth as the inverse cube of the relaxation rate is not a uniform nonlinear gain. [Characteristic crossing](AST-CUBIC-STEEPEN.md), [independently reviewed](AST-CUBIC-STEEPEN-REVIEW.md), interrupts smooth planar evolution at sufficiently weak loss on the inverse-amplitude time scale with only a small scalar energy fraction.

[At a fixed law](AST-CUBIC-FIXED-SHOCK.md), shortening the launch wavelength obstructs smooth continuation even with vanishing total work and bounded initial first derivatives. [Independent review](AST-CUBIC-FIXED-SHOCK-REVIEW.md) confirms the construction. The derivative bound depends on the deadline and need not be small. These short waves are not resonant with the original fixed field mass.

[A planar shock audit](AST-CUBIC-SHOCK.md) finds that simply retaining the smooth R1 heat source across a compressive jump violates the energy budget at cold rest. Conservation requires extra heat cubic in weak compression. The coefficient also controls acoustic steepening and can reverse sign on large field backgrounds even when the linear sound speed is unchanged. A proposed singular heat term is a new continuation assumption.

[Independent jump review](AST-CUBIC-SHOCK-REVIEW.md) confirms the heat cost for fixed traces and resolves the doubly degenerate case. [A proposed planar weak evolution](AST-CUBIC-BV.md) uses conserved stress, advected memory and nonnegative shock heating. [Independent review](AST-CUBIC-BV-REVIEW.md) upheld the small-variation existence argument for fixed finite horizons, clarifying that shock–shock interactions must be included. It does not establish general weak uniqueness or 3D continuation.

[A narrow axial pulse](AST-CUBIC-THROUGH.md) puts the proposed weak and smooth solutions on the same data. [Independent review](AST-CUBIC-THROUGH-REVIEW.md) confirms agreement while smooth and existence of a weak solution beyond the classical endpoint at fixed relaxation time. This does not establish uniqueness after breakdown, 3D continuation or natural matter formation.

[The clock comparison](AST-FREQUENCY.md) leaves one conditional interpretation of the proposed frequency increase. A carrier with spatially uniform rest phase oscillates γ times faster at a fixed lab detector after a boost. The moving center completes only `1/γ` as many cycles per lab second. The first rate can track energy without spinning anything up. The rest energy–frequency relation is an input.

[The source distinguishes compressible bulk from an incompressible core limit](RELATIVITY.md). Binyamin explicitly proposes that contraction accelerates internal circulation. Lean theorem 132 proves a volume relation given contraction and fixed transverse area. That same relation is compatible with unchanged proper density, so it cannot by itself predict faster internal motion. Derive the transfer and compare like clocks. [In a common homogeneous metric](AST-CONES.md), rods, clocks and light can agree locally; layering an additional clock slowdown onto ordinary relativistic Doppler kinematics gives a different, excluded prediction.

[Which trace would force circulation to increase?](AST-TRACE.md) A linear trace cannot see the skew components. Holding the stated quadratic contraction fixed while loading from unit q would require the internal vorticity magnitude to **decrease**. Holding the full determinant at its unloaded zero-vorticity value instead forbids positive load. Neither conservation rule is established by the source. A separate mechanism could increase vorticity per area while keeping loop circulation constant: actual shortening of one axis does that for a transverse component if material flux is conserved.

Relativistic motion constrains the material velocity. Whether a weak signal can outrun light depends on the stress response and inertia **at the state it passes through**. [A local test](AST-ONSET.md) separates the cases. A mechanism that leaves the linearized equations and light cone at rest unchanged cannot repair a wave already too fast there. If a wave starts exactly at light speed, its speed and the physical light speed must change together at first order under both signs of loading. Second-order feedback can still matter if that first test passes.

**Rotation makes the distinction measurable.** If the PP velocity is identified with material motion and its longitudinal potential is single-valued, [circulation around a loop](AST-LOOP.md) forces a minimum load. A uniform orbit would exhaust the ledger by about `0.121c` at the latest for `α=1/137`, or `0.0854c` with a single circulating channel. The tighter bound also applies with no longitudinal component and a smooth single-valued real Clebsch potential β. These limits test the identification, not relativistic rotation in general. Even identical velocity, curl and remaining load can give different tensor entries.

[Relativistic work](AST-WORK.md) can become strain, but speed does not specify how much. Exact plane waves in a proposed solid give compression and expansion at the same speed `0.75c`. A collision can store all the local excess energy at zero speed. In the [printed load formula](AST-BARRIER.md) the diagonal stress diverges while the energy stays finite as q falls to zero. A stronger inertial response can prevent saturation in replacement models, but requires accounting for the extra work and checking wave speeds before the limit.

[Opposite light paths around a ring](AST-RING.md) distinguish two possible readings of [the symmetric metric](AST-CONES.md). For a detector moving at baseline speed `βc`, the difference in return times divided by their sum is `β/q` if the optical frame is fixed in the baseline and `qβ` if it turns with the detector. This assumes the same uniform q, null propagation along the path and a timelike detector. The timing difference exists even at `q=1` with no skew field. Rotating coordinates alone do not demonstrate stored strain.

[Spinning up at fixed lab radius and angular spacing](AST-ROTATION.md#relativity-and-what-volume-contracts) **does** increase local rest spacing along the orbit. At `0.6c` the factor is `1.25`; with unchanged radial and axial spacing, proper density falls to `0.8` of its initial value. An ordinary boost changes neither proper quantity. Allowing radial adjustment changes the prediction: the [small-speed cylinder calculation](AST-ROTATION.md#why-the-100-estimate-fails) rejects the proposed hundredfold amplification. Bulk pressure gradients carry much of the load. This is a prescribed rotation test, not a near-c solution or a law of internal spin.

[Free swirl needs support](AST-SWIRL.md). Pressure alone can balance a stationary column, but for a localized steady flow with only azimuthal velocity, axial balance fixes the isotropic pressure to its far value. A constructed directional stress can instead balance the swirl in three dimensions by lowering the pressure along the orbit. Conservation alone does not tell us whether the material can produce or retain that stress.

[A relativistic string fluid](AST-HOOP.md) supplies such tension in constructed stationary swirls. The material current carries angular momentum. The same frozen flux law prevents the required string flux from arising smoothly from zero. This is a support example, not formation.

In contrast, [SC-1 with relaxation can generate material circulation](AST-KELVIN.md) from uniform rest under a gradient force per label. Shear stress produces a cubic-in-time term even when the direct force contributes zero circulation around the loop. This establishes neither persistent motion nor a mapping to the preprint's internal rotation.

### U2 · Which material numbers can coexist?

For one isotropic displacement with common inertia, the [ratio of squared shear and longitudinal front speeds](LAW-INERTIA.md) is `G/(K+4G/3)`. Inertia cancels. CM's instantaneous moduli give `α/(1+4α/3)`, not `α`. Changing the rest mass or adding passive Maxwell relaxation cannot keep both quoted speeds and these moduli. A shear **amplitude** threshold need not be a propagation speed.

Two proposed alternatives keep a luminal longitudinal front. **I-A** keeps the moduli and lowers the shear speed by 0.48%. **I-B** keeps both speeds and raises the instantaneous shear modulus by 0.98%. Their [finite-strain constructions](LAW-INERTIA.md#5-explicit-finite-strain-existence-check-for-i-a-and-i-b) have causal frozen waves at every regular strain. Both change the loaded stress law and give negative pressure at sufficiently low density. [Relaxed stability differs from frozen causality](LAW-MINORS.md): the fully relaxing example is unstable under extreme dilution. A permanent spring stabilizes the isotropic test but fails under sufficiently anisotropic dilution.

**What if both waves start at c?** In the [coincident-speed test](LAW-COINCIDENT.md), letting the Maxwell coefficient vary with density mixes a longitudinal wave and a light wave at first order in the background field. The tested smooth nonlinear field energies change the diagonal terms only at second order. One mixed wave therefore outruns the reference light cone for arbitrarily weak suitable backgrounds. This rules out a varying coefficient across a density interval in that class. The coefficient sets the normalization of the field energy; a uniform change in that coefficient alone does not change the uncoupled wave speed.

[Putting a metric into both equations](AST-SPLIT.md#s2--metric-inside-the-action) does not guarantee a common speed. One proposed metric gives equal fronts with an externally fixed frame, but speeds `1` and `5/4` in baseline units when the frame follows the material. The example tests the equations, not a measured speed of light. In a separate [interface test](AST-SPLIT.md#s3--normalization-versus-speed), changing the field normalization alone reflects part of a weak pulse without slowing propagation in either uniform region.

Across [an interval of compression](AST-INTERVAL.md), canceling the leading electric and magnetic mixing in that moving-frame model requires constant field normalization and `r²=1/(1+C s²)`, where r is the light speed in baseline units and s is label density. Starting at `r(1)=1` forces `C=0`. Keeping the preprint's full metric volume factor does not restore a varying common speed. This excludes the tested coupling, not all ways for strain to affect light.

[Directional strain changes the result](AST-DRIFT.md). A field parallel to propagation still exposes a failure after enforcing Gauss's law if the light cone stays isotropic and differs from the baseline. Letting the physical cone itself respond to shear can cancel the mixing. One explicit metric built from material label gradients does so at the level of wave propagation, but its narrowing is already present at unloaded rest. This is a proposed change to the preprint, not an admitted rest-start law.

[That narrowing cannot switch on smoothly](AST-UNLOADED.md) in the tested metric family starting from a flat unloaded cone. This holds even with arbitrary directional strain dependence if weak co-propagating waves and parallel electric fields are independently allowed throughout the strain neighbourhood. [The same two probes](AST-NONLINEAR.md) also remove the corrections from nonlinear functions of the two usual field invariants. The argument constrains this metric coupling, not the existence of relativistic swirl.

[Independent differentiation](AST-NONLINEAR-REVIEW.md) confirmed the cancellation in 16 exact anisotropic cases. It fails for other orientations, as expected.

[Retained heat can narrow the light cone](AST-HEAT.md) in a proposed local law. Shear relaxation heats the material; pure isotropic compression from relaxed rest does not. In a field, conservation and positive heating require changing the memory response. This law does not create a field from zero. If the optical response has positive slope at zero heat, [a compact incoming Maxwell pulse](AST-HEAT-FOCUS.md) can reach an undefined heat rate even from arbitrarily small initial amplitude and total energy. The wave speeds remain admissible right up to that exit. This is a failure of the thermal evolution, not a superluminal wave.

### U3 · Can strain generate a field?

[Reading the material state differently](LAW-COMMON.md) cannot generate a missing wave mode. At isotropic rest SC-1 has a single transverse front speed squared `α/(m+1)` in units of c². Neither normalization gives both CM's `α` and the luminal value `1`. Reproducing both requires different dynamics.

In the [quadratic two-form test](LAW-SLOPE.md), a luminal field at rest must have **zero first density derivatives** of both inertia and stiffness. Equal nonzero slopes keep the unloaded speed unchanged to first order but allow a superluminal mixed wave in an arbitrarily weak electric background. That excludes sharing `μ=αs²` in this model. Nonlinear field energy can offset the defect for one polarization; other backgrounds must pass the same law.

[PROPOSED G1](LAW-GRADIENT.md) lets electric and magnetic disturbances respond differently to deformation. Equal coefficients fail near rest. Unequal coefficients can pass locally, but an electric load of `137/400` defeats the tested family near nonzero compression. G1 replaces the PP load map and introduces a coefficient ratio r.

[Electric, magnetic and crossed backgrounds](LAW-NONLINEAR.md) impose compatible leading-order bounds on a nonlinear field energy. This changes the field law even at zero strain, unlike G1. The added coefficients have no independent determination here.

At the minimum tested correction, [both light polarizations propagate at exactly c](LAW-FINITE.md) on the stable, uniform, unstrained backgrounds. A sufficiently strong magnetic background still destabilizes the coupled material. One null plane wave leaves the material at rest, but overlapping waves can exert a force. This action is also even under reversal of the field, so a purely mechanical drive still cannot create a field from zero in a unique evolution.

[Compression breaks the equality](LAW-EDGE.md). For either mass the required weak-field coefficient rises as `4α²s³/(m−4αs/3)` on the isotropic branch with positive longitudinal gap. Keeping its rest value makes one mode superluminal. Tracking that formula instead fails the finite electric-field test. Elastic shear also changes the requirement by direction at fixed density. A larger coefficient passed the sampled tests but gives up exact equality of the two polarization speeds in this model.

The [G1 cone certificate](LAW-G1-CONE.md) gives sufficient conditions for causal propagation in every direction, including the interaction. **Passing initially does not guarantee continued causality.** In [three exact homogeneous controls](LAW-G1-PATH.md), relaxing strain lowers the dielectric coefficient. Conserved electric displacement then amplifies the field by more than 26 times in the formal relaxed limit. The weakest path stays certified. The middle path loses the certificate but remains causal by a sharper proof. The strongest develops a superluminal mixed mode despite exact energy balance. These prepared states do not demonstrate formation from rest.

[A compact incoming Maxwell wave](LAW-G1-FOCUS.md) can start arbitrarily weak everywhere and focus until G1 loses mechanical stiffness, even while the material stays at rest. This is a deliberately prepared counterexample.

**Saturation alone cannot fix this globally.** For interactions of the form [deformation energy times a field response](LAW-NULL.md), mechanical stiffness bounds that response above. Causality at arbitrarily small nonzero strain requires it to curve upward or stay linear along every plane-wave direction. A convex function bounded above on a whole line is constant. Those directions span the field space. [Independent checks](LAW-NULL-REVIEW.md) also bound the response slope on finite intervals. A restricted field domain or a different unloaded field law remains possible.

**How much strain must the law tolerate?** [General interactions](LAW-NULL-GENERAL.md) that vanish with their first material derivative at relaxed rest face a stronger test. If every finite field allows *some* neighbourhood of strains, the linear acoustic response at rest cannot depend on the field. A fourth-order interaction can survive if that neighbourhood shrinks with field strength. Requiring *one common* strain neighbourhood for all fields excludes even that escape under the stated covariance and stability conditions. Focusing on unstrained material alone does not establish the stronger requirement.

There is a simpler experimental limit: [reversing the field leaves the mechanical equations unchanged](LAW-G1-REST.md). From zero field, mechanical driving alone gives exactly SC-1 + R1 wherever the smooth solution is unique. To distinguish r, send an independently justified weak field probe through strained material. A compression-only run cannot measure it.

[Four attempts to source the field](LAW-SOURCE.md) sharpen that limit. R1’s algebraic tensors share principal axes when arbitrary volume-preserving label changes are respected. The tested exact boundary terms give no bulk source. Charging every label needs a new charge and a compensating background. At unloaded rest the tested velocity-derivative coupling introduces a negative-energy mode or exponential growth unless a change of variables removes the coupling. In that last case the apparent field tracks material motion. The loaded case remains open.

On [strained backgrounds](LAW-SOURCE-LOADED.md), the coefficients must cancel the extra acceleration mode exactly. Tuning that cancellation at rest alone leaves a growing mode under strain. A state-dependent change of variables leaves a possible nonlinear source. The unmatched magnetic term passes a plane-wave speed test but [fails finite propagation even with localized original data](LAW-SOURCE-SUPPORT.md). The material acceleration starts at zero in the coupled example, yet its time derivative is immediately nonzero arbitrarily far away. A bounded high-frequency wave speed did not guarantee causal signals.

For the [state-dependent shift](LAW-SOURCE-SHIFT.md) with the material velocity, homogeneous field-free backgrounds give no new linear source. Nonzero first sensitivity to heat or density at relaxed rest allows superluminal modes on explicit heat spots or compression data, even including the material acceleration. Dependence on shape alone or a vanishing first derivative at rest escapes these tests.

With a nonzero field, [a tilted reduction](LAW-SHIFT-CONSTRAINTS.md) found an extra oscillation. The [material-frame check](LAW-SHIFT-POLE.md) withdraws the negative-energy interpretation. In the tested electric block the coefficient of time evolution becomes singular at a finite wavenumber and modes grow beyond it. The magnetic example has unbounded wave speeds. The shape-only result requires frozen anisotropic memory; it does not apply to relaxed isotropic states.

### U7 · Can the same motion come back?

[Finite-speed heat conduction](AST-HEAT-FLUX.md) with strictly positive resistance cannot deliver heat on an isolated exact return: the entropy balance forces the current to vanish. A sublight thermal speed in isolation does not certify the coupled longitudinal waves. A proposed reversible current can carry angular momentum without dissipation, but its formation from rest is a separate test. The pinned shear relaxation law does not establish such a thermal channel.

[The reversible vortex has an entropy deficit](AST-HEAT-BIRTH.md). Mechanical torque can supply angular momentum but cannot leave this vortex alone at the original background in a closed system. A nonlinear pulse can generate canonical curl at positive temperature; the missing entropy could reside in a wake. This is not yet a formation mechanism.

[The regular heat-current extension fails even earlier](AST-COLD-START.md) if retained heat starts at its lower bound of zero. At finite positive temperature a compact mechanical gradient drive of either sign would force negative heat somewhere immediately. This uses the full relativistic acceleration terms and holds at any nonzero amplitude for abrupt onset. A zero-temperature edge or a genuine thermal reserve needs a different analysis.

[Mobility proportional to heat](AST-THERMAL-EDGE.md) avoids that particular onset argument but fails a smoothness test where the mechanically generated shear changes sign. With the stated power-law temperature and bounded relative flux, no joint C⁷ solution starts through the tested node. A less regular solution is undecided.

For [heat-dependent geometry](AST-HEAT-RETURN.md), a localized return without drift cannot confine a nonzero field under the stated stiffness and decay assumptions if total label excess is nonnegative. A separate [transport argument](AST-TRANSPORT.md) excludes a heated return with nonzero drift for either sign of label excess when the full material metric returns, stays uniformly regular and the exterior is at rest. The field then disperses. A repeating shape alone does not establish this kind of return.

[Independent review](AST-TRANSPORT-REVIEW.md) shows every parcel escapes that translating frame. Even without repetition, [finite energy limits displacement](AST-DISPLACEMENT.md): a parcel traveling a fixed fraction of c in net displacement for time T requires the maximum stretching of the material map to grow at least linearly with T. If that stretching stays bounded, displacement grows at most as `T^(2/5)`. This distinguishes a moving material core from a wave that continually replaces its constituents. It does not limit the number of turns on a bounded orbit.

[Even changing material memory](AST-REMODEL.md) need not allow sustained travel of the same parcels. Assume a finite energy and heating budget, uniformly regular material metric, bounded Lorentz factor and density bounded above and away from zero. Net displacement divided by elapsed time tends uniformly to zero if the largest positive velocity stretching rate has bounded long-time average. Bounded heat per label on the tested positive-stiffness branch also suffices, without a velocity-gradient bound. The weaker result is sublinear travel, not the `T^(2/5)` rate. Without those extra bounds, carrying positive mass at sustained speed requires stretching to concentrate into vanishingly small volumes repeatedly.

[Replacing the material](AST-PATTERN.md) does not automatically save a moving pattern in the heat model. With the stated smoothness, heat escape and fine-scale controls, energy in any fixed-radius ball a distance proportional to elapsed time from the origin tends to zero, even at isolated late peaks. Fixed-resolution field amplitudes decay under weaker assumptions than energy. A [moving stress argument](AST-RADIATION.md) also excludes uniformly persistent sublight tracks with sustained outward progress without assuming resolved field or density oscillations. It still requires compactness of velocity through first derivatives.

[Independent review](AST-RADIATION-REVIEW.md) strengthens this to vanishing **mean** local energy on long, uniformly sublight tracks that spend a vanishing fraction of each long interval in any fixed-size region and meet the cold-window assumptions. Isolated peaks are still possible under this weaker regularity. After a second translation removes the static pressure, the limiting radiation energy concentrates at radii approaching `c|t|` in relative terms. This is a statement about the limiting stress, not a prediction of a particle moving at c.

[Conserved helicity need not keep energy together](LAW-HELICITY.md). In both proposed field laws an exact knotted wave conserves its electric and magnetic helicities while its energy leaves every fixed-radius ball, even one following the wave. Scaling the wave keeps those helicities while making the energy arbitrarily small. In general the coupled laws do not even conserve the usual combined optical charge. This is a constructed counterexample to protection by helicity alone.

Even with a field initially present, [G1 excludes localized recurrence](LAW-G1-RETURN.md) under the stated smoothness, positive heating factor and isolation assumptions. Returning velocity and heat force the material to rest. Momentum balance then forces uniform density, leaving a free finite-energy field that disperses. This rules out recurrence, not every transient.

[The source's linear Maxwell law](AMT-LOSS.md) gives positive loss per driven cycle at every positive finite frequency. At fixed strain amplitude and relaxation time, increasing frequency drives the loss per cycle toward zero but leaves finite mean heating power. Neither the storage fraction nor the loss ratio gives a free structure's lifetime. One discriminating test is to hold a fixed shear for different durations, unload, and measure signed residual stress and net work. Linear Maxwell relaxation depends on hold duration; the tested rate-independent yield rule does not.

For smooth, unforced SC-1 + R1 in full space with the stated decay, [a localized state that repeats up to translation](SC1-RECURRENCE.md) has **no mechanical motion**. Heat production cannot be positive cycle after cycle if the heat distribution returns. With production zero, the relaxed memory follows the deformation without shear. A separate integral identity then rules out localized expansion and rotation. This works even if the region has a net material deficit.

Static heat can remain in any shape. It cannot travel relative to the far medium and repeat with the moving state. This excludes a recurrent mechanical survivor in the [field-free G1 sector](LAW-G1-REST.md) too. It gives no lifetime for a transient, and it does not apply across a cut or shock.

[Adding a permanent spring](LAW-MINORS.md) to I-A or I-B does not restore recurrent motion if even a small positive fraction still relaxes under the proposed rate. Once flow stops, a separate scaling argument rules out isolated static spring strain at finite relative energy.

Nor does declaring a [lossless high-strain core](AMT-LOSS-CORE.md) suffice. If every intermediate small nonzero elastic strain produces heat regardless of the other variables, a continuous profile connecting the relaxed exterior to the core must dissipate somewhere. Exact recurrence forbids that under the heat-budget assumptions. A jump in memory or a continuous path of zero-loss states would change this test.

[Imposed memory jumps](AMT-CORE-STATIC.md) allow bounded stress-balance examples with a material deficit under a proposed zero-loss rule. One approximate deficit estimate missed its frozen tolerance. The exact integral identity still requires negative excess label count for a nontrivially sheared static core with the specified exterior. Neither formation from rest nor stability follows.

[Removing relaxation entirely](LAW-REVERSIBLE.md) still excludes weak localized waves in these two models. [The radiation test](LAW-TRAVEL.md) further excludes rigid travel above the shear speed at any amplitude. Only a narrow range from roughly `0.070c` up to the respective shear speed (about `0.085c`) remains, with peak transverse label displacement gradient norm above `0.1`. Below shear, any such profile must have a long-range dipole tail; at shear it needs a divergent transverse first moment of gradient energy. Periodic displacement without drift requires peak gradient norm above `1/64`. These are necessary conditions, not evidence that such solutions exist.

**Exact repetition is unnecessary under stronger regularity conditions.** For [finite initial relative energy](SC1-LIMIT.md), the total heat produced over all time is finite. Suppose density stays bounded away from zero and late-time velocity profiles, viewed from any moving center, have smoothly convergent subsequences through first derivatives on bounded spacetime regions. Then velocity and elastic distortion approach their resting values uniformly, even at centers moving off to infinity. Density and pressure follow if density profiles also have locally uniformly convergent subsequences. A persistent peak would have to evade one of these conditions or the underlying equations. This gives neither a decay time nor disappearance of all energy: a disturbance can spread out, and stored heat can remain.

A [finite-duration test](SC1-DURATION.md) instead counts active time. For example, if rotation maintains a measured rate norm of at least `ω₀` throughout volume `V₀`, the total active time cannot exceed `X_max/(ω₀² V₀)` under the stated bounds on rate variation, material stiffness, heat production and boundary terms. Count every reappearance against one budget. A bound calculated from the history tests that history; forecasting a lifetime requires independent bounds.

### U4 · What we learned by holding more of the state fixed

The [topology audit](AMT-TOPOLOGY.md) caught a mistake: two changes of variables preserved the antisymmetric field but changed q. The [replacement checks](shatter/amt_spin_flux_gauge_check.py) now hold the **whole tensor** fixed. Even with orthogonal gradients, trading load between channels changes the proposed power through a face and the spin couple (W2). If the load split is also fixed, that example no longer applies. A separate example (W0) changes the proposed normal traction by varying a potential absent from the stored state.

[W3](AMT-STATE.md) goes further: even fixing the split and requiring orthogonal gradients leaves two ways to construct the same tensor. The proposed face powers and couples differ, while the tested stress and radius readings agree. Giving the same rotation potential vector on a transverse surface restores local uniqueness under the stated smoothness conditions. A singular potential representation can also occur at regular U; that alone diagnoses neither loss of order nor vacuum.

This narrows the choice without requiring another stored field. Either derive the missing information, show it has an independent measurable effect, or reject the formula that depends on it. The [oblique-wave torque conflict](AMT-SPIN-FLUX.md#which-prior-exclusions-survive) survives. Zero normal field is **necessary**, not proven sufficient, to remove the surface couple in that construction.

### A useful fork we can test now

Two locally admissible calculations predict **opposite signs** for the density change inside a plane shear pulse. The [SC-1 calculation](SC1-DOMAIN.md) predicts rarefaction in the pulse and compensating compression outside. The [cold E4 restriction](SC1-E4.md) reverses both signs. Full E4 already fails its common-q requirements. The sign difference survives as a diagnostic of the constitutive assumptions, not a second viable universe.

Before a comparison, specify the same proper-density measurement, frame, pulse and energy, and separate the bound pulse from outgoing longitudinal waves. An independent measurement could discriminate; simulating each formula and recovering its own prediction checks only the implementation.

## 4. From ordinary rest to matter

**Forward demonstration.** Start in three dimensions with uniform reference pressure, zero velocity, strain and memory, full occupancy and no defects. Apply a recorded randomized disturbance or collision and stop driving. Account for supplied energy and angular momentum. Keep every start in the denominator, including rejected launches, non-events and unresolved stops.

**Look in parallel.** Follow localized field energy, material order, flow and empty volume separately. A detector keyed only to holes cannot answer the project question. A high strain rate need not mean crystallization. A zero in a field need not be a hole. A moving peak need not be the same object. Record what would distinguish each reading.

**Reverse demonstration.** Before seeing confirmation runs, derive support and decay predictions. Constructed states test those predictions and the instruments only. For example, the [radial collapse proof](COLLAPSE-EXCLUSIONS.md) distinguishes a rebound from permanent support and a remembered hole from an independently selected radius. The [signed support tests](COLLAPSE-SUPPORT.md) specify what to measure if a cavity does appear.

**Where the paths meet.** Match predicted and measured stress, inertia, energy transfer, emitted waves and response to inward and outward perturbations. Repeat with changed launch scale, box, orientation, mesh, timestep, observation cadence and independent representation. Identify what remains invariant, what scales with the apparatus, and how long the observation can exclude decay. No finite run establishes immortality.

## 5. Predictions against reality

The finished result must say what an observer would measure **before** opening the comparison data. Populate one row per prediction, including failed ones. A missing observable stays unpredicted.

| Question | Prediction to publish | Independent comparison | Current verdict |
|---|---|---|---|
| Does the medium transmit signals consistently? | Fastest characteristic by direction and frame, with domain and error | Independent tangent, boosts and propagation in the same law | [MEET rejected](MEET-CAUSAL.md); [SC-1 partially tested](SC1-TANGENT.md) |
| Does anything self-bind? | Size, lifetime bound, restoring response and outgoing flux | Fresh 3D starts versus decay, echo and replacement controls | Open |
| Are there distinct species? | Recurrence, gaps and uncertainty across independent launches | Calibrated search on unseen seeds versus continuous outcomes | Blocked by [calibration](../../.tasks/task-shatter-calibrate.md) |
| Do properties and interactions match nature? | Dimensionless ratios, symmetry partners, scattering or decay outcomes, with units and error bars | Frozen observable map and [sealed physical comparisons](../../.tasks/task-shatter-gate.md) | No eligible candidate |

For each completed row include the law revision, inputs used to set scales, prediction interval, observation, residual, uncertainty, independent run count and reproduction link. Report which familiar facts were inputs rather than discoveries. A localized structure without a physical match remains an unnamed structure.

## 6. How to reproduce and refine this result

**Available today:** [generate an intact start](ENSEMBLE3.md) · [check the numerical exclusions](STRICT-GATES.md) · [replay a historical diagnostic](RECORD3.md) · [verify storage and regeneration](STORE3.md) · [open the viewer](../amtstream/replay/README.md) · [challenge a detector with planted controls](ZOO3.md). [Store-to-viewer replay](../../.tasks/task-shatter-replay.md) reproduced a flagged control and regenerated two evicted replicas at scaled caps on tosh. There is no end-to-end physical replay yet.

**Update this document in place.** Keep the argument short and the experiments in linked notes. When a result changes an answer:

1. Identify the affected panel or U-number. Write the old possibility, the exact assumptions tested, and what observation would distinguish it from its nearest competitor.
2. Link the frozen test, derivation and receipt or replay instructions. Say whether the evidence is a proof, sampled check, manufactured example, natural emergence or physical observation.
3. Change the relevant sentence or table cell. State what was excluded, what survives and what would reopen it. If a premise changes, revisit everything that depended on it. Keep conflicting results visible until reconciled.
4. Record the next test in the [task graph](../../.tasks/task-shatter.md). Keep historical editions in Git; never overwrite a frozen protocol or score. A changed test gets fresh data.

**Completion test:** a skeptical reader can start with the stated law and recipe, regenerate the figures, reproduce the failures as well as the successes, and tell precisely what the continuum predicted that we did not put in.
