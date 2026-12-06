# Era envelope (the gate)

An alternative is **in bounds** when everything it *requires* to run, or to
make its headline claim true, exists and works inside E1–E4 and E6. E5 isn't a
gate.

Defaults:

- **Hardware:** 2015–2020, as shipped.
- **Everything else:** OS images, protocols, formats, open weights, and
  checkers that exist by the **cutoff**. The default cutoff is late 2026.

State the cutoff in the frame if it's different. Facts below were current as
of 2026-12-05. Re-verify anything a verdict depends on.

## E1 Hardware

Reference targets (any 2015–2020 machine qualifies, so profile yours the same
way):

| Machine | CPU and SIMD | RAM and bandwidth | Other |
|---|---|---|---|
| Mac mini Late 2014 (Macmini7,1). No Mac mini shipped in 2015, and this model was sold until 2018, so a mini "bought in 2015" is this one. | Haswell, 2 cores with HT; AVX2, FMA3, F16C; no AVX-512 | 4, 8, or 16 GB LPDDR3-1600, soldered; ~25.6 GB/s | Intel HD 5000 / Iris 5100 |
| Mac mini 2018 (Macmini8,1) | Coffee Lake, 4–6 cores; AVX2; no AVX-512; T2 chip | up to 64 GB DDR4-2666; ~42.7 GB/s | Intel UHD 630 |
| M1 Mac mini and MacBook Air (2020) | 4 Firestorm + 4 Icestorm; NEON with FP16 arithmetic and dot product; **no i8mm, bf16, SVE, or SME**; AMX undocumented | 8 or 16 GB LPDDR4X-4266, unified; 68.25 GB/s peak | GPU ~2.6 TFLOPS FP32; Neural Engine ~11 TOPS. The Air is **fanless**. |

Constraints that hold across all of them:

- no ECC
- batteries and capacitors age
- Apple silicon Macs boot from the internal SSD, so writes wear a part that can't be replaced

## E2 OS and ABI

- **Official macOS caps, which differ by model.** Verify the model you're
  targeting.
  - Late 2014 Mac mini: macOS 12 Monterey.
  - Mac mini 2018: macOS 15 Sequoia. macOS 26 Tahoe dropped every Intel Mac
    mini.
  - Tahoe is the last macOS for Intel, and supports only four Intel models:
    the 2019 16-inch MacBook Pro, the 2020 four-port 13-inch MacBook Pro, the
    2020 iMac, and the 2019 Mac Pro.
  - macOS 27 Golden Gate (September 2026) runs only on Apple silicon.
- **Linux runs on all of them.** On M1 that means an Asahi-family
  distribution, which has open GPU drivers. By default its Vulkan driver
  exposes about half of RAM to the GPU.
- **ABI boundaries:**
  - Linux keeps a stable syscall ABI, so static binaries can make raw
    syscalls.
  - On macOS the stable boundary is libSystem, not syscalls.
  - arm64 macOS requires code signing. An ad-hoc signature is enough.
- **Accelerators:**
  - GPU: Metal on macOS; Vulkan through Asahi on Linux.
  - Neural Engine: Core ML on macOS. On Linux there are only experimental,
    reverse-engineered drivers.
- **Unofficial installs** (for example, OpenCore Legacy Patcher putting newer
  macOS on older Intel Macs) exist by the cutoff, so they're in bounds. They
  sit in the gray zone.

## E3 Network, protocols, formats

In bounds means **standardized and deployed by the cutoff**. Examples:

- HTTP/1.1 and HTTP/2
- HTTP/3 (RFC 9114, 2022) over QUIC (RFC 9000, 2021)
- TLS 1.3 (RFC 8446, 2018)
- WebSocket, JSON, server-sent events
- an OpenAI-compatible HTTP API
- GGUF, safetensors, ELF, Mach-O

OB means a protocol or format that doesn't exist yet: "HTTP/9", or a 2127
interchange format the period can't parse.

Drafts implemented somewhere are in bounds, in the gray zone.

**Boring ≠ old.** Prefer whatever the target environment already speaks
without adapters, and don't penalize HTTP/3 for being newer than HTTP/1.1.

## E4 Models

- **In bounds:**
  - Open weights released by the cutoff and run locally. Late-2026 examples
    that fit these machines: Qwen3.5 0.8B–9B, LFM3-1.7B, Gemma 4 E2B and E4B,
    MiniCPM5-2B, Bonsai-8B (1-bit), RWKV-7 G1.
  - Quantized or converted derivatives, as long as they're labeled (M3).
- **OB:**
  - 2127 models, or distilled 2127 substitutes.
  - Remote inference presented as native.
  - Prerecorded output presented as live.

## E5 Checkers (not a gate)

What a 2026 skeptic already has:

- Lean 4
- Bend 2 (`bend PROOF.bend`, and the `--verdict` kernel recheck)
- period llama.cpp as a reference runtime
- strace, objdump, seccomp, and `sandbox-exec`
- performance counters

Evidence that needs a checker that doesn't exist yet isn't OB. It's scored as
an unevidenced claim under J2 and J3.

## E6 Physics

- **Decode ceiling:** tok/s ≤ bandwidth ÷ bytes read per token (weights plus
  KV cache).
- **Achieved fraction:** engines on Asahi today reach roughly 50–70% of the
  ceiling. About 80% has been demonstrated on Metal. A great hand-written
  engine might aim for 75–85%.
- **Ceilings for an 8B dense model at ~4.5 bits** (≈ 4.5 GB read per token):
  - Late 2014 mini: ≲ 5.7 tok/s
  - 2018 mini: ≲ 9.5 tok/s
  - M1: ≲ 15 tok/s
- **Capacity:** a 16 GB machine holds roughly a 12 GB model plus KV cache.
  Halve that for 8 GB.
- **Thermals:** the Air throttles under sustained load. Measure after a
  warm-up.
- **Storage:** writes wear the boot SSD.
- **The rule:** a claim above a physical ceiling is OB, because it's
  impossible. Reaching a ceiling is in bounds, and impressive.

## OB handling

1. List each anachronism with its check (E1–E4, E6).
2. Give the nearest in-bounds mutation. Usually that's the era-standard
   equivalent: a period protocol, a period model, or a claim scaled down to
   the ceiling.
3. An OB alternative loses to any in-bounds one. If both are OB, score them
   anyway and mark the verdict provisional.

## Gray zone (in bounds; scored elsewhere)

| Item | Exists by the cutoff | Score on |
|---|---|---|
| M1 AMX coprocessor | yes, undocumented, with community notes | M1: characterized by probes or assumed? |
| Neural Engine on Linux | experimental reverse-engineered drivers | M1; B2 if it's on the run path |
| Patched Mesa (cooperative matrix, memory fixes) | out-of-tree patches | B2 if users must install it |
| OpenCore Legacy Patcher installs | yes | B2, plus E2 notes |
| Pre-release kernels or drivers | varies | B2, M1 |
