You are side A (astra-A); the other side is astra-B.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-configuration-survey.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# Which bounded configuration space can we explore from physical laws first?

The object is not to reproduce a paper. We want to know what arrangements
are allowed, which persist when disturbed, and their properties and behavior.
Choose a first broad but cheap generative survey within atomic physics or
benign low-energy structure. Compare at least two plausible families (e.g.
bound electronic configurations in fields or coupled oscillations around
putative equilibria). A new derivation or implementation is welcome. Prior:
a family where the full energy functional or evolution law can be identified,
with a known analytic limit and a tunable perturbation, will teach more per
minute than another fit to isolated catalogue rows. Do not just impose a
preferred configuration and then claim it emerged.

Trace what the pinned continuum/asymmetric-metric theory actually supplies
(term, equation, invariant or dynamics); distinguish a new bridge assumption,
a genuinely model-specific term, and known physics written differently.
Specify coordinates, control parameters, constraints and boundaries; what
counts as distinct; where missing degrees of freedom could reverse a result;
stability relative to which disturbance/time scale; one observable
response, a conventional comparator, positive and negative controls, method,
inputs and numerical tolerance *before* any comparisons. Prefer a finite
one-CPU stdlib grid and quick first plot. Observations, if available, check
the map rather than select its rows. Do not claim metastable lifetimes from
local curvature. No weapons, energetic device or operational applications.
No real comparisons in this debate. If no complete upstream dynamical law
is available, propose the most informative explicitly conditional calculation
and identify the missing equation; don't treat missing code as missing physics.



===== CONTEXT FILE repos/asymmetric-tensor/README.md =====
# asymmetric-tensor

Lean 4 research companion to **The Asymmetric Metric-Tensor and the
Thermodynamic Equation of State**, by Binyamin Tsadik Bair-Mosheh.

The current implementation is the author's **v5.9 formalization**, organized into
nine topic modules. It contains real 4×4 matrix algebra, Clebsch-gradient exterior
products, fixed-chart field operators, Lorentzian contraction identities, and
conditional statements motivated by the manuscript. Physical names and section
headings do not establish full manuscript coverage or empirical validity.

## Author updates versus the verified library

Binyamin can freely edit the current single-file draft at
[`AsymmetricTensor/Asymmetric Tensor v5.9.lean`](AsymmetricTensor/Asymmetric%20Tensor%20v5.9.lean).
Versioned author uploads have separate **advisory compiler diagnostics** and do
not alter the stable library or its strict proof checks. A green stable check
means the integrated library at that revision passed, not that an uploaded draft has
been accepted. The root `AsymmetricTensor.lean` remains the stable import umbrella.
See [the authoring lane and promotion rules](CONTRIBUTING.md#binyamins-single-file-authoring-lane).

## What is implemented?

Use the [current API and regression coverage report](docs/regression-coverage.md),
[module map](docs/modules.md), and [verification contract](docs/verification.md)
for this revision. The public entry point remains `import AsymmetricTensor`, but
v5.7 changes the v5.0 dimensional and dynamic-field APIs. See the
[v5.9 integration and source record](docs/v5.9-integration.md).

- `matrix_decomposition` splits any real 4×4 matrix into symmetric and
  antisymmetric parts. `U_hat` now takes two four-component Clebsch gradients;
  `omega_clebsch_2form` constructs their exterior wedge.
- v5.8 adds explicit eta-raising, boost-residual, Frobenius/Lorentzian,
  nonzero-domain and pointwise connection bridges. Their hypotheses and
  interpretation limits are recorded in the integration report; no broad
  scientific issue is closed by these additions.
- v5.9 adds the general three-dimensional determinant with its `(E · B)²`
  term, cleared polynomial and conditional volume criterion. This is not a
  Born–Infeld action, field normalization, finite self-energy or universal cutoff.
  Its optical antiderivative theorem composes two supplied derivative facts;
  the derivative conclusion is unscaled, not a finite-path integral or delay law.
  The base-10 magnitude theorem adds an explicit natural-log conversion as its
  second conjunct; positivity moves from `.2` to `.2.2`.
- `lie_derivative` includes transport and both covariant-index terms in a fixed
  chart. `is_translationally_symmetric` accepts an arbitrary vector field in this
  version; its name does not restrict that field to a constant translation.
- `lorentzian_contract` and `lorentzian_action_separation` give explicit
  background-Minkowski contraction algebra. They do not construct or vary an
  action integral.
- `covariant_conservation` is a theorem about the selected `U_hat_dynamic`.
  `DynamicClebschFields` bundles fields with a conservation condition; a
  homogeneous vacuum witnesses that this structure is inhabited, and opaque
  `dyn_state` supplies the active configuration. This does not prove conservation
  for arbitrary fields or establish a nontrivial physical solution. Conditional
  momentum identities still take continuity, product-rule, balance, or
  constitutive relations as hypotheses.
- `UnitDim` uses the integer exponents `K`, `Omega`, and `E` in place of
  `L`, `V`, and `S`. The Schwinger eigenvector bridge requires explicit zero slip
  and axial alignment; the four-effects optical theorem distinguishes
  pressure-only refraction from the combined-admittance tensor.
- `refractive_index_substitution` is pointwise optical algebra. The finite-path
  integral and strict optical-delay APIs from the older repair are absent.
  `optical_path_retardation` instead assumes an average index greater than one
  and a distance-product relation. `log10` and `magnitude_anomaly_log10_pos`
  provide a base-10 magnitude identity and strict positivity under explicit
  distance, redshift, and modulus hypotheses; the older natural-log identities
  remain alongside them.
- `interaction_hierarchy_em` returns the unscaled `α²` force expression, the
  scaled `α³` expression, and the unscaled `α⁴` strong-force ratio, given the
  radius formulas and nonzero mass and coupling. The scaled `α⁵` ratio is
  checked separately in test-local regressions. These are algebraic consequences
  of the stated formulas, not independent validation of the physical model.

Section 16 no longer contains the ten old `h_target` premises. Its replacement
statements prove particular algebraic conclusions, often under explicit physical
or constitutive assumptions. Removing `h_target` does not establish the broader
physical claims suggested by their names.

### Historical material

The [v9 equation ledger](docs/equation-coverage.md) and
[declaration audit](docs/declaration-audit.json) preserve the reviewed #9/#33
source and dependency snapshot. Their 240-declaration audit and equation labels
are historical evidence; a current-source equation mapping remains open.
Validate that archive with `python3 scripts/equation_ledger.py --check --historical`
(requires Poppler `pdftotext`). This is separate from the current proof audit.

The older [status map](docs/formalization-status.md),
[conservation](docs/conservation.md), [Lie derivative](docs/lie-derivative.md),
[action](docs/lorentzian-action.md), [optical-path](docs/optical-path.md), and
[force-hierarchy](docs/force-hierarchy.md) notes retain earlier API descriptions
and validation records. Read them as historical documentation, alongside the
[current coverage differences](docs/regression-coverage.md), rather than as
contracts for v5.9. The seven archived Lean test files are preserved but are not
executed by the current aggregate verifier.

## Building the committed version

Requires Git, Bash, Python 3, and [elan](https://lean-lang.org/install/), with
`lake` on your `PATH`. Run the following from a new project directory:

```sh
git clone https://github.com/lilalittle/asymmetric-tensor.git
cd asymmetric-tensor
lake exe cache get       # fetch the prebuilt Mathlib dependencies
./scripts/verify.sh      # build, audit, and run regression checks
git diff --exit-code -- lean-toolchain lakefile.toml lake-manifest.json
```

Elan selects Lean 4.35.0 from `lean-toolchain`, installing it if needed.
`lake-manifest.json` records the exact dependency commits; `lakefile.toml`
also pins Mathlib to `aa35a481e5f0cdb3b04a899ead15d6ca7305a624`.
Lake fetches missing dependencies at those recorded revisions. The cache
command avoids compiling Mathlib from source; let it finish successfully
before running the verification script. The final command should
produce no diff and exit successfully: normal setup must not change the
committed toolchain or dependency selection.

Do not run `lake update` for normal reproduction. It is an upgrade operation
that can rewrite the manifest and toolchain. Keep the committed manifest
rather than deleting or regenerating it to troubleshoot a cache download.

### Intentional dependency upgrades

In a separate branch, choose the desired Mathlib commit and change its `rev`
in `lakefile.toml`. Then run:

```sh
lake update mathlib
lake exe cache get
lake build AsymmetricTensor
git diff -- lean-toolchain lakefile.toml lake-manifest.json
```

`lake update mathlib` resolves the selected revision and its dependencies,
and may update `lean-toolchain` to match. Review every dependency/toolchain
change and resolve any build failures before committing the new selection.
For the update behavior, see the
[Lake manual](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/).

## Verification and scope

The [Lean proof-audit workflow](.github/workflows/lean_action_ci.yml) runs the
aggregate verifier on pushes and pull requests. It builds the library and audit
support, executes all top-level `tests/*.lean`, checks production proof completeness
and exact declared axioms, checks selected theorem dependencies, and exercises
failure mutations. Warnings remain visible and nonfatal; elaboration errors and
transitive `sorryAx` dependencies fail independently.

The v5.9 source declares no custom axioms or `sorry`/`admit` holes. The
three physical constants remain irreducible noncomputable definitions with
proved positivity bounds. Eight scalar-field definitions now project from the
witness-backed opaque `dyn_state`. The strict declared and transitive custom-axiom
policies are empty; the ordinary logical axioms `propext`, `Classical.choice`,
and `Quot.sound` remain permitted. These checks do not establish empirical
validity or a universal-field conservation law.

The [v5.9 integration record](docs/v5.9-integration.md) identifies the exact
author source, approved changes and current validation status. The aggregate
also builds an independent monolithic reference and compares source tokens,
docstrings and elaborated APIs, including structures, constructors, projections and instances. Reference fidelity and intentional migration from stable v5.8 are separate
checks. Local Lean was unavailable during preparation; hosted results must be
recorded for the exact candidate before claiming verification. Historical green
runs do not certify this candidate.

`lake build` alone does not run the regression suite. For a focused iteration
after building, run `lake env lean tests/V45FieldCalculus.lean`,
`lake env lean tests/V45MatrixAction.lean`, or
`lake env lean tests/V45OpticsForces.lean` as appropriate. Use the aggregate
verifier before reporting a complete local pass.

## Contributing and API navigation

Start with [the contributor guide](CONTRIBUTING.md) and the current test files it
links. Keep scientific assumptions, test-local recovered properties, production
APIs, and outstanding analytical work distinct. The older
[formalization roadmap](docs/formalization-roadmap.md) is a revision-pinned
planning record; recheck current source and upstream work before adopting a task.

## License

The Lean software is licensed under **Apache-2.0** — see [`LICENSE`](LICENSE).
The published manuscripts in `papers/` are licensed under **CC-BY-4.0** — see
[`papers/LICENSE`](papers/LICENSE). Copyright 2026 Binyamin Tsadik Bair-Mosheh.
These are separate licenses for separate artifacts; the manuscript's license
does not replace the software license.

## Citation

`CITATION.cff` describes the **Lean software** at the top level, with its repository
URL and Apache-2.0 license. Its `preferred-citation` describes the **manuscript**:
the DOI, v9 version, September 25, 2026 date, and CC-BY-4.0 license in that section
belong to the paper. The manuscript metadata and abstract retain the provenance
of the original Zenodo citation export, available in this repository's git history.

To cite the manuscript currently included in this checkout:

> Binyamin Tsadik Bair-Mosheh (2026). *Formalization of the Asymmetric Metric-Tensor
> and the Thermodynamic Equation of State* (v9). Zenodo.
> https://doi.org/10.5281/zenodo.22953897

If you use or discuss the Lean implementation, also cite the software revision:

> Binyamin Tsadik Bair-Mosheh. *asymmetric-tensor: Lean 4 companion to the Asymmetric
> Metric-Tensor manuscript* [Software]. https://github.com/lilalittle/asymmetric-tensor,
> commit FULL_COMMIT_SHA.

Replace `FULL_COMMIT_SHA` with the full output of `git rev-parse HEAD` in the
checkout you used, and link to
`https://github.com/lilalittle/asymmetric-tensor/tree/FULL_COMMIT_SHA` with that same
SHA. Describe any uncommitted changes separately. If you use a different paper
version, cite its version-specific DOI from the table below. A paper version and a
software revision need not match.

No software DOI or archived software release is claimed here. The manuscript DOI
identifies the paper; it is not evidence that a particular software revision was
archived.

## Published versions

The author's published manuscripts (Zenodo, CC-BY-4.0). The latest version is always at `papers/asymmetric-metric-tensor.pdf`; each published version replaced the previous one, so older versions are recoverable from this repo's git history:

| Version | Published | Zenodo record |
|---|---|---|
| v0 | 2026-07-12 | [zenodo.21321265](https://doi.org/10.5281/zenodo.21321265) |
| v1 | 2026-07-13 | [zenodo.21339079](https://doi.org/10.5281/zenodo.21339079) |
| v2 | 2026-07-20 | [zenodo.21455277](https://doi.org/10.5281/zenodo.21455277) |
| v3 | 2026-07-23 | [zenodo.21505034](https://doi.org/10.5281/zenodo.21505034) |
| v4 | 2026-08-03 | [zenodo.21780517](https://doi.org/10.5281/zenodo.21780517) |
| v5 | 2026-08-31 | [zenodo.22212278](https://doi.org/10.5281/zenodo.22212278) |
| v6 | 2026-09-09 | [zenodo.22675546](https://doi.org/10.5281/zenodo.22675546) |
| v7 | 2026-09-17 | [zenodo.22813082](https://doi.org/10.5281/zenodo.22813082) |
| v8 | 2026-09-19 | [zenodo.22847830](https://doi.org/10.5281/zenodo.22847830) |
| v9 | 2026-09-25 | [zenodo.22953897](https://doi.org/10.5281/zenodo.22953897) |
| v10 | 2026-10-19 | [zenodo.23472554](https://doi.org/10.5281/zenodo.23472554) |

All versions live at the concept DOI: https://doi.org/10.5281/zenodo.21321264

Copyright Binyamin Tsadik Bair-Mosheh — [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/).



===== OTHER SIDE'S PLAN =====
**Survey two permanent electric dipoles at fixed separation in a tunable uniform field.** The output would be a map of *all stationary orientations* in a specified plane, their energies, and their response to a small angular kick. I prefer this to a first survey of hydrogen in a static electric field: hydrogen has an excellent zero-field limit, but a finite box discretizes the escape channel and can make a Stark resonance look bound. The dipole problem has a compact configuration space without an artificial wall. One can count solutions independently of how easily a minimizer finds them.

**What comes from the pin.** The [import record](../../../../../.tasks/task-nuclear-asymmetric-tensor-updates.md) identifies upstream [Bair-Mosheh, `d2bda8d83b861568d0b79c8ab5d3c7d25769c766`](https://github.com/lilalittle/asymmetric-tensor/tree/d2bda8d83b861568d0b79c8ab5d3c7d25769c766). In the stable v5.9 [`MatrixAlgebra.lean`](../../../../../repos/asymmetric-tensor/AsymmetricTensor/MatrixAlgebra.lean), lines 94–101 construct \(d\lambda\wedge d\beta\). The wedge is standard mathematics. Its placement as signed \(\alpha t_p\Omega_k\) spatial entries of `U_hat` (lines 212–228) is a **specific model choice**. Neither operation gives the torque on a dipole. In [`FieldCalculus.lean`](../../../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean), `DynamicClebschFields` carries a conservation condition and `dyn_state` selects a state; conservation is not a constitutive relation for two rotors. The pinned [preprint](../../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex) describes a force proportional to \(A_{\mu\nu}v^\nu\), which by itself specifies neither permanent polarization nor a static orientation energy.

A **new bridge assumption** would identify a localized continuum configuration with a rigid body carrying a permanent moment \(p\,u\). To go beyond conventional electrostatics we would need a normalized matter–field coupling and source/boundary prescription yielding the two-body torque as a function of both orientations and the applied field. I did not identify that law for these objects. This is not a claim that physics is missing because code is missing. **Run the conventional conditional calculation**, not a guessed correction proportional to an antisymmetric matrix entry. No finding below would validate `U_hat`.

**Freeze the problem.** In vacuum put two labeled centers on the \(x\)-axis a distance \(R\) apart. Each body has the same fixed dipole magnitude \(p\), planar moment of inertia \(I\), and orientation \(u_i=(\cos q_i,\sin q_i)\); both angles are free and periodic. Assume object size negligible relative to \(R\), classical rotation, no induced polarization, dissipation or thermal noise. In energy units \(C=p^2/(4\pi\epsilon_0R^3)\), time units \(\sqrt{I/C}\), and field coordinates \(h=p\mathbf E/C\), the complete assumed law is
\[
H=\tfrac12(\dot q_1^2+\dot q_2^2)+V,\qquad
V=u_1^TDu_2-h\cdot(u_1+u_2),\quad D=\mathrm{diag}(-2,1),\qquad
\ddot q=-\nabla V .
\]
The matrix follows from the electrostatic point-dipole interaction, not from the asymmetric metric. Survey \(h_x,h_y=0,1/8,\ldots,3\) independently; reflections cover the other quadrants. Count ordered angle pairs modulo \(2\pi\); record site-exchange partners and degeneracies rather than merging equal-energy arrangements. No parallelism, symmetry of the solution, or candidate motif is imposed.

**Enumerate rather than seed.** At fixed \(q_1\), put \(w=Du_1-h\). Vanishing torque at site 2 requires \(u_2=s w/|w|\), \(s=\pm1\), when \(w\ne0\). This keeps maxima and saddles as well as minima. With \(a=-h\cdot u'_1,\ b=w\cdot Du'_1\), the remaining equation is \(a+s b/|w|=0\). Substitute \(t=\tan(q_1/2)\), clear denominators in \(a^2|w|^2-b^2\), and isolate every distinct real root of the square-free numerator using rational Sturm counts and bisection (`fractions.Fraction`). Test \(q_1=\pi\) separately; filter both signs against the original torques. For \(w=0\), solve \((Du'_1)\cdot u_2=h\cdot u'_1\) on the unit circle directly. Do not divide away this exceptional case. Preserve root IDs; unresolved close branches are not one solution.

**Stability and response.** For each root store \(V\) and both eigenvalues of its angular Hessian \(K\). Strict minima resist sufficiently small position **and** velocity disturbances by energy conservation in this isolated model. A negative eigenvalue gives a growing linear mode with e-fold time \(1/\sqrt{-\lambda}\) in the stated units. At minima report the lower small-kick oscillation frequency \(\sqrt{\lambda_{\min}}\); a softening mode is an observable response to changing the field. Near-zero modes are unresolved by this test, not evidence for a lifetime. As a cheap check on confinement, also allow infinitesimal tilts out of plane: the extra Hessian block has diagonal \(-u_i\cdot(Du_j-h)\), \(j\ne i\), and off-diagonal \(+1\). Flag every planar minimum with a negative tilt mode. Translational release, quantum rotation or induced moments require a different energy.

**Cheapest first step and stop rules.** Proposed command: `python3 surveys/dipole_pair.py --controls`, before implementing the full grid. At \(h=0\) both dipoles along \(+x\) must have \(V=-2\) and squared frequencies \(1,3\); reversing just one gives \(V=+2\) and two negative curvatures. These positive and negative controls test the sign of the interaction and the ability to retain an unstable orientation. As a conventional independent comparator on the transverse-field slice, equal canted angles obey \(\sin q=h_y/3\) at \(h_x=0\); require that branch where it exists, **not** that it exhaust the slice.

Then `python3 surveys/dipole_pair.py --grid --csv map.csv --svg map.svg` on one CPU, stdlib only. First plot: number of planar minima per field cell, hatching unresolved cells. Require angular isolation widths below \(10^{-11}\) rad, both torque residuals below \(10^{-9}\), analytic control energies and curvatures within \(10^{-8}\), and label \(|\lambda|<10^{-7}\) marginal. At every nondegenerate cell require minima plus maxima minus saddles to equal zero (torus index check); the identity alone does not certify completeness, so retain the polynomial root counts. A missing control branch or failed index check rejects the enumeration. Cap the pilot at five CPU minutes; if exceeded, report timing and unfinished cells rather than silently substituting a multistart search. No catalogue inputs, fitted constants, measurements, or real comparisons are needed or used in this proposal.

VERDICT: PROPOSAL