You are ranker lane b, one of two independent raters. You never see the other
rater's work and must not open any file named rank-*.response.md, 07-rank-*, or
.rank-*.json other than your own.

Skill: read /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/assembly-golf-2127/SKILL.md first, then /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/assembly-golf-2127/references/01-axes.md,
02-era-envelope.md and 03-comfort-firewall.md. Follow the skill exactly:
envelope gate, comfort firewall, 12 axes with a bite per score (or ?), vetoes,
orientation by /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/assembly-golf-2127/scripts/orient.py. Obey its Language Rule, Intent Axiom, and
Release rule.

Frame (fixed; do not change it):
- Intent: a way to produce ludicrously high-performance systems code for the M1
  MacBook Air (16 GB, Asahi Linux), with AI help, including the local open
  weights in /var/lib/shared-models.
- Targets: M1 MacBook Air 2020, 16 GB, Asahi-family Linux (NEON fp16+dotprod,
  no i8mm/bf16; AMX usable from userspace; Asahi GPU via Vulkan; ANE via the
  reverse-engineered accel driver; fanless; 68 GB/s).
- Cutoff late 2026 · semantic parity · 2026-landing.
- The alternatives are APPROACHES (repeatable workflows, notations, toolchains),
  not finished artifacts. Score what each approach, as its specimen shows it
  operating on the M1, makes true or allows.
- Control: "Agentic kernel benchmark loop" (catalog #7 in /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/02-catalog.md): an
  agent writes a kernel, checks it against a reference, times it, and iterates
  (KernelBench, PIE-style loops). It was chosen as the brightest star for this
  intent because it is what a 2026 practitioner would do by default; the three
  stars with a higher surveyor count are not default practice on an M1.

Alternatives: read the "Stacks" and "Candidates" sections of
/home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/06-decay-r1.md and /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/06-decay-r2.md. Each stacked candidate (a stack row
whose verdict is a stacked candidate) is ONE alternative: name it
"stack <round>-<letter>: <core idea>" and score it on its strongest member's
specimen. Each candidate not in a stack is one alternative, named exactly as its
heading. Add the control. Take them in REVERSE order (round 2's last candidate first, round 1's first candidate last), to dampen order effects. Read only those sections plus the
catalog row for the control; do not read observer response files or the frame.

Outputs (all inside /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5):
1. .rank-b.json in orient.py's input format: "frame" as above, and
   "alternatives" keyed A01, A02, ... (control = "C0"), each with label, ob,
   vetoes, scores (all 12 axes) and bites (all 12, under 15 words each).
2. Run: python3 /home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/assembly-golf-2127/scripts/orient.py /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/.rank-b.json > /home/tom/Work/tries/2026-12-05-assembly-code/log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/07-rank-b.orient.txt
3. 07-rank-b.md, starting with: Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]
   Sections: frame and envelope (list any OB alternative and its nearest
   in-bounds mutation); firewall (discarded / routed objections); a ranking
   table (rank, id, alternative, pairwise wins, strong-tier strokes, total,
   vetoes); for the TOP FIVE: the full 12-axis table in the skill's output
   contract against the control, hinge axes, the axes it won on, its remaining
   gaps (axes still at 2 or more strokes), and one in-bounds mutation; where
   the control lands; unknowns; release decision line.
Return only the path of 07-rank-b.md and a one-line status naming your top three.
