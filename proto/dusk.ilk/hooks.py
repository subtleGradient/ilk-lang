"""dusk.ilk's hooks for ilk (ilk/ilk.py, "Hooks"): a pixel's four bytes, for the law."""


def law_helpers(np) -> dict:
    at = np.array([0, 8, 16, 24])                                       # red is the lowest byte
    return {"rgba": lambda px: np.asarray(px, np.int64)[:, None] >> at & 255,              # [n] pixels -> [n, 4] numbers
            "pixels": lambda c: (np.asarray(c, np.int64) << at).sum(1).astype(np.int32)}   # and back
