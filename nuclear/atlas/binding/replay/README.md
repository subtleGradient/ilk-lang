# Sparse ground-state binding replay

[Light-nuclide results and matched-control summaries](results.md) cover **31 variant–nuclide pairs on 12 identities**. All are in the \(A=1\)–19 band. The chart-wide control has 2,548 eligible identities; no upstream variant has that denominator. The broadest upstream layer is the ordinary Module 04 table, with ten scored identities. These are descriptive comparisons to evaluated data, not blind tests.

- [variants.csv](variants.csv) contains every disposition, exact token, source location, uncertainty field and, where admitted, the electronic correction (MeV **per nucleus**) and the model, reference and control values (MeV **per nucleon**).
- [bands.csv](bands.csv) contains all methods, including calibration-only ones, overall and in all five mass bands. `documented_keys` counts distinct identities with attributable output for that method. Scored, calibration-only, comparator, duplicate, usable-without-output and unusable-reference counts partition each census. Broader applicability is unknown. Zero assigned failures does not mean every script succeeded.
- [binding-v1.json](binding-v1.json) freezes the formulas, empirical inputs, groups, script and transcript hashes, comparison conventions, and expression and print lines. Each candidate is identified by the pinned [observation index](../../upstream/observations.csv) hash and its one-based **data** record number. The contract was locally committed at `37b0e03` before subtraction.

## What the denominators exclude

Of the 38 indexed ground energies, five deuteron entries use the calibration target, one alpha is a restricted-basis internal comparator, and one alpha recomputes an already represented matrix element. The rest are scored once per method and identity. Module 01 records 14 and 15 have different token offsets on the same line. The ordinary ⁸Be table and the section 19 variants address the ground resonance even when the model binds it. The section 20 single-matrix ¹⁴N uses its lowest state.

All four [section 20 cluster tokens](../../../upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.out#L93) were already indexed: deuteron is a same-target check, triton and helion are internal-cluster calculations, and alpha recomputes the [section 19 isolated core](../../../upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.out#L79) with the same width and zero Gordon contribution. The ordinary internal cluster solves without a separately printed absolute energy do not supply further tokens. A later section 20 literal reuses the calculated Soldner ⁸Be energy; it is not a second output. See the [calibration and basis history](../../../upstream/history-light-results.md).

The [exceptions ledger](../../upstream/exceptions.csv) is retained with its original SHA-256. Its first two entries cite the [last progress marker](../../../upstream/replay/cb149d3/cake/temp.out#L3) and [exception](../../../upstream/replay/cb149d3/cake/temp.err#L8) from **one failed run**. The [receipt](../../../upstream/replay/cb149d3/cake/temp.receipt.txt) gives source and trimmed-run hashes and exit code 1. No failed identity can be assigned; the other two exceptions concern different observables.

## Reproduce

From the repository root, with the pinned NUBASE, AME and [Geant4 v11.2.0 implementation](https://raw.githubusercontent.com/Geant4/geant4/v11.2.0/source/particles/management/src/G4NucleiProperties.cc) in `CACHE`:

```sh
python3 -B nuclear/atlas/binding/replay/score.py CACHE --out OUT
```

CSV evidence paths are relative to this directory. The scorer checks all frozen source hashes, exact equality of candidate IDs, receipt success, token positions and unique score keys before writing results. Positive signed residual means overbinding. The 90th percentile uses sorted absolute residual at rank `ceil(0.90 n)`; empty distributions report `NA`.

Two cached stdlib passes on `tosh` took 0.023 s each, excluding retrieval and manual audit. The three generated outputs compared byte-for-byte equal. Removing record 14 or 15 individually failed reconciliation; each band and method's counts summed to its census.
