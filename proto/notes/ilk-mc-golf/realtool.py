"""Do the lab's authoring tasks with the real tool: start from instructions, run them through `ilk fmt`'s reader with the
repository's own table (none of the lab's extra rows), and grade the words with the lab's grader.

    ~/.cache/ilk-mc-golf/venv/bin/python proto/notes/ilk-mc-golf/realtool.py          (1 s; after `mcgolf setup`)

add1, max and strlen are the three that task-ilk-mc-arm-spelling names. strlen took 26 words before the table had the authors' set
(2026-12-11)."""
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "ilk" / "mc")]
import graders  # noqa: E402
import mclist  # noqa: E402

TEXT = {
    "add1": """
        add x0, x0, 1
        ret
    """,
    "max": """
        cmp x0, x1
        csel x0, x0, x1, ge
        ret
    """,
    "strlen": """
        mov x1, x0
    loop:
        ldrb w2, [x1], #1
        cbnz w2, loop
        sub x0, x1, x0
        sub x0, x0, #1
        ret
    """,
}

bad = 0
for name, text in TEXT.items():
    out, lst, _ = mclist.fmt_text(f"<ilk-mc>\n{text}", f"/nowhere/impl/aarch64/{name}.ilk.a64.htm")
    spec = tomllib.loads((HERE / "tasks" / f"{name}.toml").read_text())["grade"]
    ok, n, why = graders.grade(spec, lst.words)
    bad += why is not None
    print(f"{'ok  ' if why is None else 'FAIL'} {name}: {len(lst.words)} words, {ok} of {n} tests pass{'' if why is None else f': {why}'}")
sys.exit(bad != 0)
