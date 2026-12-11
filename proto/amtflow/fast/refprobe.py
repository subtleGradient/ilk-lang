import sys, time, numpy as np
sys.path.insert(0, "proto/amtline.ilk")
import hooks
rng = np.random.default_rng(1)
for law in range(7):
  for trial in range(3):
    B=2
    phys = rng.uniform(0.05,0.5,(B,8)); phys[:,0]=rng.uniform(0.15,0.35,B)   # a0
    drv = rng.uniform(0.02,0.4,(B,3)); cfl=rng.uniform(0.2,0.5,B); tm=rng.uniform(1,4,(B,2)); ro=rng.uniform(5,15,B)
    t=time.time()
    r = hooks.k_lrun(phys,drv,cfl,tm,ro,B,64,16,8,law,trial%3,trial%2,0,0,trial%2,10**6).reshape(B,9,16)
    print("KTSQIYN"[law], trial, f"{time.time()-t:.2f}s", "steps", r[:,8,0], "dead", r[:,8,1], "nrec", r[:,8,3], "a/a0 end", (r[:,:,1].max(1)/phys[:,0]))
