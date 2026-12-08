# Conventional nuclear comparators

Use these tables as fixed references for later comparisons. The measured inputs come from the
[AME2020/NUBASE2020 card snapshot](../measured/README.md) and [source register](../measured/sources.csv),
the [ground-state atlas](../../../atlas/README.md), or the pinned ENSDF files below. A `card_id`
of `nuc-Z-N` uses the proton and neutron numbers. The calculated columns are conventional
model outputs; the liquid-drop refit columns are fitted, with each training roster identified.

From the worktree root, with Python and NumPy:

```sh
python3 -B nuclear/cards/data/comparators/alpha_decay.py
python3 -B nuclear/cards/data/comparators/liquid_drop.py
python3 -B nuclear/cards/data/comparators/woods_saxon.py
python3 -B nuclear/cards/data/comparators/beta_decay.py
```

The β builder downloads the three `ensdf_201201_{099,199,300}.zip` files from the
[NNDC December 2020 archive](https://www.nndc.bnl.gov/ensdfarchivals/distributions/dist20/).
Pass `--ensdf-dir DIR` to read those same ZIPs from disk. Either route checks the SHA-256
digests in the builder. [The branch CSV](beta_branches.csv.gz) is compressed with a fixed
timestamp and can be read with Python's `gzip.open(path, "rt")`.

## α partial half-lives

[`alpha_decay.csv`](alpha_decay.csv) contains 642 ground-state parents with observed NUBASE2020
α emission, a finite evaluated parent half-life, and a positive non-extrapolated AME2020 `Qα`
(ground-to-ground, from `rct1`). A measured positive lower bound or an `A=?` classification
establishes an observed branch; both leave the nominal partial half-life blank. Upper limits,
unobserved modes, and lifetime limits are excluded. Approximate entries and asymmetric
uncertainties retain their NUBASE flags. Isomers do not have independent `rct1` ground-to-ground
Q-values. The 627 numeric α partial half-lives are `T_total / (α % / 100)`.

- `Sobiczewski-Patyk-Cwiok-1989`: [Phys. Lett. B **224**, 1–4 (1989)](https://doi.org/10.1016/0370-2693(89)91038-1).
  `log10(Tα/s) = (1.66175 Z − 8.5166)/√Q − 0.20228 Z − 33.9069 + h`.
  `h = 0, 1.066, 0.772, 1.114` for even–even, even–odd, odd–even, odd–odd in `(Z,N)` order.
- `Royer-2000`: [J. Phys. G **26**, 1149–1170 (2000), Eqs. 18–21](https://doi.org/10.1088/0954-3899/26/8/305).
  `log10(Tα/s) = a + b A^(1/6)√Z + c Z/√Q`. Coefficients are in [the builder](alpha_decay.py);
  both formulae take parent `Z`, `A` and `Q` in MeV, without a separate angular-momentum term.
  The extrapolated values for very light α emitters such as ⁸Be are recorded as formula outputs;
  these fits were developed for α tunneling in heavier nuclei.

Spots: for ²¹²Po, evaluated `Qα = 8954.1948(1140) keV` and `Tα = 294.4(8) ns` give
Viola–Seaborg and Royer estimates of `−7.09668` and `−6.80317` in log-seconds
(evaluated `−6.53106`). Recomputing the older inputs from
[Royer 2010, Table 1](https://doi.org/10.1016/j.nuclphysa.2010.09.009) with the 2000 coefficients
gives 9.67–24.20 ms at 11.10–11.26 MeV for the odd–even row ²⁹³Ts, versus the published
9.7–24 ms; the odd–odd row ²⁹⁴Ts at 10.86–11.06 MeV gives 0.152–0.536 s versus 0.15–0.54 s.

## Spherical Woods–Saxon single-particle levels

[`woods_saxon.csv`](woods_saxon.csv) contains 499 roots around 11 NUBASE2020-observed cores,
one neutron or proton added or removed (44 core–neighbor pairs). Cores have both `Z` and `N`
in the conventional magic list `{2,8,20,28,50,82,126}`; the list is a roster rule, not a
claim that the closure survives at the ends of the chart. This includes unusual cases such
as ¹⁰He and ⁴⁸Ni as spherical extrapolations. Neighbor entries are computed regardless of
their NUBASE existence status.

`Dudek-1982-Universal-Schwierz-2007-table-III` uses
[Dudek et al., Phys. Rev. C **26**, 1712 (1982)](https://doi.org/10.1103/PhysRevC.26.1712) as
tabulated in [Schwierz, Wiedenhöver & Volya, arXiv:0709.3525v1, Table III](https://arxiv.org/abs/0709.3525v1).
[The existing Hamiltonian](../../../theory/machines/odd_spins_ws.py) is used unchanged. Its
bare kinetic mass, reduced spin–orbit mass, and proton Coulomb sphere conventions are
retained. The table uses a 30 fm box, a 0.01 fm mesh, and a NumPy tridiagonal eigensolver
based on bisection and Schur-complement eigenvalue counts. For particles it keeps the first
unoccupied radial root in every `(ℓ,j)` channel through `ℓ = 7`; for holes it keeps every
occupied root. The filled shells use conventional occupancy, extended above 28 in
[the builder](woods_saxon.py). Orbital indices count radial nodes from zero.

`epsilon_MeV` is relative to the species separation threshold, evaluated in the odd neighbor
for a particle and in the even core for a hole. Excitations subtract the lowest unoccupied
energy for particles and reverse the difference from the highest occupied energy for holes.
Only bound roots with a bound reference get excitations or a `model_ground` label.
The 245 positive roots (`root_kind=box`) are numerics of the finite box, with no resonance
assignment.

Spots against Schwierz et al. Tables II and IV, using [the existing fixture rows](../../../theory/machines/odd_spins_wscheck.py)
(RMS in MeV): ⁴⁰Ca neutrons 1.516 versus 1.68 published; ²⁰⁸Pb neutrons 0.358 versus
0.37, protons 0.444 versus 0.43. These differences were already present with the existing
potential conventions and SciPy solver. The ⁴¹Ca `0f7/2` and ²⁰⁹Pb `1g9/2` levels shift by
0.037 and 0.064 keV, respectively, when the mesh is halved; both match at the reported
precision when the box grows to 50 fm. A positive ²⁰⁹Bi `2d3/2` box root moves from
6.274 to 3.463 MeV.

## Liquid-drop masses

[`liquid_drop.csv`](liquid_drop.csv) contains binding energies and neutral-atom mass excesses
in MeV for 3,555 chart identities with `A ≥ 2` and `0 < Z < A`, including estimated/unavailable
AME masses. The reference columns and H out-of-fold columns are populated for the 2,548
non-extrapolated AME masses. The reported AME uncertainty column is the **atomic mass**
uncertainty converted into binding-energy units; it does not include the hydrogen/neutron
reference-mass covariance. The neutral mass excess subtracts the calculated binding from
`Z ME(¹H) + N ME(n)`.

`Geant4-11.2.0-analytic` is the published fixed
[`G4NucleiProperties::BindingEnergy` fallback](https://github.com/Geant4/geant4/blob/v11.2.0/source/particles/management/src/G4NucleiProperties.cc)
(the Geant4 dispatcher can use different tables). It matches [the atlas control](../../../atlas/binding/control/binding-v1.json).
`block-bond-AME2020-refit` is the original unweighted five-term fit from
[the block-bond benchmark](../../../theory/results/block-bond.md), replayed with the same
rosters: all measured, opposite H fold (SHA-256 first byte mod 2 of card ID), and R trained
only on `A ≤ 40`. Use [`liquid_drop_fits.json`](liquid_drop_fits.json) for the actual coefficients,
sample sizes and RMSs. Use the all-measured refit as an in-sample baseline or for forecasts
beyond AME2020; use the H column to reproduce the legacy cross-fold result.

Spots: the direct ¹²C `mass_1` binding is 7.6801446 MeV/nucleon and the
[atlas control](../../../atlas/binding/control/results/chart.csv) gives 7.5175480;
the regenerated ¹²C row has 92.161735 and 90.210576 MeV total. On the legacy roster the fixed,
H out-of-fold, fixed `A > 40` and R test RMSs are 14.60982, 3.65327, 15.15958 and 54.93933 MeV;
these round to the published repository results 14.6, 3.7, 15.2 and 54.9 MeV.

## β continuum phase space

[`beta_ground_endpoints.csv`](beta_ground_endpoints.csv) contains 1,824 positive endpoints
(962 β⁻ and 862 β⁺) using non-extrapolated AME2020 `Qβ−` and `QEC` for parents with
observed NUBASE β modes. Delayed particle modes imply β feeding in the intermediate isobar.
NUBASE `B+` can include electron capture; this table contains its *energetically possible*
positron endpoint, which does not establish a measured ground-state branch. For observed
branch entries, use [`beta_branches.csv.gz`](beta_branches.csv.gz): 18,019 individual
ENSDF-201201 B/E records with a positive tabulated β intensity and resolved endpoint, including
isomeric parents and excited daughters. Excluded are unresolvable endpoints, pure EC records,
upper limits, predicted feedings, and datasets with multiple ambiguous parent records.
Questionable feedings keep `ensdf_quality_flag=?`. `source_record` is the 1-based line in the
original member of the archive. Intensity and its uncertainty are printed **as evaluated**,
possibly relative to the ENSDF normalization records. Different decay evaluations can cover
the same parent and level; do not sum those rows.

Kinetic endpoints are `Qβ− + E_parent − E_daughter` for electrons and
`QEC + E_parent − E_daughter − 2 m_e c²` for positrons. ENSDF's directly quoted B endpoint
or E transition energy takes precedence when available. `[f_endpoint_minus_unc, f_endpoint_plus_unc]`
uses the endpoint uncertainty alone (quadrature for independent printed energy errors).

`Hayen-et-al-2018-eq6` uses the relativistic point-charge `F₀` of
[Hayen et al., Rev. Mod. Phys. **90**, 015008 (2018), Eq. 6](https://arxiv.org/abs/1709.07530v2)
at `R = 1.2 A^(1/3) fm`. Integrate `p W (W₀−W)² F₀` over `1 ≤ W ≤ W₀` in electron-mass
units, using the **daughter** charge with positive sign for β⁻ and negative for β⁺. The resulting
dimensionless `f` is an allowed, continuum-only approximation: it omits EC, forbidden shape
factors, screening/exchange, finite-size corrections beyond the radius in `F₀`, radiative
corrections and recoil. For any endpoint absent from the tables, call
`allowed_f(kinetic_endpoint_keV, daughter_Z, A, "-" or "+")` in [the builder](beta_decay.py).

For a compatible `log ft`, the partial half-life in seconds is `10^(log ft) / f`; for allowed
strengths it is `K / (f [B_F + (g_A/g_V)² B_GT])` in the corresponding `K` convention.
To obtain the total half-life, sum inverse partial half-lives across distinct branches/modes.
ENSDF's positron `log ft` may include EC and forbidden tables use different `f` definitions;
do not combine those directly with this continuum-only baseline.

Spots from the frozen IAEA LiveChart evaluations for
[¹²B](../reference/iaea-decay_rads-12b-bm.csv) and [¹¹C](../reference/iaea-decay_rads-11c-bp.csv):
combining published `log ft`, absolute β branch fraction and parent half-life gives the
indicated `f` below (uncertainties propagated as independent for display; their correlations
are not supplied). ENSDF uses [Gove–Martin (1971)](https://doi.org/10.1016/S0092-640X(71)80026-8);
small differences from a bare `F₀` integral are expected.

| Branch | Evaluated-data implied continuum `f` | Calculated `f` |
| --- | ---: | ---: |
| ¹²B β⁻ → ¹²C ground, `log ft = 4.0617(5)` | 560,442 ± 866 | 565,001 |
| ¹²B β⁻ → ¹²C at 4439.82(31) keV, `log ft = 5.143(7)` | 81,333 ± 1,853 | 81,727 |
| ¹¹C β⁺ → ¹¹B ground, `log ft (EC + β⁺) = 3.5921(19)` and β⁺ fraction 99.7669(25)% | 3.1921 ± 0.0141 | 3.1869 |

## Range of validity (added 2026-12-07 after the chart-wide α test)

The Viola–Seaborg column uses the Sobiczewski–Patyk–Ćwiok (1989) parameter set, which was
fitted to heavy emitters (Z ≥ 84). Below that range it extrapolates badly: even–even rms is
1.65 dex at Z = 52–83 and 24.8 dex for ⁸Be, against 0.65 at Z ≥ 84. **Any test that beats this
column must also beat it within Z ≥ 84, and must beat Royer.** Beating only the extrapolated region
is a weak-baseline win, not evidence. See [alpha-chartwide](../../../theory/results/alpha-chartwide.md)
and the gates note.
