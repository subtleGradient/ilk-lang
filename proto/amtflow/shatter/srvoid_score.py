"""Reuse the pinned MEMVOID-CHECK detector with a canonical kick check."""
from pathlib import Path
import sys
import numpy as np


def canonical_jump(pre, post, sign):
    assert np.array_equal(pre[:,4],post[:,4])
    def q(a):
        v=a[:,2:4]
        return v/np.sqrt(1-(v*v).sum(axis=1,keepdims=True))
    wave=np.sin(2*np.pi*pre[:,1]/12+.37)
    delta=q(post)-q(pre)
    assert np.abs(delta[:,1]).max()<1e-12
    assert np.abs(delta[:,0]-sign*.01*(wave-wave.mean())).max()<1e-12


if __name__=="__main__":
    original=Path("memvoid_check.py").read_text()
    old="assert np.array_equal(suffix[0,:,3:],frames[96*8,:,3:])"
    assert original.count(old)==1
    adapter=original.replace(old,"canonical_jump(frames[96*8],suffix[0],int(branch))")
    namespace=dict(__name__="sr_detector",canonical_jump=canonical_jump)
    exec(compile(adapter,"sr_detector","exec"),namespace)
    for name in sys.argv[1:]:
        namespace["score"](Path(name),{})
