# Preregistration: a combined anytime error bar for the M05 projected radius

Written after the 297-configuration ladder run (`nuclear/anytime/scale-work/ladder-tosh.json`) and
before the fresh run it governs. Context: [m05-scale-sensitivity.md](m05-scale-sensitivity.md).

On the first set, the proposal's F4 bar (2σ over identity plus K = 4 random global orientations)
covered the N = 48 reference in only 0 / 9 / 60 / 56 / 75 % of configurations for tiers T0–T4. So that
bar fails. Looking at the same data, we then chose this bar (post hoc, which is why it needs a fresh set):

    bar(T_k) = 2 σ_orient(T_k) + |r(T_k) − r(T_{k−1})|,   k = 2, 3, 4

It uses only quantities an anytime solver already has when it reaches tier k. T0 and T1 get no bar.

**Fresh set.** The nine printed winners at sc = f × mid(his grid), f = 0.6125, 0.6625, …, 1.3625
(16 factors, none of them in the first set). Orientation seeds offset by 500000. Same tiers, K = 4,
N = 48 reference. Run on tosh:

    python3 nuclear/anytime/scale_ladder.py --fstart 0.6125 --fstop 1.39 --step 0.05 --seed0 500000 \
        --workers 3 --out nuclear/anytime/scale-work/ladder-fresh-tosh.json

**Pass.** For each of T2, T3 and T4, |r(T_k) − r(REF)| ≤ bar(T_k) in ≥ 95 % of the 144 fresh
configurations. A tier below 90 % is withdrawn from the ladder. No refitting of the bar after this
commit.

**Outcome** (added after the run, in a later commit). T2 143/144 (99.3 %), T3 144/144, T4 144/144: pass.
See [m05-scale-sensitivity.md §5](m05-scale-sensitivity.md#5-the-anytime-radius-ladder).
