# Independent audit of flat PP support contacts

## Freeze · AT274

The [AT274 draft](AMT-CONE-TANGENCY.md) was visible before this freeze.
Check it analytically against the current and cone result at `3b0216c`.
Reject if either time orientation needs extra trace data, if a pressure
endpoint or oblique tilt defeats null selection, or if curvature and
tangency require different limiting directions. Reconstruct the layer
sign without assuming smooth fields; test it on a curved moving side
and under a change of inertial frame. Check the open-patch inference
without assuming a smooth boundary. No physical run or admission.
