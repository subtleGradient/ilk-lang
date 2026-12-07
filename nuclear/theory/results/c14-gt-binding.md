# Binding gate: proceed to ¹⁴C → ¹⁴N

Both ground states pass the [preregistered gate](c14-gt-prereg.md).
All energies below are differences of M04 energies in the [full run at
03af72a](m05-final-audit-work/m04/m04-full-cake.txt), archived in `5ec5b55`.
The ¹⁴C and ¹⁴N ground states are at −99.006 and −100.891 MeV; positive
separation means the fragments lie above the ground state.

| Parent | Fragments | Separation (MeV) | M04's printed comparison (MeV) | Ratio |
|---|---|---:|---:|---:|
| ¹⁴C | ¹²C + 2n | 6.718 | 13.123 | 0.512 |
| ¹⁴C | ¹³C + n | 8.192 | — | — |
| ¹⁴N | ¹²C + d | 6.458 | 10.272 | 0.629 |
| ¹⁴N | ¹³C + p | 10.077 | — | — |
| ¹⁴N | ¹⁰B + α | 11.704 | — | — |

M04 prints the ¹²C+2n and ¹²C+d separations directly; the latter differs
by 0.001 MeV from subtracting rounded energies. The other entries use its
printed ¹³C (−90.814), ¹⁰B (−60.944) and α (−28.243) energies. M04's
¹³C is neutron-unbound, making ¹²C+2n a lower breakup limit for ¹⁴C
than the formal ¹³C+n comparison. Both named comparison ratios clear the
frozen 0.5 floor; neither indicates precise binding. The reference column
is transcribed from M04, which gives no uncertainties there.

The archived run took 2178.58 s and 6,638,206,976 bytes peak RSS on cake
([timing](m05-final-audit-work/m04/m04-full-cake.time)). No new energy
calculation or transition measurement was needed for this gate.
