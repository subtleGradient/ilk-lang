# Independent audit of AT226: release from a flat clock slice

## Freeze

Audit [AT226](AMT-NULL-HESSIAN-RELEASE.md) analytically. The draft
was visible before this freeze. Check the mixed coefficient and sign,
boundary variation and velocity Hessian on tilted cuts, then whether
the shifted domain really supplies [AT225](AMT-NULL-HESSIAN-SMOOTH.md)
with all its hypotheses. Try to retain nonzero shifted initial data
via scalar acceleration or a nonconstant coupling. Test uniqueness
with variable coefficients on the actual history, including the moving
boundary and any hidden reliance on scalar well-posedness. Separate
field uniqueness from stress, cone and existence claims. No physical run.
