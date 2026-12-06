Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# r3s-narrowband: steered observer response (Narrowband filter: budgets as laws)

Test-bed for every specimen: fp16 matrix work on the M1's Neural Engine through `/dev/accel/accel0`, or on its AMX unit from Linux userspace on an isolated P-core, sustained for one hour on the fanless Air.

## Net-Zero Cube

**Sketch:** A kernel is rated by how much fp16 work it does in one hour on an Air powered only by a 5 W USB-A phone cube. The law: at 60:00 the battery's own fuel gauge must read what it read at 0:00.

**Specimen:**
```
# law.toml  (owner-signed, v3)
[supply]   source = "5 V 1 A USB-A cube, A-to-C cable"
[battery]  energy_delta_wh = { max = 0.10 }     # read from the SMC fuel gauge, never from our own counters
[window]   minutes = 60   room_c = "21..23"

$ soak --law law.toml -- ./ffn16 --engine ane
60:00  gauge 41.86 → 41.80 Wh (Δ −0.06 ✓)   inline meter 17,612 J   tokens 41,300   2.34 tok/J
       verdict: net-zero ✓     (the burst build broke the law at 07:40: Δ −1.9 Wh)
```

**Aimed at:** S18 tails, with energy as a hard law instead of a score. It flips O3 ("fast" is one scalar on a cool, wall-powered machine) into "work per hour on a supply you can buy at a gas station."

**Beats the leaders on:** M2 (the budget is the law, held for a sustained hour), J1 (two judges the author can't write to: the battery gauge IC and an inline meter), J3 (any skeptic with a cube and an Air reruns it), R1 (the owner picks the cube).

## Coin-Cell Orchestra

**Sketch:** Two laws: the hour's energy above idle may not exceed one CR2032 (2.43 kJ), and no engine may leave its lowest DVFS state. The AI's whole search is how to spread the work across four E-cores, the ANE at its floor, and one 600 MHz AMX core.

**Specimen:**
```
law   above_idle_J ≤ 2,430   (one CR2032: 225 mAh × 3.0 V; the cell itself is taped to the printed law)
      dvfs = floor-only on every engine
plan  E0–E3 @600 MHz: norm + rope  →  ANE ps0: QKV / FFN fp16  →  cpu7 @600 MHz AMX: head + argmax

$ cat /sys/devices/system/cpu/cpu*/cpufreq/scaling_cur_freq | sort -u
600000
60:00  above idle 2,288 J ✓   tokens 18,950   8.3 tok/J above idle   (boost build: 2.1 tok/J)
```

**Aimed at:** S18 tails. The machine stays fixed (S1 heads), but the law fixes its operating point, so speed has to come from breadth across engines rather than from clock.

**Beats the leaders on:** M2 (an energy law you can hold in your hand, over the full hour), M1 (named floor states per engine on one SKU), R1 (the owner sets both laws).

## Rainflow Law

**Sketch:** Kernels are budgeted in solder-joint fatigue. The hour's SMC die-temperature trace is rainflow-counted (ASTM E1049), and any kernel with more than three ΔT≥5 K cycles per hour dies however fast it is, so the AI learns to emit flat-power kernels instead of burst-and-rest ones.

**Specimen:**
```
$ rainflow --astm-e1049 --bins 2,5,10 die_temp_c032.csv
  ΔT≥2K: 11   ΔT≥5K: 2   ΔT≥10K: 0        law ≤ 3 per hour ✓
  Miner sum (Coffin–Manson, SAC305 joints) 1.6e-6 /h  →  at 6 h/day, damage by 2031: 0.018
k31  (AMX bursts 400 ms on / 600 ms off, dodges throttle, 9% faster)   ΔT≥5K: 88   culled
```

**Aimed at:** S18 tails, pushed past per-watt into wear: the budget is the board's remaining life.

**Beats the leaders on:** M2 (an aging-aware law over a sustained-load vector), B2 (a 1985 fatigue standard is the judge, with no bespoke format), J2 (the claim "this won't shorten the board's life" gets fatigue evidence with its material model stated).

## Heat-Capacity Mortgage

**Sketch:** After ten minutes of probing, the AI fits this Air's two-node thermal model (die to chassis, chassis to room). It compiles the whole hour as one open-loop timetable: an opening AMX burst borrows the cold chassis's heat capacity, and an ANE-only stretch repays it. The timetable is proved on the fitted model to keep the palm rest under the IEC 62368-1 long-contact limit, and nothing adjusts at run time.

**Specimen:**
```
hour.tt   unit C02F…   fitted 2026-12-01: Rθ(die→case) 1.9 K/W · Cθ(case) 610 J/K · room 22.0 °C
law       palm ≤ 41.0 °C for all t     (TS1 long-contact 43 °C − 2 K margin)
00:00–06:40   AMX cpu4–7 @3.2 GHz    11.8 W   draw down
06:40–51:00   ANE + E×4               3.9 W   repay
51:00–60:00   ANE only                2.6 W   palm forecast 40.6 °C
witness   owner's IR thermometer at 60:00 → 40.2 °C ✓    tokens 52,100   (governor build: 47,800)
```

**Aimed at:** S18 tails, held on purpose at S5 heads: the heat plan is fixed before the run and spends the chassis like a battery, with no feedback controller.

**Beats the leaders on:** M2 (a sustained-load vector with its degradation planned and declared), M1 (fitted to one unit, one sharp scope), J3 (a skeptic checks it with an IR thermometer), B2 (an era safety standard supplies the number).

## Whisper Cadence

**Sketch:** The law is silence: the Air's coil whine under load must stay below the room's noise floor. Generated kernels are judged by a spectrogram from the machine's own microphone, and any tile schedule whose power draw pulses in the audible band is culled.

**Specimen:**
```
$ whisper-judge --mic hw:0,0 --floor room-2026-12-05.wav --band 200-16000 k17.bin
  peak −71 dBFS (floor −68) ✓     supply ripple fundamental 47 kHz (tile cadence 21 µs)
$ whisper-judge --mic hw:0,0 --floor room-2026-12-05.wav --band 200-16000 k09.bin
  tone 3.91 kHz −52 dBFS  ← tile gap every 256 µs     culled (k09 was 6% faster)
second judge: owner's phone at 10 cm, same verdict
```

**Aimed at:** S18 tails, judging the shape of the power waveform rather than its mean.

**Beats the leaders on:** M2 (the load vector gains a spectral term held for the hour), J1 (two microphones the generator never touches), J3 (a skeptic listens, or records on a phone).

## Joule-Typed Linker

**Sketch:** Every symbol in the object file carries a joule type, priced from this unit's monthly tariff sheet: pJ per AMX FMA16 lane at each P-state, per ANE op at each perf state, and per DRAM byte. The linker sums joules along the call graph the way it already sums stack depth, and a binary whose per-token joules exceed the owner's law doesn't link.

**Specimen:**
```
.joule ffn16_tile, 0.42 mJ     ; tariff C02F…/2026-11 line 14: AMX P@2.06 GHz 3.1 pJ per lane-FMA16

ld.joule: token_step = embed 0.09 + 22×block 0.71 + head 0.38 = 16.09 mJ  > law 15.00 mJ
ld.joule: error: link refused; largest term block.attn 0.33 mJ
ld.joule: note: tariff drift since 2026-06 is +4.2% (same unit, same room band)
```

**Aimed at:** S18 tails crossed with S14 tails (a designed notation: joule types in the symbol table). The budget is enforced at link time, before anything runs.

**Beats the leaders on:** M2 (budget as a link-time law; the monthly tariff makes it aging-aware), R1 (the owner writes the law), R3 (versioned tariff sheets answer why-blame for a refused link), M1 (priced per unit, not per family).

## Search Pays Its Own Heat

**Sketch:** The joules burned by the local drafter model and its benchmark runs are billed to the kernel they produce. The search must stop once its spent energy would pass 5% of the energy the kernel will save over the owner's declared deployment hours.

**Specimen:**
```
ledger  ffn16  v6 → v7        deployment declared: 40 h on this Air  (owner, law.toml)
  draft    qwen2.5-coder-7B q4 on AMX cpu7     26 candidates          611 J
  bench    26 × 20 s soaks + 3 × 60 min                              1,905 J
  saving   v7-c19 vs v6: 1.55 kJ/h × 40 h = 62.0 kJ    allowance 5% = 3,100 J
  spent    2,516 J ✓     next candidate est. 640 J → 3,156 J ✗     search halted; ship v7-c19
```

**Aimed at:** S18 tails against O4 ("search compute is cheap next to the payoff"), in the cell S4=T × S18=T.

**Beats the leaders on:** M2 (the energy budget covers the derivation, not just the artifact), R1 (the owner sets deployment hours and the allowance), R3 (the ledger records search cost per release).

## One-Line Engine

**Sketch:** The only machine code that ever touches the model is one 64-byte cache line: a sixteen-instruction AMX dispatch loop the owner read once. Everything a kernel author would normally write ships as a `U64` tensor of AMX operand words inside the safetensors file. The AI's whole job is breeding operand streams that a static checker proves stay inside the arena.

**Specimen:**
```
loop.S   64 bytes   sha256 9f3e…   read by owner 2026-03-02, unchanged since
  next: ldr x1,[x0],#8 ; lsr x2,x1,#62 ; and x3,x1,x9 ; add x3,x3,x10    // x9 arena mask, x10 arena base
        adr x4,ops ; add x4,x4,x2,lsl #3 ; br x4
  ops:  .word 0x00201003 ; b next                 // AMX LDX   x3
        .word 0x00201023 ; b next                 // AMX LDY   x3
        .word 0x002011E3 ; b next                 // AMX FMA16 x3
        .word 0x002010A3 ; cbnz x1,next ; ret     // AMX STZ   x3 ; a zero word ends the stream
shim.c   9 lines: pin cpu7 (isolcpus=7 amx=on), AMX SET, call loop, AMX CLR

model.safetensors   "amx.ops": U64 [41872]   "w.*": F16   __metadata__.law = "code_bytes=64"
$ opscheck model.safetensors   → 41,872 words, every offset < arena 11.4 MB ✓   (opscheck.lean, 212 lines)
```

**Aimed at:** S20 tails (the program travels inside the model file), and the empty cell S4=T × S20=T (generate many operand streams, filter by checker and timing).

**Beats the leaders on:** B1 (a frozen 64-byte guest; the stream is data, caged by the arena mask), J2 (the trusted base is named: 64 bytes, 9-line shim, checker, and the AMX enablement patch), B2 (safetensors plus one `.S` file, no bespoke JIT), R2 (one canonical store), J3.

## Mantissa Tenancy

**Sketch:** The model file contains no model-specific code at all. The control stream (tile order, loop counts, fusion flags) rides in the low three mantissa bits of the fp16 weights, which AMX multiplies as they are. A numeric spec declares those bits a labeled approximation with a stated bound, and a reference path computes with them zeroed.

**Specimen:**
```
w.ffn.0[0, 0:4] = 0x3C01 0xB7E6 0x2F03 0x3555      low3 → 001 110 011 101
                  decoded: next tile +1 col · k = 6 · fuse gelu · accumulate into z5

numeric.toml   tenant_bits = 3      bound = "|Δw| ≤ 2^-7 |w|"      accumulate = "fp32 in AMX z"
               reference = "tenant bits zeroed, fp32 numpy"      label = "approx:tenant-noise"
judge          max |Δlogit| vs reference 0.0031 (declared ≤ 0.004) ✓     separate code bytes: 0
```

**Aimed at:** S20 tails at the extreme, where code and data occupy the same bits, with M3 declared up front.

**Beats the leaders on:** M3 (a declared numeric spec, a labeled approximation, and a kept reference path), R2 (one canonical store with nothing beside it to drift), B2 (an ordinary fp16 safetensors file that any loader opens).

## ANE Doorbell Hour

**Sketch:** The CPU may make exactly one submit for the whole hour. The AI compiles the model into a ring of ANE task descriptors stored in the same buffer as the weights and the input ring, with the last task pointing back to the first. The microphone's DMA feeds the ring, and the P-cluster stays power-gated for sixty minutes.

**Specimen:**
```
$ ane-ring build kws-denoise.safetensors --ring 64 -o hour.anering     # one file: tasks · weights · ring
$ ane-ring submit hour.anering --once
  ioctl ANE_SUBMIT ×1     DART map: 3 ranges, 9.8 MB, nothing else
60:00  P-cluster residency 0.00%   E0 0.4% (irq only)   pkg 1.6 W avg   frames 1,440,000   misses 0
```

**Aimed at:** S20 tails × S8 tails (empty cell: the whole system's program lives in the model file) and S18 tails (power-gating the CPU is the goal).

**Beats the leaders on:** B1 (the ANE reaches only what the DART maps, so generated tasks can't touch the host), M2 (the power envelope is the law), J2 (the trusted base is listed: driver, DART map, one ioctl), B3 (offline; the single file is the exit).

## DRAM Sabbath

**Sketch:** After the first second, the LPDDR may not serve a single read for the rest of the hour. Weights, activations and code have to live together in the 12 MB P-cluster L2, so the AI distills the model down to fit, and AMX operand words ride in the spare tail bytes of each 128-byte weight line so code takes up no lines of its own.

**Specimen:**
```
budget   L2 12,582,912 B = weights+tails 11,403,264 · activations 917,504 · slack 262,144
         (each 128 B line: 120 B fp16 weights + 8 B AMX operand word)
$ perf stat -e apple_amcc/rd_bytes/ -I 60000 -- ./sabbath --hour
  t < 1 s    rd_bytes 11,665,408   (load)
  t ≥ 1 s    rd_bytes 0 ✓  (60 of 60 intervals)     pkg 2.7 W     die 61 °C flat
```

**Aimed at:** S18 tails × S20 tails, and the empty cell S8=T × S20=T (a whole-system layout in which code and data share cache lines).

**Beats the leaders on:** M2 (a memory-traffic law held for the hour), M1 (12 MB is this SKU's number; nothing portable is assumed), J2 (one named counter is the evidence, and its scope is stated).

## Delta Task Chain

**Sketch:** The whole ANE program for a 22-layer model must fit in 4 KB. The AI reshapes the layers (padding channels, matching strides and tile sizes) until each layer's task differs from the one before it by a dozen register writes or fewer, and the model file stores only those deltas next to each layer's weights.

**Specimen:**
```
layer 07 → 08   Δregs 3   NE.KernelH 3→1 · NE.OutCh 1024→2816 · TileDMASrc.Base +0x2C0000
layer 08 → 09   Δregs 1   TileDMASrc.Base +0x580000
program bytes 3,912 / 4,096 ✓     (full per-layer tasks: 18,432)     padding cost +2.1% FLOPs
regcheck: every Δ falls inside the 61-register whitelist ✓
```

**Aimed at:** S20 tails (the program is compiled from, and stored in, the weight file) and S17 tails (the AI edits the model's shapes so the program stays small).

**Beats the leaders on:** B1 (writes are confined to a register whitelist on a DART-caged engine), J2 (the whitelist and checker are the stated trusted base), R2 (the deltas and the weights are one store).

## Postage-Paid Tiles

**Sketch:** Every incoming batch of fp16 tiles carries a joule stamp signed by whoever sent it. The dispatcher picks the kernel variant the stamp can afford from the unit's tariff, and AMX decrements the postage as it goes. A tile whose postage runs out comes back with a done-rows mask instead of a silently worse answer.

**Specimen:**
```
tile 0x7a1  stamp 2.00 mJ (owner key 4F3A)  rows 64  → k8-fp32acc 1.71 mJ   done ✓   receipt 1.69 mJ
tile 0x7a2  stamp 0.50 mJ (guest key 91C0)  rows 64  → k4-fp16acc            postage out at row 41
            returned: done_mask rows 0–40 · rows 41–63 untouched · residue 0.00 mJ
```

**Aimed at:** S20 tails (the data brings its own budget and selects its own code), S18 tails, and the thin cell S5=T × S14=T (a run-time choice under a designed notation, the stamp).

**Beats the leaders on:** M2 (degradation is explicit and never silent), B3 (the sender holds the key to the joules spent), R1 (each request carries a human-signed budget), M3 (each variant names its accumulation precision).

## Itemized Hour

**Sketch:** Every soak hour ends with a 58 mm thermal receipt. It lists each kernel's joules, tokens and peak temperatures, then prints the full source of every kernel that ran. The code-size law is that all of it fits on one 30 cm receipt, which the owner signs and files as the release.

**Specimen:**
```
================================
 AIR C02F…  2026-12-05 14:00-15:00
 ffn16   x22   11,904 J  41.3k tok
 attn16  x22    4,210 J
 TOTAL         16,114 J  palm 40.2C
--------------------------------
 ffn16:
  ldx 0 a;ldy 0 b;fma16 z0 x0 y0
  ... (29 more lines)
 sha256 9f3e 77a0 …
 law v3 ✓   signed ______________
================================
```

**Aimed at:** S16 tails (the derivation and the code are kept as one signed artifact) and S18 tails. Code size is measured in centimetres of receipt.

**Beats the leaders on:** J2 (the trusted base is exactly what's printed), J3 (a skeptic retypes the receipt on their own machine), B3 (the paper is the exit), R3 (the signed receipts are the ledger).

## Picnic-Cooler Calorimeter

**Sketch:** Kernels are ranked on joules by melting ice. The Air runs the hour lid-closed inside a picnic cooler packed with 2 kg of ice, the melt water is poured off and weighed on a kitchen scale, and grams per thousand tokens is the energy score. Sustained speed is measured in a separate desk soak.

**Specimen:**
```
14:00  cooler sealed · ice 2,000 g · Air headless over ssh · ffn16-v7 started
15:00  melt 61.2 g − blank hour (Air idle, same cooler) 9.8 g = 51.4 g × 334 J/g = 17.2 kJ
       1.24 g per 1k tokens   (v6: 1.41 g)     inline meter said 16.9 kJ, within 2% ✓
```

**Aimed at:** S18 tails, with a judge that contains no electronics at all (method diversity).

**Beats the leaders on:** J1 (a physical judge with no software in it), J3 (a skeptic needs ice, a cooler and a kitchen scale), J2 (the blank hour states the method's error beside the number).

## Heat Fingerprint Attestation

**Sketch:** Each release ships the power waveform its kernel draws. Anyone with a USB-C pass-through current sensor can confirm which binary is actually running by correlating the live waveform with the published one, so a judge catches a swapped or self-modified kernel without reading memory.

**Specimen:**
```
release ffn16-v7   fingerprint.csv   (1 kS/s, 10 s window, layer cadence 2.3 ms → 435 Hz envelope)
$ fpcheck --sensor ina228@/dev/i2c-1 fingerprint.csv
  r = 0.97 vs v7 ✓      r = 0.41 vs v6      r ≤ 0.22 vs each of the 26 culled candidates
```

**Aimed at:** S18 tails used for authenticity: the power draw is evidence of which build ran. It flips O11 (the substrate is trusted to run what it says it runs).

**Beats the leaders on:** J1 (attestation from an instrument the generator can't touch), M3 (authenticity of the build that actually ran), J3 (a hobbyist current sensor and a CSV).

## Ten-Year Ladder

**Sketch:** The owner writes a degradation ladder keyed to battery health instead of load, one rung per 10% of capacity lost. Every rung is compiled and checked against the reference now, in 2026. The machine steps down a rung only when its own full-charge capacity crosses the line, so the 2031 build already exists and is already checked.

**Specimen:**
```
ladder.toml   owner-signed v2
rung  health≥  law W   build                  vs reference
 0     95%     8.0    ffn16-amx-p4           bit-exact
 1     85%     6.0    ffn16-ane+amx-p2       |Δlogit| ≤ 1e-3
 2     75%     4.5    ffn16-ane              |Δlogit| ≤ 4e-3
 3     65%     3.0    ffn16-ane-int8-head    top-1 agree ≥ 99.6%

$ cat /sys/class/power_supply/macsmc-battery/{cycle_count,energy_full,energy_full_design}
412
43600000
49900000                                    → health 87% → rung 1
```

**Aimed at:** S18 tails stretched across the device's whole life, held on purpose at S5 heads (every rung is built and checked before it is needed).

**Beats the leaders on:** M2 (aging-aware, with explicit degradation), R1 (the owner writes the ladder), M3 (each rung declares its numeric agreement with the reference), R3 (the signed ladder is a versioned assertion).
