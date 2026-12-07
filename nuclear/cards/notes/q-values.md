# Decay and reaction Q-values

Q is the energy released; Q > 0 means the process is energetically allowed. It is computed from atomic mass excesses Δ.

| card key | meaning | relation | file |
|---|---|---|---|
| `q_alpha` | α decay (Z,N)→(Z−2,N−2)+α | Δ(Z,N) − Δ(Z−2,N−2) − Δ(⁴He) | rct1 |
| `q_beta_minus` | β⁻ decay (Z,A)→(Z+1,A) | Δ(Z,A) − Δ(Z+1,A) | mass_1 |
| `q_ec` | electron capture (Z,A)→(Z−1,A) | Δ(Z,A) − Δ(Z−1,A) | −(Q_β⁻ of (Z−1,A)) from mass_1, flag `sign_flipped` |
| `q_2beta_minus` | double β⁻ | Δ(Z,A) − Δ(Z+2,A) | rct1 |
| `q_4beta_minus` | quadruple β⁻ | Δ(Z,A) − Δ(Z+4,A) | rct2 |
| `q_ec_p` | AME's Q(εp): electron capture followed by proton emission | | rct1 |
| `q_beta_minus_n` | AME's Q(β⁻n): β⁻-delayed neutron emission | | rct1 |
| `q_d_alpha`, `q_p_alpha`, `q_n_alpha` | AME's Q(d,α), Q(p,α), Q(n,α) listed on this nuclide's line | | rct2 |

β⁺ emission requires Q_β⁺ = Q_EC − 2m_ec² (about Q_EC − 1022 keV) > 0. With atomic masses, Q_EC already accounts for the captured electron.

Uncertainties come from AME and include the mass correlations. `#` means estimated (conventional).

Source: M. Wang et al., *The AME 2020 atomic mass evaluation (II)*, Chin. Phys. C 45, 030003 (2021). Files rct1.mas20 and rct2.mas20 use the format a1,i3,1x,a3,i3,1x,6(f12.4,f10.4).
