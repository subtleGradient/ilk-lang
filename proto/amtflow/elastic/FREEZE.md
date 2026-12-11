# Frozen choice for his elastic medium: level `M3e`

Written 2026-12-10, 22:30 EST, **before any run of `p` or `p_med` in the elastic bench**. Developed only on exact solutions, the four-roll mill, a 2D vortex pair, a vortex ring and `n`. Nothing below was chosen by looking at a proton, and it does not change after `p` is run.

**Equations** (density 1, c = 1, fm):

    du/dt + u.grad u = -grad p + div s,                    div u = 0
    s + t_r s^ = 2 mu_s t_r D,      s^ = Ds/Dt + s G + G^T s      (G_ij = d_j u_i, D = sym G)

- μ_s = v_s² = α and t_r = r_e/c = 2.81794 fm/c: his values (CM l.153, l.956; NG l.632).
- No solvent viscosity (β = 0), no throttle, no stress diffusion, no limiter. The only dissipation is his own relaxation.
- The rate s^ is the lower-convected one. **Reason, from his text alone:** the only finite strain he names is Almansi's (CM l.764–768, CS l.4635, PP l.2288, Lean `almansi_finite_strain`), and the rate at which the Almansi strain grows equals the strain rate D exactly when it is taken with the lower-convected derivative. With t_r → ∞ this is s = 2 μ_s ε_Almansi.
- The other readings (`ucm`, `jau`, `mat`, `lin`) are run beside it as a declared spread, never instead of it.

**Scope:** amplitude A2, the wall speed at his limit v_s (NG l.472). A1 is outside the range of his own compliance law (α_s² < 0) and is reported only as a stress test.

**Numerics:** square-root form of the conformation, 2/3 rule, RK4, CFL 0.4 on flow plus elastic wave speed, Hou–Li filter on the stress variable (its energy loss is booked and must vanish with the grid).

**"Works" means:** C positive and det C ≥ 1 within 1 % on at least 99.9 % of the volume; energy closed to 1e-3; bulk energies agree to 1 % between the two finest grids; and the readings' spread reported.

**Then, in this order:** `p` and `p_med` with exactly this, at the same grids as `n`. Their outcome is reported whatever it is.
