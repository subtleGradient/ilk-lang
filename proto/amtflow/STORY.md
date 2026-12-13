# Why we’re trying to make matter from a continuum

**Tom’s question · 2026-12-13.** Can one tensor continuum make independent predictions about physics on the hardware we have? Start with Binyamin’s mechanics and a recorded disturbance. Derive fields and any objects from tensor samples alone. Freeze the setup and predictions before comparing them with observations.

**Can even one pulse leave the source?** We tried to connect the leading edge to an untouched patch by a path around the drive in spacetime. Under [one precise set of stress, frame and cyclic assumptions](sources/TENSOR-COLD-COMBINED.md), that whole connected unforced region must stay at rest. [Rotation at full reserve](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1271) does not by itself resolve the problem. The [recording checks](report/cm-front3/COLD-RESIDUAL.md) now show which signed terms a candidate history would need. The next question is what the applied disturbance changes along that path, before we attribute anything to two pulses meeting.

**What would count as compression?** [Lecture 1](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L188) starts with one axis getting shorter. The [packing readout](sources/TENSOR-AXIAL-READING.md) cannot give a negative axial strain, even after a boost. We could [match the shear magnitude](report/cm-front3/AXIAL.md#comparison) while getting the sign wrong. With [neighboring samples](report/cm-front3/AXIAL-HISTORY.md) we can distinguish a changing frame from changing packing. [Transporting both axes](sources/TENSOR-LIE-RATE.md) recovers the signed transverse rate of that frame. We still need to establish whose motion it measures.

**Stress balance alone can mislead us.** A [smooth compressing example](sources/TENSOR-ACOUSTIC-CHECK.md) passes all four stress equations through cubic order on the acoustic clock. At one event even the time-time compatibility check passes. [The time-space and off-diagonal spatial entries](report/cm-front3/ACOUSTIC-INC.md) expose the failure there. Keep the ordered components and adjacent times when checking the intact background.

**The first overlap gave us a stopping test.** Two [synthetic pulses](report/cm-front3/FREE-OVERLAP.md) traveled exactly as predicted. Their signed equations still balanced at contact, but slip alone then needed twice the available reserve. The shared [wave speed](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L819-L843) did not tell us how the diagonals should respond. We kept the failed sample and stopped. [Separating frame and load changes](report/cm-front3/RATE-JET.md) exposed a further constraint during compression.

**A brighter spot can require less slip.** After [spatial refinement](report/cm-front3/PEAK-RESERVE.md), the brightest event and the largest unavoidable slip cost occurred at different places and times. Two grid sizes agreed with the Fourier calculation on both locations. The [smaller, sixth-order GPU run](report/cm-front3/PEAK-GPU.md) took 2.64 seconds to stream the transit and stayed within 0.25% relative field error at the saved times. [Four fresh starts](report/cm-front3/TRANSIT-HOLDOUT.md) also stayed within 0.25%, yet two individual frames picked different brightest cells. [Compare the original recording and Fourier replay](https://tosh.tailb4944b.ts.net/amtflow/amt-peak-space.html).

**The grid exaggerated the peak.** At the same site and `ct=33.6`, seed 41’s concentration was 7.126× the mean on the original grid but only 3.152× in the [Fourier comparison](report/cm-front3/PEAK-SPACE.md). Both used exact time evolution from the same start. That leaves a weaker bright spot in a numerical control. It tells us neither that anything moved nor that the [opposing streams](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L167-L188) needed for roll-up formed.

[Accelerator tasks](../../.tasks/task-shatter-accelerator.md) · [Pressure bound](../../.tasks/task-tensor-reserve.md) · [Onset guide](sources/wiki/onset.md)

**What happens if we start with noise? · 2026-12-13.** Tom asked for a random-start experiment alongside uniform rest and better use of both machines. The [first random recordings](report/cm-front3/RANDOM.md) show why we need both starts: about one third of raw noise’s squared norm was stationary by construction. Transverse-only noise still formed bright, short-lived concentrations. The native CPU and GTX 1080 now advance the same six entries and agree on the replay. We still need a source-based symmetric response before treating a concentration as a load on the intact medium.

**Tensor first · 2026-12-13.** Tom corrected the direction of the design: derive fields and cavities from tensor samples. We dropped the proposed displacement/velocity checkpoint. The linear box remains a numerical control. [Testing the tensor representation](report/cm-front3/TENSOR.md) exposed why the frame matters: opposite flows can have the same rest diagonal and opposite symmetric mixed entries.

**Campaign restart · 2026-12-13.** Tom asked us to resume the physics campaign and do the engineering. [The first 3D control](../../.tasks/task-front3-control.md) starts the interior at rest and moves two patches of the boundary for a finite time. The [linear displacement equation](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L151) gives us a useful negative control: paired inputs should produce the sum of the individual responses. If our instrumentation calls that particle production, the instrumentation is wrong.

**Accelerator priority · 2026-12-13.** Tom still wants to collide particles the medium made. [Lecture 7](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1027-L1051) starts its comparison with a vortex already present. Our [new sequence](ACCELERATOR.md) works back to the first slip, then follows two surviving histories forward to impact. The first useful replay should tell us whether we injected the rotation ourselves.

**Source reset · 2026-12-13.** Tom and Binyamin identified a problem with our order of work: we were recalculating before understanding the theory. Tom stopped the research and singled out *Cavitation Mechanics*. Start with the [course and source map](sources/README.md) and [reading tasks](../../.tasks/task-source-reset.md). The hourly research trigger is paused.

One example explains the change. We started a damping comparison from a static operator before following [Lecture 5’s two-way ratchet](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L571-L576). The author first specifies the object, which direction it moves, where the energy goes and when shedding ends. Recover those premises before interpreting any prior result. Everything below records the earlier project.

## The question behind the experiments

**Speed clarification · 2026-12-13.** Binyamin reiterated the material shear ceiling `√α c` and throttling as compliance collapses. His [phase/material distinction](https://github.com/lilalittle/asymmetric-tensor/issues/117#issuecomment-7656022835) separates that ceiling from c. Our [null support control](AMT-CONE-SOLENOIDAL.md) approaches cold compliance, not saturation, and uses an uncharged axis of unbounded rapidity. Retain it only as a test of the reduced balances. A wall needs its own kinematics and work balance. For source-facing work distinguish the shear budget, pattern propagation, frame drift and normal wall motion explicitly.

**Upstream handoff.** Against [the reviewed snapshot](https://github.com/lilalittle/asymmetric-tensor/tree/b31ebfc208cce31c41216f57136f924dba634407), [TeX PR #124](https://github.com/lilalittle/asymmetric-tensor/pull/124) proposes the [mixed shear allowance](https://github.com/lilalittle/asymmetric-tensor/issues/121) and [Clebsch domain](https://github.com/lilalittle/asymmetric-tensor/issues/120). Separate questions cover [director patch dependence](https://github.com/lilalittle/asymmetric-tensor/issues/118), [the zero-shear longitudinal control](https://github.com/lilalittle/asymmetric-tensor/issues/119), [geometric versus probe Deborah numbers](https://github.com/lilalittle/asymmetric-tensor/issues/122) and [Lean conservation versus ledger compatibility](https://github.com/lilalittle/asymmetric-tensor/issues/123). These are proposals and checks, not adopted changes to the source model.

Imagine giving someone a simulation of an electron. They look inside the code and find an electron-shaped hole, a rule that keeps the hole open and a constant chosen to give it the right mass. What have they learned? Perhaps how a proposed electron would behave. They still have to explain why the universe makes electrons.

Tom wants to be able to hand over something far less specific: a description of a medium, the laws that govern it and a way to disturb it. Someone else should be able to run the experiment without knowing which structures to look for, and discover what the laws themselves select.

My reading of the larger ambition is **explanatory compression**. How many facts now supplied separately about matter and its interactions could become consequences of a smaller set of laws? That is an interpretation of the direction, not a claim that one tensor must explain everything, or that a continuum has already been shown to be fundamental.

## How we got here

**Buoyancy check · 2026-12-13.** Binyamin emphasized that
strain depletes background pressure and should attract
itself through buoyancy. He distinguishes that response
from impedance loss over megaparsecs. Our conservative
comparison tests transport and channel conversion, not
that attenuation hypothesis. The [launch audit](AMT-BUOYANCY-LAUNCH.md)
compares what a probe feels with where the strain work
actually goes. A slower cone alone cannot stand in for
that feedback.

**Strain volume.** Binyamin pointed back to the
[Master Reference](https://zenodo.org/records/20368016).
Use [matched density and volume conventions](AMT-STRAIN-VOLUME.md)
for the wave and the defect. Simply dividing a conserved
energy by a constant would make agreement automatic.
Instead require an independently derived geometric
volume and compare its transport to the work current.

**Director return · 2026-12-13.** The filled comparison
can emit, but weak retention fails even on [turning tracks](AMT-FILLED-TRACK.md).
The source's director proposal offers a different test:
can a phase texture even fit the material shear budget?
The [round Hopf control](AMT-DIRECTOR-CAP.md) allows
all smooth global primitives before committing to a
particular phase compensation. It is a reverse test,
not a particle inserted into a discovery run.

**We began near the answer.** Binyamin's asymmetric metric tensor theory (AMT) offered enough mathematical and geometric detail to ask what a proton or neutron might look like. The [early experiment](../../.tasks/task-amtflow.md) asked whether their proposed flows really differed. Constructing a candidate was useful: it made the hypothesis concrete enough to attack.

**Then we asked whether it could survive, and how it could be born.** The [cavity investigation](../../.tasks/task-cavity.md) worked back toward the conditions that might make a stable knot. Tom suggested that rapid attempted collapse might make the material respond like a solid, redirect momentum and maintain circulation. The productive part of that idea is the sequence of measurable predictions. Coding the redirection into the solver would erase the question.

**We moved the starting line back to ordinary rest.** No hole, knot, stored tension, special site or particle-specific coefficient. Apply generic disturbances, including collisions, turn off the drive and find out what persists. Keep the reverse route too: a deliberately constructed state can expose an impossible stress requirement long before a large search. It cannot establish birth.

**The first encouraging gap taught us why the distinction matters.** We could [replay the separation](MEET-ADMISSION.md) and verify local opening. Then a [finer grid](MEET-MESH-RESULTS.md) exposed a launch violation, mesh orientation changed the work, and the [stress tangent](MEET-CAUSAL.md) showed that the material already transmitted signals too fast at rest. The gap was real in the calculation. It was poor evidence about nature. Better replay made that conclusion easier to reach.

**We moved upstream again, to the law itself.** [Reading the pinned TeX and Lean](AMT-CHANNELS.md) did not yield a closed material evolution. We are trying to derive what is missing, including where our own interpretation created the problem. For example, [we imposed a density ceiling](SC1-DOMAIN.md) by equating mechanical pressure with a velocity-based load fraction. That would have excluded ordinary compressions. The distinction was ours to fix.

**Then we challenged the shape of the question.** A detector that only sees enclosed holes could miss the most interesting thing in the run. A persistent organization might exchange all its constituent material. Order could disappear locally without matter disappearing. A stationary knot, traveling pattern and long-lived transient make different predictions. The [scale](AMT-SCALE.md) and [topology](AMT-TOPOLOGY.md) audits now test alternatives without first assuming a cavity. Older work orders with cavity-specific criteria describe that branch; they do not define all possible matter.

## What we hold fixed and what we can change

| Standing | Commitment | Consequence |
|---|---|---|
| Tom's priority | [Reality first](../../.tasks/task-alt.md), then closeness to Binyamin, then simplicity and computational economy. | A contradiction with observation cannot be bought off with elegance or source fidelity. |
| Premise of this investigation | Try one continuum with universal underlying dynamics and matter as emergent organization. | Introducing fundamental particle objects would change the question. Failure of this search would still be a possible outcome. |
| Discovery protocol | Start uniformly pressurized, intact, unstrained, motionless and without memory. Disturb generically in 3D. | This is a controlled experiment, not a claim about cosmological initial conditions. Random driving does not require fundamentally random physics. |
| Evidence discipline | [No numerical repairs](AGENTS.md), no target-shaped launches, no fitted particle knobs. Store irreducible state and reconstruct the rest. | Stop unresolved when continuation is undefined. Preserve recipes, rejected starts and earlier verdicts. |
| Preferred starting point | Binyamin's mathematics, pinned to a revision. | Distinguish source, interpretation and **OURS/PROPOSED**. State the physical cost and a prediction for each departure. |
| Open questions | Tensor sufficiency, frame, constitutive law, independent fields, meaning of q, phase change, fracture, spin, topology, scale and particle identity. | No named mechanism earns protection. Keep numerical geometry, material occupancy and physical geometry distinct. |

### Two corrections from Tom that should survive a context reset

**An unknown has structure.** Don't silently fill a blank with zero. Do test zero, absence, a constrained range, a relationship instead of a variable, or a different kind of mathematical object. Ask which possibilities the observations actually distinguish. If every admissible answer has a property, record that property now. We don't need the final answer to learn it.

**Start with noise and improve the answer.** Write the finished report's questions and demonstrations first. Put reproducible, unmistakably synthetic noise where we have no predictive result. Narrow the live possibilities as we learn. Replace a panel only when we can explain how to regenerate it and what it establishes. An experiment can eliminate a whole family of laws while leaving every panel at noise. These are two different kinds of progress.

## Where the projects part company

| Project | What counts as success there |
|---|---|
| Faithful AMT reproduction | Determine what the specified sources imply, including inconsistencies, missing premises and limits. A successful modification is not a successful reproduction. |
| AMT completion and broader continuum search | Find the smallest physically viable account and explain its departures. Failure of a particular closure need not eliminate the underlying theory or continuum premise. |
| Particle and nuclear studies | Compare emergent properties, interactions and composites to independent observations. Existing constructed geometries are useful controls, not ground truth. |
| Wider physics | Quantum, gravitational and cosmological observations constrain any proposed universal account. Deriving all of them is a wider project than demonstrating spontaneous localization. |
| ILK, computation and visualization | Make decisive tests cheap, reproducible and inspectable. A faster solver or better picture cannot improve the physical verdict by itself. |

## Why the intact mechanical model is now a control · 2026-12-12

We first asked whether the material could transmit waves causally. Even a positive answer would leave a harder question: can a localized motion repeat without spending more energy each cycle? [The recurrence argument](SC1-RECURRENCE.md) rules that out for smooth isolated SC-1 + R1 under its decay assumptions. Heat production must stop, and compatibility then rules out the localized flow. Static stored heat can still look like a survivor.

This changes what a large search could teach us. [G1 from a field-free start](LAW-G1-REST.md) follows those same mechanical equations under mechanical driving alone. [Dropping exact recurrence](SC1-LIMIT.md) still excludes fixed-amplitude mechanical peaks when relative energy is finite, density stays away from zero and the specified regularity holds. Prioritize a justified way out of those hypotheses over more seeds for the same intact law. Transient lifetimes, changes in the material law, additional dynamical sectors and transitions outside smooth intact evolution remain distinct questions.

## Does the speed limit itself generate strain? · 2026-12-12

Tom asked whether work that seems to demand faster-than-light motion might instead increase strain in the asymmetric tensor. Treat this as a hypothesis. The existing material models already use relativistic motion; most rejections involved the propagation of small disturbances. We need to derive the work partition, the physical cone and the effect of strain on that cone together. [The onset test](AST-ONSET.md) distinguishes a failure already present at rest from one that induced strain might prevent. Do not redirect energy by hand or infer the physical metric from the numerical grid.

Tom clarified that the motivating case is **swirling**, not just straight motion. Compare the circumference and radius measured by local observers, spin-up history, torque work and pressure support. [Circulation constrains the PP load](AST-LOOP.md) only after a physical velocity identification. Do not assume that a material orbit, proper velocity, slip and Clebsch rotation are interchangeable.

## Stop incompatible physics at the task boundary · 2026-12-12

Tom asked us to abort work that omits relativistic effects. The [source audit](RELATIVITY.md) distinguishes a compressible exterior from a proposed core limit. The old campaign omitted compressibility; we stopped both legacy drivers and retired the queue and related work orders. [Independent relativistic admission](../../.tasks/task-shatter-relativity.md) now precedes physical baseline runs. Check the actual equations and what feeds back, not the name of a model or the presence of c in its units.

The [retrospective](COMPRESSIBILITY-RETRO.md) found that gap I4 and the physical model label were recorded together before implementation. The solver did what the plan asked. Our mistake was allowing the provenance of a viscosity or shear term to stand for fidelity of the whole model. A source gap must be able to stop the queue and change the wording of a report, not just appear in a table.

## Can the pattern outrun its constituents? · 2026-12-12

We separated three hypotheses: the same material moves, new parcels replace old ones, or only a radiation pulse passes. For the proposed law with retained heat, [parcel displacement](AST-REMODEL.md) and [energy along moving tracks](AST-RADIATION-REVIEW.md) now face different conditional exclusions. Stop investing in seed searches for those excluded states. One consequential assumption is that heat travels with the labels. Any proposed transport beyond that must carry its own momentum, respect the physical signal cone and explain the entropy budget.

## Where would the confining stress live? · 2026-12-12

The preprint's exterior work integral gives a radius-dependent energy. Testing the [boosted momentum](AST-BOUNDARY-MASS.md) exposed the cost of the stress needed to hold it together. Changing only the interior cannot repair the printed exterior, even allowing [uniform translation](AST-BOUNDARY-REVIEW.md). The [symmetric connection](AST-BOUNDARY-CURVED.md) also fails in the tested radial sector. A viable explanation must account for the exterior traction and the energy of its carrier together. An increase in [fixed-detector frequency](AST-FREQUENCY.md) is not evidence of internal spin-up.

## A moving solution with stationary constituents · 2026-12-12

The [massless rotor](AST-WEDGE-ROTOR.md) cannot keep its oscillatory tail localized in the tested class. We changed the tail equation deliberately. A [constructed charged cycle](AST-CHARGE.md) now moves through a medium whose parcels remain exactly at rest. It changes the sound response as it passes. This shows what a positive reverse control can look like and what it costs: extra field content, a frequency scale and an attractive interaction. None of these is established by the printed tensor. The hard question is whether ordinary mechanical work can leave a stable localized cycle rather than just radiation. Do not count a choice of internal frequency as a predicted species.

## Generating a cycle and keeping it are different tests · 2026-12-12

The first charged cycle could pump sound, and [pure mechanical loading](AST-CHARGE-MECH-EXIT.md) could drive the material cone past light. Moving the interaction to [higher order in compression](AST-CUBIC.md) preserves signed charging but changes the acoustic prediction: the field first affects the quadratic pressure response. The bounded version now has two distinct conditional outcomes. [Small total releases disperse](AST-CUBIC-SCATTER.md), whereas [small errors around a prepared cycle](AST-CUBIC-TRACK.md) leave a moving energy core. Both depend on material regularity. We still need to explain how the medium gets from a neutral drive to the second regime, and why it would have this extra field content at all.

## First reverse bridge from mechanical work to a binding inequality · 2026-12-12

The [engineered preparation](AST-CUBIC-PREP.md) begins at neutral rest and controls only material motion. Two harmonics let us control the relative field phase. The result beats the free-radiation energy at the charge on the release slice. Even [paying for heat and memory](AST-CUBIC-RELEASE.md) is possible over a chosen finite horizon if the law permits long enough relaxation. The price is a large coherent drive and an observation-time-dependent sufficient bound on a constitutive parameter. The next distinction is between avoiding complete dispersal and forming a single reproducible moving object. This remains a reverse test of an added sector, not an AMT discovery.

## Targeting a cycle is not selecting one · 2026-12-12

[Inverse mechanical control](AST-CUBIC-TARGET.md) uses a known profile to specify the loading. It connects a cold start to the neighbourhood of the standing minimizing set in the proposed doublet law. The drive supplies the missing information about shape and frequency. A discovery mechanism would have to supply that information dynamically, and explain why the extra fields and their scale belong in the continuum.

## A moving reverse control at fixed law · 2026-12-12

[Tilted timing](AST-CUBIC-CONTROL.md) can supply the phase gradient of a moving cycle without moving the whole bath. The [longer-hold argument](AST-CUBIC-DWELL.md) trades preparation time for a chosen finite interval of unforced motion. Its quantifiers matter: preparing for a longer observation is different from following one release forever. A second discriminating question is whether two such cycles exert measurable forces and exchange charge.

## An interaction with a phase test · 2026-12-12

For two prepared profiles the [momentum flux at the midpoint](AST-CUBIC-PAIR.md) could have measured only interference in the tails. [The local center calculation](AST-CUBIC-PAIR-CORE.md) recovers the same leading force at each core. Equal phases pull inward, opposite phases push outward, and a quarter turn maximizes initial charge exchange instead. The force falls exponentially with separation. These are reverse controls for the proposed fields, not a fit to a known force or evidence that the medium selects these states.

## A mass edge is not a species rule · 2026-12-12

[Charge sharing](AST-CUBIC-SPECIES.md) changes the interpretation of the positive control. The proposed sector admits a continuous range of minimizing masses. At the lower edge an actual localized cycle ties the cost of spreading. A trial that transfers charge between equal copies lowers their combined energy. We need an independent dynamical reason for reproducible masses; minimizing the energy of the pair at fixed total charge does not supply it.

## The free-radiation test is not a survival cutoff · 2026-12-12

The [threshold audit](AST-CUBIC-SPECIES-REVIEW.md) identified a gradient-energy barrier. Following that barrier [below the binding edge](AST-CUBIC-SUBEDGE.md) gives stable localized scalar sets even where spreading costs less. This changes how to interpret a failed energy comparison: it can disprove strict binding without disproving persistence. Whether mechanical exchange preserves that barrier is a separate question.

## Can the medium supply the timing? · 2026-12-12

The inverse controls specified a motion throughout preparation. [Acoustic ringdown](AST-CUBIC-RINGDOWN.md) instead asks what happens when only a brief velocity launch is supplied. [The single-mode test](AST-CUBIC-SELF-HARMONIC.md) lets the nonlinear medium generate the second harmonic itself. The resulting charge signal is weak and the wavelength is chosen in advance. The next question is whether nonlinear steepening interrupts the conversion before it can matter for capture.

## A compression front needs its own energy accounting · 2026-12-12

[Smooth acoustic evolution can fail](AST-CUBIC-STEEPEN.md) with little energy in the doublet. At a [weak compression front](AST-CUBIC-SHOCK.md) bounded Maxwell relaxation alone cannot account for the heat required by conserved momentum and energy. Continuing would require a new weak law. This is an intact-material problem even before asking about fracture, cavities or contact.

## Following the same pulse past smooth breakdown · 2026-12-12

The [proposed planar continuation](AST-CUBIC-BV.md) conserves stress and allows the missing energy to appear as heat. A [narrow launch](AST-CUBIC-THROUGH.md) tests both descriptions on the same data. [Independent review](AST-CUBIC-THROUGH-REVIEW.md) confirmed that they agree while smooth and that the weak interval can extend further at fixed material parameters. This one-dimensional result does not settle which continuation nature selects, how oblique fronts interact, or what happens when material separates.

## Return to the tensor itself · 2026-12-12

Tom asked why the asymmetric metric alone would not suffice. The extra
doublet supplied a useful comparison for localization, but its independent
fields have not been shown necessary. Prioritize the [source channels](AMT-CHANNELS.md)
and reconstruct everything possible from the tensor. Test whether scale
can [initiate rotation](AMT-FIRST-TURN.md), and distinguish a missing
evolution equation from evidence for a missing physical variable.

## Can the current carry a pulse at all? · 2026-12-13

The [moving-frame trace budget](AMT-CONE-TRACE.md) rules out retaining
positive energy in a sublight core for global compact causal releases
with the flat PP current. The [local test](AMT-EMPTY-BALL.md) asks an
earlier question: can a loaded patch even coexist with a cold exterior?
The [connection calculation](AMT-RECOIL-PULSE.md) checks whether the
first torsion reaction changes the answer for a weak transverse packet.
The stress assigned to the tensor matters as much as its component count.

## The rotation hidden by a wave measurement · 2026-12-13

The [wave stress classification](AMT-PACKET-STRESS.md) separates
transporting a transverse wave from evolving its scale load. An
[orthogonal lift](AMT-COMPACT-LIFT.md) makes the difference testable:
the curl-free part of the rotational rate can matter even though the
induction equation never sees it. The [radiation test](AMT-RADIATION-LIFT.md)
asks how much rotational velocity a spreading wave would actually need.
This tests a strong reading of the source's orthogonality, not the
necessity of adding a new field.

## Which rotation is perpendicular? · 2026-12-13

Slip perpendicular to rotational **velocity** and slip perpendicular
to **vorticity** predict different outcomes. The [former](AMT-RADIATION-LIFT.md)
forces growing integrated load for compact outgoing free radiation.
The [latter](AMT-ORTHOGONAL-RADIATION.md) permits a bounded-load wave
but exposes what can be lost in a local tensor snapshot: signed
circulation through the surrounding region. [Independent review](AMT-ORTHOGONAL-RADIATION-REVIEW.md)
confirmed this local ambiguity. [One scale rate](AMT-SCALE-RATE.md)
appears to restore local prediction in the axial example. The next
question is what survives when the polarization is unrestricted.

## What has to stay perpendicular? · 2026-12-13

The [axial rate reduction](AMT-SCALE-RATE-REVIEW.md) passed, but
[general planar polarization](AMT-NONAXIAL-RATE-REVIEW.md) broke
it. The [compatibility test](AMT-PLANAR-GRADIENT.md) points back
to the source: requiring perpendicular Clebsch gradients throughout
the evolution could change which states are distinguishable.
Initial geometry and a law preserving that geometry are separate
claims. We still need to know which disturbances the source permits
and how the medium could enforce the restriction.

## Work has to follow the changing wave speed · 2026-12-13

The [source audit](AMT-ORTHOGONAL-SOURCE.md) found no propagation
theorem for perpendicular Clebsch gradients. Rather than assume a
constraint to make the tensor sufficient, test the exchange directly.
A [canonical skew energy](AMT-OPTICAL-HESSIAN-REVIEW.md) cannot
alone give a variable isotropic common cone. [Letting q evolve](AMT-OPTICAL-SCALE.md)
does allow reciprocal exchange, but the simplest control fails
the load and pressure tests. We need to distinguish an actual
exchange law from a prescribed refractive index.

## What does the tensor remember? · 2026-12-13

The [optical comparison](AMT-OPTICAL-TANGENCY-REVIEW.md) failed even
the first time derivative of one proposed velocity constraint.
We turned to a different question: does the tensor already contain
the signed shear history needed by a relaxing medium? [Two returns](AMT-MEMORY-CENTER.md)
look identical at the center despite opposite residual tractions
in our R1 comparison. But [nearby entries](AMT-MEMORY-JETS.md) can
restore that information if the metric axis is the material velocity.
Before adding memory to the record, test whether that identification
works along moving paths and what precision it requires.

## Heat changes what a restart must know · 2026-12-13

[Two controlled motions](AMT-MEMORY-HEAT.md) left equal net work
and identical quiet tensor records but different responses to a new
force in R1. That distinction depended on how retained heat enters
pressure. We went back to the sheet and Lean: the [vacuum Euler
relation](AMT-ENTROPY-CURRENT.md) is a hypothesis there. Applying
it to the material as well gives a third, smaller mechanical state
and a different force response. Test its loaded signal cone before
treating the reduction as viable.

## A causal law can still erase what we seek · 2026-12-13

The entropy comparison passed a [moving signal test](AMT-ENTROPY-DEPENDENCE-REVIEW.md).
But its [decay argument](AMT-ENTROPY-DECAY.md) makes the cost of
universal shear relaxation explicit. In any uniformly regular
finite-relative-energy future, even following a moving maximum
cannot keep a nonzero signal. This makes the law a mechanical
control. The next physical question is whether the tensor has
a reversible way to carry stress that survives when this particular
shear loss has stopped.

## First curl versus the physical wedge · 2026-12-13

The [two-shape calculation](AMT-ENTROPY-COMMUTATOR.md) found a way
for successive potential motions to make a gauge curl. The
[velocity-sum test](AMT-ENTROPY-VELOCITY.md) catches a problem that
the curl alone would hide. If the velocity decomposed in PP is
the material motion we prescribed, that same curl cannot be the
required wedge. Before trying another coupling, check what assigning
inertia to the rotational velocity itself costs the wave law.

## Why the original shape matters · 2026-12-13

The [weak-field test](AMT-ENTROPY-COMMUTATOR-MARGIN.md) depended
on the original shape staying bounded. [Slow creep](AMT-REFERENCE-PREPARE.md)
can quietly accumulate that distortion; a later [small load](AMT-REFERENCE-EXIT.md)
can then break the signal cone. This is why a bound on current
velocity and relaxing strain is inadequate. A law using the
orientation of the initial shape must explain whether the magnitude
of the accumulated stretch also multiplies the response.

## A controlled outgoing signal · 2026-12-13

Replacing stretch weight by the [mean direction dyad](AMT-REFERENCE-DIRECTION.md)
keeps the generated curl and avoids the tested large-stretch failure.
The [local equations](AMT-DIRECTION-LOCAL-REVIEW.md) now permit
a force-only start. [Two time profiles](AMT-DIRECTION-EMISSION.md)
can return the linear mechanical state to rest while an outgoing
field travels beyond the mechanical front. This turns a question
about a formal curl into a question about a measurable propagated
signal. The remaining test is whether the signal can actually be
read as the source tensor, and whether unstructured drives can
produce it.

## Why return to rotational velocity · 2026-12-13

The [outgoing wave](AMT-DIRECTION-EMISSION-REVIEW.md) is real in
the comparison, but [long waves](AMT-DIRECTION-LONG.md) distinguish
the magnitude of rotation from the magnitude of its curl. A smooth
local optical correction sensing only the field cannot in general
pay a speed cost set by the former. [A stationary receiver](AMT-DIRECTION-STILL.md)
tests this without guessing a Clebsch clock. Go back to the
[rotational inertia question](AMT-ROTATION-INERTIA.md): can the
velocity itself enter the restoring law and slow the signals,
and what does that cost in source fidelity and independent state?

## A collision tests the meaning of rotation · 2026-12-13

Each isolated [azimuthal pulse](AMT-ORTHOGONAL-RADIATION.md)
can have a regular rotational velocity. Yet [two such slips](AMT-ROTATION-HELICITY.md)
can produce a curl with nonzero integrated helicity. Even a
[mechanical start with no initial skew](AMT-DIRECTION-HELICITY.md)
can do this in the comparison. A different gradient choice cannot
make a single regular velocity of the form λ grad β carry that
curl. The issue is now whether keeping that velocity definition
requires changing the leading collision law itself.

## Transversality is doing real work · 2026-12-13

The [massive control](AMT-ROTATION-MASS.md) bought slow signals
with a longitudinal mode. Deleting it by [projecting the force](AMT-ROTATION-TRANSVERSE.md)
or [constraining the rate](AMT-ROTATION-CONSTRAINT.md) can change
a measured tensor entry outside the light cone. The [nonradial
test](AMT-ROTATION-MOMENT.md) challenges the whole quartic energy
choice. Instead of another coefficient change, test whether
induction and a local work balance allow a different force law.

## What a closed line means · 2026-12-13

A [closed magnetic line](AMT-DIRECTION-LOOP.md) in a stationary
region gives a direct test of the velocity: its circulation must
vanish by perpendicularity, but its spanning flux need not vanish
in the emitted wave. The line is a spatial curve at one instant.
Even if we give up the single-pair identification, we need to
check whether the coupled law can sustain any weak localized
pattern after release, including one that never exactly repeats.

## The weak radiating comparison has a decay mechanism · 2026-12-13

The [spacetime bound](AMT-DIRECTION-SCATTER.md) goes beyond
looking for periodic returns. Under uniform weak regularity,
even moving observers lose the local signal. Stored reference
distortion alone [does not evade that estimate](AMT-DIRECTION-CREEP-DECAY.md).
Return to the [gapped rotation comparison](AMT-ROTATION-MASS.md):
its speed response also changes its oscillator frequency, a
possible source of confinement absent from a free curl wave.

## Trapping in one direction does not close the other two · 2026-12-13

The [rotating sheet](AMT-ROTATION-SLAB.md) is an exact example
of a frequency gap trapping a real oscillation. It passes a
[one-dimensional stability test](AMT-ROTATION-SLAB-STABILITY.md)
but costs infinite total energy. A [periodic spectral test](AMT-ROTATION-SPECTRUM.md)
rules out its smooth localized transverse counterpart under the
stated bounds. For a [translated whole-state return](AMT-ROTATION-RETURN.md)
the mean work constraint is still stronger. The longitudinal
degree of freedom bought by the massive law deserves a separate
test rather than treating it as a free extra polarization.

The [mixed-mode test](AMT-ROTATION-MOMENTS.md) now reaches the
last frequency at the edge of the gap. Even a successful reverse
construction would have left a separate problem: in the
[uncoupled cold sector](AMT-ROTATION-RECOIL.md) no mechanical
disturbance starts the field. Return to that missing source.
An extra scalar coupling to the temporal potential could use
the existing material axis, but it must pay for the reciprocal
longitudinal response in the relativistic signal test.

The [entropy deposit](AMT-ROTATION-DEPOSIT.md) can start a
magnetic response, but the [moving lift tests](AMT-ROTATION-BRACKETS.md)
show why seeing a curl does not settle the question. Return to
the tensor itself. Which measured magnetic slots could possibly
come from a spatial wedge when the local rest planes turn?
Separate what the tensor already fixes from additional history
before adding further source terms.

## Why keep the velocity budget separate from the radius · 2026-12-13

The [moving wedge test](AMT-WEDGE-TRANSPORT.md) can determine
an area without determining a velocity. Building the whole
skew field from one spacetime pair instead creates a
[cold propagation obstruction](AMT-WEDGE-FAST.md). Even a
[free standing wave](AMT-WEDGE-STANDING.md) can keep slip
perpendicular to vorticity and lose every orthogonal spatial
chart locally. Keep the original velocity budget as a test
in its own right. Unknown contributions are nonnegative:
do even the observable slots fit inside the available load?

## A budget is weaker than a velocity law · 2026-12-13

The [split response](AMT-OPTICAL-RESIDUAL-SPLIT.md) can slow
the waves and [cover the load](AMT-OPTICAL-RESIDUAL-RING.md)
on a short interval. But at a [symmetry-fixed point](AMT-OPTICAL-RESIDUAL-FIXED.md)
there can be no vector to carry the surplus. The missing
term in a direct velocity calculation involves accumulated
spatial shear, not just curl. Test a gapless primitive with
reciprocal work before treating an independent scalar wave
as the missing motion. The cost of long wavelengths and
the transverse slip condition still have to be paid.

## Why test the edge rather than tune the core · 2026-12-13

The [flat whole current](AMT-CONE-SHELL.md) sends finite
energy into relative light shells under the stated global
trace bounds. A connection can change that test. But the
[implicit torsion estimate](AMT-RECOIL-EDGE.md) needs only
a smooth cold boundary, not a weak interior. Check whether
the edge obstruction survives motion of the material frame.
If so, any proposed escape for compact pulses must identify
what changes at weak load, including the actual conservation
and closure equations there.

## A concrete price for changing the weak stress · 2026-12-13

The [causal completion test](AMT-RECOIL-COMPLETION.md)
places incompatible requirements on the same cold boundary.
An independently conserved wave stress does not change
that test. A [tension bound](AMT-RECOIL-REACTION.md)
suggests a specific intervention: cancel the leading pressure
while retaining the original metric. The [longitudinal control](AMT-REACTION-LONGITUDINAL.md)
then propagates compact loads but loses cold sound and
changes the work budget. Check the missing shear response
before treating that change as a viable direction.

## Why a second primitive is worth testing · 2026-12-13

The [threshold shear test](AMT-REACTION-SHEAR.md) fails
at launch. A [coupled carrier](AMT-REACTION-HYBRID.md)
can store the missing work but slows its gapless mode.
An [exact light branch](AMT-REACTION-DOUBLET.md) can
instead use a dual primitive whose curl supplies slip.
Its energy can be invisible on an open cold tensor patch.
This is an acknowledged extra state cost, not a recovery
of PP's macroscopic background. Test whether nonlinear
feedback can keep both primitive and derivative work
before treating this as more than a linear comparison.

## A different reading of photon load · 2026-12-13

Keeping the [preprint's velocity charge](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
on all waves forces a local speed reduction even where
the rotational primitive crosses zero. [Derivative work](AMT-REACTION-SYMBOL.md)
then conflicts with the speed test for the examined
primitive systems. But [Cavitation Mechanics](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L167)
assigns photons zero static depletion. Test a distinct
comparison in which a null wave does not deplete q but
wave overlap can. Neither the overlap rule nor its dynamics
is implied by that sentence. Require actual feedback on
both polarizations and account for any missing recoil.

The [reciprocal clock](AMT-NULL-CLOCK.md) supplies the
missing momentum, at the cost of an independent clock
and a weaker optical identification. The [emitted sound](AMT-NULL-SOUND.md)
can [break](AMT-NULL-BREAK.md) even after the light leaves.
A [matched exceptional clock](AMT-NULL-EXCEPTIONAL.md)
avoids that planar failure. The key remaining asymmetry
is physical: light can excite the clock but a clock alone
cannot start the two-form. Test a reciprocal source whose
variation leaves the checked highest derivatives intact;
count any extra independent gradients explicitly.

## From emission to a prepared instability · 2026-12-13

The [three-gradient exchange](AMT-NULL-PUMP.md) gives
mechanical onset without changing the principal cone.
[Small localized data scatter](AMT-NULL-PUMP-DECAY.md);
the [radiated energy](AMT-NULL-ESCAPE.md) is not a
survivor. A [relative tilt](AMT-NULL-TILT.md) on a
broad patch instead creates a growing band. Its preferred
scale depends on the tilt, so it cannot yet explain
reproducible particle properties. Remove planted spatial
tilt and prescribed frequencies before asking what the
instability leaves behind. The extra clocks, modified
Gauss law and changed metric charge remain explicit costs.

## Growth is not enough · 2026-12-13

The [compact seed](AMT-NULL-TILT-PACKET.md) selects a
growing scale, and [staged compression](AMT-NULL-TILT-PREP.md)
can prepare the background. But [the fixed-charge test](AMT-NULL-GROUND.md)
exposes an energy problem at large length: the improved
work has a term linear in an unrestricted clock difference.
Test a periodic relative phase in the action itself.
Its slope can preserve weak emission, but a bounded
primitive may also remove the instability. Both predictions
matter; no numerical saturation is a constitutive repair.

## A moving energy reservoir · 2026-12-13

The [static phase band](AMT-NULL-PHASE-BAND.md) needs
more coupling than the [layered energy test](AMT-NULL-PHASE-GROUND.md)
allows. A relative clock **rate** as well as tilt makes
the interaction travel. This changes the energy available
to linear disturbances without changing the causal cone.
Test [frequency mixing](AMT-NULL-PHASE-TRAVEL.md) at
positive ground work, then check whether mechanical
data excite it. A prescribed moving phase is a reverse
control, not evidence that the medium makes one.

## From a periodic drive to a free sound pulse · 2026-12-13

The [sonic threshold](AMT-NULL-PHASE-SONIC-REVIEW.md)
matters because the exceptional clock carries arbitrary
smooth planar profiles at exactly that speed. A
[returning pulse](AMT-NULL-PHASE-PULSE.md) can therefore
test growth without a periodic drive or unequal phases
at opposite ends. Require a measured field in the pulse,
finite transverse preparation and a distinction between
amplification and a persistent object.

## One simultaneous release · 2026-12-13

The [independent release check](AMT-NULL-PHASE-RELEASE-REVIEW.md)
confirms that both disturbances can be rates on a single
flat initial slice. The second sound pulse remains in
the causal calculation. The demonstrated gain is a ratio
to a shrinking seed with growing preparation area. It
does not resolve saturation. Return to localization:
the old stationary exclusion used amplitude homogeneity
that the periodic phase law no longer has.

## A compact rigid object is not the next search · 2026-12-13

The [longitudinal](AMT-NULL-PHASE-TAIL-REVIEW.md) and
[transverse](AMT-NULL-PHASE-EDGE-REVIEW.md) edge tests
together exclude a smooth compact rigid remnant at every
strictly sublight speed in the periodic comparison.
Finite work does not imply a quiet exterior. Keep
long-tailed profiles distinct, and turn to deforming
or oscillating cores, where the response to a finite
phase excursion can differ from a stationary balance.

## What information paid for the emitter? · 2026-12-13

The [one-shot gain](AMT-NULL-PHASE-RELEASE-REVIEW.md)
is a positive comparison result in a theory with extra
labels. Before extending this branch further, test if
the label assignment is observable in the metric,
field and stress before two disturbances meet. If it
is not, the apparent simplicity of the mechanical
launch hides independent preparation data. That cost
matters for the primary tensor-only objective.

## One clock again · 2026-12-13

[The label audit](AMT-NULL-PHASE-LABEL-REVIEW.md) confirms
that identical visible histories and global charges
can give different metric responses. The periodic
comparison is useful for controlled amplification,
but its extra labels cannot just be erased. Test a
single-clock derivative coupling next. A nonzero field
on a gradient patch may be a change of variables;
require detached radiation, compatible zero-field
launch and the physical cone of the same readout.

## Between one clock and three · 2026-12-13

The [smooth source obstruction](AMT-NULL-HESSIAN-SMOOTH-REVIEW.md)
closes the postponed-order loophole in the one-clock
Hessian route under its open-domain assumptions. A
[three-clock emitter](AMT-NULL-PHASE-RELEASE-REVIEW.md)
does work but spends independent labels. Test the
intermediate case: two scalar gradients already make
a two-form, but its coefficient and electromagnetic
reaction must respect the same measured light cone.
Count a second clock explicitly; this remains OURS.

## A smaller mechanical emitter · 2026-12-13

The [general flat-launch test](AMT-NULL-HESSIAN-RELEASE-REVIEW.md)
rules out independent radiation in the tested smooth
one-clock Hessian class. With two clocks, the
[loaded cone](AMT-NULL-TWO-CONE-REVIEW.md) and
[detached signal](AMT-NULL-TWO-EMISSION-REVIEW.md)
both pass for a constant wedge in the Maxwell term
and unshifted nonlinear feedback. One initially
disturbed rate suffices. This reduces the clock cost
without recovering PP's velocity identifications.
Check what the same feedback does to compression and
localization before treating emission as a useful
step toward matter.

## Binding and state cost · 2026-12-13

The [residence bound](AMT-NULL-TWO-RESIDENCE-REVIEW.md)
excludes even partial persistent subsonic cores in
the uniformly weak regime regardless of total work.
And [compressive jumps](AMT-NULL-TWO-JUMP-REVIEW.md)
do not by themselves conserve the missing work.
Before considering stronger compression, check what
the second clock actually costs in recorded state.
The three-label ambiguity need not recur with two:
Gauss and the measured field rate may expose the
relative gradient on a whole slice.

## A scale test beyond weak binding · 2026-12-13

[Rigid exclusion](AMT-NULL-TWO-LIGHT-REVIEW.md) now
covers the original weak emitter through light speed.
The [moving band bound](AMT-NULL-TWO-BAND-REVIEW.md)
still allows increasingly fine deforming patterns.
Before pursuing those, ask whether the equations
could select **absolute** work and size even if
such patterns survived. A reproducible dimensionless
shape is a different target from a discrete mass.

## A physical relative phase as a comparison · 2026-12-13

The [scale test](AMT-NULL-TWO-SCALE.md) identifies a
structural problem with first-gradient laws even
outside weak binding. Test the least extra structure
in the two-clock comparison that can change it:
make the relative value, not just its gradient,
physical. This costs a new scale and a preparation
condition, breaks independent clock shifts and must
justify its own work. It is OURS, not evidence that
AMT needs another field. A linear gap alone does not
imply localization; test the actual nonlinear sign.

## Growth versus binding · 2026-12-13

The [instability review](AMT-NULL-TWO-SIDEBAND-REVIEW.md)
shows why holding the common charge fixed pointwise
would mislead us. Allowing it to move destabilizes
long waves despite uniform hardening. [Nonlinear
departure](AMT-NULL-TWO-LOCK-EXIT-REVIEW.md) is possible
on a prepared periodic pump. This gives a route to
concentration, but the pump is extended. Test an
isolated near-gap object with a quiet exterior and
let the equations decide the shape and its costs.

## Back to the cold edge · 2026-12-13

The locked comparison now has [compact amplification](AMT-NULL-TWO-LOCK-COMPACT-REVIEW.md)
and a [broad stability obstruction](AMT-NULL-TWO-LOCK-BASIN-REVIEW.md),
not a qualified species or a PP lift. Return to the
source current. The [cold-domain audit](AMT-CONE-HOLE-REVIEW.md)
left a specific gap: an unbounded lab density can
defeat the normal estimate even when pressure is
bounded relative to it. Determine what a putative
fast incursion would have to concentrate, rather
than giving the model a density cap.

## What the cold edge now says · 2026-12-13

The [determinant test](AMT-CONE-DETERMINANT.md)
combines two facts that looked insufficient separately.
Tilting the first-arrival test finds a contact where
the integrated pressure is small on a thin box.
At that scale the exact relativistic stress determinant
pays for bending the test across pressure spikes.
Large boosts pay separately through the timelike normal.
This removes the pressure-tail assumption from cold
light protection in the flat current. It does not
establish that a compact pulse exists. The next
question is what motion the boundary of such a pulse
would actually require.

## An actual edge is not yet a law · 2026-12-13

The [smooth front](AMT-CONE-NULL-BIRTH.md) and
[solenoidal family](AMT-CONE-SOLENOIDAL.md) change
the question. With an independent, singular material
axis the flat tensor balances really can describe
a local lightlike edge. The second construction
even passes the projected slip test. Both are
deliberate planar reverse tests with external data.
The next decision turns on whether perturbations
*inside* load also respect the physical cone.

The [loaded sound test](AMT-CONE-LOADED-SOUND.md)
finds an exact traveling change that outruns even
baseline light. Keeping the same pressure derivative
and suppressing that response would cost the desired
longitudinal mode. Instead test a change of translation
stress derived from the required cone. This is our
comparison, not a reinterpretation of the printed law.

## Keep the bath filled · 2026-12-13

The [inverse-stress comparison](AMT-INVERSE-STRESS.md)
matches sound to the desired cone. But the
[outer collar](AMT-INVERSE-COLLAR.md) shows why
changing the nonlinear pressure alone still fails
for regular irrotational launches: the entire
inertia of the moving component vanishes at cold
rest. Test finite reference enthalpy instead. The
[one-clock test](AMT-FILLED-CONE.md) isolates the
cost of distinguishing active drift from a joint
coordinate boost. A second gradient lets the two
motions differ, at a real information cost. Test
whether loaded optical stiffness can now pay for
both a drift charge and conversion to skew motion.

## What to carry into the next session

1. Read the [current answer](SOLUTION.md) and the relevant linked evidence. Look for the least justified identification. Can we eliminate an entire family before running a campaign?
2. Check the [live blockers](../../.tasks/task-shatter.md). A completed negative test does not pass its physical gate. Pivot when learning slows; don't revive regularized results, planted searches or plain-fluid campaigns as discovery evidence.
3. Work independently of Binyamin's availability. Preserve his attribution and check the source before claiming a gap. Show Tom proposed correspondence before sending; don't invent his views. [Earlier correspondence](https://github.com/lilalittle/asymmetric-tensor/issues/117) is context, not authorization for new messages.
4. Follow the [repository workflow](../../AGENTS.md) for compute and local commits. Spend machine time on discriminating tests. Freeze criteria before looking; a changed test needs new data.
5. Tom's standing direction (2026-12-12): continue into the next useful investigation without waiting for permission between milestones. Run independent work in parallel. Preserve the review requirement for correspondence.

**Maintenance:** update this story when the objective, a project boundary, a standing instruction or the reason for a major pivot changes. Date the change and link the evidence or decision. Keep Tom's directions distinct from our interpretations. Ordinary results belong in the [living solution](SOLUTION.md), detailed derivations in linked notes and execution state in the task graph.
