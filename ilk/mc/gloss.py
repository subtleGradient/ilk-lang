#!/usr/bin/env python3
"""gloss: the human story of a listing, and comments that tie it to the lines, written by a language model and kept until the code
changes. Stdlib only.

    ilk gloss LISTING|PKG...           write the stories that are missing or out of date. A current one costs nothing
    ilk gloss --check LISTING|PKG...   only say which are missing or out of date; exit 1 if any is. No model is asked
    ilk gloss --again LISTING...       write a current one again
    ... --model M                      the model to ask (default: MODEL below)

say.toml says what each line does. No table can say what a program does for a person, or why a line is there. This asks a model for
both, from the top down: a story of three to seven beats with no code in it; comments, each on a few lines and each naming the beat
it serves, so a reader can go from a beat to its instructions and back; and the ground under them: what sits where, where it bites,
what it leans on, and one conventional sentence for an engineer. The register is Topolect English. gloss.md is the model's guide.

The comments are virtual: the listing's own `// notes` are its author's and stay in the file, these are the model's and stay here.

The convention (2026-12-24, asked for by the user: "integrating an LLM to translate machine code into topolect-english would be
a huge help. And cache that stuff to avoid rework"; "The LLM decompile should focus on the human story from a high level. Then
generated virtual code comments that map the high level story to the low level machine code instructions"):

  file      <name>.ilk.<isa>.gloss.js, beside <name>.ilk.<isa>.htm. It is one call, `ilkGloss({...})`, because a page opened from
            disk can load a script but can't read any other file. The viewer shows the story above the lines and the comments between them. Generated:
            to change a sentence, change the guide or the code. ilk never reads it as a source (NEVER_SOURCE in ilk.py).
  cache     the file is the cache. `key` is the first 16 hex digits of a sha256 over the isa and the machine words (a WebAssembly
            module's bytes). Notes, comments and labels are not in it, so rewording them asks no model. When the key is not the
            listing's, the story is out of date: the viewer shows no word of it, and `ilk gloss` asks again, with the old one
            beside the new code, so a sentence that is still true stays as it was. A new guide or model makes none out of date.
  model     Claude Code's `claude -p`, on the account it is signed in with, with no tools and no project instructions. $ILK_LLM
            names another command instead: it gets the whole prompt on stdin and answers with JSON on stdout.
  checks    the program refuses one whose comments don't run through every line in order, that leaves a beat with no lines or a
            loop's start inside a comment's stretch, that puts registers in the story, or that names a register or label the
            listing doesn't have. A WebAssembly module no engine takes gets no story. Then a second reader, with the code and
            the text and nothing else, lists what the lines contradict; the first one corrects it, and the second reads again.
            What it still finds is kept in `doubts`, and shown.
  claim     none. It is a model's reading: no rung of ilk/labels.toml, evidence for nothing. The file names who wrote it, and
            the viewer says so under the story.
"""
from __future__ import annotations

import concurrent.futures as cf
import datetime
import hashlib
import html
import json
import os
import re
import shlex
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import mclist  # noqa: E402

MODEL = "claude-opus-5-6"
TRIES = 3                                # maps refused by `faults` before giving up
READS = 2                                # second readings
STR = {"type": "string"}


def _obj(**p):
    return {"type": "object", "properties": p, "required": list(p), "additionalProperties": False}


def _list(x):
    return {"type": "array", "items": x}


INT = {"type": "integer"}
MAP = _obj(title=STR, story=_list(_obj(name=STR, tells=STR)), comments=_list(_obj(**{"from": INT, "beat": INT, "says": STR})),
           places=_list(_obj(place=STR, holds=STR, moves=STR)), bites=_list(_obj(at=INT, what=STR)), gaps=_list(STR), export=STR)
WRONG = _obj(wrong=_list(_obj(where=STR, says=STR, truth=STR)))
READER = """You check a story of a piece of machine code, and the comments that tie it to the lines, against the code. They are for someone
who can't read the code and will act on them, so a false sentence does harm. You didn't write them. List every statement that the
lines contradict, every comment that sits on the wrong lines or names the wrong beat, and every purpose or person that neither the
lines nor the author's contract show. List what matters and is missing: an input or a memory layout that would crash it or spoil
the result, a value that is cut off or lost. Don't list matters of style, and don't list what is right. `where` names the part
("beat 2", "the comment at 17", "gaps"), `says` quotes it, `truth` says in one plain sentence what is so. An empty list is a good answer."""


class GlossError(Exception):
    pass


# ------------------------------------------------------------------------------------------------ the listing

def gloss_path(listing) -> Path:
    p = Path(listing)
    return p.with_name(p.name[:-len(".htm")] + ".gloss.js")


def key(lst) -> str:
    """What a map is about. ilk-mc.js computes the same from the page (glossKey); test_gloss.py holds the two equal."""
    body = bytes(lst.words) if lst.isa == "wasm" else struct.pack(f"<{len(lst.words)}I", *lst.words) + "".join(lst.kinds).encode()
    return hashlib.sha256(b"ilk-gloss\0" + lst.isa.encode() + b"\0" + body).hexdigest()[:16]


def lines_of(text: str) -> list:
    """[(number or None, line)] of the listing's body: the numbers are the viewer's, one for each line that isn't a label or a note."""
    out, n = [], 0
    for s in text.split("\n")[6:]:
        if s == "</ilk-mc>":
            break
        if m := re.match(r"\s*<ilk-(\w+)([^>]*)>(.*)</ilk-\w+>$", s):
            names = " ".join(re.findall(r'"([^"]*)"', m[2]))
            out.append((None, "    // " + " ".join(x for x in (m[1] if m[1] != "note" else "", names, html.unescape(m[3])) if x)))
        elif re.fullmatch(r"L\d+:", s) or s.startswith(("<ilk-gen", "</ilk-gen")):
            out.append((None, s))
        else:
            out.append((n, s))
            n += 1
    return out


def loops(lines) -> list:
    """The numbers of the lines that a later line jumps back to."""
    out, at, n = set(), {}, 0
    for i, s in lines:
        if i is None:
            if m := re.fullmatch(r"(L\d+):", s):
                at[m[1]] = n
            continue
        if re.match(r"\s*loop\b", s):
            out.add(i)
        for x in re.findall(r"\bL\d+\b", s) if re.match(r"(b|b\.\w+|cbn?z|tbn?z)\b", s) else ():
            if x in at:
                out.add(at[x])
        n = i + 1
    return sorted(out)


def contract(listing) -> str:
    """The column's text in its package's spec.ilk, when the path says the listing is a cell."""
    p = Path(os.path.abspath(listing))
    spec, col = p.parents[2] / "spec.ilk", p.name.split(".")[0]
    if p.parent.parent.name != "impl" or not spec.is_file():
        return ""
    m = re.search(rf"^-- col {re.escape(col)}\b.*?(?=^-- col |^== |\Z)", spec.read_text(encoding="utf-8"), re.M | re.S)
    return m[0].rstrip() if m else ""


def prompt_of(listing, lst, lines) -> str:
    lang = {"a64": "64-bit Arm machine code", "wasm": "WebAssembly"}.get(lst.isa, lst.isa)
    more = {"a64": "Boxes x0, x1, ... hold one number each (w0 is the lower half of x0). Boxes v0, v1, ... hold several side by side (s0 is the "
                   "first 4 bytes of v0).",
            "wasm": "Its numbered locals are `box 0`, `box 1`, ...; the first ones are the inputs. Its stack is `the pile`."}.get(lst.isa, "")
    c = contract(listing)
    said = f"What its author says it is for (the contract):\n\n{c}\n\n" if c else ""
    code = "\n".join((f"{n:4}  " if n is not None else "      ") + s for n, s in lines)
    return f"{lang}, `{lst.cell}`. {more}\n\n{said}The lines, numbered; `//` is the author's note, and a name with a colon is a place to jump to:\n\n{code}\n"


# ------------------------------------------------------------------------------------------------ what a map must be

BANK = {**dict.fromkeys("xw", "x"), **dict.fromkeys("vsdqbh", "v")}


def _places(isa: str, text: str) -> set:
    if isa == "wasm":
        return {("$", m) for m in re.findall(r"\$L\d+", text)}
    regs = {(BANK[a], int(b)) for a, b in re.findall(r"\b([xwvsdqbh])([12]?\d|3[01])\b", text)}
    return regs | {("L", m) for m in re.findall(r"\bL\d+\b", text)}


def faults(g, lst, lines) -> list:
    """Why a map is refused, as sentences its writer can act on; [] when it may be kept."""
    n = sum(i is not None for i, _ in lines)
    try:
        for k, s in MAP["properties"].items():
            if (not g[k].strip()) if s is STR else not isinstance(g[k], list):
                return [f"`{k}` is empty or has the wrong shape"]
        froms, beats = [c["from"] for c in g["comments"]], [c["beat"] for c in g["comments"]]
        story = " ".join([g["title"]] + [b[k] for b in g["story"] for k in ("name", "tells")])
        text = " ".join([story, g["export"]] + g["gaps"] + [b["what"] for b in g["bites"]] + [c["says"] for c in g["comments"]]
                        + [t[k] for t in g["places"] for k in ("place", "holds", "moves")])
        ats, top = [b["at"] for b in g["bites"]], len(g["story"])
    except (KeyError, TypeError, AttributeError) as ex:
        return [f"not the shape asked for ({type(ex).__name__}: {ex})"]
    out = []
    if not froms or froms[0] != 0 or any(b <= a for a, b in zip(froms, froms[1:])) or froms[-1] >= n:
        out.append(f"the comments' `from` numbers must start at 0, rise, and stay below {n}; they are {froms}")
    if hidden := [i for i in loops(lines) if i not in froms]:
        out.append(f"a later line jumps back to line {', '.join(map(str, hidden))}: a comment has to start there")
    if bad := [a for a in ats if not 0 <= a < n]:
        out.append(f"there is no line {bad[0]} for a bite")
    if not 2 <= top <= 8:
        out.append(f"the story has {top} beats; three to seven are wanted")
    if bad := [b for b in beats if not 1 <= b <= top]:
        out.append(f"a comment names beat {bad[0]}, and the story has {top}")
    if idle := [str(b) for b in range(1, top + 1) if b not in beats]:
        out.append(f"beat {', '.join(idle)} has no comment: say which lines do it, or leave the beat out")
    if named := sorted(_places(lst.isa, story)):
        out.append("the story names " + ", ".join(f"{a}{b}" if a in "xv" else b for a, b in named) + ": no registers or labels there")
    if len(g["places"]) > 12:
        out.append(f"{len(g['places'])} places; at most nine are wanted")
    data = [i for i, s in lines if i is not None and s.startswith((".word", ".float", "(data", '  "', "    \""))]
    if long := [f"{a} to {b - 1}" for a, b in zip(froms, froms[1:] + [n]) if sum(i not in data for i in range(a, b)) > max(20, n // 20)]:
        out.append(f"the comment on lines {long[0]} covers too many; leave one wherever a new piece of the story begins")
    if long := [c["from"] for c in g["comments"] if len(c["says"].split()) > 45]:
        out.append(f"the comment at line {long[0]} is longer than 45 words")
    have = _places(lst.isa, "\n".join(s for _, s in lines))
    if gone := sorted(_places(lst.isa, text) - have):
        out.append("these are named but are not in the listing: " + ", ".join(f"{a}{b}" if a in "xv" else b for a, b in gone))
    return out


# ------------------------------------------------------------------------------------------------ asking

def ask(system: str, prompt: str, schema: dict, model: str) -> tuple:
    """(the answer as JSON, its list price in dollars or 0). Runs in an empty folder, so no project instructions are read."""
    own = os.environ.get("ILK_LLM")
    shape = "\n\nAnswer with JSON only, in this schema:\n" + json.dumps(schema)
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}          # Claude Code refuses to start inside itself
    cmd = shlex.split(own) if own else ["claude", "-p", "--model", model, "--tools", "", "--strict-mcp-config", "--setting-sources", "",
                                        "--no-session-persistence", "--system-prompt", system, "--json-schema", json.dumps(schema),
                                        "--output-format", "json"]
    with tempfile.TemporaryDirectory() as cwd:
        try:
            r = subprocess.run(cmd, input=system + "\n\n" + prompt + shape if own else prompt, capture_output=True, text=True, cwd=cwd,
                               env=env, timeout=900)
        except FileNotFoundError:
            raise GlossError(f"no `{cmd[0]}` here. Install Claude Code, or set ILK_LLM to a command that reads a prompt and prints JSON") from None
        except subprocess.TimeoutExpired:
            raise GlossError(f"`{cmd[0]}` gave no answer in 15 minutes") from None
    if r.returncode:
        raise GlossError(f"`{cmd[0]}` failed ({r.returncode}): " + (r.stderr or r.stdout).strip()[:300])
    try:
        if own:
            return json.loads(r.stdout[r.stdout.index("{"):r.stdout.rindex("}") + 1]), 0
        d = json.loads(r.stdout)
        if d.get("is_error"):
            raise GlossError(f"the model stopped: {str(d.get('result'))[:300]}")
        return d.get("structured_output") or json.loads(d["result"]), d.get("total_cost_usd") or 0
    except (ValueError, KeyError) as ex:
        raise GlossError(f"the answer is not JSON ({ex}): {r.stdout.strip()[:200]}") from None


def translate(listing, lst, text, model: str, old=None) -> dict:
    """A new map of this listing, checked as the docstring says."""
    if lst.isa == "wasm" and (bad := mclist._wasmgate().loads(bytes(lst.words), text)):
        raise GlossError(f"line {bad[0][0]}: {bad[0][1]}")         # a story would tell what the lines were meant to do
    lines, guide = lines_of(text), (HERE / "gloss.md").read_text(encoding="utf-8")
    base, cost, calls, fixed, doubts = prompt_of(listing, lst, lines), 0.0, 0, 0, []
    todo = "Tell the story, then comment the lines."
    if old:
        todo = ("The code has changed since this was written, and its line numbers are the old ones. Write it again for the lines above. "
                "Keep every sentence that is still true, word for word:\n\n" + json.dumps({k: old[k] for k in MAP["properties"]}, ensure_ascii=False, indent=1))

    def write(todo):
        nonlocal cost, calls
        said = todo
        for _ in range(TRIES):
            g, c = ask(guide, base + "\n" + said, MAP, model)
            cost, calls = cost + c, calls + 1
            why = faults(g, lst, lines)
            if not why:
                return g
            said = todo + "\n\nYour last answer was refused:\n- " + "\n- ".join(why) + "\n\nIt was:\n\n" + json.dumps(g, ensure_ascii=False)
        raise GlossError(f"refused {TRIES} times: " + "; ".join(why))

    g = write(todo)
    for turn in range(READS):
        w, c = ask(READER, base + "\nThe story and its comments:\n\n" + json.dumps(g, ensure_ascii=False, indent=1), WRONG, model)
        cost, calls = cost + c, calls + 1
        doubts = [f"{x['where']}: {x['truth']}" for x in w.get("wrong", [])]
        if not doubts or turn == READS - 1:
            break
        fixed += len(doubts)
        g = write("A second reader compared this with the lines and found these:\n- " + "\n- ".join(f"{x['where']} says \"{x['says']}\". {x['truth']}" for x in w["wrong"])
                  + "\n\nCorrect what is wrong, checking each against the lines yourself. Leave every other sentence word for word. It was:\n\n"
                  + json.dumps(g, ensure_ascii=False, indent=1))
    who = os.environ.get("ILK_LLM") or model
    return {"key": key(lst), "by": who, "corrected": fixed, "on": datetime.date.today().isoformat(),
            "guide": hashlib.sha256(guide.encode()).hexdigest()[:8], **{k: g[k] for k in MAP["properties"]}, "doubts": doubts, "_": (calls, cost)}


# ------------------------------------------------------------------------------------------------ the file

def render(g: dict) -> str:
    """The file: one item a line, so that a change reads in a diff."""
    j = lambda x: json.dumps(x, ensure_ascii=False)
    rows = [f"{j(k)}: [\n" + ",\n".join("  " + j(x) for x in v) + "\n ]" if isinstance(v, list) and v else f"{j(k)}: {j(v)}"
            for k, v in g.items() if k != "_"]
    return "// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.\nilkGloss({\n " \
        + ",\n ".join(rows) + "\n});\n"


def load(path) -> "dict | None":
    p = Path(path)
    if not p.is_file():
        return None
    s = p.read_text(encoding="utf-8")
    try:
        return json.loads(s[s.index("ilkGloss(") + 9:s.rindex(")")])
    except ValueError as ex:
        raise GlossError(f"{p}: does not read ({ex}); delete it, and `ilk gloss` writes it again") from None


def find(args) -> list:
    out = []
    for a in args:
        p = Path(a)
        out += sorted(f for d in ("impl/*", "demo") for f in p.glob(f"{d}/*.ilk.*.htm")) if p.is_dir() else [p]
    return out


def one(f, model, check, again) -> tuple:
    """(exit code, what happened) for one listing."""
    text = mclist.read_text(f)
    lst = mclist.read_listing(text, f, mclist.isa_of(f))
    old = load(gloss_path(f))
    if old and "story" not in old:                               # the first day's shape: a map without a story
        old = None
    now = old and old["key"] == key(lst)
    if now and not again:
        return 0, "current"
    if check:
        return 1, "out of date: the code changed" if old else "missing"
    t = time.time()
    g = translate(f, lst, text, model, old)
    tmp = gloss_path(f).with_suffix(".tmp")
    tmp.write_text(render(g), encoding="utf-8")
    os.replace(tmp, gloss_path(f))
    calls, cost = g["_"]
    return 0, (f"written by {g['by']}: {len(g['story'])} beats, {len(g['comments'])} comments, {g['corrected']} corrected, {len(g['doubts'])} in doubt; "
               f"{calls} calls, {time.time() - t:.0f} s" + (f", ${cost:.2f} at list price" if cost else ""))


def main(argv) -> int:
    argv, model = list(argv), MODEL
    if "--model" in argv:
        i = argv.index("--model")
        model = argv[i + 1]
        del argv[i:i + 2]
    check, again = "--check" in argv, "--again" in argv
    fs = find([a for a in argv if not a.startswith("--")])
    if not fs or any(a.startswith("--") and a not in ("--check", "--again") for a in argv):
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    worst = 0
    with cf.ThreadPoolExecutor(1 if check else 4) as pool:
        for f, r in [(f, pool.submit(one, f, model, check, again)) for f in fs]:
            try:
                code, what = r.result()
            except (GlossError, mclist.ListingError, OSError) as ex:
                code, what = 1, f"no story: {ex}"
            worst = max(worst, code)
            print(f"{f}: {what}", flush=True)
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
