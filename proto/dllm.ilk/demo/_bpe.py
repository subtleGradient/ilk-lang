"""_bpe: Qwen's byte-level BPE in plain Python (no numpy, no `tokenizers`, no `regex`), read from tokenizer.json.

The demo tokenizes with the `tokenizers` library when it is installed, as Mayaz's demos do (that approach carries
over: the library reads Qwen's tokenizer.json as it is). This module is the fall-back for a Python without it, and
an independent reading of the same file: `python -I _bpe.py --verify` compares the two on a few thousand strings.

What tokenizer.json says, and what this does at each stage:
  added tokens  the 27 added tokens (<|im_start|>, <|mask|>, <think>, ...; none normalized, none stripping) are cut
                out of the raw text first, leftmost-longest, and map straight to their ids.
  normalizer    NFC on the text between them.
  pre-tokenizer the Split regex (Isolated)
                  (?i:'s|'t|'re|'ve|'m|'ll|'d)|[^\\r\\n\\p{L}\\p{N}]?\\p{L}+|\\p{N}| ?[^\\s\\p{L}\\p{N}]+[\\r\\n]*
                  |\\s*[\\r\\n]+|\\s+(?!\\S)|\\s+
                hand-matched below (the stdlib `re` has no \\p{L}); then ByteLevel: UTF-8 bytes through GPT-2's
                byte-to-unicode table.
  model         BPE by merge rank, no dropout, no unk, no byte fallback.
  decoder       ByteLevel: the inverse table, then UTF-8 with replacement for broken sequences.
"""
from __future__ import annotations

import json
import sys
import unicodedata
from functools import lru_cache

# Unicode White_Space (what \\s means in the tokenizer's regex engine)
_WS = frozenset("\t\n\v\f\r \x85\xa0            "
                "    　")
_CRLF = frozenset("\r\n")


@lru_cache(maxsize=65536)
def _cls(c: str) -> str:
    """'L' letter, 'N' number, 'S' whitespace, 'O' anything else."""
    if c in _WS:
        return "S"
    k = unicodedata.category(c)[0]
    return k if k in "LN" else "O"


_CONTRACTIONS = ("s", "t", "re", "ve", "m", "ll", "d")


def _fold(c: str) -> str:   # the simple case folding the (?i:) group needs for its letters
    return "s" if c in "sSſ" else c.lower()


def pretokenize(text: str) -> list:
    out, i, n = [], 0, len(text)
    while i < n:
        c = text[i]
        # 1. (?i:'s|'t|'re|'ve|'m|'ll|'d)
        if c == "'" and i + 1 < n:
            m = 0
            for suf in _CONTRACTIONS:
                if i + 1 + len(suf) <= n and all(_fold(text[i + 1 + j]) == suf[j] for j in range(len(suf))):
                    m = len(suf)
                    break
            if m:
                out.append(text[i:i + 1 + m]); i += 1 + m
                continue
        k = _cls(c)
        # 2. [^\r\n\p{L}\p{N}]?\p{L}+
        j = i
        if k != "L" and k != "N" and c not in _CRLF and i + 1 < n and _cls(text[i + 1]) == "L":
            j = i + 1
        if _cls(text[j]) == "L":
            j += 1
            while j < n and _cls(text[j]) == "L":
                j += 1
            out.append(text[i:j]); i = j
            continue
        # 3. \p{N}
        if k == "N":
            out.append(c); i += 1
            continue
        # 4. ' ?[^\s\p{L}\p{N}]+[\r\n]*'
        j = i + 1 if c == " " else i
        if j < n and _cls(text[j]) == "O":
            j += 1
            while j < n and _cls(text[j]) == "O":
                j += 1
            while j < n and text[j] in _CRLF:
                j += 1
            out.append(text[i:j]); i = j
            continue
        # whitespace: 5, 6, 7
        if k == "S":
            e = i
            while e < n and _cls(text[e]) == "S":
                e += 1
            last = max((p for p in range(i, e) if text[p] in _CRLF), default=-1)
            if last >= 0:                       # 5. \s*[\r\n]+
                j = last + 1
            elif e == n or e - i == 1:          # 6. \s+(?!\S) to the end, or 7. a lone \s before \S
                j = e
            else:                               # 6. \s+(?!\S): leave the last one for the next piece
                j = e - 1
            out.append(text[i:j]); i = j
            continue
        out.append(c); i += 1                   # unreachable: every character falls in some branch
    return out


def _bytes_to_unicode() -> dict:
    bs = list(range(ord("!"), ord("~") + 1)) + list(range(ord("¡"), ord("¬") + 1)) + list(range(ord("®"), ord("ÿ") + 1))
    cs = bs[:]
    n = 0
    for b in range(256):
        if b not in bs:
            bs.append(b); cs.append(256 + n); n += 1
    return {b: chr(c) for b, c in zip(bs, cs)}


class BPE:
    def __init__(self, path):
        t = json.load(open(path, encoding="utf-8"))
        m = t["model"]
        assert m["type"] == "BPE" and not m.get("dropout") and not m.get("byte_fallback"), "unexpected tokenizer model"
        assert t["normalizer"] == {"type": "NFC"}, t["normalizer"]
        self.vocab = m["vocab"]
        self.ranks = {}
        for r, mg in enumerate(m["merges"]):
            a, b = mg if isinstance(mg, list) else mg.split(" ", 1)
            self.ranks[(a, b)] = r
        self.added = {a["content"]: a["id"] for a in t["added_tokens"]}
        assert not any(a["lstrip"] or a["rstrip"] or a["normalized"] or a["single_word"] for a in t["added_tokens"])
        self.special = {a["id"] for a in t["added_tokens"] if a["special"]}
        self.inv = {i: s for s, i in self.vocab.items()}
        self.inv.update({i: s for s, i in self.added.items()})
        self.b2u = _bytes_to_unicode()
        self.u2b = {u: b for b, u in self.b2u.items()}
        self._cache = {}

    def _word(self, w: str) -> list:
        ids = self._cache.get(w)
        if ids is not None:
            return ids
        parts = list(w)
        while len(parts) > 1:
            best, bi = None, -1
            for k in range(len(parts) - 1):
                r = self.ranks.get((parts[k], parts[k + 1]))
                if r is not None and (best is None or r < best):
                    best, bi = r, k
            if best is None:
                break
            a, b = parts[bi], parts[bi + 1]
            merged, k = [], 0
            while k < len(parts):                # merge every occurrence of this pair, left to right
                if k < len(parts) - 1 and parts[k] == a and parts[k + 1] == b:
                    merged.append(a + b); k += 2
                else:
                    merged.append(parts[k]); k += 1
            parts = merged
        ids = [self.vocab[p] for p in parts]
        if len(self._cache) < 200000:
            self._cache[w] = ids
        return ids

    def _split_added(self, text: str):
        """-> [(segment, added_id or None)], cutting added tokens out leftmost-longest."""
        out, i, start, n = [], 0, 0, len(text)
        while i < n:
            if text[i] == "<":
                best = None
                for s in self.added:
                    if text.startswith(s, i) and (best is None or len(s) > len(best)):
                        best = s
                if best:
                    if start < i:
                        out.append((text[start:i], None))
                    out.append((best, self.added[best]))
                    i += len(best); start = i
                    continue
            i += 1
        if start < n:
            out.append((text[start:], None))
        return out

    def encode(self, text: str) -> list:
        assert all(s.startswith("<") for s in self.added), "the added-token scan keys on '<'"
        ids = []
        for seg, aid in self._split_added(text):
            if aid is not None:
                ids.append(aid); continue
            for piece in pretokenize(unicodedata.normalize("NFC", seg)):
                ids += self._word("".join(self.b2u[b] for b in piece.encode("utf-8")))
        return ids

    def decode(self, ids, skip_special_tokens=False) -> str:
        out, buf = [], bytearray()
        for i in ids:
            i = int(i)
            if i in self.added.values() and i in self.inv and self.inv[i] in self.added:
                if skip_special_tokens and i in self.special:
                    continue
                out.append(buf.decode("utf-8", "replace")); buf = bytearray()
                out.append(self.inv[i])
            else:
                buf += bytes(self.u2b[c] for c in self.inv[i])
        out.append(buf.decode("utf-8", "replace"))
        return "".join(out)


# ---------------------------------------------------------------- verification against the `tokenizers` library

def _corpus(seed=1234, n_random=1500):
    """Strings to compare on: prose, code, chat text, non-ASCII scripts, whitespace edge cases, random mixes."""
    import random
    import glob
    import os
    rnd = random.Random(seed)
    s = []
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    files = sorted(glob.glob(os.path.join(root, "ilk", "*.py")) + glob.glob(os.path.join(root, "proto", "**", "*.py"),
                   recursive=True) + glob.glob(os.path.join(root, "proto", "**", "*.c"), recursive=True)
                   + glob.glob(os.path.join(root, "proto", "**", "*.md"), recursive=True))
    for f in files[:400]:
        try:
            txt = open(f, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError):
            continue
        lines = txt.split("\n")
        for _ in range(3):                      # code / prose chunks of a few lines, with their real whitespace
            a = rnd.randrange(max(1, len(lines)))
            s.append("\n".join(lines[a:a + rnd.randint(1, 12)]))
    s += [
        "Hello, world!", "The printing press was invented by Johannes Gutenberg around 1440. It",
        "I'm sure they'll say we've done it; she'd go, he's IT'S WE'VE I'M 'S 'RE 'ſ x'ſ",
        "Ünïcödé façade naïve café — “quotes” ‘single’ … ½ ¾ ² ③ Ⅻ",
        "日本語のテキストです。東京は大きい都市です。", "中文测试：你好，世界！", "한국어 문장입니다.",
        "Русский текст, пример. Ёжик.", "Ελληνικά κείμενα", "עברית טקסט", "العربية نص", "हिन्दी पाठ", "ไทย ภาษา",
        "emoji 😀👍🏽 family 👨‍👩‍👧‍👦 flags 🇺🇸🇯🇵 zwj‍x", "é combining  Å vs Å (NFC)", "ﬁ ligature Ⅷ ℌ",
        "tabs\tand\t\ttabs", "trailing   ", "   leading", "a  b   c    d", "\n\n\n", "x\r\ny\rz\n\r\n", " \n \n  \n",
        "line\n    indented\n\tTab", " nbsp  x　ideographic sep", "\x1c\x1d\x1e\x1f\x85 ctl",
        "def f(x):\n    return x**2 + 1  # comment\n", "for (int i = 0; i < n; ++i) { a[i] += b[i]; }",
        "SELECT * FROM t WHERE a='x';", "<|im_start|>user\nhi<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n",
        "<|mask|><|mask|> <|mask|>x<|endoftext|><tool_call>{}</tool_call> <|im_start <im_end|> <<|im_end|>>",
        "1234567890 3.14159 1e-9 0xFF 1,000,000", "'''\"\"\"```", "!!!???...,,,;;;:::", "a'b 'tis o'clock ''s",
        "$100 €20 ¥3 £4 ₹5", "URL https://example.com/a?b=c&d=e#f", "", " ", "\t", "'", "'s", "x'S",
    ]
    pool = [chr(c) for c in list(range(32, 127)) * 3 + list(range(0xa0, 0x250)) + list(range(0x370, 0x400))
            + list(range(0x3040, 0x30ff)) + list(range(0x4e00, 0x4e80)) + [0x1f600, 0x1f44d, 0x200d, 0x301, 0xfe0f]]
    pool += ["\n", "\r", "\t", " ", "  ", "'s", "'LL", " ", "　", "<|im_end|>", "<think>"]
    for _ in range(n_random):
        s.append("".join(rnd.choice(pool) for _ in range(rnd.randint(1, 60))))
    for _ in range(300):                        # random bytes decoded leniently: lone surrogates excluded
        s.append(bytes(rnd.randrange(256) for _ in range(rnd.randint(1, 40))).decode("utf-8", "replace"))
    return s


def verify(path) -> int:
    from tokenizers import Tokenizer
    ref = Tokenizer.from_file(str(path))
    me = BPE(path)
    corpus = _corpus()
    bad = rt = 0
    ntok = 0
    for t in corpus:
        a = ref.encode(t, add_special_tokens=False).ids
        b = me.encode(t)
        ntok += len(a)
        if a != b:
            bad += 1
            if bad <= 5:
                print(f"encode differs on {t!r}:\n  tokenizers {a}\n  _bpe       {b}")
        da, db = ref.decode(a, skip_special_tokens=False), me.decode(a)
        if da != db:
            rt += 1
            if rt <= 5:
                print(f"decode differs on {a}: {da!r} vs {db!r}")
    print(f"_bpe vs tokenizers {__import__('tokenizers').__version__}: {len(corpus)} strings, {ntok} tokens, "
          f"{len(corpus) - bad} encode identical, {len(corpus) - rt} decode identical")
    return 1 if bad or rt else 0


if __name__ == "__main__":
    sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__file__), "..", "..", "dllm"))
    import dllm_paths
    tj = dllm_paths.model_file("tokenizer.json")
    if "--verify" in sys.argv:
        sys.exit(verify(tj))
    b = BPE(tj)
    for a in sys.argv[1:]:
        ids = b.encode(a)
        print(ids, repr(b.decode(ids)))
