| run | code | wall s, each repetition | CPU s | peak RSS MiB | load before |
|---|---|---|---|---|---|
| M04 full main(), 1 thread | after | 154.5, 105.3 | 154, 105 | 114 | 11, 9 |
| M04 full main(), 1 thread | before | 154.6, 126.2 | 154, 126 | 116 | 15, 13 |
| M04 full main(), all CPUs | after | 51.2, 33.1 | 182, 166 | 153 | 8, 6 |
| M04 full main(), all CPUs | before | 49.0, 52.1 | 180, 184 | 154 | 12, 9 |
| M04 full main(), all CPUs | grain | 51.4, 29.2 | 194, 172 | 159 | 7, 5 |
| M05 N=48, nine cores, 1 thread | after | 60.9, 41.9 | 61, 42 | 169 | 11, 8 |
| M05 N=48, nine cores, 1 thread | before | 60.9, 60.9 | 61, 61 | 167 | 20, 13 |
| M05 N=48, nine cores, all CPUs | after | 12.6, 8.2 | 69, 67 | 167 | 10, 8 |
| M05 N=48, nine cores, all CPUs | before | 12.7, 12.6 | 69, 70 | 166 | 19, 12 |

M05 N=48: 9 cores, every run of both codes and both thread counts bit-identical: True
