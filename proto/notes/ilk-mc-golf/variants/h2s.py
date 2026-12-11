"""H2S: H2's text with a strict reader: one spelling per word, as h0, h1 and h3. Only leniency differs from h2, so
h2 against h2s measures what the lenient reader is worth on Arm spelling."""
import re
import engine as E
from variants import h2


class V(h2.V):
    name = "h2s"
    lenient = False
    accept = ()

    def read_note(self, line):
        return line[3:] if line.startswith("// ") else None

    def split_comment(self, line):
        return line, None

    def read_gen_open(self, line):
        return h2.gen_open_rx(self, line)

    def read_gen_close(self, line):
        return line == self.gen_close

    def read_data(self, line):
        if re.match(r"\.(word|inst) ", line) and not re.fullmatch(r"\.(word|inst) 0x[0-9a-f]{8}", line):
            raise E.LineError("write the hex word as 0x and 8 lowercase hex digits")
        if not re.match(r"\.(word|inst|float) ", line):
            return None
        try:
            return super().read_data(line)
        except (ValueError, OverflowError):
            raise E.LineError("not a number")
