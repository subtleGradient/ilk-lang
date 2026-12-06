You are a spot surveyor. The last round's satellites clustered in a region
nobody surveyed: dependable and approximate computing: algorithm-based fault tolerance, N-version programming and TMR, checker cores (DIVA), result checkers (Blum-Kannan), approximate-computing languages and compilers (Rely, EnerJ, ACCEPT), loop perforation, bit-exact codec and DSP arithmetic standards, floating-point control (FTZ, rounding modes), reproducible numerics.
Category: approaches to using AI to produce ludicrously high-performance
systems code (machine code, assembly, or new syntaxes and notations). Unit: one
approach, meaning a repeatable workflow, notation, or toolchain that turns intent
into fast code a real machine executes. Pre-AI approaches count.
Catalog 15-30 bright stars from this region, as different from each other as
possible, each with a name, one line, and a citation (or "cliché"). Skip
anything already in /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02-catalog.md or in /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02b-seen-r1.md.
Write them to /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02a-spot-survey-1.md (start it with: Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]).
Another spot surveyor is working in parallel, so do NOT edit sky-r2.toml.
Instead write a TOML fragment, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/spot-1.toml, containing only a [stars] table, with
one quoted name and a placement on every slice S1-S18 per star (H, T, or ?; use ?
only where a star genuinely spans both sides). Read the slice definitions in
/home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/03-slices.md (S1-S16 in the main table, and S17-S18 in the added table at the end).
Example line:  "ABFT for matrix multiply" = { S1 = "H", S2 = "H", ..., S18 = "H" }
Check that it parses: python3 -c "import tomllib;tomllib.load(open('/home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/spot-1.toml','rb'))"
Return only the two file paths and a one-line status.
