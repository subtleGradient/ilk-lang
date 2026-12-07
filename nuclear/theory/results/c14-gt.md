# ¹⁴C β decay: M04 misses the hindrance

The two M04 ground states pass the [binding gate](c14-gt-binding.md), but
give a strong 0⁺→1⁺ transition: **|M_GT| = 2.01274, B_GT = 4.05114**.
The strength is **1.17 million times** the value inferred from the measured
comparative half-life. Both [preregistered tests](c14-gt-prereg.md) fail:
the qualitative ceiling was 0.01 and the quantitative tolerance was a
factor of three. With the measured endpoint, M05 Stage 4B gives **1.83 days**
at Σ=0, compared with the [NUBASE2020](https://doi.org/10.1088/1674-1137/abddae)
half-life of **5.70(3) thousand years**.

| Ground-state transition | \|M_GT\| | B_GT |
|---|---:|---:|
| M04, one-body operator | 2.01274 | 4.05114 |
| Maris et al., NN only | 0.275 | 0.075625 |
| Maris et al., NN+3N, c_D = −0.2 | 0.063 | 0.003969 |
| Maris et al., NN+3N, c_D = −2.0 | 0.013 | 0.000169 |
| Inferred from measured log ft | 0.001861 | 3.462 × 10⁻⁶ |

The conventional amplitudes are the magnitudes of the **total** sums in
[Maris et al., Table I](https://arxiv.org/html/1101.5124v1), Nmax=8 and
ℏΩ=14 MeV, without quoted uncertainties. The last coupling was preferred
by this decay. Even the NN-only calculation is closer than M04. The
experimental row uses [ENSDF log ft = 9.040(3)](https://www.nndc.bnl.gov/nudat3/getdecaydataset.jsp?nucleus=14N&dsid=14c%20bM%20decay&unc=y);
its strength interval from the quoted uncertainty alone is
(3.438–3.486) × 10⁻⁶. M04 implies log ft = 2.972 under the same allowed-decay
convention. The inferred strength is an effective experimental comparison;
it does not separate one-body and exchange currents.

**Half-lives.** The [Stage 4B scorer](../machines/c14_gt_score.py) uses zero
Fermi strength, daughter Z=7 and the ENSDF endpoint 156.475(4) keV. The
phase-space integral is 0.00607034. M05 supplies **no typed ¹⁴C Σ**, so
that half-life is unavailable. Transferring the nearest-A typed Σ=0.30
from ¹⁵O, as preregistered, changes 1.83 days to **2.38 days**; this is a
sensitivity check, not a separate successful prediction. [Score receipt](c14-gt-score.json).

**State and numerical checks.** The [state export](c14-gt-states.json)
reproduces M04 energies −99.00636 and −100.89081 MeV for ¹⁴C and ¹⁴N
respectively. Each state retains four natural modes from five prescribed
configurations. The [transition calculator](../machines/c14_gt.py)
reproduces the source overlap matrices within 2.6 × 10⁻¹⁶. Normalizing
the same mixtures on the full angular grid gives projected norms 0.90439
and 2.60193, respectively, before division. The Hamiltonian was not refit
on that grid.

The cofactor signs agree with explicit deletion within 9 × 10⁻¹⁷ and
the determinant replacement check within 1.6 × 10⁻¹⁶. Both laboratory
components recover √6 for the two-particle control. For ¹⁴C the reduced
amplitudes from q=+1 and q=0 differ by less than 10⁻¹⁴ on the final
(48 azimuth, 24 polar) grid. Doubling from (24,12) changed either
magnitude by less than 2.3 × 10⁻¹⁰. The 25 weighted configuration-pair
amplitudes have absolute values summing to 6.7943; their coherent sum
has magnitude 2.0127. There is partial cancellation in this basis, far
short of the observed suppression. [Raw receipt](c14-gt-raw.json);
[serialization restart disclosure](c14-gt-deviations.md).

## For Binyamin

At `03af72a`, ¹⁴C and ¹⁴N bind against the tested breakup channels.
Their five-configuration ground-state mixtures with the one-body GT
operator nevertheless give B_GT=4.05, versus about 3.46 × 10⁻⁶ from ft.
This tests the specified states and current together; it does not identify
which would need to change to reproduce the cancellation.
