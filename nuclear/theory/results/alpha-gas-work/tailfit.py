import json, numpy as np, sys
d = json.load(open(sys.argv[1])); R = np.array([x['R'] for x in d['rows']]); e = np.array([x['e'] for x in d['rows']])
VC = 4/137.035999084*197.3269804
for lo, hi in ((7, 11), (8, 12), (8, 11), (9, 12), (7, 12.5)):
    s = (R >= lo) & (R <= hi); x = 1/R[s]; y = e[s]-VC*x
    for nb in (2, 3):
        A = np.vstack([np.ones_like(x), x**2, x**3][:nb]).T; c = np.linalg.lstsq(A, y, rcond=None)[0]
        print(lo, hi, nb, np.round(c, 4), 'rms', np.sqrt(np.mean((A@c-y)**2)).round(5))
for r in (1.5, 3.9, 4.0, 4.1, 4.2, 6.0, 10.5, 12.42):
    i = np.argmin(abs(R-r)); print(r, R[i], round(e[i], 4), 'minus5.096 ->', round(e[i]-5.096, 4), ' minus e(12.42)->', round(e[i]-e[np.argmin(abs(R-12.42))], 4))
i = np.argmin(e[R < 8]); print('min', R[i], e[i])
