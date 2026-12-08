# ᴬX (Z = ‹Z›, N = ‹N›): measured record and theory slots

Template for one paper per nuclide, as requested by Binyamin on
[#112](https://github.com/lilalittle/asymmetric-tensor/issues/112). First instance: [¹¹C](c11.md).
How to fill the measured half automatically: [README](README.md#generate-a-paper-for-another-nuclide).

Each section below gives a short guide in *italics*, then the table to fill. Keep tables compact and every
number traceable.

**Tags (one on every number).**

| Tag | Meaning | Must also name |
|---|---|---|
| `measured` | a single experiment, quoted directly | paper, year, 1σ uncertainty |
| `evaluated` | an evaluation of measurements (AME2020, NUBASE2020, ENSDF), no theory input | evaluation, edition or cut-off, 1σ |
| `computed (ours: arithmetic)` | one line of arithmetic on evaluated numbers | the formula, in the row |
| `computed` | a theory calculation that used no measured value of the same quantity on this nuclide | who, code and function, upstream commit, convergence |
| `computed-then-tuned` | a calculation with any parameter fitted to data on this nuclide | as `computed`, plus which data were fitted |
| `conventional` | a standard-physics model value (shell model, mass model) | model, citation |

> **Theory cells are filled only from results files committed in this repo**, with tag, pin, file and verdict
> (§8.2). Replays, our variants and preregistered tests stay labelled as such. Never fill one from a guess or an
> uncommitted run. Write `slot` in an empty theory cell.

## 1. Architecture

*Block content (e.g. 2α ⊕ h) as proposed by the theory's author, with the source. The 3D picture comes from
[`cards/viz/`](../cards/viz/README.md) if it has a configuration for this nuclide; otherwise it is a theory
slot and the run supplies block positions and orientations. List every boundary block this nuclide
references (⁴He, ³He, ³H, d, …), linking each block's own dossier, so heavier papers can point at them. Add
the breakup threshold into the proposed blocks.*

**Picture:** ‹viewer id or THEORY SLOT›

| Block | Nuclide | Card | Viewer id | Mass excess (keV) | Tag, source |
|---|---|---|---|---|---|

Breakup threshold into the blocks: ‹value› (computed (ours: arithmetic), Σ ME(blocks) − ME, AME2020).

## 2. Ground state

*Jπ, isospin, mass excess, atomic mass, B/A, moments, charge radius, abundance, discovery year. If two
evaluations differ, give both rows.*

| Quantity | Value | Tag, source |
|---|---|---|

## 3. Thresholds and Q values

*S_n, S_p, S_α, S_2n, S_2p and the positive Q values. Name the lowest particle threshold: it splits the level
scheme into γ-decaying and particle-unbound states.*

| Channel | Energy (keV) | Tag, source |
|---|---|---|

## 4. Decay: parents, modes, daughters

### 4.1 Parents

*States whose decay ends on this nuclide (scan every NUBASE2020 row's decay modes), with mode and branch. If
there are none, say so, and list the isobaric neighbours and where they actually decay. Link each nuclide's
dossier, or write "no dossier yet".*

| Parent state | T½ | Mode | Branch (%) |
|---|---|---|---|

### 4.2 Half-life and branching per mode

*T½ from every evaluation, each decay mode with its branch and final level, partial half-lives (T½ /
branch, tagged as our arithmetic), log ft.*

| Quantity | Value | Tag, source |
|---|---|---|

### 4.3 Daughters

*Each daughter with Jπ, T½ and the levels the decay can reach given Q.*

| Daughter | Card | Jπ | T½ | First excited level | Tag, source |
|---|---|---|---|---|---|

## 5. Emitted radiation

*Every emitted particle and photon with energy and intensity per decay: β± (mean, endpoint), neutrinos, ε
lines, α, p, γ (including 511 keV annihilation), conversion electrons, X-rays. Source: IAEA LiveChart
`decay_rads`, one saved CSV per radiation type. Say explicitly when a type has no data.*

| Radiation | Energy (keV) | Intensity (% per decay) | Tag, source |
|---|---|---|---|

## 6. Level scheme

*ENSDF adopted levels and γ transitions, with the evaluation cut-off and authors. Theory columns sit next to
the measured ones.*

### 6.1 Levels below the lowest particle threshold

| # | E (keV) | Jπ | T½ | Theory E (keV) | Theory Jπ |
|---|---|---|---|---|---|

### 6.2 γ transitions

*Iγ relative within each initial level; multipolarity; B(λ) in W.u. Mark any final level we inferred.*

| Initial E (keV), Jπ | Eγ (keV) | Iγ (rel.) | Final E (keV), Jπ | Mult. | B (W.u.) | Theory B |
|---|---|---|---|---|---|---|

### 6.3 Particle-unbound levels

*Widths or lifetimes, and the decay channels with branches (α, p, n, ³He, γ).*

| # | E (keV) | Jπ | T | T½ or Γ | Decay | Theory E, Jπ, Γ |
|---|---|---|---|---|---|---|

## 7. Intermediate states the standard tables omit

*Theory slot: states the theory predicts that ENSDF does not list (cluster or hinge configurations,
transition states), each with E, Jπ, structure, decay channel and the nearest ENSDF level. Measured side:
ENSDF levels with missing energy uncertainty, Jπ or decay data, where a theory assignment would help.*

| # | E (keV) | Missing |
|---|---|---|

## 8. Measured vs theory vs conventional

*One row per comparable number. Δ = theory − measured. The conventional column holds a cited model value
(shell model for levels and moments, mass models for masses); write "not yet cited" rather than leave it
ambiguous.*

| Quantity | Measured | Theory | Δ | Conventional comparator |
|---|---|---|---|---|

## 9. What the theory run must supply

*The exact list of numbers the run fills, and which section each one fills. Each number arrives with upstream
commit, script and function, grid/box convergence, and any parameter fitted to data on this nuclide.*

| # | Quantity | Fills |
|---|---|---|

## 10. Data notes

*Conflicts between evaluations, missing values, API quirks, and any claim in the request that the data do not
support.*

## 11. Sources

*Every evaluation, API endpoint and paper used, with edition, cut-off or fetch date.*
