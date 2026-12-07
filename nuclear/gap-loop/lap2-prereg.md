# Lap 2 freeze: a bounded continuation of the anchor pair response

**One extension, ours (v1).** For each even nuclear channel let \(P(x)\) be
the frozen quartet of load-dependent Gaussian banks (each coefficient is a
quartic). Use the existing four-body pair load \(t=2s_{pn}^{(4)}\) for like
pairs, \(s_{pp}^{(4)}+s_{pn}^{(4)}\) for pn. Up to \(t\), keep \(P(x)\),
including its vacuum floor. For \(x>t\), use

\[
P_{\rm b}(x)=P(t)+P'(t)t(1-t/x).
\]

This tests the hypothesis that after a pair is immersed in its reference
environment, its *additional susceptibility* falls as the squared inverse
load: \(dP_{\rm b}/dx=P'(t)(t/x)^2\). It matches both value and slope,
saturates to \(P(t)+tP'(t)\), leaves vacuum unchanged, and adds no term at
A=1 (no pair). The functional form is our hypothesis, not a result of M05;
zero adjustable numbers, one discrete choice of continuation. Coulomb,
spin–orbit, pair arguments, widths and radial basis follow the frozen primary.
Neither bounded coefficients nor a better total mass imply correct density
shape or separation energies.

**Roster, set without new residuals.** The Si/S isotones with neutron
numbers 14, 16, 20 test the addition of the proton 1s½ pair above 0d5/2.
The Sr/Zr N=56 pair tests addition of proton 1p½ on a different shell.
Use the existing spherical subshell order through 20, 38=40 minus 1p½,
40 and 50 from the design occupations, 56=50 plus 1d5/2. These are
configurations to test, not claims of pure spherical ground states.
All eight are outside the lockbox. No old heavy-anchor endpoint appears.
A contrast takes the stricter split of its endpoints, even for an evaluated
parent-only separation-energy entry.

**Forecast:** predict the rms charge radius of ⁴²Si (Z=14, N=28); the
Angeli–Marinova table and repository post-2020 updates have no such radius.
Use the same spherical determinant even if the real ground state is deformed.
Commit the calculated value and its grid/start spread before any holdout join;
later compare with a ground-state rms charge radius, not an interaction radius.

**Numerics:** keep the frozen `anchor_slater.py` at `01519bc9…`; use a new
versioned driver. On every endpoint compare quartic, historical secant and
bounded v1; the first two are controls. Minimize over the original width
bounds from both release starts on the coarse grid; refine the lower-energy
minimum on the release fine grid. Require successful interior minima on all
three runs, spans ≤0.05 MeV in energy and ≤0.001 fm in radius. No tuning,
extra starts or dropping bad cases to win a panel. A failed gate makes the
corresponding panel unresolved; report central values as diagnostics only.

**Score:** unweighted RMS per split, on exactly matched cards:

- Target: total atomic-convention binding, AME2020; report the ordinary
  charge radius (Angeli & Marinova 2013) on available cards too.
- Fresh observables: \(S_{2p}=B_{\rm AME}(Z,N)-B_{\rm AME}(Z-2,N)\)
  vs direct AME2020 `rct1` with its own uncertainty; and the dimensionless
  charge shape \(R_4/R_2=\langle r^4\rangle^{1/4}/\langle r^2\rangle^{1/2}\)
  vs the de Vries et al. (1987) elastic-scattering Fourier–Bessel densities
  distributed in `phasr` 0.5.3. Use the first tabulation per isotope in file
  order, renormalized at q=0. Print the range across alternative entries;
  these fits lack coefficient covariances, so no significance claims.
  Use all available entries, no substitutes. This ratio tests more than size.
- For the last readout only, complete the common rms operator by a Gaussian
  convolution with squared rms increment \(d=r_E^2-\langle r_p^2\rangle_\mathrm{lab}\).
  Thus \(m_4=m_{4,p}+(10/3)d\,m_{2,p}+(5/3)d^2\). This is our parameter-free
  readout approximation, the same for all three Hamiltonians; it specifies
  neither a separate neutron charge distribution nor an exact CM projection.
- Binding and \(S_{2p}\): compare WS4+RBF, DZ28+RBF, BSkG3 and UNEDF0;
  use differences of atomic-convention bindings for the controls. Charge rms:
  WS*-rch, BSkG3 and UNEDF0. Shape: BSkG3, which tabulates both moments.
  Use the **lowest same-roster RMS** among these applicable
  [published tables](../cards/data/models/README.md) as the conventional bar.
  Fits to known masses/radii are descriptive controls, not blind predictions.
- Directional transfer requires reducing **holdout** RMS vs the quartic
  for binding, \(S_{2p}\) and shape; a tie/missing panel does not pass.
  For promotion also beat the historical secant and the strongest matching
  conventional control on all three. Otherwise stop; no rescue fit. The
  small roster tests a proposed mechanism, not chart-wide accuracy.

The [before ledger](lap2-ledger.md), this freeze, dev results and forecast,
then the single holdout score are separate steps. The lockbox stays sealed.
