"""H3L: H3's text with a lenient reader. Only leniency differs from h3, so h3 against h3l measures what a lenient
reader is worth on golfed spelling. It accepts what h2's reader accepts, as far as the syntax allows: any spacing and
indentation, commas, `#` before a number, a space before a glued number, `//` `;` `#` comments, blank lines, any label
names, unused labels. Case stays significant, because it carries the operand type (`add` / `Add` / `ADD`)."""
import re
from variants import h3


class V(h3.V):
    name = "h3l"
    lenient = True
    fold_case = False
    space_rx = r"(?:\s*,\s*|\s+)"
    glue_rx = r"\s*,?\s*#?"

    def read_note(self, line):
        m = re.fullmatch(r"(?://|;|#)\s?(.*)", line)
        return m.group(1) if m else None

    def split_comment(self, line):
        m = re.match(r"(.*?)\s*(?://|;|#(?![-+]?\d))\s?(.*)$", line)       # `#7` is a number, `# text` a comment
        return (m.group(1), m.group(2)) if m and m.group(1) else (line, None)
