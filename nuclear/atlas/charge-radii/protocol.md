# Frozen radius comparison v1

Apply the [decision](decision.md) and its [complete protocol](../../../log/2026/12/2026-12-06-astrapair-gan-radius-wide/FINAL.md) unchanged. Use the named `value` in the pinned inventory and the evaluated `rms_fm` in the census. The [manifest builder](freeze.py) derives the byte hashes exclusively from committed blobs, including this contract, both runners, plotting code, fixtures, both census products, their inputs, stdout, replay receipts and the original formatter scripts. The count-only preflight checks those hashes before and after census regeneration. The archived receipt is fetched and committed locally before either scoring run.

## Formatter provenance

The module numbers below identify the `cb149d3` scripts under `repos/asymmetric-tensor/Nuclear Geometry`. SHA-256 values are the successful cake replay receipt hashes. Lines are one-based **source** lines. All fields below use Python fixed-point nearest rounding: `.3f`, `.4f`, `.5f` give half-widths 0.0005, 0.00005, 0.000005 in the printed unit. Width/padding and explicit plus signs do not affect the increment. No assumption about unprinted accuracy is implied.

| Module / SHA-256 | Source lines | Model field; formatter |
|---|---|---|
| 00 `ab554c72c8e4728187c83c03c342c331822bdc17851225acc9600f297a986b5f` | 547 | `obs['re_d']:.3f` |
| 01 `d5a0761088abe17581c13d42398a50de2557b8405518cef5bf5ed27525474062` | 395; 645; 647 | `re_bessel_p:.4f`; `re_p_br`, `re_p_dr` in that order, `7.4f`; `re_u_dr`, `re_u_br` in that order, `7.4f` |
| 01 | 649; 2626–27 | signed neutron `re2_n_dr:+17.5f`; inverse proton `re_p_star:17.4f`, inverse neutron `re2_n_star:+17.5f` |
| 01 | 1280; 1290,1292,1294 | `rd_fd:7.3f` after model quadrupole; `r3h,r3he,r4:5.3f` in model parentheses before reference field |
| 03 `6cdebff4e825d0caae28c0acb7830b6dbe7b209b3e99e884c962ec2b550fdd6a` | 1263; 1272,1274,1278 | `a2['re_d']` and `a34['re_3h'/'re_3he'/'re_4he']`, all `.3f` |
| 04 `7ab92882d445889ce1db83bb1d7c76150ce3b5f1567a0c0ede73b90f80543709` | 1373–1391; 3564,3569,3571,3574,3576,3580 | `rm:5.3f` before `rx` in the ground-state table (also resonance); section 20 `rE=` field before reference parentheses, `.3f` |

For either gate, failure of even the optimistic endpoint means stop; failure of the conservative endpoint alone is inconclusive. For within-identity wins the conservative test compares upstream upper to its law lower; the optimistic test compares upstream lower to law upper. Neither an inconclusive gate nor a stop authorizes expansion.
