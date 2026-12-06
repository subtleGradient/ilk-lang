"""_text: what the dllm demos do with text: the tokenizer, the chat template, and where an answer ends.

Tokenizer: the `tokenizers` library when it is installed (Mayaz's demos use it; it reads Qwen's tokenizer.json as
is), else _bpe (plain Python, the same encodings: `python -I _bpe.py --verify`). DLLM_TOKENIZER=bpe forces _bpe.

Chat template: chat_template.jinja for one user message (and a system message), add_generation_prompt=True and
enable_thinking=False, the model card's recommendation. That gives

    <|im_start|>system\\n{system}<|im_end|>\\n<|im_start|>user\\n{user}<|im_end|>\\n<|im_start|>assistant\\n
    <think>\\n\\n</think>\\n\\n

which is the oracle's chat_prompt() (proto/dllm/ref/spec.py) and the golden chat rows' prompt_ids. The system
message is the oracle's default, "You are a helpful AI assistant." (the dllm framework's), unless --system says
otherwise; an empty system string leaves the system turn out, as the jinja does with no system message.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "dllm"))     # proto/dllm: dllm_paths
import dllm_paths  # noqa: E402

from dllm_engine import EOS_ID, MASK_ID, MODEL, PAD_ID, STOP_IDS  # noqa: E402,F401
SYSTEM = "You are a helpful AI assistant."


def chat(user: str, system: str = SYSTEM) -> str:
    """Qwen3's template ends with an empty think block; the Coder's (Qwen2.5) has none (spec.chat_prompt)."""
    head = f"<|im_start|>system\n{system}<|im_end|>\n" if system else ""
    tail = "<think>\n\n</think>\n\n" if MODEL == "qwen3" else ""
    return head + f"<|im_start|>user\n{user}<|im_end|>\n<|im_start|>assistant\n" + tail


class Tokenizer:
    """encode(text) -> ids (added tokens such as <|im_start|> parsed, nothing prepended); decode(ids) -> text."""

    def __init__(self, model_dir=None):
        path = dllm_paths.model_file("tokenizer.json", model_dir)
        self.kind = None
        if os.environ.get("DLLM_TOKENIZER", "") != "bpe":
            try:
                from tokenizers import Tokenizer as T
                self._t = T.from_file(str(path))
                self.kind = "tokenizers"
            except ImportError:
                pass
        if self.kind is None:
            sys.path.insert(0, str(HERE))
            import _bpe
            self._t = _bpe.BPE(path)
            self.kind = "bpe"

    def encode(self, text: str) -> list:
        if self.kind == "tokenizers":
            return self._t.encode(text, add_special_tokens=False).ids
        return self._t.encode(text)

    def decode(self, ids, skip_special_tokens=False) -> str:
        return self._t.decode([int(i) for i in ids], skip_special_tokens=skip_special_tokens)


def answer(gen_ids) -> list:
    """The generated ids up to and including the first stop token (all of them when there is none)."""
    for i, t in enumerate(gen_ids):
        if t in STOP_IDS:
            return list(gen_ids[:i + 1])
    return list(gen_ids)
