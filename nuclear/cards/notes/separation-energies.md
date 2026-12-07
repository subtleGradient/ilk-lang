# Separation energies S_n, S_p, S_2n, S_2p

A separation energy is the energy needed to remove one or two nucleons from the ground state. It follows from ground-state atomic mass excesses Δ:

- S_n(Z,N) = Δ(Z,N−1) + Δ(n) − Δ(Z,N)
- S_p(Z,N) = Δ(Z−1,N) + Δ(¹H) − Δ(Z,N)
- S_2n(Z,N) = Δ(Z,N−2) + 2Δ(n) − Δ(Z,N)
- S_2p(Z,N) = Δ(Z−2,N) + 2Δ(¹H) − Δ(Z,N)

Proton separation uses the hydrogen *atom*, so the electron counts balance.

A **negative** S_n or S_p means the ground state is unbound against emitting that particle. Such nuclides can still be observed as resonances, e.g. ⁷H or ⁵Li. Along an isotopic chain, the point where S_n or S_p first turns negative is the neutron or proton **drip line**. The cards do not draw a drip line, because beyond the measured masses it depends on a mass model.

**Source of the numbers:** AME2020 computes these from the adjusted masses, including their correlations. S_n and S_p come from `rct2_1.mas20.txt`; S_2n and S_2p come from `rct1.mas20.txt`. A value is marked `#` (conventional) if any mass involved is estimated. Unmarked values are *measured* in the sense of [ame-mass-evaluation](ame-mass-evaluation.md).

Source: M. Wang et al., *The AME 2020 atomic mass evaluation (II)*, Chin. Phys. C 45, 030003 (2021).
