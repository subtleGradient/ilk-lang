"""Tiny Markdown -> HTML converter for notes and dossiers (stdlib only)."""
import html, re


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![*\w])\*([^*\s][^*]*)\*(?!\w)', r'<i>\1</i>', s)

    def link(m):
        # sources live in cards/notes/ or cards/dossiers/, pages in cards/site/notes/ or site/card/:
        # one directory deeper, so relative links into the repo gain a '../'.
        t, u = m.group(1), m.group(2)
        if u.startswith(('http:', 'https:', 'mailto:', '#', '/')):
            pass
        elif re.match(r'^\.\./notes/[\w.-]+\.md', u):
            u = re.sub(r'^\.\./notes/([\w.-]+)\.md', r'../notes/\1.html', u)
        elif re.match(r'^[\w.-]+\.md(#.*)?$', u) and not u.startswith('..'):
            u = re.sub(r'\.md(#.*)?$', r'.html\1', u)
        else:
            u = '../' + u
        return f'<a href="{html.escape(u)}">{t}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, s)


def md(text):
    out, para, lst, tbl, code = [], [], None, [], None

    def flush():
        nonlocal para, lst, tbl
        if para:
            out.append('<p>' + inline(' '.join(para)) + '</p>'); para = []
        if lst:
            out.append(f'<{lst[0]}>' + ''.join(f'<li>{inline(x)}</li>' for x in lst[1]) + f'</{lst[0]}>'); lst = None
        if tbl:
            rows = [[c.strip() for c in t.strip().strip('|').split('|')] for t in tbl if not re.fullmatch(r'\|?[\s:|-]+\|?', t.strip())]
            h = ''.join(f'<th>{inline(c)}</th>' for c in rows[0])
            b = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
            out.append(f'<table><tr>{h}</tr>{b}</table>'); tbl = []
    for line in text.splitlines():
        if code is not None:
            if line.startswith('```'):
                out.append('<pre>' + html.escape('\n'.join(code)) + '</pre>'); code = None
            else:
                code.append(line)
            continue
        if line.startswith('```'):
            flush(); code = []; continue
        if not line.strip():
            flush(); continue
        m = re.match(r'^(#{1,6})\s+(.*)', line)
        if m:
            flush(); n = len(m.group(1)); out.append(f'<h{n}>{inline(m.group(2))}</h{n}>'); continue
        if line.lstrip().startswith('|'):
            if para or lst:
                flush()
            tbl.append(line); continue
        m = re.match(r'^\s*([-*]|\d+\.)\s+(.*)', line)
        if m:
            kind = 'ol' if m.group(1)[0].isdigit() else 'ul'
            if para or tbl:
                flush()
            if lst is None or lst[0] != kind:
                flush(); lst = (kind, [])
            lst[1].append(m.group(2)); continue
        if lst and line.startswith('  '):
            lst[1][-1] += ' ' + line.strip(); continue
        if tbl:
            flush()
        para.append(line.strip())
    if code is not None:
        out.append('<pre>' + html.escape('\n'.join(code)) + '</pre>')
    flush()
    return '\n'.join(out)
