# Tritium β decay: frozen one-body GT test

Exposed transition, independent computation, no fitting. Freeze before any transition
calculation. Primary: the two normalized M03 `d2bda8d` eigenstates from
[`capture_m03_trinucleons`](../machines/trinucleon_ff.py). Secondary: if the
[LOCV lane](../../../.tasks/task-nuclear-calc-trinucleon-ff-locv-self.md) has committed
both M04 `03af72a` states, use its exported packets and coefficients, not inferred
wavefunctions from charge densities or energies. Keep the rows separate.

**Operator (ours):** zero-momentum impulse approximation, Σᵢ σᵢ τᵢ⁺, with Pauli
σ and ⟨p|τ⁺|n⟩ = 1. No axial coupling in the matrix element, exchange current,
radius contraction, or fitted quenching. For Jᵢ = Jf = M = 1/2 use the z
component between stretched states. Report `g = |⟨f,+|O_z|i,+⟩|`,
spin-averaged `B_GT = 3g²` (the M05 column), and the squared Wigner–Eckart
reduced matrix element `(2Jᵢ+1) B_GT = 6g²`. Also contract the Fermi operator
without σ as a check. Normalize the two states separately.

- M03: antisymmetrize each species-ordered state on its like pair, flip either
  neutron and reorder coordinates **and spins** with fermion parity into the
  daughter convention. Integrate the S–S and D–D blocks in intrinsic Jacobi
  coordinates; the orbital scalar cannot connect S to D. Keep their signed
  amplitudes in a common phase. Require c†Sc within 1e−6 of unity and the
  symmetric spatial S wave with a singlet like pair to give `g = |F| = 1`
  within 1e−8. Check the adjoint by reversing the transition to 1e−7.
- M04: use the projected positive-parity J = M = K = 1/2 states, with the
  upstream configuration mixing frozen. Evaluate charge-changing Slater minors
  (or equivalent signed permutation sum) between both projected states.
  Use the packets as exported at a common origin: a spin/charge operator has
  no spatial argument; this convention retains any residual CM overlap of the
  two localized states. No new localization scale or CM wavefunction.
  Refine angular integration holding coefficients fixed; require a change
  <1e−5 in `g` on doubling the final quadrature and the symmetric S-wave
  check. If no usable state exists, record that, do not substitute a guessed one.

**Two comparisons (separate verdicts).** Use the consistent convention of
[Baroni et al., PRC 94, 024003 (2016), arXiv v3 incl. erratum](https://arxiv.org/abs/1605.01620v3),
Sec. IV, Eqs. (33–34) and Table I:

1. Experimental corrected comparative half-life `(1+δ_R) f_V t = 1134.6(3.1) s`
   from [Simpson, PRC 35, 752 (1987)](https://doi.org/10.1103/PhysRevC.35.752)
   as used there; δ_R = 0.019. Compare directly in seconds via Eq. (33):
   `6144.5 / [0.9998² + (2.8505/2.8355) × 1.2723² × B_GT]`.
   Hold their Fermi element and weak constants fixed to isolate GT. Report the
   fractional error and the corresponding comparison with their extracted
   `g_exp = 0.9511(13)`. Practical screen: corrected ft within **3%**;
   this tolerance allows omitted currents, not experimental uncertainty.
2. Like-for-like impulse reference: hyperspherical harmonics, AV18/UIX,
   LO axial operator, parenthesized `g = 0.9224` in both Table I columns
   (theory point; no uncertainty quoted). Require `g` within **2%** relative.
   Show the typed M05 `B_GT = 3` control beside both. Do not fit to either.

**M05 substitution**, separate from the screens: `03af72a` Stage 4B's
³H row at Q = 18.59 keV, B_F = 1, its Sargent integral, weak constants and
g_A/√(1+Σ), with Σ = 0.18 and 0. Report seconds, Julian years and ratio to
its typed 12.32 y, for typed and computed strengths. This is conditional on
measured Q. No lifetime, matrix element or residual for ¹⁴C is to be computed.
