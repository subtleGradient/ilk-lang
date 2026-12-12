# G35 half-speed refinement

## Freeze before launch

New convergence block, separate from [G35](G35.md) and its
[speed amendment](G35-SPEED.md). Case 5 only: U=.45, S=.20, P=.16,
L=32; unchanged finite-range law, Verlet, no clamps. Cross N=96,128,160
with dt=1/96,1/192 through t=10. All three grids have cell faces at
x=−8,0,8 and y=±6 relative to centre; check 3/16 of mass released,
total mass 1024 exp(−.34). Unit kernel support is 3,4,5 spacings;
at the cutoff both weight and gradient vanish.

Record first |v|≥1 and peak over full steps; after first hit interpret
only as Newtonian diagnostics. Compare sampled energy drift (gate .001),
longest G35 track endpoints, duration, peak radius and mean spin. Cross
output intervals 1/32 and 1/8 on the same states with detector pitches
1/8 and 1/16, rescaling pixel padding and area, same physical gates.
Report differences at fixed other settings; no extrapolation from a
single step halving. End of qualification does not imply closure.
