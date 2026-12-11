"""Run every packet of a wave with a headless `opencode run`, N at a time, and record each agent's token use.

    python3 run_wave.py WAVE_ROOT HARNESS_MODEL [-j N] [--timeout S]

WAVE_ROOT is what `mcgolf wave ROOT` made. Each agent starts in its own packet directory, outside this repository, so
the repository's AGENTS.md does not leak in. It is run without --auto: tools that would ask for permission are refused.
The event log is kept in WAVE_ROOT/logs/, outside the packet. Finished packets (with a log) are skipped, so a run cut
off by a usage limit resumes; a run whose log has no finished step is an infrastructure failure, reported and retried
next time, not a model failure.
PRIVACY: opencode also sends its own system prompt, with the user's global instructions and skill list. Use providers
the user already works with; check what is sent before pointing this at a free or third-party one."""
import argparse, concurrent.futures as cf, json, os, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROMPT = ("Work only in the current directory and read nothing outside it. Read TASK.md and do what it says: edit the "
          "listing, run ./check, repeat until it says ALL TESTS PASSED (give up after 15 runs). Reply with one line: "
          "the last line ./check printed.")


def one(packet, model, timeout, logs):
    log = logs / (packet.name + ".jsonl")
    if log.exists():
        return packet.name, "skipped", 0, 0
    t = time.time()
    with open(log, "w") as f:
        try:
            subprocess.run(["opencode", "run", "--archived", "--format", "json", "-m", model, PROMPT],
                           cwd=packet, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, timeout=timeout)
            how = "done"
        except subprocess.TimeoutExpired:
            how = "timeout"
    out, steps = 0, 0
    for line in open(log):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") == "step_finish":
            u = d["part"]["tokens"]
            out += u["output"] + u["reasoning"]
            steps += 1
    secs = time.time() - t
    if not steps:
        log.rename(log.with_suffix(".failed"))
        return packet.name, "INFRA", 0, secs
    # output + reasoning tokens only: the harness prompt is the same for every variant and would swamp the difference
    subprocess.run([str(HERE / "mcgolf"), "usage", str(packet), str(out), f"{secs:.1f}"], check=True, stdout=subprocess.DEVNULL)
    return packet.name, how, out, secs


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("root"), ap.add_argument("model")
    ap.add_argument("-j", type=int, default=5), ap.add_argument("--timeout", type=int, default=240)
    a = ap.parse_args()
    root = Path(a.root).expanduser().resolve()
    logs = root / "logs"
    logs.mkdir(exist_ok=True)
    packets = sorted(p.parent for p in root.glob("*/*/check"))
    bad = 0
    with cf.ThreadPoolExecutor(a.j) as ex:
        for name, how, tok, secs in ex.map(lambda p: one(p, a.model, a.timeout, logs), packets):
            print(f"{name:24} {how:8} {tok:6} tok {secs:6.1f}s", flush=True)
            bad += how == "INFRA"
    sys.exit(1 if bad else 0)
