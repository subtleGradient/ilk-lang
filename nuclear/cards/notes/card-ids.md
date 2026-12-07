# Card ids

The grammar is defined in [schema.md](../schema.md#1-card-ids). Examples:

- `nuc-6-6` is ¹²C (Z=6, N=6).
- `nuc-73-107-m1` is NUBASE2020's first non-ground state of ¹⁸⁰Ta, the long-lived isomer ¹⁸⁰ᵐTa.
- `atom-26` is the element iron.
- `ion-2-2-q1` is ⁴He⁺.
- `exotic-muonic-hydrogen` is muonic hydrogen.

`-m<i>` keeps NUBASE2020's own state index *i*. NUBASE uses indices 1 and 2 for isomers and 3 to 6 for further isomers, levels or resonances, so check the card's `nubase_letter`, half-life and excitation energy before calling a state an isomer.
