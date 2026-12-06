Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# r3s-alien-eye: observer response (steered)

Label: **steered**. Filter: Alien Eye. Aim: S6=T × S11=T, reached by changing who or what reads the form first.
Test-bed throughout: a byte-level BPE tokenizer (GPT-2 r50k pre-split regex, NFC first) on one household's M1 Air (Asahi Linux, 16K pages, fanless), a Late 2012 Intel Mac mini (i5-3210M Ivy Bridge: SSSE3/AVX, no AVX2), and an Android phone (A78 + A55 clusters).

## Compatible-String Kernels

**Sketch:** Each tokenizer variant is a device-tree node whose `compatible` list runs from the exact board down to the scalar reference, and a loader that applies the OS's own most-specific-match rule picks the variant on each machine. The Mac mini has no device tree, so it copes by synthesizing a compatible list from CPUID and DMI, the way ACPI's PRP0001 bridge lets ACPI devices carry DT strings.

**Specimen:**
```dts
presplit-t8103 {
    compatible  = "apple,t8103-bpe", "arm,armv8.4a-neon-bpe", "bpe,ref";
    budget-mw   = <1200>;   budget-sustained-s = <600>;   thermal-zone = <&smc_tp0d>;
    spec        = "ucd-15.1,nfc", "r50k-presplit";        ref = <&presplit_ref>;
    text        = /incbin/("out/t8103/presplit.o");        /* relocatable ELF; data until linked */
};
```
```
$ bpe-probe
M1 Air     apple,j313 apple,t8103            → presplit-t8103            (exact)
Phone      qcom,sm7325 → arm,armv8.2a-neon   → presplit-a64-v82          (fallback 1, labeled)
Mac mini   [synth] apple,macmini6,1 intel,ivybridge x86,ssse3 → presplit-ssse3 (fallback 2, labeled)
```

**Aimed at:** S6=T (a tree of nodes with phandles, not a source file) × S11=T (the compatible fallback chain is the fanout). The reader is the kernel's OF matcher, far from any compiler.

**Beats the leaders on:** M1 (the board's own identity string selects the artifact, and every fallback rung is labeled), M2 (budgets are properties bound by phandle to that board's real thermal zone), B2 (DTS, dtc, overlays, and ACPI _DSD are period-standard, with no bespoke JIT).

## Interlinear Kernel

**Sketch:** The program is a field linguist's interlinear text. Tier `\in` holds the household's intent in plain words, `\law` holds the portable rule, then there is one tier per machine and an `\ev` tier, all aligned column by column. A glossing checker refuses any cell whose machine gloss doesn't validate against the law cell above it.

**Specimen:**
```
\in     cut  's 't 're 've 'm 'll 'd  off as their own pieces
\law    CONTR := '(s|t|re|ve|m|ll|d)   | cut-equal to r50k ref
\t8103  cmeq v1,v0,#0x27   | tbl v2,{v20},v3  | and v4,v1,v2  | ext v5,v4,v4,#1
\ivb    pcmpeqb xm1,QUOT   | pshufb xm2,SUF   | pand xm4,xm1  | palignr xm5,xm4,1
\a55    cmeq v1,v0,#0x27   | tbl v2,{v20},v3  | and v4,v1,v2  | (2-pass; no ext)
\ev     exh 2^24 trigrams  | exh 256          | exh 2^16      | corpus 30 d + exh 2^24
```
`as` reads only its own tier (`interlinear --tier ivb > presplit.s`), the household reads only `\in`, and the AI regenerates every tier below `\law`.

**Aimed at:** S6=T (a multi-tier aligned grid) × S11=T (one tier per SKU under one law tier). The first reader is a glossing checker, as in ELAN or Toolbox.

**Beats the leaders on:** R1 (only humans write `\in`, and everything below it regenerates), J2 (every aligned cell names its evidence kind and scope in `\ev`), M1 (one tier per profiled SKU, all hanging from one law).

## Espresso Sheets

**Sketch:** Every finite-domain function in the tokenizer (UTF-8 lead class, the GPT-2 letter/number/space class, NFC quick-check) is kept only as an exhaustive truth table. Each machine's code is whatever a 1980s logic minimizer finds against that machine's measured op-cost sheet, and the table doubles as the proof.

**Specimen:**
```
tables/gpt2_class.tt   1,114,112 rows  cp → {L,N,WS,OTHER}   (built from UCD 15.1; never hand-edited)
costs/ivb.ops          pshufb 1  pcmpeqb .5  pand .33  psrlw 1        (measured on this Mac mini)
costs/a55.ops          tbl 2  cmeq 1  and 1  ushr 1                      (in-order, dual-issue)
$ minimize --sheet tables/utf8_lead.tt --costs costs/ivb.ops --emit x86 > lead.ivb.s
$ exhaust lead.ivb.s tables/utf8_lead.tt         256/256 ✓        0.0 s   (Mac mini)
$ exhaust class.a55.s tables/gpt2_class.tt  1,114,112/1,114,112 ✓  0.9 s   (on the phone itself)
```

**Aimed at:** S6=T (truth tables and cost sheets, not code) × S11=T (one cost sheet per SKU, so one minimization per SKU). The reader is Espresso.

**Beats the leaders on:** J2 (exhaustive enumeration is exactly the right evidence for a finite domain, and the trusted base is a table plus a 40-line checker), J3 (any skeptic reruns it with a period minimizer and a for-loop on their own machine in seconds), M3 (the table *is* the numeric spec, so nothing is approximate).

## House Rules Card

**Sketch:** The top layer is designed first for the household member who pays the electricity and carries the phone. It is a one-page grid of devices by rules written in sensory units (warm to hold, fan audible, battery lost overnight). Each signed cell compiles to a per-SKU budget law that the AI's kernels must satisfy, and each cell carries a witness that person can run by hand or ear, alongside a meter reading.

**Specimen:**
```
                M1 Air (fanless)       Mac mini 2012         Phone
warm to hold    palm rest ≤ 35 °C      —                     back ≤ 39 °C after 10 min
audible         —                      fan ≤ 1800 rpm        —
battery         ≤ 2 % per 1M tokens    (mains)               ≤ 1 %/h in background
when it can't   slow down, stay right  slow down, stay right  defer until charging
witness         hand on deck, 10 min   listen at 1 m         phone in pocket, 10 min
signed: M. (2026-12-05)
$ house-rules compile card.ods → laws/t8103.law laws/ivb.law laws/a55.law   (17 laws, 3 witnesses each)
```

**Aimed at:** S6=T (a signed grid card) × S11=T (one column per device). The reader is a non-programmer who bears the risk.

**Beats the leaders on:** R1 (budgets and taste stay with the risk bearer, in their own units), M2 (a sustained-load vector and an explicit degradation row per device), B3 (the person who bears the risk signs and holds the keys), J3 (the witness is a hand, an ear, or a period meter).

## Resident Regex Engines

**Sketch:** The pre-split is kept as a cut transducer, and the AI's only job is to re-express it in whichever dialect each device's resident regex engine compiles fastest. A rewrite is accepted only when deterministic-transducer equivalence over the byte alphabet holds. That check is decidable, so it is a proof rather than a test.

**Specimen:**
```
canon: presplit.cut   412 states, 19 byte classes, lookahead \s+(?!\S) compiled out
dialect   engine (resident)         rewrite                                  equiv          µs/MB
pcre2     PCRE2 10.42 JIT (mini)    's|'t|… → '(?:[stdm]|ll|ve|re)           cut ≡ ✓ (0.4 s)   1,930
vscan     Vectorscan 5.4 (M1)       \s+(?!\S) → \s+ then 1-byte backoff      cut ≡ ✓ (0.6 s)     610
icu       ICU 74 (phone)            \p{L} → explicit UCD 15.1 ranges         cut ≡ ✓ (1.1 s)   3,400
```

**Aimed at:** S6=T (automaton graphs) × S11=T (one dialect per resident engine per device). The readers are the regex JITs the OSes already ship.

**Beats the leaders on:** B2 (no bespoke JIT; the codegen is each OS's period engine), J2 (the equivalence is decided, and the trusted base is named: engine version plus checker), M1 (dialects are chosen per profiled device).

## Wear Surface

**Sketch:** Each machine's variant choice is a 2D surface over component age and temperature, drawn per unit and read at load time from that unit's own aging counters. The code degrades on a schedule as the hardware ages, so the slowdown is never a surprise.

**Specimen:**
```
phone.surface      <30 °C        30–36 °C      36–40 °C      >40 °C
 health 100–90 %   A78×2 neon    A78×1 neon    A55×2 neon    A55×1 paced
 health  90–80 %   A78×1 neon    A55×2 neon    A55×1 neon    defer (charging)
 health  <80 %     A55×2 neon    A55×1 neon    defer         defer
read: /sys/class/power_supply/battery/{health,cycle_count}, thermal_zone*/temp
macmini.surface    rows: fan rpm at idle (dust proxy)  1,800 (2019) … 2,600 (2026) → drops AVX 256-bit path
```

**Aimed at:** S6=T (a policy surface per unit) × S11=T (fanned out per unit, not just per SKU). The readers are a battery fuel gauge and a fan's tachometer.

**Beats the leaders on:** M2 (aging-aware, explicit degradation is the whole form), M1 (per-unit artifacts from one portable law), R1 (the household signs every `defer` cell).

## Bisector's Lattice

**Sketch:** The program is shaped for `git bisect` to read. It is a lattice of single-claim edges from the reference tokenizer to each machine's leaf kernel, and every edge is one named assertion with its own evidence. A regression on any machine bisects in log₂ steps to one claim, and undo is one step back along one edge.

**Specimen:**
```
ref.py ─e1 NFC quick-check skip on ASCII runs [exh 2^21 ✓]→ s1
s1 ─e2 16-byte class LUT [exh 256 ✓]→ s2 ┬─e3a tbl×2 (t8103) [exh 2^16 ✓]→ M1 leaf     34 µs/KB
                                          ├─e3b pshufb (ssse3) [exh 2^16 ✓]→ mini leaf  61 µs/KB
                                          └─e3c tbl×1 2-pass (a55) [sampled 1e6]→ phone leaf 88 µs/KB
$ lattice why phone:leaf -- 'cuts differ on "don’t"'
  blame e3c (the only sampled edge on the path) · undo → s2 + scalar tail · regenerate e3c with exh 2^24
```

**Aimed at:** S6=T (a DAG of claims, not a file history) × S11=T (one leaf per machine sharing trunk edges). The reader is a bisector.

**Beats the leaders on:** R3 (why-blame and undo are the program's shape), J2 (blame lands first on the weakest evidence kind, and each edge states its scope).

## Interlocking Tables

**Sketch:** This borrows its first reader from railway signalling. Each core's datapath is a station track plan, the tokenizer's stages are train routes, and the program is the interlocking table of which routes may be set at once. A second checker from a different lineage must independently pass every station before the AI's generated schedule may run there, as signalling law requires.

**Specimen:**
```
STATION t8103-firestorm   tracks LD0 LD1 LD2 | V0 V1 V2 V3 | ST0 ST1
 route  from     to      via           conflicts   flank
 R1     src[i]   cls[i]  LD0, V0(tbl)  R4 (V0)     —
 R2     cls[i]   cut[i]  V1(cmeq)      —           R1 clears V0
STATION ivb-3210m         tracks p2 p3 | p0 p1 p5 | p4
 R1     src[i]   cls[i]  p2, p5(pshufb) R2 (p5)    —
$ interlock-check-A tables/*.ilt   ✓ (Lean, written by model family A)
$ interlock-check-B tables/*.ilt   ✓ (Prolog, written by family B; human signs station sheets)
```

**Aimed at:** S6=T (track plans and route tables) × S11=T (one station per core type). The reader is a signal engineer's interlocking verifier.

**Beats the leaders on:** J1 (two checkers of different lineage and method are mandatory, and a person signs each station), M1 (one profiled track plan per core type), J2 (route conflicts are proved, and only timing is measured).

## Witness Matrix

**Sketch:** Each machine reads the other two machines' binaries through a different emulator lineage, filling a 3×3 matrix. Behavior claims need at least two off-diagonal cells with unrelated emulators; speed claims are accepted only on the native diagonal.

**Specimen:**
```
built for ↓  runs on →   M1 Air (Asahi)            Mac mini                    Phone (Termux)
t8103 kernel             ids ✓  34 µs/KB ✓          ids ✓ qemu-aarch64 8.2       ids ✓ native-other-core
ivb kernel               ids ✓ FEX 2412             ids ✓  61 µs/KB ✓            ids ✓ box64 0.3
a55 kernel               ids ✓ native-other-core    ids ✓ qemu-aarch64 8.2       ids ✓  88 µs/KB ✓
rule: speed only on ◣ diagonal · ids need ≥2 off-diagonal lineages · corpus = last 30 days of house text
```

**Aimed at:** S6=T (a witness matrix is the release artifact) × S11=T (three SKUs, each witnessed on all three). The readers are the other machines.

**Beats the leaders on:** J1 (three machines and three emulator lineages give measured method diversity), J2 (each claim kind is tied to the cell type that can support it), J3 (every cell reruns with period emulators the skeptic already has).

## Kernel Locales

**Sketch:** Each ISA is a target locale in a self-hosted translation-management system. Source strings are human-written laws, each machine's assembly is a translation with XLIFF review states, untranslated units fall back along a locale chain, and any change to the source law demotes every translation to "fuzzy" until it is re-reviewed.

**Specimen:**
```
Weblate on the Mac mini · project: bpe · string freeze 2026-12-12
unit presplit.contraction   source: "cut 's 't 're 've 'm 'll 'd off as their own pieces"
  x-a64-t8103   final      (reviewed: exh 2^24 ✓, signed M.)
  x-x86-ssse3   reviewed
  x-a64-a55     fuzzy 87%  (source edited 12-04: added 'd) → falls back x-a64 → x-ref
fallback chains:  t8103 → a64 → ref    a55 → a64 → ref    ssse3 → x86-64 → ref
```

**Aimed at:** S6=T (a translation memory of aligned segments with states) × S11=T (one locale per SKU with fallback). The reader is a localization manager.

**Beats the leaders on:** R1 (humans own the source strings, and targets regenerate), M1 (one locale per SKU with an explicit fallback), B2 (XLIFF 2.1 and Weblate are period tools that are self-hosted and offline).

## Tenancy Ledger

**Sketch:** Every generated kernel is a tenant holding a lease on each machine, and the OS's own resource controllers are the landlord that reads and enforces it. The lease sets rent in CPU, memory, and energy, sets a term, and names an eviction path to the reference. Budgets are therefore laws that the machine itself enforces, not promises from the generator.

**Specimen:**
```
lease presplit@a55   premises: phone/little   term 2026-12-05 → 2027-03-05 (renew after battery survey)
  rent      ADPF hint session target 4 ms/batch · thermal headroom ≥ 0.25 · RSS ≤ 24 MB
  breach    evict → bpe-ref (scalar), log, tell lessor (M.)
lease presplit@t8103 premises: M1/cgroup bpe.slice   cpu.max 200000 100000 · memory.max 64M
lease presplit@ivb   premises: mini/cgroup bpe.slice  cpu.max 100000 100000 · applesmc fan1 ≤ 1800
witnessed by: cpu.stat, memory.peak, getThermalHeadroom(), battery charge_counter
```

**Aimed at:** S6=T (a lease table, not code) × S11=T (one lease per premises). The readers are cgroup v2 and Android's ADPF and thermal APIs.

**Beats the leaders on:** M2 (budgets are laws enforced by the OS, with a stated eviction path and renewal tied to aging), J2 (budget evidence comes from the OS's counters, not the generator's own report).

## Crossword Kernels

**Sketch:** The program is a crossword in which rows are stages and columns are machines. Each row's across clue is a behavior law, each column's down clue is that machine's budget, and each crossing letter is the buffer layout handed between adjacent stages. A cell is filled only when it answers both clues and agrees with its neighbors.

**Specimen:**
```
             1-DOWN t8103 ≤1.2 W, 16K pg   2-DOWN ivb fan ≤1800   3-DOWN a55 ≤0.4 W
1-ACROSS NFC        U8 ▸[qc-skip 64B]▸ U8        U8 ▸[qc 16B]▸ U8        U8 ▸[qc 16B]▸ U8
2-ACROSS presplit   U8 ▸[···]▸ MASK64            U8 ▸[···]▸ MASK16       U8 ▸[···]▸ CUTS16
3-ACROSS bpe        MASK64 ▸[···]▸ IDS           MASK16 ▸[···]▸ IDS      CUTS16 ▸[···]▸ IDS
clue 2-ACROSS: cut-equal to r50k on all inputs   clue 3-DOWN: 10 min sustained, back ≤ 39 °C
$ xw check   3/9 cells open · crossing 2A×3D: CUTS16 agreed · 3A×3D awaiting fill
```

**Aimed at:** S6=T (a grid with crossing constraints) × S11=T (one column per machine). The reader is a setter's crossing checker.

**Beats the leaders on:** M2 (every column is anchored by a budget clue), M1 (per-SKU columns under shared row laws), R2 (crossings stop any stage view from silently changing an interface).

## Canonical-Ordering Scheduler

**Sketch:** The tokenizer already ships a Unicode normalizer, so the kernels are written for it. Each op is a private-use code point, each machine's port classes are its canonical combining classes, and its fusible pairs are canonical compositions. ICU's `Normalizer2`, loaded with one custom `.nrm` file per machine, sorts independent ops by port and fuses the pairs. Two programs are the same exactly when their normalized forms match.

**Specimen:**
```
# ops.t8103.txt (gennorm2 source)     # ops.ivb.txt
E000:0      # LD (starter, barrier)   E000:0      # LD
E001:10     # TBL → V0/V1 class       E001:15     # PSHUFB → p1/p5 class
E002:20     # CMEQ → any V            E002:5      # PCMPEQB → p0/p1/p5
E010=E000 E001   # LD+TBL composes    (no LD+PSHUFB composite on ivb)
$ gennorm2 -o t8103.nrm ops.t8103.txt ; gennorm2 -o ivb.nrm ops.ivb.txt
$ opnorm --nrm t8103.nrm presplit.ops | emit-a64 > presplit.t8103.s
```

**Aimed at:** S11=T (one class table per SKU) × S14=T, and S6=T in that the program is a canonical-equivalence class rather than a string. The reader is the NFC algorithm.

**Beats the leaders on:** M1 (the only per-SKU artifact is a small class table derived from one portable program), B2 (the scheduler is ICU's stock normalizer with period `gennorm2` data, so no new runtime).

## Merge-Rank Fusion

**Sketch:** The tokenizer's own BPE trainer reads the tokenizer's op graph. Each machine learns a ranked merges list over op pairs from its own timing traces, and the fused kernels are exactly the learned merges. Every prefix of a list is a valid program, so truncating it is both undo and explicit degradation.

**Specimen:**
```
alphabet:  LD CLS CUT NFCQ RANK LOOK EMIT
merges.t8103   1 CLS CUT → CC (−0.07 cyc/B)   2 LD CC → LCC (−0.05)   3 RANK LOOK → RL (−0.11)
merges.ivb     1 LD CLS → LC (−0.09)          2 RANK LOOK → RL (−0.06)   (CUT stays alone: p5 pressure)
merges.a55     1 RANK LOOK → RL (−0.04)       (nothing else pays on the in-order core)
$ fuse --merges merges.a55 --upto 0     # degrade: unfused ref ops, same ids, 1.6× slower, −30 % W
```

**Aimed at:** S6=T (a merge forest over an op alphabet) × S11=T (one merges list per SKU). The reader is a BPE trainer turned on the tokenizer's own code.

**Beats the leaders on:** M1 (per-SKU merges learned on the SKU from a shared alphabet), R3 (each merge is a ranked, revertible line carrying its measured gain), M2 (truncating the prefix gives an explicit, ordered degradation ladder).

## Cage Atlas

**Sketch:** The sandboxes are the first readers. One capability graph is drawn once and lowered into each OS's own cage: Landlock plus seccomp on Asahi, an SBPL profile on the Mac mini's macOS Catalina, and an `isolatedProcess` service on Android. The AI's generated kernels are only ever linked inside that cage.

**Specimen:**
```
cage.graph   [stdin bytes] → (nfc) → (presplit) → (bpe) → [stdout u32]
  syscalls  read(0) write(1) mmap(anon) mprotect(once, at load) futex exit_group
  files     vocab.bpe ro · merges.txt ro        net  none
lowered:
  M1 Asahi       landlock ruleset + seccomp-bpf (11 syscalls)       check: scmp_bpf_disasm
  Mac mini 10.15 (version 1)(deny default)(allow file-read* (literal "/opt/bpe/vocab.bpe"))
  Phone          <service android:isolatedProcess="true"> + seccomp filter from zygote
```

**Aimed at:** S6=T (a capability graph) × S11=T (lowered per OS and per device). The readers are three OS sandboxes, not a compiler.

**Beats the leaders on:** B1 (capabilities are declared once, enforced by each OS, and the generated output stays inside a minimal guest), J2 (each device's trusted base is named: Landlock and seccomp, Sandbox.kext, zygote seccomp).

## Treatment Record

**Sketch:** Each machine's tokenizer installation is treated as a conserved object. A conservator's dossier holds dated condition surveys and numbered treatments, and every treatment must be minimal, reversible, documented with its materials (generator, prompt, pin), and approved by the owner before it is applied.

**Specimen:**
```
OBJECT     phone …4F2 · bpe installation         CONDITION 2026-12-05  41 µs/KB sustained · back 38.4 °C · health 91 %
TREATMENT  T-0007  a55 class LUT 2 regs → 1 reg   reason: frees v20 for the merge loop
  materials  qwen2.5-coder-7b-q4 @sha:9c1e… · prompt p-31 · seed 7     reversible: yes (T-0006 retained)
  approved   M. 2026-12-05      after: 37 µs/KB · 38.1 °C · ids exh class ✓, 30-day corpus ✓
NEXT SURVEY 2027-03 (battery age; re-run T-0001…T-0007 after-conditions)
```

**Aimed at:** S6=T (a dossier of surveys and treatments) × S11=T (one record per physical unit). The reader is a museum conservator.

**Beats the leaders on:** R3 (pinned materials, why, reversibility, and undo per treatment), M2 (scheduled condition surveys make it aging-aware), R1 (the owner approves every treatment).

## Verifier First

**Sketch:** The hot loops are written first for an eBPF verifier, with loop bounds and memory windows declared before any arithmetic. PREVAIL checks them in userspace, and uBPF's arm64 and x86-64 JITs lower the same verified object on all three machines.

**Specimen:**
```
$ prevail --domain=zoneCrab presplit.bpf.o
  ✓ loop L1 ≤ 4096 · loads ⊆ [ctx.data, ctx.data_end) · no helpers beyond {map_lookup}
$ ubpf-run --jit presplit.bpf.o < house.txt     # arm64 JIT on M1 and phone, x86-64 JIT on the mini
  M1 118 µs/KB · mini 160 µs/KB · phone 240 µs/KB · ids = ref ✓  (no SIMD; the cage costs ~3×)
```

**Aimed at:** S11=T and S10=T. It misses S6, because the verifier's reader shapes a linear object.

**Beats the leaders on:** B1 (a verifier-bounded guest with no syscalls), J2 (the trusted base is the PREVAIL abstract domain plus a named uBPF JIT, and the scope is stated).
