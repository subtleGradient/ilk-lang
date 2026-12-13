# Independent C3 constitutive review

## Freeze · 2026-12-12

Target [C3](AST-CUBIC.md) at `d6fc23d`, both replacements, flat
`−+++`, `L_m=−e`, frozen memory and heat. OURS per the
[source distinctions](RELATIVITY.md). Exact algebra only: any nonzero
residual, failed strict inequality or undetected planted error reopens
the corresponding claim.

* Differentiate the full metric action along time, space and combined
paths using [SC-1 series machinery](shatter/sc1_cone_check.py). Test
unit density and both sides inside the stated interval, both masses,
cold and heated, relaxed and non-coaxial anisotropy, longitudinal,
transverse and oblique. Reject missing interaction inertia and wrong
stiffness. Check the all-ray inequalities separately and exhibit an
identity-response state with positive inertia but superluminal sound.
* Recover field work and pressure from the interaction, check both mixed
derivatives, pressure parity and invertibility, unit-density decoupling.
Reject missing cosines, pressure without energy subtraction and a
lower-power pump.
* Reconstruct proper onset and signed charge by field evolution and
current divergence. Check weak reversal for the compact drive. Reject
lab density, reversed charge and a zero seventh-moment control as evidence
for signed generation.

This tests local identities and sufficient bounds. The
[admission gate](../../.tasks/task-shatter-relativity.md) remains open:
no physical runs, reachability, constraint propagation or survival test.

## Verdict · no discrepancy in the frozen claims

The [exact checker](shatter/ast_cubic_check.py) passed **6/6** on cake
in 1.004 s. The bounded response has a field-independent frozen cone
margin. The identity response loses it even inside the density interval.
Neither conclusion says the dynamics preserve that interval.

### Metric action and cone

Put `D=[0|F]` and vary it by `t Fa [w|k nᵀ]`. In `DηDᵀ` the temporal
column contributes `−t²w² Fa aᵀFᵀ`. Thus the proper density has
`s′=skz`, `s″=−sw²|a|²` at zero: the spatial determinant is affine,
and the temporal term already has degree two. For `−H` this yields
`sw² H_s |a|² − s²k² H_ss z²`. Treating density as a spatial
determinant alone misses the entire first term.

The checker instead expands the full metric energy through degree two.
It used 24 states (cube roots `39/40,1,41/40`; both masses; heat
`0,1/7`; relaxed or label shear `F₁₂/s^(1/3)=1/2` with noncommuting
memory), four response corners and three polarizations on
`n=(2,1,2)/3`. Time, space and combined `(w,k)=(2,−3)` curvatures
agree, including the combined path after a joint oblique boost.
Omitting interaction inertia or halving nonzero added stiffness fails.

For all rays, set `X=|a|√(n·Bn)`. Positivity and `‖B‖≤T` give
`|a·Bn|≤√T X`. In the [base form](SC1-CONE.md), completing the
square in X costs `25αT/9` against `20αT/9`. Subtracting the maximum
`2/12+3/144` leaves at least `15197/19728` on `z²`; when `z=0`
the term `αX²` suffices. For the gap the trace cost is
`20/9+10/3+1−(4/3−1)=56/9` in units of `αT`, using the positive
base longitudinal coefficient. Deducting both interaction bounds,
including `(1/144+1/1728)/(11/12)` for inertia, leaves
`54649/1410552` in units of `s²|a|²`. These inequalities, rather
than ray sampling, cover the full response square. Conversely at
`s=(41/40)³`, relaxed and cold, identity `(φ,ψ)=(10,0)` gives
`Q_L>M_L>0` for **both** masses. Isotropy makes inertia scalar.

### Reciprocal work and signed probe

Differentiating `V_cell H(N/V_cell,U)` gives pressure with the
`−H` subtraction. Its field gradient obeys `p_U+H_U=s ∂s H_U`
for the interaction. Polarized jets recover `P′δ²,R′δ³` for the
mixed derivatives. In the [canonical stress](AST-CHARGE.md) the
gradient–Hessian terms cancel by Hessian symmetry, leaving
`(□U−V_U)·∂^νU=H_U·∂^νU`. The checker differentiates stress rows
with independent potential derivative slots and nonzero temporal
and spatial exchange. Reversing the material sign or retaining
identity sources at the tested sine phases fails.

At unit density the entire interaction jet through degree two vanishes
identically in U, so even background field gradients cannot restore
a linear pump. A quadratic density interaction fails this test.
The two volume-derived parity rows are `(1,3d²/4)` and `(2/3,1)`;
omitting `−H` fails, and the determinant exceeds `287/288`. This
recovers response values, not a unique phase.

### Charge sign

In the [drive notation](AST-CHARGE-DRIVE.md#a-compact-signed-drive)
use **actual** acceleration `a=εa₀` in C3's onset formula. Multiplying
the conserved lab density by `√(1−v²)` gives
`A=εd−ε²|a₀|²/2`; lab density alone fails at second order.
For `k=3,4`, the first field term is
`−A^k t^(2k+2)/[k(2k+1)(2k+2)]`. Smooth spatial derivatives preserve
time order, the radial potential gradient is proportional to each
component, and both response slopes start at one. The current therefore
has coefficient `(10−8)A⁷/(168·360)` at degree 17. Its derivative
agrees with the signed source at degree 16; reversing the current fails.

Disjoint support removes all cross terms in `∫d⁷`; changing variables
in the outer bump gives `R³ R⁻²¹=R⁻¹⁸`. Thus for sufficiently large
fixed R, `∫A⁷=ε⁷(∫b⁷−R⁻¹⁸∫h⁷+O(ε))` reverses sign for sufficiently
weak drives. Equal opposite constant cells cancel this leading weak
moment despite local charging. This is a moment control, not smooth
drive data. Reversal need not be exact at finite strength; take short
time at fixed nonzero ε under the drive's regularity assumptions.

Replay from root:

```sh
tools/ilk-remote --lane amt-cubic-check --no-merge cake -- nice -n 10 env OPENBLAS_NUM_THREADS=1 ilk-python -B proto/amtflow/shatter/ast_cubic_check.py -v
```
