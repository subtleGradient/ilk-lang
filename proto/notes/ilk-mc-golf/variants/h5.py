"""H5: the hybrid: type standard Arm, keep the golfed file. The listing is H3 text; the reader takes H3L and H2 lines,
mixed at will; `./check` rewrites the file to H3 whenever it parses and prints every rewritten line beside what
was typed. The bet: Arm is cheapest to write (wave 1), h3 is cheapest to read and diff.
The two spellings do not collide: an Arm register always carries its number (`x0`), a golfed one never does."""
import re
import engine as E
from variants import h3l

ARM = re.compile(r"\b([xwvqd]\d+|[xw]zr|sp)\b")


class V(h3l.V):
    name = "h5"
    rewrite = True

    def read_data(self, line):
        return E.variant("h2").read_data(line)

    def gen_attr_in(self, k, v):
        return E.variant("h2").gen_attr_in(k, v) if k == "reg" and ARM.fullmatch(v) else super().gen_attr_in(k, v)

    def parse_insn(self, line, ctx):
        """Golfed first, Arm only if that fails: `mov x10` is register x (23) = 10, never `mov x1, 0`."""
        try:
            return super().parse_insn(line, ctx)
        except E.LineError as ex:
            try:
                return E.variant("h2").parse_insn(line, ctx)
            except E.LineError as arm:             # answer in the spelling that was meant
                raise (arm if ARM.search(line) else ex)
