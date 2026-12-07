# ENSDF via the IAEA LiveChart API

The ENSDF worker's rows (`data/ensdf/`) come from the IAEA Nuclear Data Section's LiveChart of Nuclides data API. That API serves adopted levels and γ rays from **ENSDF**, the Evaluated Nuclear Structure Data File, the evaluated database of nuclear level schemes. Nuclear moments come from N.J. Stone's IAEA tables. Fetch details, editions and per-nuclide evaluation cut-off dates are in the ENSDF worker's files under `data/ensdf/`.

Points to keep in mind:

- An ENSDF level `nuc-Z-N-L<k>` and a NUBASE state `nuc-Z-N-m<i>` can be the same physical state. `same_state_as` links them, and the flag `delta_keV=` records how far the two quoted energies differ.
- ENSDF brackets tentative spin-parity assignments, including those based on systematics. NUBASE2020 separates systematics with `#` instead, so ENSDF and NUBASE `spin_parity` rows can legitimately differ in brackets. See [spin-parity](spin-parity.md).
- `magnetic_moment` is in nuclear magnetons (`mu_N`) and `quadrupole_moment` in barn (`b`).
