| run | code | wall s, each repetition | CPU s | peak RSS MiB | load before |
|---|---|---|---|---|---|
| M04 full main(), 1 thread | after | 105.3, 105.5, 105.5 | 105, 105, 105 | 114 | 7, 8, 8 |
| M04 full main(), 1 thread | before | 105.5, 105.6, 105.6 | 106, 106, 106 | 114 | 16, 10, 9 |
| M04 full main(), all CPUs | after | 33.2, 33.1, 33.1 | 167, 167, 166 | 152 | 6, 5, 5 |
| M04 full main(), all CPUs | before | 33.2, 33.2, 33.2 | 167, 167, 167 | 152 | 14, 7, 6 |
| M04 full main(), all CPUs | grain | 29.2, 29.2, 29.2 | 172, 172, 172 | 155 | 4, 5, 5 |
| M05 N=48, nine cores, 1 thread | after | 60.9, 41.9, 41.8 | 61, 42, 42 | 169 | 11, 8, 6 |
| M05 N=48, nine cores, 1 thread | before | 60.9, 60.9, 42.0 | 61, 61, 42 | 167 | 20, 13, 8 |
| M05 N=48, nine cores, all CPUs | after | 12.6, 8.2, 8.3 | 69, 67, 68 | 167 | 10, 8, 6 |
| M05 N=48, nine cores, all CPUs | before | 12.7, 12.6, 8.3 | 69, 70, 68 | 166 | 19, 12, 8 |

M05 N=48: 9 cores, every run of both codes and both thread counts bit-identical: True
