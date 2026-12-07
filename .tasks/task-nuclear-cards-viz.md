---
id: task-nuclear-cards-viz
level: low
status: done
blocked_by: []
---

# 3D geometry viewer for the theory's nuclear shapes (side task)

GPT-6.2 Sol worker. Writes only `nuclear/cards/viz/`. Each shape cites its
source and labels stated / computed / guessed. Done when the offline viewer
opens, the generator reproduces at least one upstream numeric geometry, and
PNG renders exist. Not a blocker of `task-nuclear-cards`.

## Evidence

GPT-6.2 Sol worker. `nuclear/cards/viz/index.html` (offline three.js) with 59 configurations,
6 PNG renders, `generate.py` JSON export by (Z,N). Reproduced upstream proton/neutron radii,
0.748234 fm static deuteron separation, 2.440170 fm 16O α-center spacing, 3.853593 fm 8Be
turnover. Guessed: electron-ring thickness, 52Fe packing. Heavier nuclei shown as block
inventories only. 8Be animation is a coordinate scan, not time.
