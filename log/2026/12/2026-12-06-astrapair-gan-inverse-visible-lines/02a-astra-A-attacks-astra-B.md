<!-- openai/gpt-6.2-astra#high · attack · ses_db2b951f7ffeAKyLfcKIQeav8A · 119 s -->

**BLOCKING for benchmark sign-off — no synthetic sweep tests a candidate actually leaving the plausible set.** The revised fixtures test loss of a *pass*, but not *exclusion*. A worker could compute the nominal set correctly, hold that set fixed throughout the sweep, and update only pass versus unresolved. It would pass every listed end-to-end synthetic case. The scalar equality tests would not catch the defect. In use, that worker could report “β remains plausible” at a calibration setting where the contract requires “none.”

I checked the synthetic arithmetic with `python3 -c`. For \(y=p_4+.040\), the largest swept \(|d|\) is .090 nm, short of the .130 nm exclusion boundary. For \(y=p_4+.060,\ s=.001\), it reaches .110 nm, just short of the .112 nm boundary. Neither the robust singletons, midpoint pair, nor distant absent readings change membership either.

**Repair without increasing the batch size:** replace \(p_4+.060\) by \(p_4+.075\) in the \(s=.001,\ B=.010,\ b=0\) fixture. It still tests a poor fit despite a nominal pass: the best-calibration discrepancy is now **65** reading standard deviations. It also tests all three dispositions in one sweep. With \(d(t)=-.075+t\) and \(U=.012\) nm, the oracle must give:

| Additional zero point \(t\), nm | Set | Disposition |
|---|---|---|
| \([-.050,-.037)\) | empty | absent |
| \([-.037,-.013)\) | {β} | inconclusive singleton |
| \([-.013,+.050]\) | {β} | unique within use tolerance |

The displayed roots are rounded; compare locations from the serialized input to the registered \(10^{-9}\) nm tolerance and check endpoint inclusion separately. At the first root equality **retains** β; at the second it **passes** β. This is a test of the stated rule, not a change to the tolerance or a request to inspect any measured residual.

**MINOR — make the uncertainty regime an explicit input to the computation that produces margins.** The same \(y,b,s,B\) can require different answers depending on whether the constants are shared with the synthetic generator. For example, using only the proposed formula, \(y=p_3+.080-5\times10^{-10}\) nm, \(s=.010,\ b=B=0\) gives \(|d|+U=0.09999999950\) nm under shared constants and \(0.10000000095\) nm under adjusted-constant uncertainty. Both decisions are defensible; deriving the regime from \(B=0\), row order, or a recognizable wavelength is not. Bind `shared_generator_constants` or `adjusted_constants` to the batch manifest and command, or apply that distinction in a registered assessor. No family label is needed.

**What survives.** I checked the four selected keys in the rendered NIST ASD v5.12 export: the quoted values occupy `obs_wl_vac(nm)`, not the distinct Ritz column. [ASD Lines Help, “Uncertainties of Observed and Ritz Wavelengths”](https://physics.nist.gov/PhysRefData/ASD/Html/lineshelp.html) supports the one-standard-deviation convention. My direct raw-byte request returned HTTP 403, so I did not independently reverify the digest this turn. The proposed fail-closed archive requirement is appropriate under `nuclear/solutions/v1/template.md:49–57`. No reference row was scored. The main trust objection—calling agreement with four previously seen catalogue labels a held-out measurement success—is addressed by explicitly withholding that credit. Keep the distinction in the receipt, not just the design notes.

`tools/README.md:7–16` supports `tosh` as the one-worker Linux target; I found no hardware reason to broaden the design. The 2 s and 128 MiB limits are proposed caps, not measurements. The corrected sign test, opposite midpoint rank orders, known lack-of-fit example, separate replay and timing records, and pending pilot dependency should all stand. The remaining blocker costs one synthetic coordinate change, not another measurement campaign.

VERDICT: BLOCKING
