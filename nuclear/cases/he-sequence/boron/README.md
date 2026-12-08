# B IV transfer: failed; stop

The NIST ASD v5.12 (2024) B IV ground-state ionization threshold is **(259.374379) ± 0.000009 eV**. The single returned row is for Z = 5, ground level ¹S₀; it is the energy to ionize B³⁺ to B⁴⁺. Parentheses denote a theoretical value, reference L10054 ([Drake 1988](https://doi.org/10.1139/p88-100)), not an independent measurement. The row does not identify a boron isotope; no isotope assignment or adjustment was made.

[Raw HTML response](asd.html) from the [exact B IV query](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=B+IV&units=1&format=0&order=0&at_num_out=on&sp_name_out=on&level_out=on&e_out=0&unc_out=on&biblio=on), retrieved 2026-12-06. The same response states the edition in its citation. SHA-256: `bb7578b979fcea92e7f8c36104c5193f2584ccf87c7537b88e8fca2b5be2ad72`.

The [gate](../../../../log/2026/12/2026-12-06-astrapair-gan-he-sequence/FINAL.md) and [forward outputs](../forward.jsonl) were committed before this public-data lookup (pre-lookup HEAD `2ca70da09ae67b4d53b6a5a41d1d5fa1e43e8737`). With quoted uncertainty 0.000009 eV and last-digit increment 0.000001 eV, the gate uses **[259.3743695, 259.3743885] eV** (uncertainty plus half an increment on either side). Signed errors below are frozen prediction minus reference, rounded to 0.0001 meV after subtraction.

| Method | Frozen prediction (eV) | Central error (meV) | Error across interval (meV) |
|---|---:|---:|---:|
| Screened | 257.76410799415595 | −1610.2710 | [−1610.2805, −1610.2615] |
| Sheet extension | 259.2947484704924 | −79.6305 | [−79.6400, −79.6210] |
| PT2 | 259.39706816638164 | +22.6892 | [+22.6797, +22.6987] |
| PT3 | 259.3497256250073 | −24.6534 | [−24.6629, −24.6439] |

Even at its closest endpoint the sheet misses by 79.6210 meV, exceeding the 50 meV ceiling. Throughout the interval it beats screened but loses to both PT2 and PT3. The stop rule therefore ends the transfer sequence here, without retuning or replacing the target.

The previously exposed **259.350949 eV** value in the [fixed comparison](../../../../log/2026/12/2026-12-06-astrapair-gan-he-sequence/FINAL.md) matches the predictions’ nonrelativistic infinite-mass Hamiltonian. It is distinct from the physical ASD threshold scored here; PT3 was closest on that matched row, whereas PT2 is closest on the ASD row.
