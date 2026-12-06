
### tosh — 2026-12-06 01:56 EST

- hardware: Intel i7-7700K (4C/8T Kaby Lake, AVX2 2xFMA256) + NVIDIA GTX 1080 (8 GB GDDR5X), DDR4 dual channel; 4 physical cores used for the parallel run; 31.3 GB
- OS/runtime: Omarchy 7.3.6-11-omarchy; Python 3.12.16, numpy 2.5.5, onnxruntime 1.32.0; GPU NVIDIA GeForce GTX 1080, 580.196.11, 2025 MHz, 3, 16; governor powersave
- weights: sha256 839e7eeb083e7aa8… (/home/tom/perf-matrix-scratch/proto/golden/weights.f32)
- folder `linux-x86_64-x86_64_v3`: unit=03dcbaedcb79815b; binding=gemm=x86_64_v3 ln=c99 rope=c99 softmax=x86_64_v3 colscale=c99 geglu=x86_64_v3 expneg=x86_64_v3 gelu=x86_64_v3 embed=c99 rope_gather=c99 bias=c99 pool=c99 bilin=c99 decide=c99 decide_gpu=vulkan decide_auto=vulkan
- folder `linux-x86_64`: unit=1d38bc188fec19b9; binding=gemm=c99 ln=c99 rope=c99 softmax=c99 colscale=c99 geglu=c99 expneg=c99 gelu=c99 embed=c99 rope_gather=c99 bias=c99 pool=c99 bilin=c99 decide=c99 decide_gpu=vulkan decide_auto=vulkan
- load average (1/5/15 min): start [1.79, 4.11, 2.57], end [1.53, 1.74, 1.97]  **→ provisional: host busy (load > 1)**
- unavailable: **npu** — no NPU tier on this platform
- unavailable: **batch** — no batched entry point: decide takes one row (its K options side by side); many = sequential calls

**Preloaded, warm (one process; Resident.preload, then timed calls through Resident.logits). µs.**

| path | tier | preload open ms | first call ms | L=23 med / p90 / p99 / max | L=71 med / p99 | L=272 med / p99 | L=565 med / p90 / p99 / max | max\|Δlogit\| (tol) |
|---|---|---|---|---|---|---|---|---|
| c99-cpu | cpu lib of linux-x86_64 | 53.2 | 1047.1 | 223188 / 223532 / 223727 / 223749 | 459362 / 461288 | 4530670 / 4622655 | 9601842 / 9636485 / 9640520 / 9640968 | 8.6e-06 (0.0001) ok |
| native-cpu | cpu lib of linux-x86_64-x86_64_v3 | 53.4 | 23.9 | 4953 / 5012 / 5321 / 5369 | 11089 / 11469 | 44130 / 46068 | 122452 / 124401 / 127843 / 128251 | 6.7e-06 (0.0001) ok |
| gpu | vulkan | 135.9 | 3.3 | 1077 / 1088 / 1101 / 1153 | 1181 / 1330 | 1865 / 1990 | 3672 / 3695 / 3897 / 3907 | 7.6e-06 (0.0001) ok |
| auto | vulkan | 139.8 | 6.8 | 997 / 1011 / 1089 / 1290 | 1148 / 1233 | 1866 / 2006 | 3666 / 3689 / 3885 / 3928 | 7.6e-06 (0.0001) ok |
| ref-ort-1t | onnxruntime-cpu | 147.1 | 17.7 | 2977 / 3072 / 3487 / 3572 | 7508 / 7943 | 32951 / 33648 | 99513 / 99901 / 102057 / 102379 | 8.6e-06 (0.0001) ok |
| ref-ort-4t | onnxruntime-cpu | 140.1 | 8.4 | 1801 / 1873 / 2420 / 2509 | 3659 / 4524 | 14431 / 15479 | 47057 / 48615 / 53337 / 53871 | 8.6e-06 (0.0001) ok |

auto served 22 of 22 golden items on the GPU, 0 on the CPU.

**Many decisions, preloaded: sequential single calls on one handle (no real batch exists).**

| path | 22-item passes | decisions | elapsed s | decisions/s | call med / p99 / max µs | one item L=71 for 2 s: decisions/s |
|---|---|---|---|---|---|---|
| c99-cpu | 2 | 44 | 51.46 | 0.9 | 477549 / 9578223 / 9583799 | 2.2 |
| native-cpu | 8 | 176 | 3.38 | 52.1 | 11265 / 123810 / 184457 | 89.9 |
| gpu | 107 | 2354 | 3.02 | 779.6 | 1117 / 3677 / 3886 | 883.0 |
| auto | 107 | 2354 | 3.02 | 778.9 | 1124 / 3677 / 3843 | 883.7 |
| ref-ort-1t | 10 | 220 | 3.05 | 72.1 | 7500 / 99787 / 100252 | 132.0 |
| ref-ort-4t | 21 | 462 | 3.06 | 150.9 | 3696 / 47624 / 48890 | 270.0 |

parallel handles: 4 processes × native-cpu on synthetic/012 (L=71) for 3 s: **346 decisions/s** in total (load after: [1.53, 1.74, 1.97]).

**No preload: a fresh process; the first call loads (Resident, lazy). ms. Cache = weights file page-cache state, verified with mincore.**

| path | item | cache (resident) | runs | open (lib+pack+device) | first decision | open+first | process wall (incl. Python start) | 22 items incl. load |
|---|---|---|---|---|---|---|---|---|
| c99-cpu | L=23 | warm (100%–100%) | 3 | 52.5–53.9 | 223.6–224.3 | 276.1–278.2 | 377.7–384.7 | |
| c99-cpu | L=23 | cold (0%–0%) | 2 | 87.4–88.7 | 223.2–223.5 | 310.6–312.2 | 413.8–414.7 | |
| c99-cpu | L=565 | warm (100%–100%) | 3 | 54.1–54.6 | 9531.0–9541.7 | 9585.6–9596.1 | 9687.1–9699.5 | |
| c99-cpu | L=565 | cold (0%–0%) | 2 | 88.0–90.1 | 9552.9–9561.6 | 9643.0–9649.7 | 9745.9–9754.6 | |
| c99-cpu | 22 golden | warm (100%–100%) | 1 | 53.1 | 1045.5 | | 25911.4 | 25810.2 |
| c99-cpu | 22 golden | cold (0%–0%) | 1 | 89.8 | 1043.3 | | 25887.5 | 25785.0 |
| native-cpu | L=23 | warm (100%–100%) | 3 | 53.8–55.0 | 5.4–5.4 | 59.2–60.4 | 160.7–161.6 | |
| native-cpu | L=23 | cold (0%–0%) | 2 | 80.1–84.9 | 5.4–5.4 | 85.5–90.3 | 187.2–191.6 | |
| native-cpu | L=565 | warm (100%–100%) | 3 | 52.7–54.3 | 122.0–129.0 | 176.1–181.7 | 276.9–297.9 | |
| native-cpu | L=565 | cold (0%–0%) | 2 | 80.7–88.7 | 122.8–123.9 | 204.6–211.4 | 306.5–316.8 | |
| native-cpu | 22 golden | warm (100%–100%) | 1 | 53.5 | 22.5 | | 561.0 | 459.7 |
| native-cpu | 22 golden | cold (0%–0%) | 1 | 92.0 | 22.4 | | 598.1 | 496.7 |
| gpu | L=23 | warm (100%–100%) | 3 | 137.7–140.3 | 2.2–2.2 | 139.8–142.5 | 255.6–259.9 | |
| gpu | L=23 | cold (0%–0%) | 2 | 173.9–174.5 | 2.1–2.2 | 176.1–176.7 | 292.5–292.6 | |
| gpu | L=565 | warm (100%–100%) | 3 | 136.1–138.5 | 5.2–5.2 | 141.3–143.7 | 258.4–274.8 | |
| gpu | L=565 | cold (0%–0%) | 2 | 170.0–174.6 | 5.2–5.2 | 175.2–179.9 | 291.0–295.2 | |
| gpu | 22 golden | warm (100%–100%) | 1 | 137.6 | 2.6 | | 285.1 | 170.0 |
| gpu | 22 golden | cold (0%–0%) | 1 | 166.9 | 2.5 | | 314.6 | 199.2 |
| auto | L=23 | warm (100%–100%) | 3 | 137.1–139.1 | 2.0–2.1 | 139.2–141.1 | 252.8–258.6 | |
| auto | L=23 | cold (0%–0%) | 2 | 166.0–170.8 | 2.0–2.0 | 168.0–172.8 | 284.6–288.8 | |
| auto | L=565 | warm (100%–100%) | 3 | 135.7–139.0 | 4.7–4.8 | 140.4–143.8 | 255.1–259.6 | |
| auto | L=565 | cold (0%–0%) | 2 | 169.8–172.1 | 4.7–4.8 | 174.6–176.8 | 291.5–292.5 | |
| auto | 22 golden | warm (100%–100%) | 1 | 137.4 | 2.4 | | 281.5 | 167.0 |
| auto | 22 golden | cold (0%–0%) | 1 | 170.8 | 2.5 | | 316.8 | 200.5 |
| ref-ort-1t | L=23 | warm (100%–100%) | 3 | 138.1–143.6 | 3.7–4.6 | 141.9–148.2 | 271.1–277.4 | |
| ref-ort-1t | L=23 | cold (0%–0%) | 2 | 167.3–169.8 | 3.7–3.8 | 171.0–173.5 | 298.9–304.4 | |
| ref-ort-1t | L=565 | warm (100%–100%) | 3 | 138.5–140.2 | 107.7–108.9 | 246.3–249.1 | 374.6–377.3 | |
| ref-ort-1t | L=565 | cold (0%–0%) | 2 | 159.0–170.3 | 107.9–108.6 | 267.6–278.2 | 397.2–408.4 | |
| ref-ort-1t | 22 golden | warm (100%–100%) | 1 | 137.9 | 17.3 | | 580.4 | 452.0 |
| ref-ort-1t | 22 golden | cold (0%–0%) | 1 | 162.2 | 17.3 | | 608.2 | 477.7 |
| ref-ort-4t | L=23 | warm (100%–100%) | 3 | 137.8–139.3 | 2.7–2.7 | 140.5–141.9 | 268.5–270.2 | |
| ref-ort-4t | L=23 | cold (0%–0%) | 2 | 154.2–175.1 | 2.6–2.7 | 156.9–177.7 | 284.6–308.0 | |
| ref-ort-4t | L=565 | warm (100%–100%) | 3 | 137.9–140.9 | 53.5–54.5 | 191.4–195.2 | 320.2–323.9 | |
| ref-ort-4t | L=565 | cold (0%–0%) | 2 | 161.7–161.8 | 53.7–54.1 | 215.5–215.9 | 345.9–345.9 | |
| ref-ort-4t | 22 golden | warm (100%–100%) | 1 | 137.4 | 8.5 | | 423.6 | 292.9 |
| ref-ort-4t | 22 golden | cold (0%–0%) | 1 | 170.8 | 8.5 | | 456.1 | 326.9 |

**Ideal limits (estimates) and potential achieved.** Latency: 100 × ideal / measured median; throughput: 100 × measured / ideal. Ranges come from the assumption ranges (see Assumptions); *estimates, not measurements*.

| path | workload | measured | ideal (low–high) | potential achieved |
|---|---|---|---|---|
| c99-cpu | 1 decision L=23, warm | 223188 µs | 499.6–587.8 µs (cpu) | 0.22–0.26 % |
| c99-cpu | 1 decision L=565, warm | 9601842 µs | 11741.2–16773.1 µs (cpu) | 0.12–0.17 % |
| c99-cpu | 22 golden items, sequential stream | 0.9 /s | 363–519 /s batched (cpu) | 0.16–0.24 % |
| c99-cpu | open + first decision L=23, cold page cache | 311.4 ms | 6.99–28.76 ms | 2.2–9.2 % |
| c99-cpu | open + first decision L=23, warm page cache | 277.0 ms | 1.00–2.75 ms | 0.36–0.99 % |
| native-cpu | 1 decision L=23, warm | 4953 µs | 499.6–587.8 µs (cpu) | 10–12 % |
| native-cpu | 1 decision L=565, warm | 122452 µs | 11741.2–16773.1 µs (cpu) | 9.6–14 % |
| native-cpu | 22 golden items, sequential stream | 52.1 /s | 363–519 /s batched (cpu) | 10–14 % |
| native-cpu | open + first decision L=23, cold page cache | 87.9 ms | 6.99–28.76 ms | 8.0–33 % |
| native-cpu | open + first decision L=23, warm page cache | 59.7 ms | 1.00–2.75 ms | 1.7–4.6 % |
| gpu | 1 decision L=23, warm | 1077 µs | 65.0–90.5 µs (gpu) | 6.0–8.4 % |
| gpu | 1 decision L=565, warm | 3672 µs | 750.3–1084.7 µs (gpu) | 20–30 % |
| gpu | 22 golden items, sequential stream | 779.6 /s | 5724–8178 /s batched (gpu) | 9.5–14 % |
| gpu | open + first decision L=23, cold page cache | 176.4 ms | 7.78–29.70 ms | 4.4–17 % |
| gpu | open + first decision L=23, warm page cache | 141.6 ms | 1.78–3.69 ms | 1.3–2.6 % |
| auto | 1 decision L=23, warm (served by gpu) | 997 µs | 65.0–90.5 µs | 6.5–9.1 % |
| auto | 1 decision L=565, warm (served by gpu) | 3666 µs | 750.3–1084.7 µs | 20–30 % |
| auto | 22 golden items, sequential stream | 778.9 /s | 5724–8178 /s batched (gpu) | 9.5–14 % |
| ref-ort-1t | 1 decision L=23, warm | 2977 µs | 499.6–587.8 µs (cpu) | 17–20 % |
| ref-ort-1t | 1 decision L=565, warm | 99513 µs | 11741.2–16773.1 µs (cpu) | 12–17 % |
| ref-ort-1t | 22 golden items, sequential stream | 72.1 /s | 363–519 /s batched (cpu) | 14–20 % |
| ref-ort-1t | open + first decision L=23, cold page cache | 172.3 ms | 6.99–28.76 ms | 4.1–17 % |
| ref-ort-1t | open + first decision L=23, warm page cache | 142.7 ms | 1.00–2.75 ms | 0.70–1.9 % |
| ref-ort-4t | 1 decision L=23, warm | 1801 µs | 499.6–587.8 µs (cpu) | 28–33 % |
| ref-ort-4t | 1 decision L=565, warm | 47057 µs | 11741.2–16773.1 µs (cpu) | 25–36 % |
| ref-ort-4t | 22 golden items, sequential stream | 150.9 /s | 363–519 /s batched (cpu) | 29–42 % |
| ref-ort-4t | open + first decision L=23, cold page cache | 167.3 ms | 6.99–28.76 ms | 4.2–17 % |
| ref-ort-4t | open + first decision L=23, warm page cache | 140.5 ms | 1.00–2.75 ms | 0.71–2.0 % |
| native-cpu ×4 processes | L=71 stream, all cores | 346 /s | 587–839 /s (cpu) | 41–59 % |

C-level `bench latency` for native-cpu (no Python; 5 warm + 50 timed per item; µs):

```
# mayaz_open: 51.5 ms (read 70.7 MB f32, pack panels, tables, arena)
# engine cpu
synthetic/004     23   2     4806.8     4780.3     4929.6     7.15e-07
synthetic/012     71   5    10874.9    10794.2    11035.8     1.19e-06
synthetic/018    272  64    42586.5    42296.8    42843.6     3.34e-06
synthetic/020    565   6   121792.9   120031.7   129739.4     2.15e-06
# worst |dlogit| over all items: 6.68e-06
```

C-level `bench latency` for gpu (no Python; 5 warm + 50 timed per item; µs):

```
# mayaz_open: 51.3 ms (read 70.7 MB f32, pack panels, tables, arena)
# GPU: the vulkan tier; mayaz_gpu_open 85.3 ms (device, weights into GPU memory)
# engine gpu
synthetic/004     23   2      842.9      749.3      849.3     2.86e-06
synthetic/012     71   5      993.8      905.5     1000.6     2.15e-06
synthetic/018    272  64     1677.7     1539.7     1685.3     4.77e-06
synthetic/020    565   6     3449.7     3310.5     3461.9     1.91e-06
# worst |dlogit| over all items: 7.63e-06
```

C-level `bench latency` for auto (no Python; 5 warm + 50 timed per item; µs):

```
# mayaz_open: 51.7 ms (read 70.7 MB f32, pack panels, tables, arena)
# GPU: the vulkan tier; mayaz_gpu_open 89.9 ms (device, weights into GPU memory)
# engine auto
synthetic/004     23   2      836.2      698.7      853.3     2.86e-06
synthetic/012     71   5      999.1      885.2     1027.3     2.15e-06
synthetic/018    272  64     1671.6     1554.0     1679.2     4.77e-06
synthetic/020    565   6     3451.4     3310.9     3468.6     1.91e-06
# worst |dlogit| over all items: 7.63e-06
```

### cake — 2026-12-06 01:50 EST

- hardware: Apple M4 (Mac mini, 4P+6E, 10-core GPU, 16-core Neural Engine), LPDDR5X-7500 120 GB/s unified; 4 physical cores used for the parallel run; 24.0 GB
- OS/runtime: macOS 27.0.1; Python 3.9.6, numpy 2.0.2, onnxruntime 1.19.2
- weights: sha256 839e7eeb083e7aa8… (/Users/lila/perf-matrix-scratch/proto/golden/weights.f32)
- folder `darwin-arm64`: unit=80aa83aa416a3615; binding=gemm=c99 ln=c99 rope=c99 softmax=c99 colscale=c99 geglu=c99 expneg=c99 gelu=c99 embed=c99 rope_gather=c99 bias=c99 pool=c99 bilin=c99 decide=c99 decide_gpu=metal decide_auto=metal
- folder `darwin-arm64-t8132`: unit=daee8ddce17e190c; binding=gemm=t8132 ln=t8132 rope=t8132 softmax=t8132 colscale=t8132 geglu=t8132 expneg=t8132 gelu=t8132 embed=c99 rope_gather=c99 bias=t8132 pool=c99 bilin=c99 decide=c99 decide_gpu=metal decide_npu=ane decide_auto=metal
- load average (1/5/15 min): start [1.86, 1.57, 1.46], end [3.43, 2.24, 1.73]  **→ provisional: host busy (load > 1)**
- unavailable: **batch** — no batched entry point: decide takes one row (its K options side by side); many = sequential calls

**Preloaded, warm (one process; Resident.preload, then timed calls through Resident.logits). µs.**

| path | tier | preload open ms | first call ms | L=23 med / p90 / p99 / max | L=71 med / p99 | L=272 med / p99 | L=565 med / p90 / p99 / max | max\|Δlogit\| (tol) |
|---|---|---|---|---|---|---|---|---|
| c99-cpu | cpu lib of darwin-arm64 | 11.3 | 298.5 | 48474 / 48955 / 49022 / 49030 | 122522 / 124254 | 517614 / 521378 | 1312518 / 1315383 / 1325577 / 1326709 | 5.5e-06 (0.0001) ok |
| native-cpu | cpu lib of darwin-arm64-t8132 | 11.0 | 3.4 | 661 / 672 / 702 / 1020 | 1355 / 1410 | 4741 / 4799 | 12343 / 12430 / 12466 / 12480 | 8.9e-06 (0.0001) ok |
| gpu | metal | 35.3 | 7.1 | 1046 / 1138 / 1485 / 1590 | 1407 / 1519 | 2605 / 2743 | 5526 / 5599 / 5668 / 5740 | 1.5e-05 (0.0001) ok |
| auto | metal | 36.4 | 17.9 | 650 / 665 / 707 / 1030 | 1317 / 2228 | 2608 / 2740 | 5381 / 5416 / 5509 / 5511 | 1.5e-05 (0.0001) ok |
| npu | ane | 513.7 | 1.8 | 470 / 482 / 518 / 806 | 568 / 619 | 2624 / 2658 | 4967 / 5000 / 5013 / 5015 | 1.3e-02 (0.05) ok |
| ref-ort-1t | onnxruntime-cpu | 45.2 | 17.2 | 2647 / 2684 / 2802 / 2816 | 7613 / 7672 | 33373 / 34231 | 87217 / 87787 / 87837 / 87846 | 6.4e-06 (0.0001) ok |
| ref-ort-4t | onnxruntime-cpu | 45.4 | 6.6 | 1089 / 1111 / 1121 / 1125 | 2762 / 2869 | 11780 / 12145 | 30425 / 30481 / 30933 / 31035 | 6.4e-06 (0.0001) ok |

auto served 12 of 22 golden items on the GPU, 10 on the CPU (004(L=23), 005(L=30), 006(L=34), 007(L=62), 009(L=30), 010(L=54), 013(L=64), 014(L=36), 015(L=48), 021(L=42)).

**Many decisions, preloaded: sequential single calls on one handle (no real batch exists).**

| path | 22-item passes | decisions | elapsed s | decisions/s | call med / p99 / max µs | one item L=71 for 2 s: decisions/s |
|---|---|---|---|---|---|---|
| c99-cpu | 2 | 44 | 9.54 | 4.6 | 123759 / 1314425 / 1314760 | 8.1 |
| native-cpu | 65 | 1430 | 3.04 | 470.6 | 1358 / 12454 / 12851 | 725.0 |
| gpu | 89 | 1958 | 3.00 | 652.6 | 1280 / 5610 / 5743 | 763.7 |
| auto | 89 | 1958 | 3.03 | 647.2 | 1293 / 5486 / 5565 | 719.3 |
| npu | 150 | 3300 | 3.02 | 1094.4 | 577 / 4968 / 5205 | 1773.0 |
| ref-ort-1t | 11 | 242 | 3.19 | 75.9 | 7254 / 87768 / 88149 | 131.3 |
| ref-ort-4t | 29 | 638 | 3.07 | 207.7 | 2814 / 30751 / 32822 | 361.6 |

parallel handles: 4 processes × native-cpu on synthetic/012 (L=71) for 3 s: **1430 decisions/s** in total (load after: [3.43, 2.24, 1.73]).

**No preload: a fresh process; the first call loads (Resident, lazy). ms. Cache = weights file page-cache state, verified with mincore.**

| path | item | cache (resident) | runs | open (lib+pack+device) | first decision | open+first | process wall (incl. Python start) | 22 items incl. load |
|---|---|---|---|---|---|---|---|---|
| c99-cpu | L=23 | asfound (100%–100%) | 3 | 11.2–11.4 | 52.7–52.9 | 63.8–64.4 | 226.5–230.8 | |
| c99-cpu | L=565 | asfound (100%–100%) | 3 | 11.0–11.2 | 1295.7–1301.9 | 1306.7–1313.1 | 1470.0–1478.0 | |
| c99-cpu | 22 golden | asfound (100%–100%) | 2 | 11.3–11.4 | 298.2–298.8 | | 4882.5–4911.6 | 4718.0–4743.1 |
| native-cpu | L=23 | asfound (100%–100%) | 3 | 11.0–11.1 | 6.2–6.4 | 17.2–17.4 | 184.3–194.9 | |
| native-cpu | L=565 | asfound (100%–100%) | 3 | 11.1–11.3 | 18.0–18.2 | 29.2–29.3 | 195.9–201.2 | |
| native-cpu | 22 golden | asfound (100%–100%) | 2 | 11.0–11.2 | 8.2–8.3 | | 234.4–236.6 | 64.5–64.9 |
| gpu | L=23 | asfound (100%–100%) | 3 | 35.5–37.9 | 11.9–12.9 | 47.8–50.9 | 217.9–225.6 | |
| gpu | L=565 | asfound (100%–100%) | 3 | 35.7–36.1 | 18.7–18.9 | 54.5–54.9 | 225.1–226.6 | |
| gpu | 22 golden | asfound (100%–100%) | 2 | 35.5–36.3 | 12.2–12.5 | | 253.4–262.0 | 83.5–91.1 |
| auto | L=23 | asfound (100%–100%) | 3 | 35.8–36.5 | 6.8–7.3 | 42.6–43.8 | 216.8–219.8 | |
| auto | L=565 | asfound (100%–100%) | 3 | 35.8–36.3 | 18.7–20.5 | 54.9–56.3 | 227.6–232.5 | |
| auto | 22 golden | asfound (100%–100%) | 2 | 36.1–36.5 | 13.0–13.7 | | 258.3–261.3 | 85.9–86.4 |
| npu | L=23 | asfound (100%–100%) | 3 | 500.3–534.3 | 6.9–7.8 | 507.3–541.2 | 683.9–718.8 | |
| npu | L=565 | asfound (100%–100%) | 3 | 502.1–504.5 | 11.6–11.7 | 513.7–516.1 | 689.4–696.5 | |
| npu | 22 golden | asfound (100%–100%) | 2 | 505.8–512.3 | 7.5–8.0 | | 715.9–724.5 | 534.0–539.6 |
| ref-ort-1t | L=23 | asfound (0%–100%) | 3 | 44.7–60.1 | 3.2–3.4 | 47.8–63.5 | 227.0–244.2 | |
| ref-ort-1t | L=565 | asfound (100%–100%) | 3 | 44.0–45.1 | 88.1–91.0 | 132.1–136.1 | 311.0–317.0 | |
| ref-ort-1t | 22 golden | asfound (100%–100%) | 2 | 44.9–46.5 | 17.2–17.2 | | 516.9–522.0 | 337.5–339.5 |
| ref-ort-4t | L=23 | asfound (100%–100%) | 3 | 44.6–45.3 | 1.7–1.7 | 46.3–47.0 | 225.7–230.4 | |
| ref-ort-4t | L=565 | asfound (100%–100%) | 3 | 44.8–45.6 | 32.9–33.1 | 77.8–78.7 | 258.6–264.9 | |
| ref-ort-4t | 22 golden | asfound (100%–100%) | 2 | 44.1–45.5 | 6.6–6.6 | | 339.1–344.6 | 155.1–156.0 |

**Ideal limits (estimates) and potential achieved.** Latency: 100 × ideal / measured median; throughput: 100 × measured / ideal. Ranges come from the assumption ranges (see Assumptions); *estimates, not measurements*.

| path | workload | measured | ideal (low–high) | potential achieved |
|---|---|---|---|---|
| c99-cpu | 1 decision L=23, warm | 48474 µs | 105.1–188.1 µs (cpu) | 0.22–0.39 % |
| c99-cpu | 1 decision L=565, warm | 1312518 µs | 3306.3–4723.3 µs (cpu) | 0.25–0.36 % |
| c99-cpu | 22 golden items, sequential stream | 4.6 /s | 1290–1843 /s batched (cpu) | 0.25–0.36 % |
| c99-cpu | open + first decision L=23, asfound page cache (cache state unverified: estimate assumes warm) | 64.1 ms | 0.26–0.88 ms | 0.41–1.4 % |
| native-cpu | 1 decision L=23, warm | 661 µs | 105.1–188.1 µs (cpu) | 16–28 % |
| native-cpu | 1 decision L=565, warm | 12343 µs | 3306.3–4723.3 µs (cpu) | 27–38 % |
| native-cpu | 22 golden items, sequential stream | 470.6 /s | 1290–1843 /s batched (cpu) | 26–36 % |
| native-cpu | open + first decision L=23, asfound page cache (cache state unverified: estimate assumes warm) | 17.2 ms | 0.26–0.88 ms | 1.5–5.1 % |
| gpu | 1 decision L=23, warm | 1046 µs | 164.9–208.1 µs (gpu) | 16–20 % |
| gpu | 1 decision L=565, warm | 5526 µs | 1557.3–2237.5 µs (gpu) | 28–40 % |
| gpu | 22 golden items, sequential stream | 652.6 /s | 2748–3926 /s batched (gpu) | 17–24 % |
| gpu | open + first decision L=23, asfound page cache (cache state unverified: estimate assumes warm) | 47.8 ms | 0.32–0.90 ms | 0.68–1.9 % |
| auto | 1 decision L=23, warm (served by cpu) | 650 µs | 105.1–188.1 µs | 16–29 % |
| auto | 1 decision L=565, warm (served by gpu) | 5381 µs | 1557.3–2237.5 µs | 29–42 % |
| auto | 22 golden items, sequential stream | 647.2 /s | 2748–3926 /s batched (gpu) | 16–24 % |
| npu | 1 decision L=23, warm | 470 µs | 31.1–194.0 µs (npu) | 6.6–41 % |
| npu | 1 decision L=565, warm | 4967 µs | 368.0–597.2 µs (npu) | 7.4–12 % |
| npu | 22 golden items, sequential stream | 1094.4 /s | 12258–17511 /s batched (npu) | 6.2–8.9 % |
| npu | open + first decision L=23, asfound page cache (cache state unverified: estimate assumes warm) | 508.3 ms | 0.19–0.89 ms | 0.04–0.17 % |
| ref-ort-1t | 1 decision L=23, warm | 2647 µs | 105.1–188.1 µs (cpu) | 4.0–7.1 % |
| ref-ort-1t | 1 decision L=565, warm | 87217 µs | 3306.3–4723.3 µs (cpu) | 3.8–5.4 % |
| ref-ort-1t | 22 golden items, sequential stream | 75.9 /s | 1290–1843 /s batched (cpu) | 4.1–5.9 % |
| ref-ort-1t | open + first decision L=23, asfound page cache (cache state unverified: estimate assumes warm) | 48.3 ms | 0.26–0.88 ms | 0.55–1.8 % |
| ref-ort-4t | 1 decision L=23, warm | 1089 µs | 105.1–188.1 µs (cpu) | 9.6–17 % |
| ref-ort-4t | 1 decision L=565, warm | 30425 µs | 3306.3–4723.3 µs (cpu) | 11–16 % |
| ref-ort-4t | 22 golden items, sequential stream | 207.7 /s | 1290–1843 /s batched (cpu) | 11–16 % |
| ref-ort-4t | open + first decision L=23, asfound page cache (cache state unverified: estimate assumes warm) | 46.7 ms | 0.26–0.88 ms | 0.57–1.9 % |
| native-cpu ×4 processes | L=71 stream, all cores | 1430 /s | 2085–2978 /s (cpu) | 48–69 % |

C-level `bench latency` for native-cpu (no Python; 5 warm + 50 timed per item; µs):

```
# mayaz_open: 10.5 ms (read 70.7 MB f32, pack panels, tables, arena)
# engine cpu
synthetic/004     23   2      584.0      579.0      595.0     1.19e-06
synthetic/012     71   5     1279.0     1274.0     1284.0     5.48e-06
synthetic/018    272  64     4642.0     4628.0     4655.0     5.96e-06
synthetic/020    565   6    12257.0    12051.0    12305.0     2.86e-06
# worst |dlogit| over all items: 8.94e-06
```

C-level `bench latency` for gpu (no Python; 5 warm + 50 timed per item; µs):

```
# mayaz_open: 10.5 ms (read 70.7 MB f32, pack panels, tables, arena)
# GPU: the metal tier; mayaz_gpu_open 20.9 ms (device, weights into GPU memory)
# engine gpu
synthetic/004     23   2      945.0      870.0      983.0     1.91e-06
synthetic/012     71   5     1222.0     1158.0     1260.0     2.62e-06
synthetic/018    272  64     2474.0     2447.0     2498.0     3.34e-06
synthetic/020    565   6     5396.0     5321.0     5444.0     2.38e-06
# worst |dlogit| over all items: 1.45e-05
```

C-level `bench latency` for auto (no Python; 5 warm + 50 timed per item; µs):

```
# mayaz_open: 11.5 ms (read 70.7 MB f32, pack panels, tables, arena)
# GPU: the metal tier; mayaz_gpu_open 21.3 ms (device, weights into GPU memory)
# engine auto
synthetic/004     23   2      600.0      586.0      628.0     1.19e-06
synthetic/012     71   5     1357.0     1241.0     1382.0     2.62e-06
synthetic/018    272  64     2592.0     2499.0     2650.0     3.34e-06
synthetic/020    565   6     5403.0     5310.0     5429.0     2.38e-06
# worst |dlogit| over all items: 1.45e-05
```

C-level `bench latency` for npu (no Python; 5 warm + 50 timed per item; µs):

```
# mayaz_open: 10.5 ms (read 70.7 MB f32, pack panels, tables, arena)
# NPU: the ane tier; mayaz_npu_open 481.0 ms (fp16 weights, the compiled graph, every length loaded)
# engine npu
synthetic/004     23   2      410.0      398.0      415.0     8.31e-03
synthetic/012     71   5      484.0      468.0      489.0     6.25e-03
synthetic/018    272  64     2569.0     2533.0     2583.0     1.32e-02
synthetic/020    565   6     4867.0     4826.0     4895.0     6.72e-03
# worst |dlogit| over all items: 1.34e-02
```

### gold — 2026-12-06 02:04 EST

- hardware: Apple M1 (MacBook Air, 4P+4E, 7/8-core GPU) under Asahi Linux, LPDDR4X-4266 68 GB/s unified; 8 physical cores used for the parallel run; 15.3 GB
- OS/runtime: Arch Linux ARM 7.3.0-7-1-ARCH; Python 3.12.16, numpy 2.5.5, onnxruntime 1.32.0; governor schedutil
- weights: sha256 839e7eeb083e7aa8… (/home/tom/Work/tries/2026-12-05-assembly-code-wt/perf-matrix/proto/golden/weights.f32)
- folder `linux-aarch64`: unit=7b08e57c988e9ec6; binding=gemm=c99 ln=c99 rope=c99 softmax=c99 colscale=c99 geglu=c99 expneg=c99 gelu=c99 embed=c99 rope_gather=c99 bias=c99 pool=c99 bilin=c99 decide=c99 decide_gpu=agx decide_auto=agx
- folder `linux-aarch64-t8103`: unit=5498940faaf85bb3; binding=gemm=t8103 ln=t8103 rope=t8103 softmax=t8103 colscale=t8103 geglu=t8103 expneg=t8103 gelu=t8103 embed=c99 rope_gather=c99 bias=t8103 pool=c99 bilin=c99 decide=c99 decide_gpu=agx decide_auto=agx
- load average (1/5/15 min): start [6.42, 4.27, 4.34], end [19.33, 9.8, 6.4]  **→ provisional: host busy (load > 1)**
- unavailable: **npu** — no NPU tier on this platform
- unavailable: **batch** — no batched entry point: decide takes one row (its K options side by side); many = sequential calls

**Preloaded, warm (one process; Resident.preload, then timed calls through Resident.logits). µs.**

| path | tier | preload open ms | first call ms | L=23 med / p90 / p99 / max | L=71 med / p99 | L=272 med / p99 | L=565 med / p90 / p99 / max | max\|Δlogit\| (tol) |
|---|---|---|---|---|---|---|---|---|
| c99-cpu | cpu lib of linux-aarch64 | 139.5 | 165.6 | 21714 / 27110 / 31830 / 33801 | 60448 / 76697 | 247355 / 277900 | 728068 / 811120 / 815165 / 815614 | 8.6e-06 (0.0001) ok |
| native-cpu | cpu lib of linux-aarch64-t8103 | 49.7 | 7.6 | 1532 / 4325 / 8071 / 22466 | 4107 / 15654 | 17577 / 35876 | 53740 / 67384 / 95044 / 103248 | 8.9e-06 (0.0001) ok |
| gpu | agx | 136.9 | 19.9 | 4134 / 6950 / 9159 / 12909 | 7059 / 12771 | 15762 / 22018 | 28887 / 35111 / 37094 / 37403 | 8.1e-06 (0.0001) ok |
| auto | agx | 106.3 | 55.3 | 2157 / 5395 / 8772 / 11293 | 4751 / 15248 | 19605 / 35919 | 43092 / 46917 / 49154 / 49255 | 8.9e-06 (0.0001) ok |
| ref-ort-1t | onnxruntime-cpu | 200.7 | 79.3 | 9270 / 15428 / 25308 / 44926 | 31590 / 58337 | 133402 / 198602 | 309179 / 342711 / 350895 / 351804 | 0.0e+00 (0.0001) ok |
| ref-ort-8t | onnxruntime-cpu | 184.6 | 140.2 | 20822 / 37875 / 59084 / 64877 | 53416 / 116130 | 172855 / 304410 | 362252 / 466640 / 528894 / 535811 | 0.0e+00 (0.0001) ok |

auto served 1 of 22 golden items on the GPU, 21 on the CPU (000(L=149), 001(L=84), 002(L=81), 003(L=153), 004(L=23), 005(L=30), 006(L=34), 007(L=62), 008(L=146), 009(L=30), 010(L=54), 011(L=93), 012(L=71), 013(L=64), 014(L=36), 015(L=48), 016(L=121), 017(L=164), 018(L=272), 019(L=66), 021(L=42)).

**Many decisions, preloaded: sequential single calls on one handle (no real batch exists).**

| path | 22-item passes | decisions | elapsed s | decisions/s | call med / p99 / max µs | one item L=71 for 2 s: decisions/s |
|---|---|---|---|---|---|---|
| c99-cpu | 2 | 44 | 4.95 | 8.9 | 73784 / 710124 / 828474 | 21.3 |
| native-cpu | 17 | 374 | 3.19 | 117.1 | 4778 / 62275 / 82215 | 175.2 |
| gpu | 15 | 330 | 3.03 | 108.8 | 7314 / 34847 / 36255 | 124.5 |
| auto | 18 | 396 | 3.04 | 130.4 | 4723 / 43394 / 46398 | 206.3 |
| ref-ort-1t | 3 | 66 | 3.10 | 21.3 | 28274 / 331398 / 363639 | 38.8 |
| ref-ort-8t | 2 | 44 | 3.22 | 13.7 | 43251 / 373129 / 404053 | 17.6 |

parallel handles: 8 processes × native-cpu on synthetic/012 (L=71) for 3 s: **595 decisions/s** in total (load after: [19.33, 9.8, 6.4]).

**No preload: a fresh process; the first call loads (Resident, lazy). ms. Cache = weights file page-cache state, verified with mincore.**

| path | item | cache (resident) | runs | open (lib+pack+device) | first decision | open+first | process wall (incl. Python start) | 22 items incl. load |
|---|---|---|---|---|---|---|---|---|
| c99-cpu | L=23 | warm (100%–100%) | 3 | 74.8–132.2 | 21.1–38.0 | 98.2–170.1 | 389.1–502.7 | |
| c99-cpu | L=23 | cold (0%–0%) | 2 | 153.7–163.7 | 25.7–37.4 | 179.4–201.0 | 483.5–506.7 | |
| c99-cpu | L=565 | warm (100%–100%) | 3 | 105.7–148.7 | 699.2–740.5 | 834.6–847.9 | 1246.7–1554.1 | |
| c99-cpu | L=565 | cold (0%–0%) | 2 | 161.9–278.2 | 664.9–683.9 | 845.8–943.1 | 1544.8–1605.2 | |
| c99-cpu | 22 golden | warm (100%–100%) | 1 | 65.0 | 105.5 | | 2690.3 | 2153.7 |
| c99-cpu | 22 golden | cold (0%–0%) | 1 | 164.5 | 115.9 | | 2982.9 | 2289.4 |
| native-cpu | L=23 | warm (100%–100%) | 3 | 54.1–73.3 | 2.5–6.4 | 56.6–79.6 | 269.9–588.0 | |
| native-cpu | L=23 | cold (0%–0%) | 2 | 125.0–160.7 | 4.6–5.7 | 130.7–165.2 | 326.9–337.4 | |
| native-cpu | L=565 | warm (100%–100%) | 3 | 54.4–60.4 | 44.4–58.8 | 104.7–113.2 | 319.4–353.9 | |
| native-cpu | L=565 | cold (0%–0%) | 2 | 120.7–143.4 | 57.2–101.3 | 177.9–244.7 | 423.2–511.2 | |
| native-cpu | 22 golden | warm (100%–100%) | 1 | 56.1 | 7.4 | | 528.6 | 267.9 |
| native-cpu | 22 golden | cold (0%–0%) | 1 | 122.8 | 6.2 | | 531.6 | 276.5 |
| gpu | L=23 | warm (100%–100%) | 3 | 96.4–157.7 | 7.5–16.5 | 103.9–174.2 | 293.8–746.1 | |
| gpu | L=23 | cold (0%–0%) | 2 | 117.7–155.1 | 7.1–8.8 | 124.8–163.9 | 320.5–350.0 | |
| gpu | L=565 | warm (100%–100%) | 3 | 86.2–95.3 | 27.2–44.5 | 113.4–139.8 | 303.4–386.8 | |
| gpu | L=565 | cold (0%–0%) | 2 | 137.5–146.6 | 40.3–49.3 | 177.9–196.0 | 345.5–398.0 | |
| gpu | 22 golden | warm (100%–100%) | 1 | 85.0 | 13.0 | | 447.5 | 257.2 |
| gpu | 22 golden | cold (0%–0%) | 1 | 181.4 | 18.3 | | 554.8 | 332.0 |
| auto | L=23 | warm (100%–100%) | 3 | 90.5–136.1 | 1.3–2.0 | 92.2–137.3 | 307.0–518.7 | |
| auto | L=23 | cold (0%–0%) | 2 | 153.5–165.8 | 1.6–3.4 | 155.0–169.3 | 342.1–411.0 | |
| auto | L=565 | warm (100%–100%) | 3 | 103.1–113.7 | 45.3–50.4 | 153.5–163.6 | 376.6–397.4 | |
| auto | L=565 | cold (0%–0%) | 2 | 181.2–295.9 | 47.7–54.9 | 236.1–343.6 | 434.5–553.1 | |
| auto | 22 golden | warm (100%–100%) | 1 | 96.9 | 11.8 | | 478.2 | 247.5 |
| auto | 22 golden | cold (0%–0%) | 1 | 164.2 | 12.0 | | 582.8 | 343.8 |
| ref-ort-1t | L=23 | warm (100%–100%) | 3 | 153.8–249.4 | 7.6–19.7 | 164.6–269.1 | 349.2–899.1 | |
| ref-ort-1t | L=23 | cold (0%–0%) | 2 | 219.6–259.4 | 10.2–17.8 | 229.9–277.2 | 459.6–556.2 | |
| ref-ort-1t | L=565 | warm (100%–100%) | 3 | 153.5–193.6 | 315.7–352.9 | 469.1–545.2 | 676.7–773.1 | |
| ref-ort-1t | L=565 | cold (0%–0%) | 2 | 237.9–270.3 | 310.3–314.4 | 548.2–584.7 | 761.0–878.0 | |
| ref-ort-1t | 22 golden | warm (100%–100%) | 1 | 175.2 | 72.6 | | 1525.5 | 1276.4 |
| ref-ort-1t | 22 golden | cold (0%–0%) | 1 | 225.4 | 58.2 | | 1559.6 | 1257.4 |
| ref-ort-8t | L=23 | warm (100%–100%) | 3 | 178.6–189.6 | 18.7–38.0 | 207.6–216.6 | 443.3–606.0 | |
| ref-ort-8t | L=23 | cold (0%–0%) | 2 | 254.8–293.2 | 10.0–19.5 | 264.8–312.7 | 519.6–531.5 | |
| ref-ort-8t | L=565 | warm (100%–100%) | 3 | 174.2–233.0 | 433.4–453.1 | 619.7–686.1 | 808.8–865.0 | |
| ref-ort-8t | L=565 | cold (0%–0%) | 2 | 239.5–260.9 | 278.8–462.9 | 539.7–702.5 | 764.7–879.8 | |
| ref-ort-8t | 22 golden | warm (100%–100%) | 1 | 213.0 | 116.0 | | 2218.4 | 1983.0 |
| ref-ort-8t | 22 golden | cold (0%–0%) | 1 | 275.6 | 131.1 | | 2033.1 | 1815.9 |

**Ideal limits (estimates) and potential achieved.** Latency: 100 × ideal / measured median; throughput: 100 × measured / ideal. Ranges come from the assumption ranges (see Assumptions); *estimates, not measurements*.

| path | workload | measured | ideal (low–high) | potential achieved |
|---|---|---|---|---|
| c99-cpu | 1 decision L=23, warm | 21714 µs | 140.1–330.7 µs (cpu) | 0.65–1.5 % |
| c99-cpu | 1 decision L=565, warm | 728068 µs | 4408.4–6297.7 µs (cpu) | 0.61–0.86 % |
| c99-cpu | 22 golden items, sequential stream | 8.9 /s | 968–1382 /s batched (cpu) | 0.64–0.92 % |
| c99-cpu | open + first decision L=23, cold page cache | 190.2 ms | 8.10–34.84 ms | 4.3–18 % |
| c99-cpu | open + first decision L=23, warm page cache | 127.9 ms | 0.42–1.55 ms | 0.33–1.2 % |
| native-cpu | 1 decision L=23, warm | 1532 µs | 140.1–330.7 µs (cpu) | 9.1–22 % |
| native-cpu | 1 decision L=565, warm | 53740 µs | 4408.4–6297.7 µs (cpu) | 8.2–12 % |
| native-cpu | 22 golden items, sequential stream | 117.1 /s | 968–1382 /s batched (cpu) | 8.5–12 % |
| native-cpu | open + first decision L=23, cold page cache | 148.0 ms | 8.10–34.84 ms | 5.5–24 % |
| native-cpu | open + first decision L=23, warm page cache | 66.1 ms | 0.42–1.55 ms | 0.64–2.3 % |
| gpu | 1 decision L=23, warm | 4134 µs | 286.1–360.7 µs (gpu) | 6.9–8.7 % |
| gpu | 1 decision L=565, warm | 28887 µs | 2548.3–3663.3 µs (gpu) | 8.8–13 % |
| gpu | 22 golden items, sequential stream | 108.8 /s | 1677–2396 /s batched (gpu) | 4.5–6.5 % |
| gpu | open + first decision L=23, cold page cache | 144.3 ms | 8.24–34.87 ms | 5.7–24 % |
| gpu | open + first decision L=23, warm page cache | 112.7 ms | 0.57–1.58 ms | 0.50–1.4 % |
| auto | 1 decision L=23, warm (served by cpu) | 2157 µs | 140.1–330.7 µs | 6.5–15 % |
| auto | 1 decision L=565, warm (served by gpu) | 43092 µs | 2548.3–3663.3 µs | 5.9–8.5 % |
| auto | 22 golden items, sequential stream | 130.4 /s | 1677–2396 /s batched (gpu) | 5.4–7.8 % |
| ref-ort-1t | 1 decision L=23, warm | 9270 µs | 140.1–330.7 µs (cpu) | 1.5–3.6 % |
| ref-ort-1t | 1 decision L=565, warm | 309179 µs | 4408.4–6297.7 µs (cpu) | 1.4–2.0 % |
| ref-ort-1t | 22 golden items, sequential stream | 21.3 /s | 968–1382 /s batched (cpu) | 1.5–2.2 % |
| ref-ort-1t | open + first decision L=23, cold page cache | 253.5 ms | 8.10–34.84 ms | 3.2–14 % |
| ref-ort-1t | open + first decision L=23, warm page cache | 219.2 ms | 0.42–1.55 ms | 0.19–0.71 % |
| ref-ort-8t | 1 decision L=23, warm | 20822 µs | 140.1–330.7 µs (cpu) | 0.67–1.6 % |
| ref-ort-8t | 1 decision L=565, warm | 362252 µs | 4408.4–6297.7 µs (cpu) | 1.2–1.7 % |
| ref-ort-8t | 22 golden items, sequential stream | 13.7 /s | 968–1382 /s batched (cpu) | 0.99–1.4 % |
| ref-ort-8t | open + first decision L=23, cold page cache | 288.8 ms | 8.10–34.84 ms | 2.8–12 % |
| ref-ort-8t | open + first decision L=23, warm page cache | 208.3 ms | 0.42–1.55 ms | 0.20–0.74 % |
| native-cpu ×8 processes | L=71 stream, all cores | 595 /s | 1563–2234 /s (cpu) | 27–38 % |

C-level `bench latency` for native-cpu (no Python; 5 warm + 50 timed per item; µs):

```
# mayaz_open: 56.0 ms (read 70.7 MB f32, pack panels, tables, arena)
# engine cpu
synthetic/004     23   2     1370.1      836.7     4355.8     1.19e-06
synthetic/012     71   5     3172.3     2080.7     5694.2     5.48e-06
synthetic/018    272  64    16313.9     8511.1    23632.6     5.96e-06
synthetic/020    565   6    55535.1    30177.9    74791.9     2.86e-06
# worst |dlogit| over all items: 8.94e-06
```

C-level `bench latency` for gpu (no Python; 5 warm + 50 timed per item; µs):

```
# mayaz_open: 60.6 ms (read 70.7 MB f32, pack panels, tables, arena)
# GPU: the agx tier; mayaz_gpu_open 81.9 ms (device, weights into GPU memory)
# engine gpu
synthetic/004     23   2     3890.8     2814.1     5011.7     2.15e-06
synthetic/012     71   5     7215.3     4016.4     9993.7     5.48e-06
synthetic/018    272  64    18308.6    14358.5    19963.6     3.34e-06
synthetic/020    565   6    31157.3    21292.5    42187.5     3.34e-06
# worst |dlogit| over all items: 8.11e-06
```

C-level `bench latency` for auto (no Python; 5 warm + 50 timed per item; µs):

```
# mayaz_open: 88.3 ms (read 70.7 MB f32, pack panels, tables, arena)
# GPU: the agx tier; mayaz_gpu_open 73.6 ms (device, weights into GPU memory)
# engine auto
synthetic/004     23   2     1351.6      870.9     1754.0     1.19e-06
synthetic/012     71   5     3415.1     2074.2     8799.3     5.48e-06
synthetic/018    272  64    13812.0     8162.3    23230.7     5.96e-06
synthetic/020    565   6    41913.5    26901.2    45812.7     3.34e-06
# worst |dlogit| over all items: 8.94e-06
```
