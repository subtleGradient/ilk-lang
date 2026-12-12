# Shear hit — pre-run contract, 2026-12-12

Use [material tests 1 and 3](OPENING-KINEMATIC.md) and the separate
[Maxwell pair](OPENING-LOCALIZATION.md#4-maxwell-time-damping-not-growth).
Fixed rest frame; units ρ=a=packet support radius L=1. Periodic [-8,8),
through t=3 (reference alignment 1.5). Start F=A b(x+1.5),
H=s A b(x−1.5), b(z)=exp(−z²/(1−z²)) inside |z|<1, zero outside.
V=F+H, elastic strain or Maxwell stress H−F. A=.45,.65; s=1,−1,0.
Reference elastic, Maxwell L/(a t_r)=0.1,1,10 (width choices),
and separately conditional product stress (1−V²)G. No combined law.

* Score first grid bracket of max |V| reaching 1, retain last safe
  endpoint. No continuation. Also measure accumulated time with max
  V²≥0.9 before stop (left samples), first location, peak, center,
  integrated V² charge against the diagnostic budget, mechanical energy
  and Maxwell loss. No electric charge assignment or void test.
* 64,128,256,512 cells/L. Linear: exact unit characteristic shifts per
  step with half relaxation either side. Compare reference to translated
  profiles. Product: centered fourth differences, RK4 dt=dx/8; guard
  each stage. Stop unresolved on adjacent jump ≥.05 in V or G (20
  cells per unit change), speed × dt/dx ≥1, nonfinite or domain exit.
  No smoothing, repair or shock continuation. Record product energy
  exchange from q_t separately; no claim of closure.
* Require finest two completed linear results to agree in classification,
  bracket times within two coarser steps for hits, peak within .02,
  energy plus loss relative error <1e−9 and reference field error <1e−10.
  Apply same classification and peak checks to smooth product endpoints
  with relative energy residual <1e−4 after exchange. Guard stops
  are unresolved regardless of trend. Diagnostic only: neither complete
  reserve nor post-hit duration follows from these systems.
