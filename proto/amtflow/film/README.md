# The story film

An 88 s silent film and three loops for Binyamin, drawn from the stored runs of the night of 2026-12-10/11. The story and the rules are in [STORYBOARD.md](STORYBOARD.md), the words in [captions.json](captions.json). Videos are not in git.

| File | What |
|---|---|
| [`prep.py`](prep.py) | reads the streams (never writes them) and caches the fields the film needs, about 30 GB |
| [`film.c`](film.c) | blending along the flow, ray marching, tracer trails, glow; CPU only, built by `engine.py` with `cc` |
| [`engine.py`](engine.py) | fields at any time, camera, colours, text |
| [`shots.py`](shots.py) | every shot, laid out for 16:9 and 9:16 |
| [`make.py`](make.py) | stills, plates (pictures without words), cut, loops |
| [`on`](on) | syncs this folder to tosh and runs a command there, niced. Nothing heavy runs on gold |

```sh
./on 'python prep.py ~/ilk-lanes/amtflow-film/cache'            # once, about 15 min
./on 'python make.py stills --shots race,flip --per 3'          # look first (film-out/stills)
./on 'python make.py plates'                                    # slow: about 1 s a picture; resumes where it stopped
./on 'python make.py cut'                                       # words and cross-fades: film-out/film-16x9.mp4
./on 'python make.py plates --tall' ; ./on 'python make.py cut --tall'
./on 'python make.py loop [loop-helium4] [--tall]'              # one loop, or all three
./on ./share.sh                                                 # videos, page and contact sheets into film-out/share
```

`./on ./all.sh` does what is missing, in order; about 2.5 hours from nothing on a busy tosh. The page is served from `film-out/share` by a copy of [serve.py](../handoff/serve.py) on tosh's tailnet address, port 8766; it does not survive a reboot:

```sh
ssh tom@tosh 'cd ~/ilk-lanes/amtflow-film && setsid nohup python3 serve.py $HOME/ilk-lanes/amtflow-film/film-out/share --bind $(tailscale ip -4) --port 8766 > serve.log 2>&1 < /dev/null &'
```

Setup on tosh: a venv at `~/ilk-lanes/amtflow-film-venv` with numpy, scipy and pillow, and the lane `~/ilk-lanes/amtflow-film`. The GPU is not used.

**What is data and what is drawing**

- The glow is |ω| as stored (`vid`, 128³; for the rewound neutron and the ring, `w_core` inside and the curl of `u_trk` outside), refined by zero padding in Fourier space. In the plain fluid the scale is 1.2 to 80 c/fm, in his medium 0.062 to 4 c/fm: the same width, 19.5 times lower, because the flow there is about 20 times slower.
- Violet shells are four levels of |e|, his Almansi strain (0.025, 0.06, 0.115, 0.20).
- Between stored times a picture is made by carrying both neighbours along the stored velocity to the moment shown, then mixing them. No event is added; stored frames are 0.1 τ₀ apart (0.25 for the rewound neutron and the first elastic run).
- In ⁴He the colour is a label we carry with the stored flow from the start; it marks which kind of knot the fluid came from.
- White specks are the stored tracers.
- `rewind`, `hollow` and `question` are illustrations and say so.

**Numbers on screen**

| Number | Source |
|---|---|
| 27 printed values matched | `receipts/ic-check.json`: 27 rows, all ok, each within half a unit of his last digit plus the stated discretisation error ([SOLVER.md](../SOLVER.md)) |
| 1.5 and 2.5 τ₀, plain fluid | [`lifetimes.json`](../report/night-2026-12-11/tables/lifetimes.json), M0r2000 N 256: p 1.50 (2 seeds), n 2.52 (2.50 to 2.55); the runs shown, seed 1, are 1.50 and 2.50 in `runs.json` |
| 1.5 τ₀, rewound neutron | `runs.json`: `n.M0r2000.R1.A1.N192.s1.X_b`, 1.50; the proton at the same grid, 1.50 |
| 180 simulations | the 180 tiles drawn; the snapshot's `runs.json` lists 191 finished runs |
| 3.4 and 2.4 τ₀, his medium | `lifetimes.json`, M3e N 192, one seed each |
| from 1 τ₀ the stress was not physical | [SOLVER.md](../SOLVER.md) on M3; `V_not_spd` of the run shown is 0.03 fm³ at 0.75 τ₀ and 0.29 at 1.0 |
| energy within 0.6 % | [ELASTIC.md](../ELASTIC.md), full run against his wave equation, p and n to 10 τ₀ |
| only plain rings lasted the whole run | `lifetimes.json`: of all kinds only `ring1` and `ring3` have `survived_run`, to 20 τ₀, in the plain fluid |
| τ₀ = 0.378 fm/c | [PREREG.md](../PREREG.md) §3 |

**Said carefully.** τ₀ is the plain fluid's turnover time, so "turnovers" would be wrong in his medium, where the wall speed is capped at v_s and the flow is about 20 times slower; the film says τ₀ everywhere. For the same reason the two races differ in speed as well as in medium: the label on the second says so. In his medium the core line fades more than it breaks (ELASTIC.md), so the film says "lasts longer" there and "comes apart" only in the plain fluid.
