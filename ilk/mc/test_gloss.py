#!/usr/bin/env python3
"""Tests for a listing's story and comments (gloss.py) with a stand-in for the language model ($ILK_LLM). Stdlib only; one test needs node.

What they hold: a current story asks no model, and rewording a note keeps it current; a changed instruction makes it out of date,
and the old story goes along with the next question; one that hides a loop, leaves a beat without lines, puts a register in the
story or names one the listing lacks is refused, and nothing is written when it stays refused; what the second reader finds is
corrected, or kept as a doubt; the viewer computes the same key as gloss.py for every committed listing; every committed story
would still be kept.
"""
import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import gloss  # noqa: E402
import mclist  # noqa: E402

LISTING = """<ilk-mc>
mov x2, #0
again:
// one turn
ldr w3, [x0, x2, lsl #2]
add x2, x2, #1
cmp x2, x1
b.lt again
ret
</ilk-mc>
"""
GOOD = {"title": "To the last number", "story": [{"name": "A row of numbers", "tells": "Someone brings numbers in a row."}, {"name": "One by one", "tells": "Each is read once."}],
        "comments": [{"from": 0, "beat": 1, "says": "Stands at the first number."}, {"from": 1, "beat": 2, "says": "One number, then round again."}, {"from": 5, "beat": 2, "says": "Hands back."}],
        "places": [{"place": "x2", "holds": "how far along", "moves": "one step every turn"}], "bites": [{"at": 1, "what": "Reads even when there is nothing."}],
        "gaps": ["x1 is at least 1."], "export": "A loop."}
# the stand-in: logs each prompt, answers with the next line of the file $FAKE (a map, or a second reader's findings)
FAKE = "import json,os,sys\np=os.environ['FAKE']\nq=sys.stdin.read()\nopen(p+'.log','a').write(json.dumps(q)+'\\n')\n" \
       "a=open(p).read().splitlines()\nprint(a[0])\nopen(p,'w').write('\\n'.join(a[1:]))\n"


class Gloss(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir)
        self.f = self.dir / "impl/aarch64/walk.ilk.a64.htm"      # where a cell sits: its path gives it its name
        self.f.parent.mkdir(parents=True)
        self.f.write_text(LISTING)
        self.quiet(mclist.cmd_fmt, [str(self.f)], False)
        (self.dir / "fake.py").write_text(FAKE)
        for k, v in {"ILK_LLM": f"{sys.executable} {self.dir / 'fake.py'}", "FAKE": str(self.dir / "answers")}.items():
            old = os.environ.get(k)
            os.environ[k] = v
            self.addCleanup(lambda k=k, old=old: os.environ.pop(k) if old is None else os.environ.__setitem__(k, old))

    def quiet(self, f, *a):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            self.said = f(*a), out.getvalue()
        return self.said[0]

    def run_with(self, *answers, args=()):
        """Run `ilk gloss` with these answers waiting: (exit code, the prompts it sent)."""
        (self.dir / "answers").write_text("\n".join(map(json.dumps, answers)))
        log = self.dir / "answers.log"
        log.unlink(missing_ok=True)
        code = self.quiet(gloss.main, [str(self.f), *args])
        return code, [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

    def map(self):
        return gloss.load(gloss.gloss_path(self.f))

    def test_cache(self):
        self.assertEqual(self.run_with(args=["--check"]), (1, []))
        code, asked = self.run_with(GOOD, {"wrong": []})
        self.assertEqual((code, len(asked)), (0, 2), self.said)
        self.assertIn("   1  ldr w3, [x0, x2, lsl #2]", asked[0])
        self.assertEqual(self.run_with(), (0, []))                                       # current: no model is asked
        self.f.write_text(self.f.read_text().replace("one turn", "a turn"))
        self.assertEqual(self.run_with(args=["--check"]), (0, []))                       # a reworded note costs nothing
        self.f.write_text(self.f.read_text().replace("add x2, x2, #1", "add x2, x2, #2"))
        self.assertEqual(self.run_with(args=["--check"]), (1, []))                       # a changed instruction does
        self.assertIn("out of date", self.said[1])
        code, asked = self.run_with(GOOD, {"wrong": []})
        self.assertEqual((code, len(asked)), (0, 2), self.said)
        self.assertIn("Keep every sentence that is still true", asked[0])
        self.assertIn("Stands at the first number.", asked[0])

    def test_refused(self):
        a, b, c = GOOD["comments"]
        hides = {**GOOD, "comments": [a, {**b, "from": 2}, c]}
        gone = {**GOOD, "gaps": ["x7 is one more."], "story": [{"name": "Start", "tells": "x2 is 0."}, GOOD["story"][1]], "comments": [a, {**b, "beat": 1}, {**c, "beat": 1}]}
        code, asked = self.run_with(hides, gone, GOOD, {"wrong": []})
        self.assertEqual((code, len(asked)), (0, 4), self.said)
        self.assertIn("a later line jumps back to line 1", asked[1])
        for why in ("not in the listing: x7", "the story names x2", "beat 2 has no comment"):
            self.assertIn(why, asked[2])
        gloss.gloss_path(self.f).unlink()
        code, asked = self.run_with({**GOOD, "comments": []}, {**GOOD, "bites": [{"at": 6, "what": "?"}]}, {"title": 1})
        self.assertEqual((code, len(asked), self.map()), (1, 3, None), self.said)

    def test_second_reader(self):
        slip = {"wrong": [{"where": "export", "says": "A loop.", "truth": "w3 holds the last number."}]}
        code, asked = self.run_with(GOOD, slip, {**GOOD, "export": "The last number is in w3."}, {"wrong": []})
        self.assertEqual((code, self.map()["export"], self.map()["corrected"], self.map()["doubts"]), (0, "The last number is in w3.", 1, []))
        self.assertIn('export says "A loop.". w3 holds the last number.', asked[2])
        code, asked = self.run_with(GOOD, slip, GOOD, slip, args=["--again"])
        self.assertEqual((len(asked), self.map()["doubts"]), (4, ["export: w3 holds the last number."]))

    def test_committed_stories(self):
        for g in sorted((ROOT / "proto").glob("*.ilk/**/*.gloss.js")):
            f = g.with_name(g.name[:-len(".gloss.js")] + ".htm")
            text = mclist.read_text(f)
            lst = mclist.read_listing(text, f, mclist.isa_of(f))
            self.assertEqual(gloss.faults(gloss.load(g), lst, gloss.lines_of(text)), [], str(g))

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_viewer_has_the_same_key(self):
        fs = sorted(f for f in (ROOT / "proto").glob("*.ilk/**/*.ilk.*.htm") if mclist.isa_of(f) in f.name and ".x64." not in f.name)
        want = {str(f): gloss.key(mclist.read_file(f, mclist.isa_of(f))) for f in fs}
        js = """const M=require(process.argv[1]),fs=require('fs');for(const f of process.argv.slice(2)){
          const isa=/\\.ilk\\.(\\w+)\\.htm$/.exec(f)[1],T=M.compile(M.TABLES[isa]),t=fs.readFileSync(f,'utf8').split(/<ilk-mc[^>]*>\\n/)[1].split('</ilk-mc>')[0];
          const items=t.split('\\n').map((l)=>(/^\\s*<\\/?ilk-/.test(l)?{t:'el',tag:'x',attrs:[],text:''}:{t:'text',s:l}));
          console.log(f+'\\t'+M.glossKey((isa==='wasm'?M.analyzeWasm:M.analyze)(items,T).rows,T))}"""
        r = subprocess.run(["node", "-e", js, "--", str(HERE / "ilk-mc.js"), *want], capture_output=True, text=True)
        self.assertEqual(dict(x.split("\t") for x in r.stdout.splitlines()), want, r.stderr[-800:])
        self.assertGreater(len(want), 15)


if __name__ == "__main__":
    unittest.main()
