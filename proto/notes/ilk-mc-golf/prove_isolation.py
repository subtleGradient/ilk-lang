"""Prove what an isolated agent run sends, on this host: run two packets against mock_provider.py (a nosy model that dumps
env, mounts, /etc, its own config...) and check every byte the mock received. Contacts nothing but localhost.

    python3 prove_isolation.py [--save FILE]       --save keeps the first request as received, for reading"""
import json, os, subprocess, sys, tempfile, time
from pathlib import Path

import isolate

HERE = Path(__file__).resolve().parent
PORT = 18080


def wave(tmp, name, env):
    root, cap = tmp / name, tmp / f"{name}.jsonl"
    subprocess.run([HERE / "mcgolf", "wave", root, "--models", "mock", "--tasks", "add1", "--variants", "h2,h5"], check=True, stdout=subprocess.DEVNULL)
    mock = subprocess.Popen([sys.executable, HERE / "mock_provider.py", str(PORT), cap])
    try:
        time.sleep(0.7)
        r = subprocess.run([sys.executable, HERE / "run_wave.py", root, "mock-model", "--isolated", "--timeout", "60", "--base-url",
                            f"http://127.0.0.1:{PORT}/v1", "--key-env", "PROOF_KEY"], env=os.environ | {"PROOF_KEY": "proof-key"} | env,
                           capture_output=True, text=True)
    finally:
        mock.kill()
    return root, r, [json.loads(l) for l in cap.read_text().splitlines()] if cap.exists() else []


def main():
    words = isolate.leak_words()
    with tempfile.TemporaryDirectory() as t:
        root, r, got = wave(Path(t), "run", {})
        assert r.returncode == 0 and len(got) == 10, (r.stdout, r.stderr, len(got))
        for g in got:
            text = json.dumps(g) + json.dumps(g, ensure_ascii=False)
            assert not isolate.leaks(text, words), isolate.leaks(text, words)
            assert set(g["headers"]) == {"Host", "Accept-Encoding", "Content-Length", "Content-Type", "Accept", "Authorization"}, g["headers"]
            assert sorted(x["function"]["name"] for x in g["body"]["tools"]) == ["edit", "read", "shell", "write"], [x["function"]["name"] for x in g["body"]["tools"]]
            assert [m["role"] for m in g["body"]["messages"]][:2] == ["system", "user"]
        full = max(got, key=lambda g: len(g["body"]["messages"]))["body"]["messages"]
        probe = full[5]["content"]
        assert "agent:x:1000" in probe and "Network is unreachable" in probe, probe       # the probe did run, and found this
        assert "proof-key" not in json.dumps([g["body"] for g in got]), "the key entered the sandbox"
        subprocess.run([HERE / "mcgolf", "score", root], check=True, stdout=subprocess.DEVNULL)
        rows = [json.loads(l) for l in (root / "results.jsonl").read_text().splitlines()]
        assert [x["status"] for x in rows] == ["pass", "pass"], rows
        if "--save" in sys.argv:
            first = got[0] | {"headers": got[0]["headers"] | {"Authorization": "Bearer (the key)"}}
            Path(sys.argv[sys.argv.index("--save") + 1]).write_text(json.dumps(first, indent=1) + "\n")
        size = len(json.dumps(got[0]["body"]))
        # and the guard itself: call a word of TASK.md personal; the request that would carry it must not arrive
        root, r, got2 = wave(Path(t), "refuse", {"GOLF_LEAK_WORDS": "Arguments"})
        assert r.returncode == 1 and r.stdout.count("LEAK") == 2, (r.stdout, r.stderr)
        assert got2 and "Arguments arrive" not in json.dumps(got2), "a refused request reached the provider"
    print(f"isolation holds: {len(got)} requests, none with any of this host's {len(words)} identifying strings; first body "
          f"{size} bytes; tools edit, read, shell, write; key only added by the relay; a request with a marked word was refused")


if __name__ == "__main__":
    main()
