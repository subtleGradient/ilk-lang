# History rewrite, 2026-12-07: generated papers removed

Approved by the user ("We can force push if you need to"). `git filter-branch --index-filter` removed
`nuclear/papers/nuc-*.md` (about 87 MB per version, three versions) from the 81 commits after
`5440f8f^` on `lane/nuclear`. Nothing else changed: the final tree is byte-identical, and author and
commit dates and messages are preserved. Commit *order*, which is the preregistration proof, is unchanged.

**Hashes cited before this rewrite refer to the old commits.** Resolve them with this table
(short hashes as cited in results files and GitHub issues). The old tip was `c4b9bc8`; the new tip
before this file was `f4b8b95`.

| Old | New | Time | Subject |
|---|---|---|---|
| `5440f8f` | `d195ab0` | 14:24 | nuclear: a paper for every NUBASE2020 ground state, decay_rads manifest, index, data notes, spot check |
| `da94dbc` | `00581c1` | 14:25 | nuclear: papers-wide task done, with evidence |
| `42ba386` | `479ab95` | 14:25 | cards: note that decay_rads was fetched later for the papers |
| `d1688e2` | `1d53fe6` | 14:34 | Record argon seed-zero cost and trial energy as exploratory only |
| `3264471` | `90da505` | 14:35 | Confirm oxygen and neon on frozen grids; extend silicon after eight-start checkpoint |
| `d817b42` | `f55711d` | 14:53 | Retain silicon seeds 8–9 and drive subsequent independent panels to the frozen stop |
| `b1ce2c4` | `5d58c8c` | 14:58 | Freeze v2 tetrahedral-growth search and cross-family confirmation before revalidation |
| `9bd5f9b` | `0b94312` | 14:59 | Bind v2 checkpoints and forecast scorer to frozen search revision |
| `b2246a7` | `10de046` | 15:12 | m05-fast: results, tosh speed receipt, converged N=48 tables; close task-nuclear-m05-fast-kernel |
| `f68541e` | `0f62edc` | 15:12 | nuclear: M05 kernel done; queue M04 Full-K kernel and the drop-in offer |
| `ab227b7` | `039d53e` | 15:13 | m04-fast: start task-nuclear-m04-fast-kernel |
| `496b5e2` | `b30dc5e` | 15:13 | anchor-slater-scale: results write-up, radial receipts (pass 1, repaired partial), forward-difference gate receipt; task done |
| `99b88fe` | `ae59baa` | 15:14 | nuclear: freeze heavy-anchor calculator hash before any reserved evaluation |
| `7210c0c` | `c5cddc0` | 15:21 | Build the frozen heavy-anchor forecast and dev-only controls |
| `4e33b79` | `d6b1dea` | 15:22 | Preregister the heavy-anchor executable, inputs and verbatim pass rules |
| `bad6b8f` | `9bc0836` | 15:27 | Freeze the non-lockbox lap-end scoring scope |
| `c950544` | `961cb03` | 15:30 | Retain sulfur singleton as exploratory v1 benchmark for v2 |
| `a87007c` | `8abdedc` | 15:31 | Compare v2 confirmations, upper bounds and actual per-count costs against exposed receipts |
| `e2fcf8b` | `524e3fd` | 15:31 | Prefer each seed’s tightened energy to its earlier local-fit endpoint |
| `1b71cb5` | `9990714` | 15:44 | m04core: C kernels for M04's four Full-K GCM functions; golden check passes on cake and tosh |
| `21b8935` | `3fdea6d` | 15:55 | m04core: add q2_slater_batch, work-scaled threads, README, full-run and comparison scripts |
| `0e0727e` | `f9cac69` | 15:56 | nuclear: worker brief: long remote runs in background shells; check for orphans |
| `dfd3a00` | `812dc3e` | 16:02 | m04-fast: cake function profile of the unmodified M04 (one BLAS thread) |
| `6315f54` | `65fda1d` | 16:06 | tools/ilk-remote: --detach runs that survive SSH drops, with status/fetch/kill/ps; sync keeps job outputs |
| `a43d7a2` | `44f5b5f` | 16:07 | tasks: wire computed theory and comparators into per-nuclide papers |
| `7337e36` | `4e9d4e0` | 16:15 | m04-fast: C full-run records, thread bit-identity, and a draft edge case on the AMT B(E2) weight's orbital basis |
| `4ba4689` | `a24783b` | 16:17 | m04-fast: scripted check of the drop-in instructions and the replay command |
| `e274030` | `185b3c7` | 16:18 | nuclear/papers: wire committed theory results and conventional comparators into the per-nuclide papers |
| `fe36077` | `2a0eff9` | 16:19 | tasks: papers theory wiring done, with fill counts and checks |
| `c9b09a9` | `b4e58e7` | 16:19 | tasks: papers wiring round 2 after the heavy forecast |
| `9978553` | `fb4c842` | 16:26 | Record first independent v2 silicon searches: two vertex hits, no cross-family confirmation yet |
| `568dbdd` | `44ce7ae` | 16:28 | Confirm v2 oxygen across all seed families and start per-count validation ledger |
| `3d34da0` | `8d5fd97` | 16:39 | m04-fast: cake Python reference run; block fidelity <= 8.7e-12 on every solved matrix; untrack matrix dumps |
| `e924ecf` | `27dec6b` | 16:42 | Validate v2 neon from eight independent starts and measure search cost |
| `659d9b2` | `41e28e7` | 17:16 | Commit the 288 heavy-anchor predictions before joining any truth |
| `c77891b` | `c81c249` | 17:16 | Score the heavy-anchor holdout once with the lockbox sealed |
| `99aa7f7` | `b123b62` | 17:19 | Report heavy-anchor panel verdicts and sealed custody |
| `45eaaad` | `9ad8a58` | 17:19 | nuclear: record heavy-anchor forecast verdict; queue the stress-reading edge case |
| `10aaf47` | `56fc873` | 17:21 | Prepare heavy-anchor stress and M04 charge-operator follow-ups |
| `0f5c680` | `76caa85` | 17:22 | Index heavy-anchor and M04 upstream receipts |
| `7587a5b` | `86ca4ab` | 17:23 | Record lap 2 dev gaps and rank fixes before intervention |
| `43b5ccb` | `61e7d9d` | 17:24 | Freeze bounded stress equation, unused observables and validation roster |
| `914c97d` | `c56335d` | 17:25 | Implement isolated v1 bounded stress on the frozen Slater calculator |
| `db0e993` | `9d77834` | 17:25 | nuclear/papers: wire heavy-anchor predictions, M04 Hoyle/13C, A=7 gamma, alpha-gas, block-bond and cluster rotor |
| `e68f81e` | `6fc7d6c` | 17:26 | tasks: papers wiring round 2 done, with fill counts and checks |
| `30c5f58` | `2b43d12` | 17:27 | Freeze split-first scoring and elastic charge-shape readout before validation |
| `dd07831` | `f45e164` | 17:28 | Reserve both splits’ secondary-observable scores for the lap-end receipt |
| `9a84de5` | `04442ce` | 17:29 | Register the bounded-model silicon-42 charge-radius forecast before holdout |
| `81634e1` | `4f8ba8a` | 17:30 | Trace the dev binding shift to channel energies at unchanged widths |
| `073e760` | `0b55b72` | 17:32 | Record larger dev gaps for bounded stress before the validation opening |
| `cb1001e` | `889f7f9` | 17:33 | Confirm v2 magnesium across three families and measure its replay cost |
| `4bc0896` | `46dcf0e` | 17:34 | Seal lap 2 holdout predictions before joining evaluations |
| `a179df4` | `f873c89` | 17:35 | Score lap 2 holdout once and stop the bounded stress line |
| `c48f2e1` | `e30d23c` | 17:35 | Close gap-loop lap 2 with validation and forecast receipts |
| `76adeaf` | `97c9b92` | 17:35 | nuclear: forecast ledger (first entry from lap 2); record lap-2 stop |
| `b9d3bf9` | `f2d040f` | 17:36 | tasks: correlated states as preregistered labelled variants |
| `08ae8f6` | `392f4f3` | 17:38 | Freeze the primary LOCV state extension and six one-change alternatives |
| `abd0981` | `9b5f1fe` | 17:51 | Measure correlated-state dev movement and record unresolved carbon-14 transition |
| `0625f75` | `001ca24` | 17:52 | Preregister lithium-6 and carbon-12 tests against in-range nuclear comparators |
| `eaefca3` | `1994c31` | 18:05 | Seal correlated lithium and carbon validation estimates before comparison |
| `f32c190` | `62d7a88` | 18:06 | Score frozen correlated-state variants: no validation credit after norm replay failures |
| `17f3f31` | `a60ac0b` | 18:12 | m04-fast: results, speed receipt and drop-in instructions; close task-nuclear-m04-fast-kernel |
| `44e42cb` | `e262c25` | 18:12 | tasks: shared exp and persistent thread pool in common.ilk |
| `3f4041b` | `9723270` | 18:12 | nuclear: queue M04 drop-in offer for the digest |
| `1cfb6c7` | `1dd64a8` | 18:16 | Diagnose norm failures and freeze a numerical-only precision rerun |
| `94c14e6` | `30a9692` | 18:38 | Seal fixed-budget precision estimates before the norm-first score |
| `f1e1a3c` | `d5f7eb7` | 18:39 | Score precision rerun: norms pass and all three primary comparisons fail |
| `9911560` | `bf0baf5` | 18:39 | nuclear: correlated-state variants fail validation; 4He dev gain did not transfer |
| `07f6c56` | `4d714fa` | 18:41 | ilk: move the vector exp and a persistent thread pool into common.ilk; m05core and m04core import them |
| `bcd87c1` | `fbc92aa` | 19:44 | ilk shared pool: lower m04core's thread cap, commit the speed receipt, close the task |
| `a70ed49` | `0c7405f` | 19:45 | nuclear: drop-in now needs common.ilk; fix dropin.sh and the digest install line |
| `524176a` | `df27bdc` | 19:46 | Verify refactored M05 builds against prior compiled fixtures and validation endpoints |
| `0aded6d` | `df41ff9` | 19:46 | Record build transition evidence required before using refactored M05 in forecasts |
| `e60a9de` | `f55c6af` | 20:14 | Retain three lower exploratory argon starts and update exposed v1 benchmark |
| `30513fc` | `6e98a36` | 20:16 | Requalify refactored cake build bit-for-bit and pin both hashes in validation ledger |
| `9fafd55` | `c99344f` | 20:30 | Confirm low silicon basin in five independent v2 starts across two families |
| `5edea40` | `2d676fc` | 20:56 | Confirm sulfur low basin from compact and mixed v2 starts at order 40 |
| `03e74a7` | `f55c03d` | 21:00 | Requalify refactored tosh build on prior 36 v2 endpoints and six fine checks |
| `f77681b` | `c5d2df5` | 21:55 | papers: stop tracking the 3,558 generated nuclide papers (regenerate with make_paper.py --all) |
| `03fa80a` | `9ba439a` | 21:55 | papers: untrack the 3,558 generated nuclide papers (gitignored; regenerate with make_paper.py --all) |
| `c4b9bc8` | `f4b8b95` | 21:55 | tasks: ask about papers history rewrite and git-lfs |
