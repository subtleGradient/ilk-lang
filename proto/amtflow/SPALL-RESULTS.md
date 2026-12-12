# Two release pulses leave a persistent slit in a stretched layer model

**Development only, 2026-12-12.** A collision opens one initially absent interaction-free interval in a proposed material with reversible cohesion. It settles at the **extension of the box**, not an intrinsic radius. This is neither a spinning bubble nor evidence of a particle. No inference that the unmodified AMT equations have this branch.

## Experiment

Take a periodic stack of 64 identical layers with 2% mean extension. Launch two compact longitudinal release packets of amplitude 0.045c from opposite quarters, moving toward each other. Their peak strains initially lie on the intact elastic branch. The two pulses have opposite material velocities pointing away from the collision. The other links are slightly less stretched to conserve total length. No external work is done after launch. There is no special central link. See the [force, relaxation law and tests](SPALL.md).

At offset 0.25, dt = 1/32, the first gap opened at link 32 after **0.2622 nominal sound crossings**. Its excess width reached **2.1469 layer spacings**. That same gap remained open until the run ended at **3,000 crossings**. It oscillated before settling to **1.10915**. The maximum relative energy accounting error including Maxwell loss was 0.0064%. The exact equations restore traction if the faces approach again; the simulation never locks a link open.

The original 100-crossing test **failed**: all 16 admissible cases missed at least one condition, two further starts were outside the specified intact branch. At 2% and 0.045c, the last 50 crossings still spanned 0.570–1.629. O2b was frozen **after seeing that result**, extending the observation to 3,000 crossings without changing the material or the late-window gates. Time is measured in N reference spacings divided by c, not by tracking a signal through the gap.

| O2b | Paired runs | First opening, crossings | Final width | Max energy error |
|---|---:|---:|---:|---:|
| E=.02, A=.045 | 4/4 | .261–.266 | 1.10915 | .0244% |
| E=.04, A=.030 | 4/4 | .269–.276 | 2.38915 | .0099% |

Each row includes the original step, half step, and two new offsets at half step. No extra link opened in these eight runs. Neither packet alone, neither packet present, nor reversing one into compression opened anything. The same two amplitudes with zero initial mean extension never opened in the long comparison. The higher-amplitude .06c unstretched short screen did open, then reclosed. The [equal-energy controls](shatter/receipts/spall-matched.csv) on three further offsets opened only for the counterpropagating pair, not for co-moving packets with identical initial extension and energy, even after matching total momentum. This strengthens attribution of opening to the collision, not to energy alone.

## Why it stays and what falsifies a particle interpretation

Once a link separates its equilibrium work is k s², independent of further separation. The connected material on the rest of the periodic interval loses vibration through Maxwell relaxation. Its unstressed length then fixes the empty width to **NE−2s**, exactly the observed 1.10915 and 2.38915. This also explains why the unstretched system cannot settle in that state. This is a proposed microscopic geometry with a finite interaction range; the equations don't derive that range from the continuum. The equilibrium is insensitive to sign reversals of small disturbances as long as there is insufficient residual energy to close the gap. It is not independent of mass, prestress or box size.

The [confinement check](SPALL.md) gives an energy-based upper bound on departure from that static width. We sum residual energy directly because subtracting the separation work from the rounded total loses all significant digits at late times. This is a conditional mechanical bound on the continuation of a measured state, not nine-digit accuracy for the integration.

**Disturbance test.** At crossing 1,500, add a sinusoidal kick of peak speed .01c throughout the stack. [Both kick directions and both timesteps](shatter/receipts/spall-knock.csv) kept the original gap, with no new ones. Its width swung through roughly 0.70–1.52 and returned to 1.10913–1.10918 over the last 50 crossings. Injected work .00160; the residual-energy bound at the end is under .000019 spacing. This tests recovery, not just a long undisturbed trajectory.

## Reproduce on a compute host

From `proto/amtflow/shatter` in an isolated lane on tosh, C++17 and Python standard library:

```sh
g++ -std=c++17 -O3 spall.cpp -o spall
./spall > receipts/spall-screen.csv
./spall matched > receipts/spall-matched.csv
./spall knock > receipts/spall-knock.csv
python3 spall-run.py
python3 spall-replay.py
```

The [solver](shatter/spall.cpp) uses endpoint force half-kicks, half-drifts and exact local memory relaxation at fixed midpoint strain. [O2b](shatter/spall-run.py) saves raw traces locally on the compute host and SHA-256 in the [long receipt](shatter/receipts/spall-long.csv). [Replay extraction](shatter/spall-replay.py) checks stretch, energy and hashes before writing [sampled frames](shatter/receipts/spall-replay.json). Full traces have time, kinetic energy, elastic energy, accumulated loss then one (extension, velocity, memory) triple per layer. Trace stride is half a time unit until four crossings, then a quarter crossing. Pass marks use every integration step. The [original screen](shatter/receipts/spall-screen.csv) and [O2c](shatter/receipts/spall-matched.csv) have `control_or_miss` for failing the short stability gate even if `birth_N` records an opening. A negative `birth_N` means no opening; `bound=-1` means the conditional bound did not apply.
