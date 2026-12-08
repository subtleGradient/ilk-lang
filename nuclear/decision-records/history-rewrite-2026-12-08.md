# History rewrite, 2026-12-08: trivially regenerable files removed

Requested by Tom ("Deeply remove from git any files we can trivially regenerate and I'll force push").
`git filter-branch --index-filter` removed the 19 paths verified in [regenerable-files-2026-12-08.md](regenerable-files-2026-12-08.md)
from all 514 commits in `origin/master..lane/nuclear`. Readers rebuild them on demand with `nuclear/cards/build/ensure.py`.
The final tree is the old tree minus exactly those paths. Dates, messages and order are unchanged; `master` is untouched.
Uncompressed blob bytes in the branch range: 347.1 MB → 148.4 MB.

This follows the [2026-12-07 rewrite](history-rewrite-2026-12-07.md). A hash cited before 2026-12-07 22:30 needs both maps, in order.
Old tip `4e31861`; new tip before this file `5771b65`.

| Old | New | Subject |
|---|---|---|
| `ed2a931` | `ed2a931` | Squashed 'repos/asymmetric-tensor/' content from commit cb149d3 |
| `b34f170` | `b34f170` | Merge commit 'ed2a931c17505a48513b7a447dda1fd6baeecc1e' as 'repos/asymmetric-tensor' |
| `522d0c2` | `522d0c2` | Track atomic and nuclear physics work in DotOK |
| `54a6c3e` | `54a6c3e` | Add tools/gan Fable-vs-Astra debate loop and a nuclear orchestrator agent; seed the nuclear game plan and worker-pool task |
| `9f54f93` | `9f54f93` | nuclear: question file for the 'solved' definition debate; claim task-nuclear-define-solved |
| `19d8cfa` | `19d8cfa` | nuclear: question file for the gas schedule debate |
| `9b169c8` | `9b169c8` | tools/subtree-pull: squashed asymmetric-tensor subtree update with a dry run; upstream is 4 commits ahead (d2bda8d) |
| `f6a54e0` | `f6a54e0` | nuclear: record the subtree dry-run evidence; upstream moved to d2bda8d |
| `e7e229c` | `e7e229c` | nuclear: asymmetric-tensor claim inventory at cb149d3 and the changes at upstream d2bda8d |
| `a55b226` | `a55b226` | nuclear: transcribe the CODATA 2022 hydrogen and deuterium level theory (arXiv:2409.03787v1) with the Yerokhin et al. cross-check table |
| `63bcc0c` | `63bcc0c` | nuclear: pinned reference values (CODATA 2022, H/D and helium spectroscopy, muonic radii, AME2020, NUBASE2020), 200 of 209 source-verified |
| `88364da` | `88364da` | ilk-remote: put ilk-python (the checker's NumPy Python) on PATH on the host; nuclear/upstream/replay.sh runs the vendored trefoil scripts as they are |
| `0934765` | `0934765` | nuclear: trace carbon and boron claims from script to text; index all 47 folder revisions |
| `3c23185` | `3c23185` | nuclear: preserve partial debates and provider errors (no final audit) |
| `656c8e1` | `656c8e1` | nuclear: import only the inspected upstream SHA; skip untracked work as well |
| `c2e6c75` | `c2e6c75` | Squashed 'repos/asymmetric-tensor/' changes from cb149d3..d2bda8d |
| `37cc9ff` | `37cc9ff` | Update repos/asymmetric-tensor to upstream d2bda8d (squashed subtree pull) |
| `1ab152e` | `1ab152e` | nuclear: open ratification proposal, record debate interruption and verified subtree pull |
| `57f5860` | `57f5860` | nuclear: record UNRATIFIED Astra continuations and unresolved domain threshold |
| `c5e6cbc` | `c5e6cbc` | nuclear: freeze receipt standard question before deliberation |
| `3fc6936` | `3fc6936` | nuclear: pose hydrogen pilot contract, distinguishing two subtree revisions |
| `9b3f81c` | `9b3f81c` | nuclear: exercise provisional acceptance policy on synthetic fixtures |
| `1efd0e7` | `1efd0e7` | nuclear: freeze UNRATIFIED W0 meter and calibration harness before host comparisons |
| `8769447` | `8769447` | nuclear: split provisional policy prerequisite from human ratification |
| `61a6d2b` | `61a6d2b` | nuclear: capture six W0 fixtures, C99 gas and timing on tosh |
| `29b8285` | `29b8285` | nuclear: freeze exposed H centroid pilot with three methods and four radial grids |
| `51e6451` | `51e6451` | nuclear: pose A=2 calibration and fit-ancestry question before comparison |
| `4e8ec39` | `4e8ec39` | nuclear: retain receipt-template synthesis and audit (Astra only) |
| `ca373ea` | `ca373ea` | nuclear: stage isolated H replay worker and D transfer question |
| `71bb023` | `71bb023` | nuclear: make the seed isotope transfer a separate calibration work order |
| `0d049f2` | `0d049f2` | nuclear: pin plain and metered H-line kernels before any host run |
| `972f312` | `972f312` | nuclear: publish UNRATIFIED v1 receipt standard and replayable synthetic pair |
| `2bf8e73` | `2bf8e73` | nuclear: close receipt-standard task after pin and mutation checks; claim gas validation |
| `9d6c1dc` | `9d6c1dc` | nuclear: archive cake upstream bank-builder stdout, timing and source checksum |
| `567bc39` | `567bc39` | nuclear: bind v1a hydrogen attempt to its checked recipes before any comparison |
| `5128e1d` | `5128e1d` | nuclear: trace light-state results from parameter banks and basis changes to manuscript revisions |
| `3838e2c` | `3838e2c` | nuclear: freeze D transfer abstention and separately register exposed mass diagnostic |
| `c391744` | `c391744` | nuclear: register inverse optical spectroscopy benchmark question |
| `f2cb435` | `f2cb435` | nuclear: freeze isolated D diagnostic; verify manifest before mounting solver inputs |
| `808a121` | `808a121` | README: lead with the physics question and the purpose of law-first kernels |
| `a3edfa8` | `a3edfa8` | nuclear: verify cake replay outputs including the coupled-channel Hoyle result and failed draft |
| `834a1a5` | `834a1a5` | nuclear: freeze deuteron binding calibration routes and verification requirements |
| `a46e03e` | `a46e03e` | nuclear: verify exact cross-host W0 output, counts and path digests |
| `9883bd4` | `9883bd4` | nuclear: close gas calibration; start atomic replay |
| `7c11ec6` | `7c11ec6` | Capture both H-A6 v1a worker artifacts before assessment |
| `f57c128` | `f57c128` | Bring frozen H-A6 replay evidence into the nuclear lane |
| `c8297cd` | `c8297cd` | nuclear: close atomic pilot with three H-A6 receipts; record cake clock-resolution failure |
| `1df9c0f` | `1df9c0f` | nuclear: release transfer, nucleus and worker-pool work after atom receipt review |
| `f6fdf0b` | `f6fdf0b` | nuclear: freeze Balmer inverse benchmark and catalogue authorization |
| `e97acf2` | `e97acf2` | Capture exposed D transfer arithmetic on tosh |
| `f40e836` | `f40e836` | Bring D transfer diagnostic evidence into the nuclear lane |
| `8a2dfaf` | `8a2dfaf` | nuclear: close D transfer with exposed arithmetic and explicit clean-test gap |
| `9d6f532` | `9d6f532` | nuclear: add single-coordinator resumable roster-based worker dispatcher |
| `c312312` | `c312312` | nuclear: pose bounded forward-coverage and expansion question |
| `8803bdf` | `8803bdf` | nuclear: publish navigable gas and accuracy comparison with replay limits |
| `c575332` | `c575332` | nuclear: preserve real outage/resume/cached evidence and declare third worker inventory |
| `bb7cf3a` | `bb7cf3a` | nuclear: document measured Balmer holdout search and exclusions |
| `658c7e7` | `658c7e7` | nuclear: separate measured holdout data access from runnable inverse tests |
| `9de77bb` | `9de77bb` | nuclear: close worker pool after third-host qualification and verified cache reuse |
| `63dcc74` | `63dcc74` | nuclear: freeze Balmer worker, runtime, sealed cases and oracle before scoring |
| `751a241` | `751a241` | Add Markdown reference fixer and staged link check |
| `ca15d00` | `ca15d00` | Make internal Markdown references clickable |
| `4a24096` | `4a24096` | nuclear: pin deuteron calibration replay and synthetic enclosure preflight |
| `e45bbc4` | `e45bbc4` | nuclear: register unique host attempts before deuteron preflight |
| `0ab69a8` | `0ab69a8` | nuclear: preserve order-19198 tosh preflight and Darwin identity failure |
| `52b1107` | `52b1107` | nuclear: order duplicate dyld image names without dropping missing digests |
| `89061e6` | `89061e6` | nuclear: register both fresh v1b preflights after metadata fix |
| `a4eedb8` | `a4eedb8` | nuclear: preserve compiler-header gap on cake and repeated verified synthetic matrix on tosh |
| `0b88a72` | `0b88a72` | nuclear: freeze six-cell forward coverage and conditional radius gates |
| `b0a69e7` | `b0a69e7` | nuclear: pin cake verifier development headers to installed runtime derivations |
| `b951b1a` | `b951b1a` | nuclear: withhold strict arithmetic attestation for both installed forward paths |
| `57658ad` | `57658ad` | nuclear: use verified cake header recipe for independently linked interval checker |
| `385b181` | `385b181` | nuclear: preregister header-corrected synthetic preflights only |
| `3842db2` | `3842db2` | nuclear: record verified synthetic energy and watchdog parity on cake and tosh |
| `f09ce88` | `f09ce88` | nuclear: pin confined compiler and rounded AV18 math build probes |
| `85c0040` | `85c0040` | nuclear: register strictly rounded independent scalar forward implementation |
| `1b22d00` | `1b22d00` | nuclear: freeze helium coverage packets, oracle and host recipes before comparison |
| `16e38d7` | `16e38d7` | nuclear: retain first confined AV18 build attempts on both hosts |
| `a96ea85` | `a96ea85` | nuclear: decode authenticated Arch keyring and support empty flags in Apple Bash |
| `32aec3b` | `32aec3b` | nuclear: preserve second AV18 build and dependency audit receipts |
| `8e3af09` | `8e3af09` | nuclear: clarify exposure in hydrogen replay receipts |
| `7f75bf7` | `7f75bf7` | nuclear: qualify confined AV18 build and binary64 integer-power helper on both hosts |
| `dda6e4e` | `dda6e4e` | nuclear: freeze strict deuteron v2 primary and method-specific verification gates |
| `ae30aeb` | `ae30aeb` | nuclear: preregister strict v2 attempts for both hosts |
| `1682ffc` | `1682ffc` | nuclear: distinguish verified v2 synthetic gates from physical calibration |
| `a76e598` | `a76e598` | nuclear: record strict known-energy results on both hosts and unapproved review manifests |
| `d976b3a` | `d976b3a` | nuclear: verify host-specific rounded primitive and directed interval library identities |
| `57be8a8` | `57be8a8` | nuclear: review host primary solver and outer stencil arithmetic |
| `96292ce` | `96292ce` | nuclear: seal T and C arithmetic evidence on both workers before physical calls |
| `8040519` | `8040519` | nuclear: preserve all four sealed deuteron attempts including unresolved Argonne checks |
| `0bfbbf1` | `0bfbbf1` | nuclear: close deuteron comparison with fitted T pass and unresolved Argonne enclosure |
| `61ba8c8` | `61ba8c8` | nuclear: release preregistered helium and inverse spectroscopy tests |
| `f37f05c` | `f37f05c` | nuclear: retain helium launch refusal on changed dependency |
| `29d4ee6` | `29d4ee6` | Capture registered inverse spectroscopy attempts and separate worker replay |
| `df3099b` | `df3099b` | Merge verified inverse spectroscopy worker receipts |
| `c4c7d58` | `c4c7d58` | nuclear: bind tested inverse dispositions to replayed tosh evidence |
| `2c17f6a` | `2c17f6a` | nuclear: close synthetic and exposed catalogue component, not the held-out measurement |
| `38baa87` | `38baa87` | nuclear: retain tosh helium deliveries and cake startup refusal |
| `c17c5f9` | `c17c5f9` | nuclear: register helium runtime-only retry after exposed Linux results |
| `054c469` | `054c469` | nuclear: retain matched helium receipts and graded schema checks on both hosts |
| `62a0915` | `62a0915` | nuclear: close forward coverage with measured runtimes and bounded domain |
| `89a02ad` | `89a02ad` | nuclear: close coverage decision without extrapolating to all nuclei |
| `6f923dc` | `6f923dc` | nuclear: activate autonomous exploratory branch and preregister transfer question |
| `b678629` | `b678629` | nuclear: identify constant-offset degeneracy before transfer comparison |
| `78ea0bc` | `78ea0bc` | nuclear: rank three cheap independent falsification leads by evidence and cost |
| `8057b95` | `8057b95` | nuclear: select lithium magnetic test, freeze question and release worker |
| `c8cdeb8` | `c8cdeb8` | nuclear: pin isotope-specific evaluated theory and target-free transfer kernels |
| `799b7bf` | `799b7bf` | nuclear: pin lithium measured lifetime, transition conventions and GFMC strength comparator |
| `6b4ac09` | `6b4ac09` | nuclear: separate conditional M1 width from total half-life before comparison |
| `48c9a18` | `48c9a18` | nuclear: bind He sequence replay and B IV stopping rule before physical-row lookup |
| `0133567` | `0133567` | nuclear: close two-ion replay with gains over PT2 and losses to PT3 |
| `2ca70da` | `2ca70da` | nuclear: release single prespecified boron row lookup |
| `eb02d13` | `eb02d13` | Grade frozen B IV predictions against ASD v5.12 and stop transfer |
| `da7d85e` | `da7d85e` | nuclear: pivot to chart-wide census of 3558 ground-state entries with typed gaps |
| `f7fb7f5` | `f7fb7f5` | nuclear: queue chart-wide residual benchmark before looking at errors |
| `2c794d8` | `2c794d8` | nuclear: index 124 traceable upstream structure outputs including failures and variants |
| `54a02c1` | `b6c620c` | nuclear: close full-chart census and join all indexed model outputs by identity |
| `4a926e5` | `855a5a5` | nuclear: release full-chart binding residual work order |
| `87cedcf` | `e7f4e22` | nuclear: distinguish recursive shell proposal from runnable mass model |
| `91d47b7` | `79ca224` | nuclear: open orthogonal chart-wide charge-radius census |
| `8132d3d` | `a87f06a` | nuclear: adopt lithium partial-width comparison and no total-lifetime verdict |
| `67a86b4` | `78d4c6b` | nuclear: close lithium half-life test as partial only |
| `30d6c0d` | `416ee3a` | Index evaluated charge-radius coverage and state-matched upstream variants |
| `b954a31` | `bcd8c4a` | nuclear: reconcile overlap of three evaluated observables across every atlas identity |
| `94f7c93` | `34f849a` | nuclear: preregister chart-wide radius residual design question |
| `a58452a` | `a8fd205` | nuclear: adopt full binding chart design before any residual subtraction |
| `139c31c` | `2875058` | nuclear: visualize reference coverage and gaps on the full neutron-proton chart |
| `377fa78` | `0060e85` | Freeze Geant4 analytic binding control and reference checks before scoring |
| `37b0e03` | `ea678de` | Freeze sparse binding replay identities, energy convention and variant dispositions before scoring |
| `697659e` | `484916b` | Publish repeat-verified chart-wide Geant4 control from tosh |
| `63c9cc8` | `70eeb8a` | nuclear: surface chart-wide errors and light-region selection effect |
| `6bd5f70` | `416dbd4` | Publish verified light-nuclide binding variants and same-key Geant4 comparisons |
| `6d400e1` | `b22c378` | nuclear: close chart-wide binding comparison and publish all matched variant residuals |
| `275f0c2` | `697cc5b` | nuclear: adopt full-radius map and same-identity comparison before scoring |
| `c4a269c` | `fe45c98` | Freeze radius comparison protocol, runner and synthetic fixtures before scoring |
| `da2b3eb` | `68ed422` | Archive verified count-only tosh radius freeze receipt |
| `eb9556b` | `9bf11d0` | Publish repeated radius residual panels and bounded coverage-audit decision |
| `6fa9e9c` | `89adbde` | nuclear: activate bounded radius-route audit on passing paired gate |
| `40e09df` | `fb8691d` | nuclear: close coverage-only radius audit; separate 13C claim from replay |
| `69498fc` | `6a29d1c` | nuclear: close breadth exploration with full chart and explicit expansion limits |
| `2f7412b` | `67cd726` | nuclear: cross-link the three open human decisions to GitHub issues |
| `3c52aee` | `234835e` | nuclear: freeze decision axes and constraints before adversarial review |
| `62fee0d` | `f9c5a27` | nuclear: document option elimination, counterexamples and selected working policy |
| `cd2be11` | `114d89d` | nuclear: orient forward inquiry around configurations, stability and response |
| `b99d241` | `a1d7f6a` | nuclear: refocus on a card deck of measured vs derived properties; record stopped debates |
| `0c890b1` | `3ab8461` | nuclear: resolve the three delegated decisions and close issues #1-#3 |
| `af2a9d3` | `329d6b1` | nuclear: drop stale held-out blocker from inference |
| `ae496a5` | `8b8b448` | nuclear: add ENSDF and atomic bulk-data tasks; data over site |
| `56d8ca3` | `779f0d3` | nuclear: add published conventional-model comparison task |
| `5290d58` | `7e9c0ee` | nuclear: add side task for 3D nuclear geometry visuals |
| `17e5794` | `cf41cde` | nuclear: atomic data layer (NIST ASD, SRD 144, CIAAW) in card long format |
| `7ed9e82` | `f41bc4c` | nuclear: measured layer, merged long table, coverage matrix, notes and minimal site |
| `64acaf8` | `cbd4811` | nuclear: theory map, assumptions log, Binyamin questions, machines #0 and #1 |
| `ebe9862` | `da3a854` | nuclear: post 21 theory questions to Binyamin as 7 grouped issues; first derived values |
| `3f4b6f2` | `1a3b428` | nuclear: close theory map; start block-bond and alpha-gas machines |
| `581e87e` | `0464c21` | nuclear: sampler and first 26 dossiers with anomaly log |
| `edb3de9` | `4a1f764` | nuclear: offline 3D viewer of the theory nuclear geometries |
| `6b42b0c` | `6135f1f` | nuclear: 23 published conventional model tables with fit-set flags and rms checks |
| `2d7d9fa` | `590bfd8` | nuclear: preregister block-bond machine #1b (partition, contact rule, splits, metrics) |
| `3ca3dc8` | `091e033` | nuclear: block-bond v1 chart-wide machine fails vs liquid drop; record and plan v2 |
| `08903d5` | `4e24d1d` | nuclear: fruit provenance kinds, sureness grades, per-apple comparison summary |
| `ce1e43e` | `aa402e4` | nuclear: 30 more dossiers (56 total), 14 shared notes, fruit kinds, 20 anomalies |
| `62fa81b` | `2be9535` | nuclear: ENSDF levels, gammas and moments via IAEA Live Chart with NUBASE cross-check |
| `7696566` | `13935c5` | nuclear: 85 dossiers with machine-backed theory sections, post-2020 discoveries list, 28 anomalies |
| `6b6444f` | `612212a` | nuclear: add post-2020 blind-test and anomaly-investigation tasks |
| `990ec1a` | `8a5e499` | nuclear: preregister alpha-gas-0plus (machine #2) before n>=4 runs |
| `4bfa875` | `c3c41e5` | nuclear: post-AME2020 blind mass test set (353 values, 77 papers) and model scores |
| `25d39f5` | `bfb08ee` | nuclear: 115 dossiers, idempotent theory sections, coverage report and hole-boost sampling |
| `dc18a7d` | `23b5f88` | nuclear: wire post-2020 blind set into cards, newest-value columns and blind comparison mode |
| `18b467d` | `d89f1a7` | nuclear: anomaly investigation, Live Chart export bugs and 240Pu transcription conflict |
| `33ac5da` | `2969e48` | nuclear: ENSDF ground-state Jπ from per-nuclide rows; flag lost branch operators |
| `d20426d` | `0bb618a` | nuclear: rebuild merged tables with corrected ENSDF layer |
| `9d41882` | `c220784` | nuclear: 148 dossiers incl. Hoyle state, exotic atoms, ion classes; weird.md corrections |
| `b814f76` | `8de2c87` | nuclear: 191 dossiers incl. anions, positronium, muonium, hypernuclei, halos; 187Re resolved |
| `b9bcfed` | `8e1e718` | nuclear: fix card README link |
| `daffe94` | `a325c69` | nuclear: 236 dossiers, hand lists drained, post-2020 discoveries list rebuilt to 142 |
| `01b3f7f` | `e4fe57c` | nuclear: 266 dossiers, default-weight draws, repeat-rate finding |
| `59b195b` | `1b00427` | nuclear: drip-line existence test on 142 post-2020 discoveries; 30 new discovery values |
| `e5d9c1a` | `df544fb` | nuclear: 296 dossiers with --no-repeat sampling; discovery-list fixes |
| `5bdda50` | `fea1834` | nuclear: start cluster-rotor and odd-block-moment machines |
| `b4ae6d0` | `513451c` | nuclear: preregister odd-block-moment machine #5 (block rule, hub g_l, metrics, Schmidt comparators) |
| `608113b` | `8200305` | nuclear: odd-block magnetic-moment machine loses to Schmidt lines (prereg b4ae6d0) |
| `59bfe55` | `eba87aa` | nuclear: preregister cluster-rotor (machine #3) before reading E2 data |
| `995113f` | `40c6b6d` | nuclear: alpha-gas Hoyle-analogue machine; 12C reproduced, n>=4 held-out mostly misses (prereg 990ec1a) |
| `4c9eaba` | `b5cb5ec` | nuclear: start block-bond v2 |
| `614480f` | `7e89373` | nuclear: 326 dossiers; magnetic-moment machine on cards; generator reads committed derived only |
| `d6df4d2` | `8b8fcb3` | nuclear: cluster-rotor machine fails on E(2+) and B(E2) beyond light alpha nuclei (prereg 59bfe55) |
| `7d4878f` | `8de5b41` | nuclear: preregister block-bond v2 (V_text curve, all-pair Coulomb, NG-calibrated immersion contacts, annealed geometry) |
| `320ad10` | `4d33d47` | nuclear: 356 dossiers; alpha-gas on cards; 36 memory-typed author citations corrected |
| `9420250` | `76f58e5` | nuclear: 386 dossiers; cluster-rotor on cards; hand lists drained; discovery credit fixes |
| `4109168` | `1932e52` | nuclear: 416 dossiers; FRIB discovery-key matching fixes |
| `f0307d7` | `f389c8a` | nuclear: 446 dossiers |
| `f90e69a` | `ca2fd95` | nuclear: 476 dossiers |
| `8fef556` | `bd899b5` | nuclear: 506 dossiers |
| `5ea8039` | `669680c` | nuclear: 536 dossiers |
| `898e045` | `ade00b9` | nuclear: 566 dossiers |
| `2d33972` | `bcd3700` | nuclear: 596 dossiers |
| `c81ccf0` | `845f378` | nuclear: 626 dossiers |
| `4b8c81e` | `d6533f9` | nuclear: 656 dossiers |
| `fa259ff` | `93a036c` | nuclear: 686 dossiers |
| `c76d833` | `9506522` | nuclear: 716 dossiers |
| `37d8b75` | `258b1ef` | nuclear: 746 dossiers |
| `a51752d` | `863819a` | nuclear: 776 dossiers |
| `7665306` | `ed563f8` | nuclear: 806 dossiers |
| `e1b20b0` | `3c2cd43` | nuclear: 836 dossiers; blind-hit ordinals corrected |
| `5377dc4` | `64a9911` | nuclear: 866 dossiers; last Rydberg hole closed |
| `17fb028` | `ef4c83d` | nuclear: block-bond v2 fails worse than v1 (prereg 7d4878f); contact extrapolation and alpha collapse |
| `806fa3c` | `51c84e3` | nuclear: start ILK port of theory machines and three-alpha force machine |
| `2c2f99e` | `a738456` | nuclear: frame the working-calculator planning question before adversarial review |
| `fd2fd54` | `c688da0` | nuclear: isolate projector and connected three-alpha tests before further fitting |
| `8ae18a7` | `e013323` | nuclear: allow explicit continuum-theory revisions with independent tests |
| `63ea06c` | `63ea06c` | Squashed 'repos/asymmetric-tensor/' changes from d2bda8d..01ada1f |
| `37fbc6d` | `b58a7ff` | Update repos/asymmetric-tensor to upstream 01ada1f (squashed subtree pull) |
| `a0ad27d` | `fcce2c3` | nuclear: rank calculator tests and adopt two-revision audit correction |
| `9565b09` | `c716aef` | nuclear: expose evaluated gamma frequencies and frame a spectral-pattern test |
| `b7b0790` | `2a20145` | nuclear: link upstream gamma spectroscopy benchmark question |
| `182910e` | `ecd7319` | tasks: capture the nuclear calculator plan, M04/M05 follow-ups and gamma work as a blocker graph |
| `0d757cb` | `e39fe8f` | cards: attach block-bond v2 verdict to dossier theory sections |
| `626cab5` | `41ac9ea` | cards: batch 20261256 (30 new dossiers, --no-repeat), coverage, weird items 142-146 |
| `4cdee68` | `386bc35` | tasks: close nuclear cards sampler (paused by user at 896 dossiers) |
| `ac12f78` | `cbb41a0` | nuclear: record all upstream replies #103-#110 and add anchor-Slater, odd-spin and 11B gamma tasks |
| `090a302` | `b81b76a` | nuclear: port hydrogenic-1s to ILK (hlike) as a bit-exact control, with gas and wall time |
| `8b82413` | `5f40f5f` | tasks: queue the alpha-gas ILK port after the three-alpha work |
| `4ccd4ab` | `50285a0` | nuclear: replay M05 singlet crossing; box-dependent, mesh-stable; trace alpha fit and G_M units |
| `f8b73e0` | `e29b9ae` | nuclear: trinucleon form-factor calculator, internal checks, Collard Table II transcription and Argonne comparator (no model-vs-data comparison) |
| `a739ac9` | `e4937fd` | nuclear: preregister trinucleon charge form-factor test (code, operator, rows, comparators, stop rule frozen) |
| `156e2e4` | `dfbecc9` | tasks: trinucleon form-factor prereg done |
| `76d1a29` | `33c4d55` | nuclear: score preregistered trinucleon form factor — STOP on both isotopes (C1, C3 fail); 4He transfer not earned |
| `e952332` | `8d56e10` | nuclear: record first calculator outcomes in the gates note |
| `a6cc70d` | `79df9c9` | nuclear: freeze gap-loop holdout split and rules before any fix |
| `5f216fe` | `42026ab` | tasks: claim gap-loop lap 1 |
| `a91aeeb` | `f349832` | nuclear: freeze extrapolation lockbox and map the gap loop to train/validate/test |
| `8434053` | `27f0deb` | nuclear: gap-loop lap 1 dev ledger (gaps before fixes; holdout and lockbox filtered first) |
| `ce5528a` | `708fc47` | anchor-slater: M05 Stage 2 replay with timing and scale scan, HO Slater calculator, Brink-limit cross-check |
| `5583e9a` | `69e0f2c` | nuclear: gate 1 projector test: exact antisymmetrization is the 2n_r+L<4 rule; NG L961 displays 0s+0p; 8Be shifts +0.13/+0.35 MeV |
| `e1427cb` | `898f141` | nuclear: archive n-p total cross-section replay of M03 (mesh, folding, ENDF/B-VII.1; verdict archive) |
| `04ad3eb` | `40a572a` | tasks: close task-nuclear-calc-np-archive with evidence |
| `f8d9c8b` | `4cee3ef` | nuclear: record n-p archive outcome and gold-slot lapse |
| `cc3c185` | `0a2fb16` | nuclear: preregister alpha-gas-3b (Pauli floor, spectator dressing, our 3-alpha force fixed on 12C g.s.) before n>=4 runs |
| `88ab480` | `cdb5966` | nuclear: time the draft 13C/13N mirror kernel; no-go (unresolved, budget) |
| `8c631db` | `0325f30` | nuclear: drop AppleDouble files from mirror-timing receipts |
| `28f583c` | `0e5e630` | nuclear: record mirror timing budget stop |
| `59cc193` | `391b1ce` | nuclear: M04 Hoyle at 01ada1f vs promised fixes; four rule-fixed variants, Soldner path receipt, #106 note |
| `e4a4778` | `aaec97b` | nuclear: A=7 mirror M1 replay from M04 01ada1f; computed vs literal trace, ENSDF residuals, CK comparator |
| `4065d78` | `29a9328` | nuclear: record M04 Hoyle and A=7 replay outcomes |
| `eb17d1e` | `ea67581` | nuclear: add #110 reply and A=7 replay context to the gamma-pattern question |
| `0e86a1c` | `3f29879` | tasks: claim gamma-pattern design debate |
| `d9599a0` | `c651f9d` | nuclear: gap-loop lap 1 hypotheses, numerical fixes (M05 O(3) quadrature 4->32, pair box 88 fm, unconverged 17O resonance unscored; M03 basis not the cause) and theory-change drafts |
| `5176acb` | `840a4db` | nuclear: gap-loop lap 1 holdout and second-observable scores (random holdout only; lockbox unopened); lap-2 choice |
| `1a5d480` | `73dbb98` | nuclear: gamma-pattern design debate converges on a sensitivity-audited 11B 5.02 MeV parent; queue source audit |
| `1f1ce9a` | `520e906` | nuclear: record gap-loop lap 1, queue lap 2 behind anchor-Slater and alpha-gas-3b |
| `173a8c8` | `85aeeb3` | nuclear: 11B 5.02 MeV source audit — two established branches, extras not testable; frozen R in [0.148, 0.185] |
| `eed0c88` | `b70cf43` | nuclear: 11B gamma calculator stopped at frozen sensitivity gate |
| `f4caba8` | `0fd1552` | anchor-slater: variational E(b_p,b_n) for 4He/16O/40Ca/56Ni with CHOICE variants (cake); faster SO fold; Euler-grid convergence driver |
| `3649b7b` | `a531c00` | nuclear: alpha-gas-3b fails (prereg cc3c185): 3-alpha force fixed on 12C g.s. collapses 20Ne/24Mg; published Pauli floor/spectator dressing leave no state |
| `2c4ab8c` | `b127cda` | nuclear: record projector and three-alpha outcomes; retire alpha-gas ILK port; document per-worker ilk-remote lanes |
| `39f0e42` | `92bb824` | anchor-slater: results (replay both columns at author and converged grid, scale runaway, Slater fidelity, open choices), #105 gap comment; task done |
| `6a897d6` | `ebfb81e` | nuclear: record anchor-core replay (M05 cores lack a minimum); queue Slater scaling before heavy-anchor prereg |
| `ad9ffe3` | `cfe2f0a` | anchor-slater-scale: axis-factorised parity-blocked two-body contraction (matches dense to 4e-10 MeV on all stored minima, tosh); radial-ladder basis with variational Theta; task in progress |
| `a458abe` | `a25e0fa` | nuclear: record Binyamin #112 reply; queue 11C paper template and LOCV form-factor retest |
| `33e0cb4` | `33e0cb4` | Squashed 'repos/asymmetric-tensor/' changes from 01ada1f..03af72a |
| `ea357c3` | `86e671b` | Update repos/asymmetric-tensor to upstream 03af72a (squashed subtree pull) |
| `f7ebf4a` | `bd42872` | tasks: queue audit of finalized M05 (03af72a) |
| `a994215` | `1d82d3e` | cards: Carbon Fourteen, an animated ten-scene decay drama (sourced numbers, Binyamin architecture) |
| `30c319c` | `73cb5d1` | cards: The 13C House, an animated level-scheme drama of 13C variants and their gamma cascades (ENSDF adopted + IAEA decay_rads for 13B/13N) |
| `9e8b12d` | `00558db` | tasks: storyboard side quest as a delegated series with the house standard |
| `f2f412b` | `60e0fcd` | tasks: storyboard tone standard: over-the-top drama, accurate physics, plain-language decoder |
| `d8f4dac` | `5dd39b9` | tasks: storyboard parody standard (real host names as labelled satire) |
| `df2a553` | `81a2c90` | tasks: park Nuclear Love Island 3D video series for later |
| `261aa37` | `67eacce` | cards: ¹²B → ¹²C: The Cascade, a twelve-scene 3D reality drama of ¹²B decay and the Hoyle state (ENSDF, IAEA decay_rads for ¹²B, TUNL 2017KE05 pair width, M04 03af72a Hoyle replay) |
| `5f2a41f` | `cdc2ed8` | cards: Who's the Father of This Carbon?, an eight-scene ¹²C paternity parody (¹²B vs ¹²N vs triple-α fingerprints; IAEA decay_rads for ¹²N) |
| `abe82f9` | `0e90fa7` | cards: ¹³C House tone pass with 3D scenes, Binyamin's state labels, and the thermal-capture feeding note |
| `de28ae4` | `6ee9063` | tasks: list the ¹²B cascade and ¹²C paternity storyboards and the new house standard |
| `db32e66` | `fa518e4` | nuclear: queue M04 03af72a Hoyle/capture findings for the next Binyamin digest |
| `b799947` | `4c9297f` | tasks: close task-nuclear-upstream with evidence |
| `cdf26d9` | `81bc246` | tasks: close task-nuclear-inference on the narrowed synthetic+catalogue inverse benchmark (verify.py re-run) |
| `942b7e8` | `78539fd` | tasks: close task-nuclear-cards (full map, chart-wide block-bond machine, 896 dossiers); file models-manifest rebuild defect |
| `311cb26` | `e4733a4` | tasks: keep task-nuclear-calibration pending (pilots re-verified on cake; gas total and format record missing), add two low tasks |
| `853a867` | `d1c8229` | papers: per-nuclide paper template and the ¹¹C instance (measured data only, theory slots for Binyamin's M04 Full-K run); IAEA decay_rads for 11c |
| `ff547cf` | `a73f1e7` | nuclear: queue 11C paper template and data notes for the Binyamin digest |
| `345d541` | `1af7588` | nuclear/cards: track the model raw manifest so a clean tree rebuilds the site (cake+tosh identical, 25677 card pages) |
| `a02835f` | `0dfee81` | nuclear: odd-spins replay of M05 3A h_rel roots on 16O/40Ca cores vs Universal Woods-Saxon (17O and 17F inverted to 1/2+), 56Ni feasibility |
| `460a15a` | `de8a881` | nuclear/D-Bd-cal-v1: price T's recorded v2 gas on W0 and bound it within the 1e8 cap; record why C is not comparable |
| `26d4228` | `7262649` | nuclear: prereg odd-spins forecast on the 56Ni core (57Ni/57Cu/55Ni/55Co) vs Universal Woods-Saxon, code hashes frozen |
| `9230dfa` | `58bf1b7` | nuclear/solutions: record what the calibration pilots changed about the v1 format; adopt three one-phrase template edits (UNRATIFIED) |
| `f93fab3` | `8f5265a` | nuclear: odd-spins forecast run on the 56Ni core (raw output, unscored; prereg 26d4228) |
| `fc8a3e5` | `c51fcc6` | tasks: close task-nuclear-calibration (T gas bounded on W0 within cap; pilot format changes recorded) |
| `6a2e821` | `83e5397` | tasks: ilk-remote must sync tracked files that gitignore would exclude |
| `2ed5025` | `dcf3aab` | nuclear: score odd-spins forecast (56Ni core): M05 ties Universal WS on spins 4/6, loses on energies (E1 7.10 vs 1.10 MeV, E2 2.96 vs 1.42); no credit |
| `25d7ff2` | `659d67b` | tasks: close task-nuclear-calc-odd-spins with evidence |
| `78511f7` | `9877e86` | nuclear: log first lockbox opening (odd-spins forecast) and record its outcome |
| `c197106` | `8ed13c6` | tools/ilk-remote: sync git's view of the worktree (tracked + untracked-not-ignored); delete stale lane files via git check-ignore |
| `dc71ae8` | `626135d` | tasks: capture diffusion-model side quest for a separate orchestrator |
| `5ec5b55` | `8990d3e` | nuclear: audit finalized M05 (03af72a): replay exact; Eq.77 kernel bounded; Euler grid/scale grid unconverged; literal map, box gate, comparators; M04 Hoyle/13C confirmed |
| `c049b31` | `ca7f2e0` | tasks: m05-final audit posted on #105 |
| `9227744` | `58fc87a` | tasks: capture 3D physics simulator / game engine brain dump for a separate side quest |
| `e69a5fa` | `e58d3ef` | nuclear: record final-M05 audit and confirmed M04 findings; hold remaining digest to tomorrow |
| `66d7f36` | `ed35ce2` | anchor-slater-scale: cost receipts to i13/2 (tosh), radial pass 1 (single warm start); calculator accepts M05 03af72a (engine span byte-identical to 01ada1f), replay/check stay strict; multi-start radial driver |
| `a70ab1a` | `ea59b5d` | anchor-slater-scale: re-run anchor_slater_run.py validation on new code (ac4f26cd, M05 03af72a file): all stored minima reproduce to 2e-7 MeV; fidelity re-run |
| `90b38e8` | `8b42766` | nuclear: shared worker brief and a parallel wave of five independent tasks |
| `6ebc1e6` | `44fbc9e` | nuclear: frame heavy-anchor forecast design question before adversarial review |
| `2643527` | `762310a` | Claim M05 free alpha-shape replay lane |
| `6c002a4` | `aee3d6b` | nuclear: stop the ¹³C bound-state forecast at the neutron threshold |
| `613edc8` | `07c41c6` | Claim conventional comparator tables |
| `fa593cb` | `3f13aec` | nuclear: close ¹³C excited-state task with threshold evidence |
| `1026e38` | `d3d6275` | tasks: compute GT matrix elements from the theory wavefunctions (3H first) |
| `7f5bb7e` | `63c6ac1` | Preregister tritium one-body GT operator, ft and impulse controls |
| `b8448f8` | `f9707ac` | Add blind free-coordinate M05 search and exposed shape comparison |
| `0fc79a9` | `00a3337` | nuclear: preregister the M04 LOCV trinucleon form-factor retest |
| `a7b0064` | `431461c` | nuclear: fix LOCV projection axis before the model run |
| `f0c7484` | `c7d4e0a` | Compute tritium impulse strength from both M03 ground states |
| `0156457` | `6af80ff` | nuclear: export M04 LOCV states and intrinsic form factors before scoring |
| `e8890cb` | `d50b5a0` | Allow resumable restart ranges and record failed projected fits |
| `95de471` | `611560d` | Contract the tritium GT operator between both committed LOCV states |
| `eb016f5` | `4ee93cd` | nuclear: score LOCV trinucleon form factors; screen passes without promotion |
| `d907519` | `33170aa` | tasks: close the LOCV trinucleon retest and upstream-export wait |
| `cd211ee` | `15ff799` | Record unrestricted oxygen minimum and expose configuration-specific fidelity check |
| `2b08982` | `c66cd24` | nuclear: record LOCV A=3 form-factor pass; queue 4He diffraction-minimum transfer |
| `219889c` | `6ad06fb` | m05core: C kernel for M05 Stage 2 O(3) projection (ILK c99 + x86_64_v3), Python drop-in binding |
| `e50c190` | `65a2735` | Score both tritium matrix elements and isolate the Stage 4B quenching term |
| `4748659` | `4c09e97` | Close tritium GT task with ordered evidence and run receipts |
| `8ca3a84` | `c4969e4` | nuclear: record 3H GT outcome; open 14C hindrance forecast |
| `00f74c3` | `2a97629` | Validate a lower oxygen shape against continuous scale and orientation controls |
| `e4efb26` | `e2dabb9` | Freeze carbon-14 binding gate and one-body hindrance test |
| `97a1bb7` | `b5dce03` | Measure native work for generic starts on all nine exposed cores |
| `26b9b79` | `987f756` | Build reusable conventional nuclear comparator tables |
| `4b1c0d8` | `34da04a` | Qualify compiled M05 on all nine generated-shape pairs before free fits |
| `b7dbe57` | `65fe19c` | Record nuclear comparator coverage and verification |
| `4d59073` | `8786cfe` | tasks: chart-wide WKB alpha forecast against the new comparator tables |
| `3758d4d` | `d4e865a` | Record the passing M04 breakup thresholds for both A=14 states |
| `7078d1f` | `f5bd5d2` | Reproduce lower oxygen geometry from all eight independent starts |
| `bb8b82e` | `bc56c16` | Transcribe the 4He Frosch charge form-factor measurements |
| `c9ce0e2` | `1273aaf` | Preregister chart-wide M05 Stage 4A alpha lifetime test |
| `95e3f69` | `5401060` | Record frozen M05 alpha half-life predictions on cake |
| `2e9ea24` | `2b0302d` | Score chart-wide M05 alpha lifetimes and log lockbox opening |
| `e32c12e` | `118733a` | Preregister the unchanged 4He charge form-factor transfer |
| `1fbcebc` | `0fb196e` | nuclear: chart-wide alpha pass is a weak-comparator win; record Z breakdown and comparator validity range |
| `8ce8f62` | `e63cf54` | nuclear: worker brief requires the strongest comparator within its validity range |
| `e64f48a` | `2ee3077` | Export the pinned M04 4He state and signed charge curve |
| `124a8a7` | `d67c362` | Score 4He: LOCV charge form factor fails diffraction shape |
| `834e658` | `a45dc9e` | Close the 4He charge form-factor transfer task |
| `66bf586` | `aafc28f` | nuclear: record 4He form-factor stop and the short-range-density clue |
| `41768bc` | `5e35acb` | Export both normalized ground-state mixtures from pinned M04 |
| `d608fae` | `cd87b7f` | Validate eight unrestricted neon starts; reuse only the qualified binary hash |
| `cacd8c9` | `7070844` | Prepare restart pooling and commit-gated scoring without opening forecast cards |
| `3a8ac91` | `694a916` | Disclose A=14 receipt serialization restart before scoring |
| `76e8b27` | `bbd3902` | m05core: ilk check PASS on tosh and cake (20 projections, <5e-12 vs upstream); bench driver |
| `f973b29` | `b13eeee` | m05core: converged N=40/48 runs and drop-in main() replay on cake (output identical to author's) |
| `091a230` | `a94e1e1` | Compute converged carbon-14 GT strength from the frozen states |
| `7095861` | `070f644` | Score carbon-14: the one-body M04 transition is unhindered |
| `b35500d` | `c05958d` | nuclear: record 14C GT hindrance fail and the many-body target it defines |
| `515a316` | `d7c8c86` | tasks: A=3 magnetic moments as a second observable for the theory states |
| `030511e` | `dc05565` | m05-fast: line profile of upstream su4_proj_alphasq on cake (L877 pocket matrix 66-75%); report tables script |
| `84cfc22` | `6e9595d` | Preregister A=3 impulse magnetic moments |
| `c8f60de` | `def6bec` | nuclear: freeze heavy-anchor forecast design (Astra xhigh, no blocking objections) |
| `d45475d` | `d0cb172` | Compute A=3 impulse moments on frozen states |
| `9ea2d8a` | `7cbaddd` | Score A=3 moments against the frozen one-body benchmark |
| `fe11edd` | `12e7da8` | nuclear: A=3 moments fail at the pure-S limit; record the missing-correlation gap cluster |
| `2d8243a` | `9e43d14` | tasks: gap-loop mini-lap on correlated state export |
| `adca783` | `5004d83` | Claim the M04 correlated-state extraction audit |
| `01e542c` | `ab860c2` | Trace M04 LOCV radial amplitudes and document the state-operator stop |
| `227bde8` | `0d1e4a3` | Close the correlated-state mini-lap with the pinned source evidence |
| `cc91fc6` | `880abd9` | nuclear: queue the two correlator questions for the Binyamin digest |
| `2384278` | `9fa2e47` | nuclear: edge-case protocol for Binyamin; workers classify findings; first batch queued |
| `15943f0` | `66dfb39` | tasks: go wide with per-nuclide papers; edge-case queue is standing, not a blocker |
| `978899b` | `9d89504` | Draft and deduplicate nuclear physics edge cases |
| `39e957d` | `de3a0a5` | anchor-slater-scale: release gates 1-3 and 5 — pn exchange with swapped ket widths (legacy kept selectable), species-weight and intrinsic-skin fixtures, R_LS parameter, secant/curvature readings, design occupations; fixtures pass on tosh |
| `5af28d5` | `ee1f884` | Record upstream nuclear edge-case posts |
| `fac6294` | `b8f17bf` | nuclear: generalize the per-nuclide paper generator; add the decay_rads fetcher (c11 byte-identical) |
| `fa4c37b` | `337b8f3` | m05-fast: cake speed receipt (N=32/48, py vs C), tosh C timings and converged runs; tosh default-BLAS Python partial |
| `65f9fda` | `1279ee0` | m05core: package README, cake re-check at final files; results draft (tosh Python timings pending) |
| `c7fee07` | `bebd4e0` | nuclear: queue BLAS-threading speed tip for Binyamin |
| `5ba9d3d` | `af91ff2` | Validate eight magnesium minima 13.335 MeV below the tournament mesh |
| `e3c046d` | `ffcddf1` | Record competing silicon minima and singleton 16.62 MeV gain |
| `8ab74f0` | `88e6865` | anchor-slater-scale: all release gates pass on cake (anchor_slater.py sha256 01519bc97b9c4fa1): exchange fixtures, species weights, skins, both grids (40Ca trial -412.983015 reproduced to 5e-7 MeV; 96 minima, spreads <=2e-3 MeV), repaired i13/2 cost <=1.4 s and 101 MiB |
| `8d16d5e` | `fd2e49e` | anchor-slater-scale: anchor_slater_run.py validation at final hash (repaired pn exchange), cake |
| `5a8abb3` | `6204fc9` | Freeze multistart confirmation, basin gap and unresolved stop before new trials |
| `82a9e1b` | `88a5aa0` | Apply frozen checkpoint and basin rule; withhold all unresolved forecast values |
| `0aca180` | `0e0b425` | Confirm magnesium against frozen basin rule and tabulate per-count search cost |
| `d195ab0` | `9986ef8` | nuclear: a paper for every NUBASE2020 ground state, decay_rads manifest, index, data notes, spot check |
| `00581c1` | `3d82b25` | nuclear: papers-wide task done, with evidence |
| `479ab95` | `12b440c` | cards: note that decay_rads was fetched later for the papers |
| `1d53fe6` | `bf59c9d` | Record argon seed-zero cost and trial energy as exploratory only |
| `90da505` | `5be5056` | Confirm oxygen and neon on frozen grids; extend silicon after eight-start checkpoint |
| `f55711d` | `8cb26a3` | Retain silicon seeds 8–9 and drive subsequent independent panels to the frozen stop |
| `5d58c8c` | `2950060` | Freeze v2 tetrahedral-growth search and cross-family confirmation before revalidation |
| `0b94312` | `feb33e3` | Bind v2 checkpoints and forecast scorer to frozen search revision |
| `10de046` | `a9ebfd8` | m05-fast: results, tosh speed receipt, converged N=48 tables; close task-nuclear-m05-fast-kernel |
| `0f62edc` | `f4cecda` | nuclear: M05 kernel done; queue M04 Full-K kernel and the drop-in offer |
| `039d53e` | `ff71351` | m04-fast: start task-nuclear-m04-fast-kernel |
| `b30dc5e` | `100dcdd` | anchor-slater-scale: results write-up, radial receipts (pass 1, repaired partial), forward-difference gate receipt; task done |
| `ae59baa` | `9b9b63b` | nuclear: freeze heavy-anchor calculator hash before any reserved evaluation |
| `c5cddc0` | `cb9af51` | Build the frozen heavy-anchor forecast and dev-only controls |
| `d6b1dea` | `7bc9b7d` | Preregister the heavy-anchor executable, inputs and verbatim pass rules |
| `9bc0836` | `ded32d0` | Freeze the non-lockbox lap-end scoring scope |
| `961cb03` | `66c5ec7` | Retain sulfur singleton as exploratory v1 benchmark for v2 |
| `8abdedc` | `e9f7a0a` | Compare v2 confirmations, upper bounds and actual per-count costs against exposed receipts |
| `524e3fd` | `4311caa` | Prefer each seed’s tightened energy to its earlier local-fit endpoint |
| `9990714` | `dcdca8a` | m04core: C kernels for M04's four Full-K GCM functions; golden check passes on cake and tosh |
| `3fdea6d` | `703cf67` | m04core: add q2_slater_batch, work-scaled threads, README, full-run and comparison scripts |
| `f9cac69` | `c1cc9b9` | nuclear: worker brief: long remote runs in background shells; check for orphans |
| `812dc3e` | `59a7fc8` | m04-fast: cake function profile of the unmodified M04 (one BLAS thread) |
| `65fda1d` | `a829d71` | tools/ilk-remote: --detach runs that survive SSH drops, with status/fetch/kill/ps; sync keeps job outputs |
| `44f5b5f` | `20929b0` | tasks: wire computed theory and comparators into per-nuclide papers |
| `4e9d4e0` | `b8c9d51` | m04-fast: C full-run records, thread bit-identity, and a draft edge case on the AMT B(E2) weight's orbital basis |
| `a24783b` | `5992388` | m04-fast: scripted check of the drop-in instructions and the replay command |
| `185b3c7` | `9b8b611` | nuclear/papers: wire committed theory results and conventional comparators into the per-nuclide papers |
| `2a0eff9` | `d284ad6` | tasks: papers theory wiring done, with fill counts and checks |
| `b4e58e7` | `3f76330` | tasks: papers wiring round 2 after the heavy forecast |
| `fb4c842` | `ab25a8a` | Record first independent v2 silicon searches: two vertex hits, no cross-family confirmation yet |
| `44ce7ae` | `b4c0a03` | Confirm v2 oxygen across all seed families and start per-count validation ledger |
| `8d5fd97` | `ea29a91` | m04-fast: cake Python reference run; block fidelity <= 8.7e-12 on every solved matrix; untrack matrix dumps |
| `27dec6b` | `7ba292d` | Validate v2 neon from eight independent starts and measure search cost |
| `41e28e7` | `d3ff29a` | Commit the 288 heavy-anchor predictions before joining any truth |
| `c81c249` | `b35b6be` | Score the heavy-anchor holdout once with the lockbox sealed |
| `b123b62` | `acd5a6b` | Report heavy-anchor panel verdicts and sealed custody |
| `9ad8a58` | `f175526` | nuclear: record heavy-anchor forecast verdict; queue the stress-reading edge case |
| `56fc873` | `90aa456` | Prepare heavy-anchor stress and M04 charge-operator follow-ups |
| `76caa85` | `c8a8b15` | Index heavy-anchor and M04 upstream receipts |
| `86ca4ab` | `ebc1c6e` | Record lap 2 dev gaps and rank fixes before intervention |
| `61e7d9d` | `f1a9d54` | Freeze bounded stress equation, unused observables and validation roster |
| `c56335d` | `1a906e9` | Implement isolated v1 bounded stress on the frozen Slater calculator |
| `9d77834` | `718f2c8` | nuclear/papers: wire heavy-anchor predictions, M04 Hoyle/13C, A=7 gamma, alpha-gas, block-bond and cluster rotor |
| `6fc7d6c` | `71ffbc6` | tasks: papers wiring round 2 done, with fill counts and checks |
| `2b43d12` | `8a4bad8` | Freeze split-first scoring and elastic charge-shape readout before validation |
| `f45e164` | `4bde18f` | Reserve both splits’ secondary-observable scores for the lap-end receipt |
| `04442ce` | `aae12ef` | Register the bounded-model silicon-42 charge-radius forecast before holdout |
| `4f8ba8a` | `395466c` | Trace the dev binding shift to channel energies at unchanged widths |
| `0b55b72` | `402d79c` | Record larger dev gaps for bounded stress before the validation opening |
| `889f7f9` | `f7d1b22` | Confirm v2 magnesium across three families and measure its replay cost |
| `46dcf0e` | `45d1b44` | Seal lap 2 holdout predictions before joining evaluations |
| `f873c89` | `8d9a22c` | Score lap 2 holdout once and stop the bounded stress line |
| `e30d23c` | `4913e30` | Close gap-loop lap 2 with validation and forecast receipts |
| `97c9b92` | `80cc139` | nuclear: forecast ledger (first entry from lap 2); record lap-2 stop |
| `f2d040f` | `e715a36` | tasks: correlated states as preregistered labelled variants |
| `392f4f3` | `8e5d168` | Freeze the primary LOCV state extension and six one-change alternatives |
| `9b5f1fe` | `8412c3d` | Measure correlated-state dev movement and record unresolved carbon-14 transition |
| `001ca24` | `0d0f05c` | Preregister lithium-6 and carbon-12 tests against in-range nuclear comparators |
| `1994c31` | `b796fd0` | Seal correlated lithium and carbon validation estimates before comparison |
| `62d7a88` | `fbb1c21` | Score frozen correlated-state variants: no validation credit after norm replay failures |
| `a60ac0b` | `9af9761` | m04-fast: results, speed receipt and drop-in instructions; close task-nuclear-m04-fast-kernel |
| `e262c25` | `73c6672` | tasks: shared exp and persistent thread pool in common.ilk |
| `9723270` | `70918ba` | nuclear: queue M04 drop-in offer for the digest |
| `1dd64a8` | `d97748b` | Diagnose norm failures and freeze a numerical-only precision rerun |
| `30a9692` | `362701b` | Seal fixed-budget precision estimates before the norm-first score |
| `d5f7eb7` | `5044fe0` | Score precision rerun: norms pass and all three primary comparisons fail |
| `bf0baf5` | `631e865` | nuclear: correlated-state variants fail validation; 4He dev gain did not transfer |
| `4d714fa` | `7223acf` | ilk: move the vector exp and a persistent thread pool into common.ilk; m05core and m04core import them |
| `fbc92aa` | `629b174` | ilk shared pool: lower m04core's thread cap, commit the speed receipt, close the task |
| `0c7405f` | `034f735` | nuclear: drop-in now needs common.ilk; fix dropin.sh and the digest install line |
| `df27bdc` | `4015b69` | Verify refactored M05 builds against prior compiled fixtures and validation endpoints |
| `df41ff9` | `5b11da4` | Record build transition evidence required before using refactored M05 in forecasts |
| `f55c6af` | `e8b6bb6` | Retain three lower exploratory argon starts and update exposed v1 benchmark |
| `6e98a36` | `732ed93` | Requalify refactored cake build bit-for-bit and pin both hashes in validation ledger |
| `c99344f` | `6c82f27` | Confirm low silicon basin in five independent v2 starts across two families |
| `2d676fc` | `d9b1483` | Confirm sulfur low basin from compact and mixed v2 starts at order 40 |
| `f55c03d` | `ac00dad` | Requalify refactored tosh build on prior 36 v2 endpoints and six fine checks |
| `c5d2df5` | `e5a711e` | papers: stop tracking the 3,558 generated nuclide papers (regenerate with make_paper.py --all) |
| `9ba439a` | `090717f` | papers: untrack the 3,558 generated nuclide papers (gitignored; regenerate with make_paper.py --all) |
| `f4b8b95` | `cee56f9` | tasks: ask about papers history rewrite and git-lfs |
| `48f7257` | `ab82ac0` | nuclear: record old-to-new hash map for the papers history rewrite |
| `f7eede0` | `fd0fe8b` | Emit rewritten v2 rule revision while retaining original checkpoint provenance |
| `bb784b0` | `8a263dc` | daily: nuclear lab story for 2026-12-07 |
| `bb01dde` | `af30d1a` | Record calcium SSH loss and preserve the remote panel for recovery |
| `993605c` | `12d5e72` | Track surviving calcium panel and arrange read-only recovery on exit |
| `f062841` | `2cb3a7b` | Freeze radius benchmark folds and validation-only promotion rule |
| `2f163f3` | `7e33e36` | Run bounded radius residual ensembles on gold’s Asahi GPU |
| `37cbe13` | `c864962` | Record gold GPU inner-fold radius evaluation |
| `bf2f62e` | `d5d410e` | Benchmark fold-excluded charge-radius residuals on the tosh GPU |
| `dc2ca45` | `b49affd` | Publish immediate charge-radius estimates with fold-gated local refinement |
| `e571d28` | `805d549` | Curate chain-blocked development charge radii with ID-first custody |
| `e865e19` | `b7468d0` | Benchmark progressive charge-radius residual diffusion on cake Metal |
| `67dc1bb` | `e152c68` | Cross-check thirteen empirical contenders and freeze validated radius checkpoint |
| `180f33b` | `7c91bd0` | Record one-shot dev assessment after checkpoint freeze |
| `4e49449` | `6e0301b` | Measure direct-packet M05 charge radii against matching projected winners on GPU |
| `02e42f0` | `ff0fc5b` | anytime: M05 radius-only projection reproduces upstream to 2e-15 fm at ~300x less time (worker stopped by quota; committed by orchestrator) |
| `162e2ec` | `2c11088` | anytime: morning entry point and HTML chart demo (unfinished; worker stopped by quota) |
| `44c773d` | `086fd97` | log: anytime radius GAN debates (empirical: converged; AMT: stopped at round 1, Astra quota out) |
| `09d6e1f` | `ab13440` | anytime: one-command morning demo (theory-first summary + standalone HTML, stdlib only) |
| `e172461` | `cc2ddd7` | anytime: batched GPU M05 radius projection (CUDA, Metal); FP32 within 2.2e-7 fm on 1152 jittered configs (OURS-numerics) |
| `ed9e9a8` | `52b17d9` | anytime: morning demo tabulates the batched GPU projection receipts |
| `ac40cf6` | `926c162` | anytime: batched GPU M05 projection energy in FP32 (CUDA, Metal); 4-per-core check within 4e-4 MeV |
| `53acd2b` | `221c58c` | anytime: fastsearch adjoint (reverse-mode) gradient of the m05core projection and v2-ladder runner |
| `6d842e1` | `04c61d4` | anytime: morning demo tabulates GPU energy receipts; raw run dirs only counted |
| `b67af07` | `ae0e959` | anytime: GPU projection results and receipts: 1152 jittered configs, radius 2.2e-7 fm, E_LOCV4 within 5.1e-4 MeV in FP32 (OURS-numerics) |
| `1bb7f9d` | `0e62c1a` | anytime: M05 scale sweep (0.6-1.4x, cake) and radius ladder (297 configs, tosh); preregister combined error bar before fresh run |
| `4450d68` | `7f91848` | anytime: fastsearch GPU driver (batched FD, transpose pairing), v2-receipt report; adjoint ladder reproduces 16/16 24Mg/32S starts |
| `5c0313e` | `655beb4` | anytime: morning demo shows scale report headlines and shape-search gradient timings |
| `6243edf` | `9ecad0a` | anytime: log fold -1 display incident; mark fold -1 spent |
| `e2a7ef8` | `7831551` | M05 scale sensitivity: 7/9 picks on grid edge, dr_E/dsc 0.46-0.84; anytime radius ladder, combined bar passes preregistered fresh set |
| `32c5d35` | `724def7` | gates: queue M05 scale-edge finding and speed results for the next digest |
| `6d454ee` | `2699511` | m05core: radius-only column rproj (c99, x86_64_v3); amt_radius uses it |
| `cd2d10d` | `3986e1d` | gates: queue rotation-dedup edge case for the digest |
| `82d359c` | `6174942` | Confirm argon v2 basin at the eight-start checkpoint (3/8, compact and vertex, 2.0 ks/start on cake) |
| `96dd072` | `09b2105` | anytime: fastsearch results: >10x free alpha-centre search in the v2 basins (adjoint and GPU gradients), receipts |
| `68ecfc5` | `1890ed9` | anytime: drop superseded fastsearch launcher |
| `97842a2` | `d5ce678` | Freeze v3 alpha-shape search rule: v2 starts and acceptance, adjoint/GPU gradients and carried Hessian |
| `cd52512` | `c8d6740` | Implement v3 search driver, concurrent panel and v3 pooling (rule 97842a2); scorer requires v3 |
| `1bded07` | `4ba52c5` | Requalify committed m05core binding 4bde8ae on cake and tosh for v3 (22/22 bit-identical to prior builds) |
| `5a2832f` | `82a8d13` | m05core: radius-only preparation column rprep; amt_radius uses it |
| `0b58d38` | `5f6f994` | diffseed: score-based alpha-centre seeds (LOCO 4-8), searches for n=4..8 and v2-screen comparator n=4..7 |
| `08bc326` | `f74f1af` | Record v2 calcium panel stopped for cost during start 0 (superseded by v3) |
| `1c2ee85` | `3e22c16` | Add v3 forecast assembly from final per-count checkpoints (cost-capped counts enter as unresolved) |
| `5866ed3` | `890bb84` | anytime: fastsearch GPU reverse-mode gradient (CUDA, persistent Metal server) as new engine gpu-adj; cpu/gpu/auto unchanged for the v3 rule |
| `09baab5` | `18de1d9` | m05core: move rprep's binding to m05prep.py; restore m05core.py byte for byte |
| `69c0ffc` | `cfa49df` | anytime: fastsearch basin-mismatch diagnostic |
| `59f3513` | `1ecd08c` | Validate v3 on 4-9 alpha: all restart-confirmed with v2's memberships, within 0.00004 MeV; 36Ar 26x faster on cake |
| `3c69418` | `0da98f4` | anytime: fastsearch gpu-adj benchmark (24Mg/28Si/32S), interface contract; 28Si seed 1 leaves v2's minimum under the carried Hessian |
| `f1a218b` | `c635d04` | anytime: AMT chart: first-draft E and r_E per (Z,N) from Binyamin's equations with provenance tags |
| `4b3d387` | `39e97a1` | anytime: second fold -1 head incident; reserved folds go in a separate file |
| `2208dff` | `2208dff` | Squashed 'repos/asymmetric-tensor/' changes from 03af72a..22b2b43 |
| `fb99942` | `a6512cc` | Update repos/asymmetric-tensor to upstream 22b2b43 (squashed subtree pull) |
| `cc2c25a` | `15dca88` | cards: untrack the 45 MB regenerable properties.csv (rebuild with build/build.py) |
| `4e31861` | `5771b65` | repo: ignore trivially regenerable outputs and rebuild them on demand |
