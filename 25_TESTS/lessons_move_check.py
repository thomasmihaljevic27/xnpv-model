"""Check that moving CLAUDE.md's "Don't" list into 00_STATE/LESSONS.md lost nothing (2026-12-18).

Reads the "## Don't" section of an old CLAUDE.md (a file, or `git show <rev>:CLAUDE.md`),
splits it into its bullet items, and checks against the new CLAUDE.md plus 00_STATE/LESSONS.md:
  1. every item appears verbatim (whitespace normalised) in LESSONS.md;
  2. every date (YYYY-MM-DD) and every double-quoted passage in the old list occurs at least
     as many times in the new files together as it did in the old list.
Prints the counts before and after and exits 1 on any miss.

Usage: python 25_TESTS/lessons_move_check.py OLD_CLAUDE.md [NEW_CLAUDE.md] [LESSONS.md]
"""
import re
import sys
from collections import Counter

SCRIPT_VERSION = "lessons_move_check v1.0 (2026-12-18)"
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
QUOTE = re.compile(r'"[^"]{1,600}"', re.S)   # straight double quotes; the list has no curly ones


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def read(path):
    return open(path, encoding="utf-8").read().replace("\r\n", "\n")


def dont_items(text):
    start = text.index("\n## Don't\n") + len("\n## Don't\n")
    end = text.index("\n## ", start)
    body = text[start:end].strip("\n")
    return re.split(r"\n(?=- \*\*)", body)


def main():
    print(SCRIPT_VERSION)
    old_path = sys.argv[1]
    new_path = sys.argv[2] if len(sys.argv) > 2 else "CLAUDE.md"
    les_path = sys.argv[3] if len(sys.argv) > 3 else "00_STATE/LESSONS.md"
    items = dont_items(read(old_path))
    old_list = "\n".join(items)
    lessons = read(les_path)
    new_all = norm(read(new_path) + "\n" + lessons)
    les_norm = norm(lessons)

    missing_items = [i for i, it in enumerate(items) if norm(it) not in les_norm]
    print(f"items in the old Don't list: {len(items)}; verbatim in LESSONS.md: {len(items) - len(missing_items)}")

    ok = not missing_items
    for name, pat in (("dates", DATE), ("double-quoted passages", QUOTE)):
        before = Counter(norm(m) for m in pat.findall(old_list))
        short = {k: (v, new_all.count(k)) for k, v in before.items() if new_all.count(k) < v}
        after = sum(min(v, new_all.count(k)) for k, v in before.items())
        print(f"{name}: {sum(before.values())} before ({len(before)} distinct); "
              f"{after} found after in CLAUDE.md + LESSONS.md")
        for k, (v, n) in short.items():
            ok = False
            print(f"  MISSING {name[:-1]}: {k[:80]!r} (old {v}, new {n})")
    # dated quotes: items that carry both a date and a quote, the incident records proper
    dated = [it for it in items if DATE.search(it) and QUOTE.search(it)]
    dated_after = [it for it in dated if norm(it) in les_norm]
    print(f"dated quoted items: {len(dated)} before; {len(dated_after)} after")
    for i in missing_items:
        print(f"  MISSING item {i}: {items[i][:90]!r}")
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
