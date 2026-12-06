Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Frame

- **Category:** approaches to using AI to produce ludicrously high-performance systems code: machine code,
  assembly, or new syntaxes and notations for systems code.
- **Unit:** one approach. That's a repeatable workflow, notation, or toolchain by which people and AI lanes
  (including local open-weight models) turn intent into fast code that a real machine executes.
- **Boundary:** an approach leaves the category when it no longer yields code that a real machine executes,
  for example pure analysis, pure ranking, or prose about performance. Crossing it on purpose is allowed if
  marked `boundary`.
- **Local canon:** every .md file in /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1116-assembly-syntax-and-ai-fitness/, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1220-software-engineering-class-elimination/, /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1311-2127-retro-future-and-culture/, and /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1204-m1-open-weight-models/; plus /var/lib/shared-models/README.md and /home/tom/Work/tries/2026-12-05-assembly-code/repos/bend/README.md.
- **Context:** the user's machine is an M1 MacBook Air, 16 GB, running Asahi-family Linux. The local open
  weights in /var/lib/shared-models are both possible generators and the workload that the fast code has to
  run.
- **Test-beds:** each observer gets a different one, because the unit is a procedure.
- **Ranker** (observers never see this line): assembly-golf-2127.
  - Intent: a way to produce ludicrously high-performance systems code for the M1 MacBook Air (16 GB, Asahi
    Linux), with AI help, including the local open weights.
  - Targets: M1 MacBook Air 16 GB on Asahi. Cutoff: late 2026. Parity: semantic. Landing: 2026-landing.
  - Control: the brightest star.
  - After ranking, a **steered** round, requested by the user, aims at beating the top-ranked candidates.
- **Size:** Standard, using the post-dogfood skill.
  - 4 surveyors and 1 spectrograph
  - 5 observers in round 1 and 3 in round 2, with a quota of 12
  - 1 spectroscopist per round, plus a spot surveyor if needed
  - then the ranker, 3 steered observers, steered spectroscopy, and the ranker again
- **Isolation:** every lane is a separate subagent session. They share one model lineage, so stacks are "same
  weights" evidence.
