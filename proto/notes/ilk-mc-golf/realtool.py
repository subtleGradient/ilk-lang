"""Do the lab's authoring tasks with the real tool: start from instructions, run them through `ilk fmt`'s reader with the
repository's own table (none of the lab's extra rows), and grade the words with the lab's grader.

    ~/.cache/ilk-mc-golf/venv/bin/python proto/notes/ilk-mc-golf/realtool.py          (1 s; after `mcgolf setup`)

add1, max and strlen are the three that task-ilk-mc-arm-spelling names. The table has no csel, ldrb or cbnz, since no
listing in the repository uses one, so max branches and strlen reads whole aligned words. That strlen is also the
safer one: an aligned word never crosses into the next page."""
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
        b.ge done           // x0 is already the larger
        mov x0, x1
        done: ret
    """,
    "strlen": """
        // x3 walks the aligned words; in the first one, the bytes before the string are made nonzero
        and  x3, x0, #-4
        and  x1, x0, #3
        adr  x4, before
        ldr  w4, [x4, x1, lsl #2]
        ldr  w2, [x3, xzr]
        orr  x2, x2, x4
    next:
        and  x4, x2, #0xff
        cbz  x4, found
        add  x3, x3, #1
        and  x4, x2, #0xff00
        cbz  x4, found
        add  x3, x3, #1
        and  x4, x2, #0xff0000
        cbz  x4, found
        add  x3, x3, #1
        and  x4, x2, #0xff000000
        cbz  x4, found
        add  x3, x3, #1
        ldr  w2, [x3, xzr]
        b    next
    found:
        subs x0, x3, x0
        ret
    before:
        .word 0
        .word 0xff
        .word 0xffff
        .word 0xffffff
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
