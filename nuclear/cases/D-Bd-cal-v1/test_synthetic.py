"""Small local fixtures only. No physical operator, mass set, host or EBd."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

from av_interval import expression, generate
from evidence import audited, fallback, local
from grade import compare
from fractions import Fraction as Q
from mass import closure
from stages import verifier
from audit_v2 import primary, qualification
from sources import CASE
from worker import partial_gas
from worker import stage


def fixture(out, energy=-1., ba=0., counts=(0,1)):
    def put(stage, rows):
        (out/(stage+".stdout")).write_text("".join(json.dumps(r)+"\n" for r in rows))
    put("forward",[dict(trial="cold",E_hex=energy.hex(),E_MeV=energy)])
    put("verify",[dict(ba=ba,independent=energy,low=energy-4e-9,high=energy+4e-9,
                       counts=counts,mpfr_bits=256)])


class Gates(unittest.TestCase):
    def test_endpoint_and_fallback(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            dirs = {h:root/h for h in ("cake","tosh")}
            for d in dirs.values():
                d.mkdir()
                (d/"manifest.json").write_text("{}")
                fixture(d,counts=(0,2))
                self.assertIsNone(local(d))
            def receipts(_,host,method):
                self.assertEqual(method,"T")
                return dirs[host],dict(identity_ok=True,stages={"forward":{}})
            with patch("evidence.sealed"), patch("evidence.receipt",side_effect=receipts):
                self.assertEqual(set(fallback(root)),set(dirs))
                # Bound, nonbinding and sign-ambiguous local enclosures each
                # veto substitution, independently of the other host or score.
                for energy,sign in ((-1.,"bound"),(1.,"no-bound-state"),(0.,"binding-sign-unresolved")):
                    fixture(dirs["tosh"],energy)
                    self.assertEqual(local(dirs["tosh"])["sign"],sign)
                    with self.assertRaises(ValueError): fallback(root)
                fixture(dirs["tosh"],ba=2.1e-8)
                self.assertIsNone(local(dirs["tosh"]))
            with patch("evidence.sealed"), patch("evidence.receipt",side_effect=FileNotFoundError):
                with self.assertRaises(FileNotFoundError): fallback(root)

    def test_mass_units_exact_margin(self):
        data = {key:dict(unit=unit,value=value,uncertainty=u) for key,unit,value,u in
                (("mp_u","u","1.1","0.001"),("mn_u","u","1.2","0.002"),
                 ("md_u","u","2.25","0.003"),("u_MeV","MeV","10","0.01"))}
        r = closure(data)
        self.assertEqual(Q(r["exact_keV"]),500)
        b = Q(float.fromhex(r["B_hex"]))
        self.assertEqual(Q(r["b_M_keV"]),abs(b-500))
        self.assertEqual(Q(r["margin_without_reference_keV"]),121+abs(b-500))
        data["u_MeV"]["unit"] = "keV"
        with self.assertRaises(ValueError): closure(data)
        self.assertEqual(compare(Q(10),Q(9),Q(0)),"pass")
        self.assertEqual(compare(Q(10),Q(8),Q(1)),"unresolved")
        self.assertEqual(compare(Q(10),Q(8),Q(1,2)),"miss")

    def test_watchdog(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td)
            info = stage(out,"probe",[sys.executable,"-c","import time;time.sleep(5)"],
                         time.monotonic()+1,.1)
            self.assertTrue(info["timed_out"])
            self.assertEqual(info["signal"],9)
            self.assertTrue((out/"probe.end.json").exists())

    def test_translation(self):
        self.assertIn("power(r,3)",expression("-.25*r**3/exp(-r)"))
        with self.assertRaises(ValueError): expression("r**-1")

    def test_missing_toolchain_or_pin(self):
        with self.assertRaisesRegex(ValueError,"wrong source"):
            generate(b"wrong vintage")
        with patch("stages.shutil.which",return_value=None):
            with self.assertRaisesRegex(ValueError,"missing C\\+\\+"):
                verifier(Path("."),"T")

    def test_incomplete_standalone_and_partial_cost(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td)
            (out/"receipt.json").write_text('{"qualified":false}')
            with self.assertRaisesRegex(ValueError,"missing host standalone"):
                qualification(out,"tosh")
            (out/"forward.stdout").write_text('{"n":1920,"trial":"cold"}\n{')
            ledger = partial_gas(out,"T")
            self.assertIsNone(ledger["total"])
            self.assertEqual(list(ledger["per_completed_evaluation"]),["forward/cold"])
            self.assertEqual(ledger["per_completed_evaluation"]["forward/cold"]["gaussian_requests"],36485)

    def test_attestation_scopes(self):
        from sources import sha
        with tempfile.TemporaryDirectory() as td:
            out = Path(td)
            identity = b'{"primary":{"findings":[]}}\n'
            (out/"identity.stdout").write_bytes(identity)
            release = out/"release"
            release.write_text("synthetic release")
            audit = out/"audit"
            row = dict(identity_sha256=sha(identity), method="T", strict_binary64=True, evidence="fixture")
            with patch("evidence.resultdir",return_value=out):
                for method in ("T","M"):
                    row["method"] = method
                    audit.write_text(json.dumps({h:row for h in ("cake","tosh")}))
                    audited(out,release,audit,method)
                    with self.assertRaisesRegex(ValueError,"scope mismatch"):
                        audited(out,release,audit,"C")

    def test_real_drivers_tiny_synthetic(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("strict_driver",CASE/"strict-forward/run.py")
        driver = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(driver)
        with tempfile.TemporaryDirectory() as td:
            out = Path(td)
            if not shutil.which("c++"):
                self.skipTest("no C++ compiler")
            # Probe actual development headers/linker before claiming coverage.
            probe = subprocess.run(["c++","-x","c++","-","-lmpfr","-lgmp","-o",str(out/"probe")],
                                   input="#include <mpfr.h>\nint main(){return 0;}",text=True,capture_output=True)
            if probe.returncode:
                self.skipTest(probe.stderr)
            primary(out,out)
            band = driver.preflight(10)
            energy = driver.lowest(driver.library(out/"primary.so"),band,10)
            self.assertAlmostEqual(energy,-1.,places=10)
            raw = bytes(band)
            verifier(out,"P")
            matrix = out/"band.bin"
            matrix.write_bytes(raw)
            cmd = [out/"verify","P","10",matrix,energy.hex(),"-","test"]
            rows = [json.loads(s) for s in subprocess.check_output(cmd,text=True).splitlines()]
            self.assertEqual(rows[0]["ba"],0)
            self.assertEqual(rows[1]["counts"],[0,1])
            self.assertLessEqual(rows[1]["low"],-1)
            self.assertGreaterEqual(rows[1]["high"],-1)
            self.assertAlmostEqual(rows[2]["independent"],-1,places=9)
            import struct
            corrupted = bytearray(raw)
            struct.pack_into("<d",corrupted,0,1.125)
            matrix.write_bytes(corrupted)
            rows = [json.loads(s) for s in subprocess.check_output(cmd,text=True).splitlines()]
            self.assertEqual(rows[0]["ba"],.125)
            self.assertNotEqual(rows[1]["counts"],[0,1])


if __name__=="__main__":
    unittest.main(verbosity=2)
