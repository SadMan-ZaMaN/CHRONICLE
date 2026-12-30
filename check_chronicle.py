"""Check a chronicle: broken links, and the parts that are being neglected.

Run from the project root:  python chronicle/scripts/check_chronicle.py
Another notes folder:       python chronicle/scripts/check_chronicle.py learn

Exits with 1 if a link is broken (2 if the folder doesn't exist). The warnings
are advice and don't change the exit code. Needs only Python 3.8+.
"""
import datetime
import os
import re
import sys
import unicodedata
import urllib.parse
from pathlib import Path

FENCE = re.compile(r"^[\s>]*(`{3,}|~{3,})(.*)$")
# [text](target), [text](<target with spaces>), [text](target "title"); one level of () allowed
INLINE = re.compile(r'\]\(\s*(?:<([^>]+)>|((?:[^()\s]|\([^()\s]*\))+))(?:\s+["\'][^)]*["\'])?\s*\)')
REFERENCE = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))")
HTML = re.compile(r'<(?:img|a)\b[^>]*?\b(?:src|href)\s*=\s*["\']([^"\']+)["\']', re.I)
LIMITS = [("START_HERE.md", 1200), ("04-story/00-", 1500), ("04-story/", 1200),
          ("05-concepts/", 1200), ("03-code-tour/", 1200)]


def read(path):
    return path.read_text(encoding="utf-8-sig", errors="replace")


def outside_code(text):
    """The lines that aren't inside a fenced code block."""
    lines, fence = [], None
    for line in text.splitlines():
        m = FENCE.match(line)
        if m and fence is None:
            fence = m.group(1)
        elif m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
            fence = None
        elif fence is None:
            lines.append(line)
    return lines


def slug(heading):
    """The anchor GitHub gives a heading."""
    heading = re.sub(r"<[^>]+>", "", heading)
    heading = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    heading = heading.replace("`", "").replace("*", "")
    kept = [c for c in heading.lower()
            if c in " -" or unicodedata.category(c)[0] in "LMN" or unicodedata.category(c) == "Pc"]
    return "".join(kept).replace(" ", "-")


def anchors(path):
    text, found, seen = read(path), set(), {}
    for line in outside_code(text):
        m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            s = slug(m.group(1))
            n = seen.get(s, 0)
            seen[s] = n + 1
            found.add(s if n == 0 else f"{s}-{n}")
    found.update(re.findall(r'<a\s+(?:id|name)="([^"]+)"', text))
    return found


def exists_exactly(path):
    """Like path.exists(), but upper and lower case must match, as on GitHub and Linux."""
    if not path.exists():
        return False
    while path != path.parent:
        if path.name not in os.listdir(path.parent):
            return False
        path = path.parent
    return True


def targets(line):
    line = re.sub(r"`[^`]*`", "", line)
    for pattern in (INLINE, REFERENCE, HTML):
        for m in pattern.finditer(line):
            yield next(g for g in m.groups() if g)


def check_links(root, files):
    broken, total, cache = [], 0, {}
    for md in files:
        for line in outside_code(read(md)):
            for target in targets(line):
                if re.match(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//)", target):
                    continue                                  # http:, mailto: ...
                total += 1
                name, _, anchor = target.partition("#")
                dest = md if not name else Path(os.path.normpath(md.parent / urllib.parse.unquote(name)))
                where = md.relative_to(root.parent).as_posix()
                if not exists_exactly(dest):
                    why = "wrong upper/lower case" if dest.exists() else "missing file"
                    broken.append(f"{where}: {why} -> {target}")
                elif anchor and dest.suffix == ".md":
                    if dest not in cache:
                        cache[dest] = anchors(dest)
                    if urllib.parse.unquote(anchor) not in cache[dest]:
                        broken.append(f"{where}: missing anchor -> {target}")
    return total, broken


def practice_rows(root, today):
    """(topics in practice.md, how many of them are overdue)."""
    path = root / "practice.md"
    topics = overdue = 0
    for line in outside_code(read(path)) if path.exists() else []:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.lstrip().startswith("|") and len(cells) >= 4 and re.search("🔴|🟡|🟢|⏭|🎓", line):
            topics += 1
            due = re.fullmatch(r"\d{4}-\d{2}-\d{2}", cells[3])
            overdue += bool(due and due.group() < today)
    return topics, overdue


def warnings(root, files):
    today = datetime.date.today().isoformat()
    words = {f: len(read(f).split()) for f in files}
    notes = {f.relative_to(root).as_posix(): n for f, n in words.items()}
    total = sum(n for name, n in notes.items() if not name.startswith("archive/"))
    chapters = [n for n in notes if re.match(r"04-story/(?!00-)\d", n)]
    topics, overdue = practice_rows(root, today)
    roadmap = root / "roadmap.md"
    phases = 0
    if roadmap.exists():
        phases = sum(1 for line in outside_code(read(roadmap))
                     if re.match(r"^\|\s*(?:\*\*)?(?:phase\s*)?\d+(?:\*\*)?\s*\|.*✅", line, re.I))
    print(f"{total:,} words (about {total / 150 / 60:.1f} h to read) · {len(chapters)} chapters · "
          f"{topics} topics practised, {overdue} overdue")
    if phases > len(chapters):
        yield f"{phases} finished phases but only {len(chapters)} chapters: close the chapter"
    if total > 5000 and topics == 0:
        yield "nothing in practice.md yet: these notes were written but never tested. Say \"quiz me\""
    if overdue > 5:
        yield f"{overdue} topics are overdue for practice"
    long = []
    for name, n in sorted(notes.items(), key=lambda item: -item[1]):
        if "/modules/" in name or "/details/" in name:
            continue                                          # depth 3 has no limit
        limit = next((lim for start, lim in LIMITS if name.startswith(start)), None)
        if limit and n > limit * 1.25:
            long.append(f"{name} is {n:,} words (limit {limit:,})")
    yield from long[:5]
    if len(long) > 5:
        yield f"and {len(long) - 5} more files over their limit"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")              # emoji crash Windows' default encoding
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "chronicle").resolve()
    if not root.is_dir():
        print(f"No such folder: {root}. Run this from the project root.")
        return 2
    files = sorted(root.rglob("*.md"))
    total, broken = check_links(root, files)
    print(f"{total} relative links checked, {len(broken)} broken")
    for item in broken:
        print("  ❌ " + item)
    for item in warnings(root, files):
        print("  ⚠️ " + item)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
