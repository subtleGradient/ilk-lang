# Storyboard: a knot tries to survive

**Historical draft · withdrawn for physical attribution.** The [retrospective](../COMPRESSIBILITY-RETRO.md) shows the solver removes longitudinal response. Do not use the original captions or renders to describe these diagnostics as Binyamin's full equations or draw a proton verdict.

For Binyamin Tsadik Bair-Mosheh, from the night of 2026-12-10/11. About 88 s, silent, made to be watched on a phone. Words: [captions.json](captions.json). Shots: [shots.py](shots.py).

**The story in one line.** Can his knot be a proton? We set it free, it comes apart, we learn why, we break his medium and repair our own mistake, it lasts longer there, it still fades, and one question only he can answer comes next.

| Story part | Here |
|---|---|
| expected pattern | a proton is a thing that lasts |
| what breaks it | the knot comes apart |
| what is tried | let it go; rewind the neutron; try his medium; repair our code |
| dead end | everything knotted fades; only plain rings lasted |
| new regime | ours were solid, his are hollow: a question, not a verdict |

## Rules

- One colour, one meaning: amber = proton, blue = neutron, violet = the medium's strain, grey-white = neither. Brightness = vorticity on a log scale of under two decades.
- Every shot carries a quiet label: which medium, whether it is simulation data or an illustration, and the time in τ₀.
- One caption at a time, at most seven words a line. It works without sound.
- "We" speaks, never a named person. "You" is Binyamin.
- The film never says his tube's wall slips. His text has both a traction-free tangential wall (NG l.651) and a wall that shears the medium (NG l.470–472), so slip or hold on is asked, not told.
- `uuu`, `ddd` and `b_obl` started out overlapping; their times are not shown.

## Shots

| Shot | Seconds | Picture | Says | Real? |
|---|---|---|---|---|
| hook | 4.4 | close on the proton knot, pulling back | Can a knot be a proton? | `p` N 256 |
| pair | 6.6 | his two curves draw themselves and fill | built from your numbers; same knot, different winding | start states, N 256 |
| race | 10.6 | both run free, a life line each | the proton comes apart first (1.5 against 2.5) | `p`, `n` N 256 |
| rewind | 3.6 | the blue curve takes the proton's pitch | we wound the neutron like a proton | illustration |
| same | 6.6 | both run again, in step | same winding, same fate (1.5 and 1.5) | `p` N 256, `n` `X_b` N 192 |
| wall | 5.4 | pull back over 180 runs, all moving | 180 simulations, one night | 180 finished runs |
| broke | 5.8 | the first elastic run jams and turns grey | it broke; our mistake, not yours | `n` M3 N 144; the judder and the grey are ours |
| runs | 6.2 | the proton in his medium, strain spreading in shells | your equations, your constants, now it runs | `p` M3e N 192 |
| flip | 9.4 | the race again, in his medium | the proton now lasts longer (3.4 against 2.4) | `p`, `n` M3e N 192 |
| fade | 6.4 | the knot dissolves, shells widen | fades as ripples, as fast as your wave equation says | `p` M3e N 192 |
| ring | 4.4 | a ring swims to 20 τ₀ | only plain rings lasted the whole run | `ring1` N 192 |
| hollow | 8.0 | the knot cut open turns from solid to hollow | ours were solid; yours have a hollow core; that's next | illustration |
| question | 5.6 | a turning core: the medium stays, or winds up | does its surface slip, or hold on? | illustration |
| answer | 5.0 | ⁴He, four living knots | we'd love your answer; a first look, nothing settled | `he4` N 216 |

**Changing the ending.** The last two shots, `question` and `answer`, stand alone. New words: edit [captions.json](captions.json), then `make.py cut` (about a minute; no pictures are redone). A new picture, for instance from today's cavity runs: add a class in [shots.py](shots.py), put it in `FILM`, and only that shot is rendered.

## Loops

Three clips of about 10 s whose end melts into their start: the proton in a plain fluid beside his medium; proton beside neutron; ⁴He from his placements.
