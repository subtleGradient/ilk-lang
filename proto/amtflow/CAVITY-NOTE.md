# Your cavity wall, in motion: a note for Binyamin

2026-12-11. DRAFT, not sent. Details: [CAVITY-RESULTS.md](CAVITY-RESULTS.md); your statements as we read them, with file and line: [CAVITY-LEDGER.md](CAVITY-LEDGER.md).

In [ELASTIC.md](ELASTIC.md) we found that a smooth vortex bonded to your medium radiates its spin away as shear waves within a few τ₀ (τ₀ = 0.378 fm/c). You have a cavity there instead: an empty core with a wall that carries no traction (NG l.651). So today we gave the spin a cavity and asked one question: **does the spin stay?**

## What we ran

A straight hollow vortex: an empty core, your Maxwell medium outside with μ_s = ρ_τ v_s² and t_r = r_e/c, and a wall free to move and to slip. We checked the code first against Kelvin's hollow vortex, Rayleigh's collapse time (your 0.915, CM l.223) and exact solutions.

Then every way of reading your text that we could find:
- an empty core or a stream inside;
- the wall held by spin, by your curvature pressure (CM l.265) or by a stream;
- the medium as your equation, with η_eff = α_s η (CM l.1030), with α_s multiplying the acceleration (CS l.2703), as your Navier–Stokes, or yielding where α_s = 0;
- the swirl reaching to infinity, or only as far as a ring or a trefoil of your size;
- with and without relaxation.

That made 668 runs to 100 τ₀ and some to 2000 τ₀, with the pass marks written down before any of them ran. We also tried a wave circling outside the wall, a wave trapped inside it (your j₀ root), and a frozen twist with no flow at all.

## What your medium does at your speed limit

**With the wall moving at v_s, as NG l.472 has it, the spin does not stay.** Half of it is gone in 1 to 3.5 τ₀ in every reading: empty or filled, held by spin or by curvature pressure, with or without relaxation. It leaves the way it left the smooth core, as shear waves at v_s. A free wall cannot stop that. The medium next to the wall is sheared and pulls on the swirl, and the wall has nothing to push back with. The cavity's waves fare the same: none of them keeps its energy longer than about five periods.

## The one thing that keeps it

Take h/M (NG l.469) as a circulation of the medium itself. The flow at the wall is then c, which is 11.7 v_s at r_c. By your own α_s formula (CM l.198), the medium yields out to r_c/√α = 2.46 fm around a straight tube. If yielded medium carries no stress, as your η_eff = α_s η implies, the spinning core sits in a layer that cannot grab it. **The spin then stays, unchanged, for as long as we ran: 2000 τ₀.**

**We now take this as our leading reading.** It is the picture the user has arrived at as well: a fluid that shatters past De = 1, a void that nothing can stick to, and a flow at its surface at c. It also agrees with your Γ = 2πr_c c (CS l.2878) and P_c = ½ρ_τc² (PP l.131).

**But it contradicts something else you wrote.** You bound the material speed by v_s: "material circulation is bounded by the shear cavitation limit", and M_s > 1 does not occur (CS l.2526–2535). You call c the phase speed and v_s the material speed (CS l.2759), and you put the wall at |u_wall| ≤ v_s (NG l.472). The reading that keeps the spin needs the material itself to move at c.

**Two more things about it, both still open:**
- In that yielded layer, half and double the circulation do just as well. Nothing there picks out h/M.
- Around a closed loop the layer is not thin. Using your Γ and r_t, we worked out where a ring and your two trefoils yield.
  - **Counted against v_s:** each structure becomes one broken blob, 1.4 to 2.2 fm across, with no stressed medium left between the strands.
  - **Counted against c:** a ring keeps a thin sheath, but in your proton the flows of neighbouring strands add to more than c between them, so the strands still share one broken region. Your neutron's strands touch, so the test says nothing there.

## Our best guess: our mistake, or the theory?

We do not think it is our numerics. The code reproduces the exact answers, the spin-down times were predicted before the runs, and they agree within a few percent.

We think it is a real fork in the theory. At v_s the spin cannot survive, by a short argument: any steady swirl strains the medium, and your relaxation turns strain into heat. At c it can, but only by breaking your bound.

## The question

**Is h/M a flow of the medium itself, 11.7 v_s at the wall and yielding it out to 2.46 fm? Or is it a phase pattern moving at c over material that moves at v_s?** If it is the second, what holds the spin? We have not been able to find anything in your equations that does.

Two smaller questions:
- **Which De?** You use five forms of De as one (state, place, rate, energy, boost). As local tests they disagree, for the electron by orders of magnitude. Which one decides where the medium breaks?
- **What is Φ_mot** on the wall (NG l.650)? It is the only term through which your field stress could ever turn the wall.
