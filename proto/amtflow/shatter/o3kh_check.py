"""Known-answer diagnostic checks, not trajectories."""
import numpy as np

from o3kh import flow, spectral


xy = (np.indices((64, 64)).reshape(2, -1).T+.5)/2
x, y = xy.T
shear = np.column_stack((xy, np.sin(y*np.pi/16), np.zeros_like(x)))
assert all(s[0] == 0 for s in flow(shear))
wave = np.column_stack((xy, np.zeros_like(x), .2*np.sin(4*x*np.pi/16)))
np.testing.assert_allclose(np.array(flow(wave))[:, 1:], [[0, .2], [0, .2]], atol=1e-14)

# Solid rotation restricted to an interior disk; tangential pair minimum
# is Omega*sqrt(2), set by the diagonal bins.
z = xy - [15.75, 15.75]
velocity = z[:, ::-1]*[-.3, .3]
velocity[np.linalg.norm(z, axis=1) > 4] = 0
for sign in (-1, 1):
    score = flow(np.column_stack((xy, sign*velocity)))[1][0]
    np.testing.assert_allclose(score, sign*.3*np.sqrt(2))

series = np.zeros((193, 2, 3))
series[6:9, 1, :] = [.3, 0, .14]
series[10:12, 1, 1] = .15  # too short
series[20:23, 1, 1] = .15
result = spectral(series)
assert result["first_sheet"] == 1 and result["sheets"][1]["age"] == 7
print("OK: straight shear, transverse modes, angular sign and pairing age")
