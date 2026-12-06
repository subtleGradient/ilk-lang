# Deuteron binding — fitted calibration, UNRATIFIED

[Registration](../../registration-v2.md) `dda6e4e`, schedule `ae30aeb`, seal `96292ce`, four raw attempts `8040519`. Both interactions used this observable in their historical fits. The reported energies correspond to their fixed discrete operators, not continuum extrapolations. Reference: CODATA 2022, 2224.56640(38) keV. One observation group.

| Method | Binding magnitude on both hosts (MeV) | Median of 3 warm forward evaluations, cake / tosh | Independent verification and 1 keV grade |
|---|---:|---:|---|
| M03 strict T | 2.2245699993653494 | 45.04 / 70.92 ms | Endpoint counts (0,1); fitted reproduction passes, residual +3.60 eV. |
| Argonne v18 C | 2.2247012259905867 (uncertified) | 1218.40 / 2023.53 ms | Counts (1,1): lowest level already lies below the lower endpoint. Unresolved, not a physics miss. Mesh-change diagnostic 0.381 keV flagged. |

See [T grade](grade-T.json), [C grade](grade-C.json) and [schedule mapping host to attempt directory](schedule.json) for raw cold/warm timers, verification, setup and toolchain identities. This is a wall-clock ratio between these particular implementations and meshes, not a minimum cost at matched accuracy. Per evaluation T requested 36,485 Gaussians; C called its partial-wave potential 9,599 times. Neither has full primitive counts. Gas total and cap compliance unknown. The evaluated-mass fallback is not authorized because T has a certified enclosure on both hosts. Reopen C with a new preregistered primary accuracy improvement, not a retrospective change to endpoint acceptance.
