# Tensor Grid App

Tom's single-file app for Binyamin's asymmetric tensor: the Space, Shear, Spin and Wake tabs. Open [index.html](index.html) in a browser. It needs no build.

## Wake tab

The Wake tab follows Binyamin's newest sources in [lilalittle/asymmetric-tensor](https://github.com/lilalittle/asymmetric-tensor) at `ca6ff98`: "Continuum Mechanics/Cheat Sheet - Condensed.tex" and "Cavitation Mechanics/Cavitation Mechanics.tex" (both last changed 2026-12-06), and `AsymmetricTensor/Asymmetric Tensor v6.1.lean`.

What it draws, from him:

- The wake is a swirl around the core. Outside `r_c` it falls as 1/r: `u_phi = v_s r_c / r`, `v_phi = c r_c / r` (Condensed §23.4, Cavitation Lecture 5).
- At the wall the swirl reaches `v_s = c sqrt(alpha)` and the core cavitates (Condensed §14, Lean `v_s_shear`).
- The standing wave is inside the core: `psi ~ j0(kr)`, sealed at the wall. Leptons use `kR = pi`; quark necks use `tan kR = kR`, `kR ~ 4.4934` (Condensed §31.2, Cavitation Lecture 5).
- A sealed core radiates nothing, so the wake is steady (Cavitation Lecture 5).
- Charge is the winding number `W = ±1`, the chirality (Condensed symbol table; §30.5 "Chiral Inversion & Pair Cancellation"). Opposite turning senses attract (Condensed §37, Cavitation Lecture 8).
- Overlapping a vortex and its anti-vortex cancels the circulation and sends out S-waves (Condensed §30.5, §31.5).

What moves:

- Dye tracers ride the swirl. Near the core they lap fast; far out they crawl, because the angular speed falls as 1/r².
- The core's standing wave breathes as `j0(kr) cos(wt)`.
- Add the anti (its mirror twin) and it drifts toward the source, faster as it closes (Bjerknes attraction, Coulomb 1/d², Cavitation Lecture 8, §37). On contact the swirls cancel and the pair annihilates, then resets. For e⁻ and e⁺ the spin button picks the channel (see below).
- Flip turns the source over. Its swirl reverses on screen, but its handedness stays the same.
- Pause stops all of it. With reduced motion turned on, the tab starts paused.

### Annihilation channels (Binyamin, 2026-12-11)

Binyamin's answer, passed on by Tom. What leaves depends on how the two spins line up:

- **Spins opposite (para, J = 0):** charge and spin cancel, and the current (magnetic circulation, `mu ~ q S`) doubles. It leaves as two back-to-back flashes with spins `+hbar` and `-hbar`, in about 0.125 ns.
- **Spins the same (ortho, J = 1):** charge and magnetic moments cancel, and the spin doubles. Two photons can't carry J = 1 (Landau–Yang, C-parity), so it leaves as three flashes, in about 142 ns, roughly 1100 times longer.

This replaces our Dec 10 guess that a doubled flow leaves as the spin of two γ. The on-screen wait before the flashes, and the flash paths and speeds, are ours.

### Handedness (ours, provisional)

Tom's working answer, added 2026-12-10 while we wait for Binyamin. Clockwise versus counter-clockwise can't be the charge, because a plain ring turned over swaps one for the other.

- Each core has two flows: the swirl around it (on screen) and a flow through it (⊗ into or ⊙ out of the screen). Together they make a screw.
- `W = +1` is a right-hand screw (e⁻), `W = −1` a left-hand screw (e⁺). The app labels each core R or L.
- The positron is the mirror twin: swirl reversed, through-flow kept. Reversing both flows is the same particle turned over, which is what Flip shows.
- Proton and neutron show the handedness of their net charge only.

What is ours, not his: the handedness picture above, reading the wake on the app's Shear axis as `alpha u_phi / c`, which way e⁻ turns on screen, the proton and neutron lobe ripple, the colors, the core size on screen, the dye tracers, and all on-screen speeds (the slowed time and the drift rate).

The first version of the tab (commit `bd06ccb`) drew a radial push or pull with a `(r_c/r)^2` envelope and an outgoing wave outside the core. None of that is in his newest sources, so it was replaced on 2026-12-10.

## Open questions for Binyamin

- The core is cavitated. What carries `psi` inside it?
- Lecture 1's lock `Omega / k = c` with `Omega = c / r_c` gives `kR = 1`, but Lecture 5 and §31.2 use `kR = pi`.
- If charge is the turning sense, a neutron (Q = 0) has no net swirl. Where does its spin and magnetic moment show in the wake?
- Which way does an electron turn?
- How does the through-flow in our screw picture relate to the spin `S` in your para and ortho answer?
- What does `W` count? Reversing every flow keeps a screw's handedness, so the field that exactly cancels an electron is another right-hand screw. Our provisional answer is above: the mirror twin reverses only one of the two flows.
