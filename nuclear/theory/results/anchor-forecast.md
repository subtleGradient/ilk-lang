# Heavy closed-shell anchor forecast

**No chart-wide follow-up.** The primary failed both fully scored size panels: the Ca shift
is −0.19687 fm² against +0.001 fm², and the ⁴⁸Ca and ²⁰⁸Pb skin pulls are +1.45σ and
−2.59σ. One ²⁰⁶Pb coarse start did not converge, leaving the primary's all-roster
mass ordering unresolved. Four panels are incomplete because the lockbox is still sealed.
On the open rows alone, the primary overbinds by 89–1,058 MeV and underpredicts every
charge radius by 0.36–0.97 fm.

The [frozen design](../../../log/2026/12/2026-12-07-astrapair-gan-heavy-anchors/FINAL.md)
already ruled out promotion on the exposed ⁴⁰Ca bound: the primary cannot meet both the
absolute-mass and Ca-gain cuts. The measurements joined at this lap end remain public,
calculator-unseen where applicable. Neither the finite-nucleus gains nor the skins
establish a bulk symmetry energy \(J\).

## Panel verdicts

| Reading | Mass ordering | Absolute binding | Local neutron addition | Mean neutron gain | Absolute charge radius | Ca shift | Skins |
|---|---|---|---|---|---|---|---|
| Primary | Unresolved | Incomplete | Incomplete | Incomplete | Incomplete | Fail | Fail |
| Global stress | Pass | Incomplete | Incomplete | Incomplete | Incomplete | Fail | Fail |
| κ = 0 | Unresolved | Incomplete | Incomplete | Incomplete | Incomplete | Fail | Unresolved |
| κ = 1 | Pass | Incomplete | Incomplete | Incomplete | Incomplete | Fail | Fail |
| Secant | Pass | Incomplete | Incomplete | Incomplete | Incomplete | Fail | Fail |
| Curvature | Unresolved | Incomplete | Incomplete | Incomplete | Incomplete | Unresolved | Unresolved |

**Incomplete = SEALED — pending next permitted lockbox opening.** The frozen denominators
are seven binding, six charge-radius, and two rows in each neutron panel. The open-row
diagnostics below use five, five, one, and one respectively. They confer no panel credit.
Neutron usefulness remains incomplete; even among the open contrasts, the primary's Ca
gain error is +2.099 MeV/neutron and the central Pb \(S_{2n}\) error is +27.550 MeV
(numerically unresolved). No variant replaces the primary.

| Reading | Open mass RMS (MeV) | Open radius RMS (fm) | ²⁰⁸Pb \(S_{2n}\) error (MeV) | Ca gain error (MeV/neutron) | Ca shift (fm²) | Ca / Pb skin pulls (σ) | Pb−Ca skin (fm) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Primary | 620.025 | 0.71272 | +27.550† | +2.099 | −0.19687 | +1.45 / −2.59 | −0.07358 |
| Global stress | 639.872 | 0.76917 | +30.985 | +2.658 | −0.29291 | +2.27 / −0.96 | +0.01352 |
| κ = 0 | 553.108 | 0.64376 | +30.138† | −0.698 | +0.13477 | +1.70 / −2.54† | −0.07860† |
| κ = 1 | 693.917 | 0.78682 | +24.296 | +5.146 | −0.53780 | +1.20 / −2.65 | −0.06833 |
| Secant | 225.128 | 0.08873 | +16.307 | −0.292 | +0.14612 | +1.74 / −2.32 | −0.06415 |
| Curvature | 20,710.14† | 2.50799† | +473.258† | +91.426† | −7.07906† | −0.36† / −0.48† | +0.14074† |

† Central value from the lower fine-grid run; at least one required numerical gate failed.
The measured Pb−Ca skin contrast is +0.162 fm; the primary reverses its sign. κ = 0 and
secant have Ca gain errors under 1 MeV/neutron, but both lose to each Ca-gain control.
Secant has the lowest model radius RMS and still misses the 0.04 fm threshold on the open
subset; its largest open error is 0.116 fm. The primary is too compact and overbound
across all measured anchors opened here.

### Conventional controls on identical open rows

| Open diagnostic | Slater primary | Geant4 fixed | Geant4 refit | UNEDF0 | SLy4 |
|---|---:|---:|---:|---:|---:|
| Absolute binding RMS (MeV) | 620.025 | 7.565 | 7.760 | 1.930 | 1.652 |
| Absolute charge-radius RMS (fm) | 0.71272 | — | — | 0.02313 | 0.03692 |
| Pb \(S_{2n}\) absolute error (MeV) | 27.550† | 1.436 | 1.412 | 0.439 | 0.852 |
| Ca mean gain absolute error (MeV/neutron) | 2.09885 | 0.12912 | 0.14200 | 0.00087 | 0.04413 |
| Ca shift absolute error (fm²) | 0.19787 | — | — | 0.13973 | 0.24546 |
| Skin RMS (fm) | 0.13517 | — | — | 0.09349 | 0.09178 |

UNEDF0 is the frozen microscopic decision control; SLy4 is shown alongside. The model
tables are applicable even-even BMEX rows; Ca/Pb overlap UNEDF0 calibration. The fixed
and dev-only refit [coefficients and fit IDs](anchor-forecast-ld-fit.json) were committed
before the run. The [score receipt](anchor-forecast-score.json) gives signed residuals,
reference uncertainties, comparator predictions, and dev/holdout breakdowns for every
opened row. It uses the AME2020 direct \(S_{2n}\) row for Pb and Ca endpoint covariance.

## Numerical release and forecast checks

The [release receipt](anchor-slater-scale-work/gates-cake.json) passed before the reserved
run, including the exposed ⁴⁰Ca equal-width point within \(5\times10^{-7}\) MeV and
the primary minima below the trial on both grids. All 288 forecast starts recorded the
registered mesh and actual LS endpoints of 14 and 28 fm. There were 281 successful
interior starts and 62 of 72 endpoint/reading groups passed all numerical gates.

| Reading | Endpoints passing /12 | Max energy span (MeV) | Max radius/skin span (fm) | Max binding-difference span (MeV) | Ca-shift span (fm²) |
|---|---:|---:|---:|---:|---:|
| Primary | 11 | 0.00542 | 0.0000123 | 0.01060 | 0.0000323 |
| Global stress | 12 | 0.00552 | 0.0000120 | 0.01083 | 0.0000344 |
| κ = 0 | 11 | <0.000001 | 0.0000021 | <0.000001 | 0.0000080 |
| κ = 1 | 12 | 0.01240 | 0.0000284 | 0.02422 | 0.0000720 |
| Secant | 12 | 0.00210 | 0.0000068 | 0.00388 | 0.0000334 |
| Curvature | 4 | 9868.19 | 1.65141 | 716.34 | 6.82943 |

The last two columns cover the registered neutron contrasts (before division by neutron
count) and the Ca radius shift. No non-curvature binding-order comparison exceeded the
0.10 MeV difference limit. The other two optimizer failures were coarse L-BFGS-B exits:
primary ²⁰⁶Pb from \((2.4,2.4)\), and κ = 0 ²⁰⁸Pb from \((1.4,1.4)\). Curvature
had 11 binding-order spread exceptions; the ⁹⁰Zr–⁷⁸Ni and
⁵⁶Ni–⁴⁸Ca ordering margins straddled zero. Its Ca skin cut also straddled the one-sigma
limit. All three cuts are unresolved. Seven curvature fine-grid selections used clipped arguments;
its enormous start dependence and boundary hits rule out variational credit there.

For runtime, cake completed 144 starts in 3,758 s (3.67 core-hours, 148.2 MiB peak worker
RSS); tosh completed 144 in 4,928 s (5.04 core-hours, 139.1 MiB). Total measured
8.707 core-hours plus a 5.34 core-hour conservative charge for the incident below
gives ≤14.05 core-hours. Each evaluation used one thread. Both lanes were cleaned after
fetching the receipts ([cake](anchor-forecast-cake.json), [tosh](anchor-forecast-tosh.json)).
Only K = 0 convergence was tested; the [radial freedom results](anchor-slater-scale.md)
remain a separate limitation.

## Custody

- [Preregistration](anchor-forecast-prereg.md) `4e33b79`; [lap-end custody addendum](anchor-forecast-custody.md) `bad6b8f`.
  All [truth-free predictions](anchor-forecast-predictions.json) are committed at `659d9b2`
  (assembled 22:16:38 UTC, 7 Dec 2026). [Lap-end scoring](anchor-forecast-score.json) is `c77891b`,
  once at 22:16:54 UTC after the forecast commit.
- **Sealed:** ⁶⁸Ni binding and radius, ¹⁰⁰Sn binding, ⁶⁸Ni−⁶⁶Ni \(S_{2n}\), and
  ¹³²Sn−¹⁰⁰Sn mean neutron gain. The predictions for all of these are in `659d9b2`.
  ⁶⁶Ni and ⁵⁶Ni measurements were also not joined; the latter is an exposed,
  ordering-only model reference. No lockbox opening occurred. The 726-ID set retained
  digest `60332998bfeaf87b`.
- **Holdout:** ⁹⁰Zr and ²⁰⁸Pb entered the open score, as did exposed ⁴⁰Ca in the Ca
  contrasts. ⁷⁸Ni remains forecast-only (AME2020 estimated mass). **Reserved dev:**
  ⁴⁸Ca, ¹³²Sn, ¹⁴⁶Gd, and the ²⁰⁶Pb auxiliary. A contrast inherits the stricter
  endpoint split: Pb \(S_{2n}\), Ca mean gain, Ca shift and Pb−Ca skin are holdout;
  Ni \(S_{2n}\) and Sn gain are lockbox.

## Execution incident

The initial launch on each host used a 1,800-second OpenCode shell timeout. Both local
launchers reported that timeout and exit 143 (SIGTERM). Remote solver PIDs were still live
immediately after the local timeout; they subsequently exited before creating a shard receipt.
The original stdout was attached to the lost SSH sessions, so the remote exit code and
traceback are unavailable. A subsequent receipt fetch found no file on either host.

There was no concurrent edit to `tools/ilk-remote` during those invocations: its worktree
mtime preceded the launches and it still matched Git. On tosh the kernel journal had no OOM
entry for the window, and the user cgroup showed zero OOM kills. On cake, the follow-up check
showed 89% memory free and no Python/jetsam crash report in the accessible diagnostic folders;
the kernel unified log was not readable over SSH. These observations identify the local
timeout as the trigger, without establishing the precise remote exit signal.

The retries used the same frozen commands and lanes, with stdout and stderr redirected to
`.ilk-remote/anchor-forecast-{cake,tosh}.log` on the respective hosts. The local wrappers were
given four hours and ran as background shell jobs. No additional restart was made during
diagnosis. A lane-scoped process and stdout audit confirmed only the logging retry
coordinator plus its four workers on each host (cake PID 84315, tosh PID 271744).
Original coordinator PIDs 78453 and 255644 had exited; there were no orphan workers to kill.
The two abandoned attempts are charged conservatively at up to 5.34 core-hours in total
(four workers on each
host for less than 40 minutes per host). They produced no usable forecast rows and no truth
was joined.
