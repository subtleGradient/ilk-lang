# Prereg: M05 Stage 3A h_rel roots on the ⁵⁶Ni core (⁵⁷Ni, ⁵⁷Cu, ⁵⁵Ni, ⁵⁵Co)

Ours. Committed **before** any M05 or Woods–Saxon root on the ⁵⁶Ni core was computed. The only
earlier ⁵⁶Ni-core quantity seen is the one exposed upstream (see Exposure). Task:
[task-nuclear-calc-odd-spins](../../../.tasks/task-nuclear-calc-odd-spins.md). Replay and
feasibility: [odd-spins-replay.md](odd-spins-replay.md).

This is a forecast for the model, scored against measured values that are public (AME2020,
NUBASE, ENSDF). Upstream M05 never computes these neighbours, so it is not blind in the
"unmeasured" sense: it is a model-unseen, publicly-evaluated test.

## Frozen code

| file | sha256 |
|---|---|
| upstream `trefoil_05_supernucleon_periodic_ladder.py` (03af72a, unmodified) | `f49585c12193a5d1c3b29949edcc0bf976c6e8d425407f8e97ee23587b0b94ff` |
| [`odd_spins.py`](../machines/odd_spins.py) | `ec22f8aac6ff74dcd1fd0a6295edda13157ffb5dfdf59362b516ff6cbe31ae00` |
| [`odd_spins_ws.py`](../machines/odd_spins_ws.py) | `2b7cfdf6f08541d6dc5be978adfce32787b8e74ce289b3bd453e1eeadb3ac89e` |
| [`odd_spins_data.py`](../machines/odd_spins_data.py) | `4d945c728cd6d8c9555b527e40a9b258e8324644c52e5fee7258d66e48f47529` |
| [`odd_spins_report.py`](../machines/odd_spins_report.py) (scoring) | `947bff7823925aa6b3f634f6526439b54760348b5fee0d561f49fd73e9892622` |

Run: `tools/ilk-remote cake --lane odd-spins -- ilk-python nuclear/theory/machines/odd_spins.py forecast nuclear/theory/results/odd-spins-forecast.json`,
then `python3 nuclear/theory/machines/odd_spins_report.py nuclear/theory/results/odd-spins-forecast.json --score`.
Results go in a separate commit from this prereg, and the score in a later commit.

## Method (model)

Each step uses M05's own function:

1. `SuperNucleonEngine(b_core=1.43)`
2. `run_stage2_macro_cores` (unmodified), giving the ⁵⁶Ni tournament winner (printed upstream as
   O_h FCC cage 6a+8a) and core_out
3. `build_core_quasiparticle_fields(eng, rc, 14, 2.68, is_proton)` on the default Z = N = 28 core,
   with the scale argument ignored once Stage 2A has run
4. `solve_quasiparticle_sturm_liouville` for every (ℓ, j) with ℓ ≤ 5

Masses and fields follow Stage 3A (M05:1384-1396), with the core energy E_LOCV4. The g.s. rule is
the one from #108 point 3:

- **particle:** root n_r = n_occ(ℓ, j), lowest over channels
- **hole:** root n_r = n_occ − 1, highest ε over occupied channels

n_occ is the standard N = Z = 28 filling through 0f7/2. The scored grid is the author's
(r_m = 18 fm, n_g = 320). Convergence is reported on (27, 480), (36, 640) and (18, 640).

## Comparator

Woods–Saxon "Universal" (Dudek et al., PRC 26, 1712 (1982); values from Schwierz et al.,
arXiv:0709.3525v1 Table III), with no refit and conventions as documented in `odd_spins_ws.py`
and checked in the replay. Same g.s. rule, same n_occ. h = 0.01 fm, box 25 fm. Seminole
(Schwierz Table V) was fitted to these very ⁵⁶Ni orbitals, so it is shown for reference and
never scored as the comparator.

## Observables and measured values (from our card snapshot)

| system | measured gs | ε(gs orbital) = −S | excited (lowest ENSDF level of that J^π) |
|---|---|---|---|
| ⁵⁷Ni (ν particle) | 3/2⁻ | −10.248 (−S_n ⁵⁷Ni) | 5/2⁻ 0.7685, 1/2⁻ 1.1126 (Bhat 1998) |
| ⁵⁷Cu (π particle) | 3/2⁻ | −0.690 (−S_p ⁵⁷Cu) | 5/2⁻ 1.028, 1/2⁻ 1.106 (Bhat 1998) |
| ⁵⁵Ni (ν hole) | 7/2⁻ | −16.643 (−S_n ⁵⁶Ni) | — |
| ⁵⁵Co (π hole) | 7/2⁻ | −7.167 (−S_p ⁵⁶Ni) | — |

These levels are the textbook s.p. proxies. Schwierz Table II lists the ⁵⁷Ni ones with
spectroscopic factors of 0.90 to 0.91. ⁵⁷Cu 0f5/2 and 1p1/2 are proton-unbound, held by the
Coulomb barrier.

## Score (frozen in `odd_spins_report.py --score`)

- **S (6 items):** g.s. J^π of ⁵⁷Ni, ⁵⁷Cu, ⁵⁵Ni and ⁵⁵Co, plus the ordering
  ε(1p3/2) < ε(0f5/2) < ε(1p1/2) in ⁵⁷Ni and in ⁵⁷Cu.
- **E1:** mean |ε_model − ε_meas| over the four measured-g.s. orbitals.
- **E2:** mean |Ex_model − Ex_meas| over Ex(0f5/2) and Ex(1p1/2) in ⁵⁷Ni and ⁵⁷Cu, with
  Ex_model = ε(orbital) − ε(1p3/2).
- **Box-limited roots:** a root that moves by more than 0.1 MeV from the 18 fm box to the 36 fm
  box (M05), or from 25 to 40 fm (WS), is flagged "box-limited". It is still scored at the
  scored grid.
- **Credit:** M05 earns credit only if **S_M05 ≥ S_WS and E1_M05 < E1_WS and E2_M05 < E2_WS**.
  If Universal scores 6/6 on S, the spin test is a tie at best, and only the energies can earn
  credit. The report will say so.
- **Reported, not scored:** S from the lowest root when the spin is wrong, the f splitting
  ε(0f5/2, particle) − ε(0f7/2, hole) (measured 7.16 ν, 7.50 π), r_rms, and the Seminole numbers.

## Exposure and data status (recorded before running)

- **⁵⁵Co energy is not blind.** The published 03af72a Stage 3B line gives dE(−2p, 0f7/2⁻²) =
  +25.95 MeV and E_2p^int = +0.022 MeV. Those imply ε(π0f7/2 hole, ⁵⁶Ni core) ≈ −12.99 MeV, though
  with the E_C3 core energy in the mass. We derived this while reading the code. It is 5.8 MeV
  deeper than the measured −7.167.
- **Correlated with ⁵⁷Ni.** Stage 3B's dE(+2n, 1p3/2²) = −32.34 MeV is on the ⁵⁴Fe core
  (Z = 26, N = 28), not the ⁵⁶Ni core, so it is not the ⁵⁷Ni root. It is correlated with it.
- **The comparator is not unseen either.** Schwierz Table IV reports Universal's RMS on the
  ⁵⁶Ni orbitals as 1.18 MeV (n) and 1.40 MeV (p). That is published, and we read it before
  this prereg.
- **Gap-loop split** ([holdout.py](../../gap-loop/holdout.py),
  [lockbox.py](../../gap-loop/lockbox.py), checked on 2026-12-07):

  | card | role | split | lockbox |
  |---|---|---|---|
  | nuc-28-29 (⁵⁷Ni) | particle system | dev | no |
  | nuc-29-28 (⁵⁷Cu) | particle system | dev | no |
  | nuc-27-28 (⁵⁵Co) | hole system | dev | no |
  | nuc-28-27 (⁵⁵Ni) | hole system | **holdout** | **lockbox** |
  | nuc-28-28 (⁵⁶Ni) | core; its S_n and S_p are the ⁵⁵Ni and ⁵⁵Co hole energies | **holdout** | **lockbox** |

  This is a model forecast, not a gap-loop fix. No fix is chosen from it, and lockbox status
  doesn't forbid it, but scoring compares against two lockbox cards. The orchestrator should
  log that in the gap-loop README's lockbox-openings section, which is not ours to edit.
  Among the replay cards, ³⁹Ca and ⁴⁰Ca are holdout and ⁴¹Sc is lockbox; all of them were
  already exposed upstream.
