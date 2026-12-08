"""Small synthetic comparisons only. Argument: compiled primary.so."""
import ctypes as ct
from decimal import Decimal, localcontext
import hashlib
import math
from pathlib import Path
import sys

import numpy as np
from run import library, lowest, preflight


def scalar_rows(bank):
    """Independent spot oracle: decimal exp, explicit rounded source operations."""
    b = bank.tolist()
    r = np.linspace(.02,24.,960).tolist()
    h = r[1]-r[0]
    k = 197.3269804**2/(2*((938.272088*939.565420)/(938.272088+939.565420)))
    kd = k/(h*h)
    def dot(rad, widths, coeffs):
        total = 0.
        with localcontext() as ctx:
            ctx.prec = 100
            for width, coeff in zip(widths, coeffs):
                g = float(Decimal.from_float(-(rad*rad)*width).exp())
                total += g*coeff
        return total
    def pocket(rad):
        widths, fits = b[32:37], b[72:77]
        f = 1/(1+max(0.,dot(rad,widths,fits)))
        weighted = dot(rad,widths,[a*s for a,s in zip(widths,fits)])
        return f, 2*weighted*(f*f)
    for i in (0,1,479,958,959):
        local, deriv = pocket(r[i])
        left = pocket(.5*h if i==0 else .5*(r[i-1]+r[i]))[0]
        right = pocket(r[i]+.5*h if i==959 else .5*(r[i]+r[i+1]))[0]
        vc = dot(r[i],b[4:32],b[77:105])
        vt = dot(r[i],b[4:32],b[133:161]) if i else 0.
        ts = kd*(left+right)+k*deriv
        td = ts+6*k*local/(r[i]*r[i])
        yield i, [ts+vc,td+vc-2*vt,math.sqrt(8)*vt,-kd*right if i<959 else 0.]


def check_solver(lib):
    assert abs(lowest(lib, preflight(10), 10)+1) < 2e-12
    for n in (2, 3, 8, 19, 51):
        # H=J^2+J/2-I for the path adjacency J; a sign conjugation varies
        # rotation signs without changing any eigenvalue.
        a = (ct.c_double*(3*n))()
        signs = [(-1)**(i//3) for i in range(n)]
        for i in range(n):
            a[i] = int(0<i<n-1)
            if i+1<n:
                a[n+i] = .5*signs[i]*signs[i+1]
            if i+2<n:
                a[2*n+i] = signs[i]*signs[i+2]
        roots = [2*math.cos(k*math.pi/(n+1)) for k in range(1,n+1)]
        expected = min(x*x+.5*x-1 for x in roots)
        assert abs(lowest(lib,a,n)-expected) < 2e-12


def check_assembly(lib):
    case = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(case))
    from sources import M03, M03_SHA
    raw = M03.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == M03_SHA
    lines = raw.decode().splitlines(True)
    # Literal operator slices from sources.extract; inject a manufactured
    # bank at the unpack boundary. Never decode the physical bank.
    code = "".join(lines[i-1] for i in (43,46,48,50)) + "".join(lines[227:229])
    code += "\ndef assemble(betas, al5, fits, sog):\n"
    code += "".join(lines[273:279]+lines[281:302]) + "    return ab\n"
    scope = {"np": np}
    exec(code, scope)
    bank = np.zeros(385)
    bank[4:37] = np.linspace(.1, 2, 33)
    bank[72:77] = [-.25, 1., -.5, .7, -.1]
    bank[77:105] = np.linspace(.8,-.5,28)
    bank[133:161] = np.linspace(-1.,1.,28)
    output = (ct.c_double*(3*1920))()
    assert lib.strict_t(bank.ctypes.data_as(ct.POINTER(ct.c_double)), output)
    actual = np.ctypeslib.as_array(output).reshape(3,1920)
    expected = scope["assemble"](bank[4:32], bank[32:37], {"s_pn":bank[72:77]},
                                 {"VC_pn_ev":bank[77:105], "VT_pn_ev":bank[133:161]})
    np.testing.assert_allclose(actual, expected, rtol=3e-15, atol=2e-14)
    assert np.array_equal(actual[expected==0],expected[expected==0])
    for i, row in scalar_rows(bank):
        j = 2*i
        observed = actual[[0,0,1,2],[j,j+1,j,j]]
        assert observed.tobytes()==np.array(row).tobytes()
    # Non-associative fixture: left-to-right sum is 0, pairwise sum may be 1.
    # Make VC the only change and inspect every word (including padding).
    bank[4:32]=0
    bank[77:105]=0
    assert lib.strict_t(bank.ctypes.data_as(ct.POINTER(ct.c_double)), output)
    before = bytes(output)
    bank[77:80] = [2.**54,1.,-2.**54]
    assert lib.strict_t(bank.ctypes.data_as(ct.POINTER(ct.c_double)), output)
    assert bytes(output)==before


if __name__ == "__main__":
    lib = library(Path(sys.argv[1]))
    check_solver(lib)
    check_assembly(lib)
    print("passed synthetic band and M03 triplet-stencil fixtures")
