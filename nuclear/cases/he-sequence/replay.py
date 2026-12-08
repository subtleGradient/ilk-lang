"""Fixed eV inputs per committed Astra synthesis. No target input or fitting."""
import json
from fractions import Fraction as Q
from formulas import thresholds
H=Q('27.211386245981')
for z in (3,4,5):
    y=thresholds(z); y['pt2']=Q(z*z,2)-Q(5*z,8)+Q('.15766642946915'); y['pt3']=y['pt2']-Q('.00869903152790')/z
    print(json.dumps(dict(Z=z,eV={k:float(H*v) for k,v in y.items()})))
