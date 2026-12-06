import json, math
from m1 import one_body_strength,reduced_to_strength,partial_half_life_fs
B=[one_body_strength(2.9814),one_body_strength(2.79284734463),reduced_to_strength(3.13)]
T=[partial_half_life_fs(b,.477595,938.272088,1/137.035999084,6.582119569e-22) for b in B]
W=[1e24*math.log(2)*6.582119569e-22/t for t in T]
assert math.isclose(W[1]/W[0],B[1]/B[0],rel_tol=1e-12) and math.isclose(T[1]/T[0],B[0]/B[1],rel_tol=1e-12)
print(json.dumps([dict(method=name,b_muN2=b,width_meV=w,partial_half_life_fs=t,total_score=None) for name,b,w,t in zip(['circular','free','published_GFMC'],B,W,T)],indent=2))
