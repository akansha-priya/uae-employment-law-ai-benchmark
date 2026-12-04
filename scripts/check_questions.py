#!/usr/bin/env python3
"""Check questions/questions.csv against the law texts in sources/text/.

Standard library only. Run from anywhere with:  python3 -I scripts/check_questions.py

Fails unless:
  * the header is exactly the agreed columns and every row fills all of them;
  * ids run Q001, Q002, ... with no gaps or repeats;
  * type, status and old_law_differs hold allowed values, and topic is a row of docs/topic-map.csv;
  * every part of `quote` (parts joined with " [...] ") appears verbatim, whitespace-normalised,
    in one of the files named in `source`;
  * every quote part sits inside an article cited in `articles`, and every cited article
    (and clause, when one is given) holds at least one quote part.

Prints any problems, then a one-line PASS/FAIL summary. Exit code 0 on PASS, 1 on FAIL.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUESTIONS = ROOT / "questions" / "questions.csv"
TEXTS = ROOT / "sources" / "text"
TOPIC_MAP = ROOT / "docs" / "topic-map.csv"

COLUMNS = ["id", "type", "topic", "question", "answer", "articles", "quote", "source", "status", "old_law_differs"]
TYPES = {"Fact", "Calculation", "Scenario", "Outdated-law trap", "Hand-off"}
STATUSES = {"draft", "checked", "reviewed"}
INSTRUMENTS = {
    "Decree-Law 33/2021": "decree-law-33-2021.txt",
    "Cabinet Resolution 1/2022": "cabinet-resolution-1-2022.txt",
}
SEP = " [...] "
MIN_PART = 25  # characters; stops trivially short quote parts from passing
ITEM_RE = re.compile(r"^(?P<inst>.+?) Art\. (?P<art>\d+)(?P<clauses>(?:\([0-9a-z]+\))*)$")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


class Text:
    """A law text flattened to one line, with article and clause numbers for each position."""

    def __init__(self, path):
        self.flat = ""
        self.art_at = []  # (start offset, article number)
        self.clause_at = []  # (start offset, top-level clause number or None)
        art, clause = None, None
        parts = []
        pos = 0
        for line in path.read_text(encoding="utf-8").split("\n"):
            line = norm(line)
            if not line:
                continue
            m = re.match(r"^Article \((\d+)\)", line)
            if m:
                art, clause = int(m.group(1)), None
            else:
                c = re.match(r"^(\d{1,2})\. ", line)
                if c:
                    clause = int(c.group(1))
            self.art_at.append((pos, art))
            self.clause_at.append((pos, clause))
            parts.append(line)
            pos += len(line) + 1
        self.flat = " ".join(parts)

    def _lookup(self, table, offset):
        found = None
        for start, value in table:
            if start > offset:
                break
            found = value
        return found

    def locations(self, quote):
        """All (article, clause) pairs where the quote starts."""
        out = []
        i = self.flat.find(quote)
        while i >= 0:
            out.append((self._lookup(self.art_at, i), self._lookup(self.clause_at, i)))
            i = self.flat.find(quote, i + 1)
        return out


def main():
    problems = []
    texts = {}
    for name in INSTRUMENTS.values():
        p = TEXTS / name
        if not p.exists():
            problems.append(f"missing law text {p.relative_to(ROOT)}")
        else:
            texts[name] = Text(p)

    topics = set()
    if TOPIC_MAP.exists():
        with TOPIC_MAP.open(encoding="utf-8", newline="") as f:
            topics = {row["topic"] for row in csv.DictReader(f)}
    else:
        problems.append("missing docs/topic-map.csv")

    with QUESTIONS.open(encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = [r for r in reader if any(cell.strip() for cell in r)]
    if header != COLUMNS:
        problems.append(f"header is {header}, expected {COLUMNS}")

    counts = {}
    parts_checked = 0
    for n, cells in enumerate(rows, 1):
        tag = f"row {n}"
        if len(cells) != len(COLUMNS):
            problems.append(f"{tag}: has {len(cells)} cells, expected {len(COLUMNS)}")
            continue
        row = dict(zip(COLUMNS, cells))
        tag = row["id"] or tag
        for col in COLUMNS:
            if not row[col].strip():
                problems.append(f"{tag}: empty {col}")
        if row["id"] != f"Q{n:03d}":
            problems.append(f"{tag}: id should be Q{n:03d}")
        if row["type"] not in TYPES:
            problems.append(f"{tag}: unknown type {row['type']!r}")
        counts[row["type"]] = counts.get(row["type"], 0) + 1
        if row["status"] not in STATUSES:
            problems.append(f"{tag}: unknown status {row['status']!r}")
        old = row["old_law_differs"]
        if not (old in ("no", "unchecked") or re.match(r"^yes: \S", old)):
            problems.append(f"{tag}: old_law_differs must be 'no', 'unchecked' or 'yes: <short phrase>'")
        if topics and row["topic"] not in topics:
            problems.append(f"{tag}: topic {row['topic']!r} is not in docs/topic-map.csv")

        sources = [s.strip() for s in row["source"].split(";") if s.strip()]
        for s in sources:
            if s not in texts:
                problems.append(f"{tag}: unknown source file {s!r}")
        sources = [s for s in sources if s in texts]

        # cited articles, per source file
        cited = []  # (file, article, clause or None, raw item)
        for item in [i.strip() for i in row["articles"].split(";") if i.strip()]:
            m = ITEM_RE.match(item)
            if not m or m.group("inst") not in INSTRUMENTS:
                problems.append(f"{tag}: cannot read article reference {item!r}")
                continue
            fname = INSTRUMENTS[m.group("inst")]
            if fname not in sources:
                problems.append(f"{tag}: {item!r} cites a text not listed in source")
            first = re.match(r"\((\d+)\)", m.group("clauses"))
            cited.append((fname, int(m.group("art")), int(first.group(1)) if first else None, item))

        # quote parts
        located = []  # (file, article, clause)
        for part in row["quote"].split(SEP):
            part = norm(part)
            parts_checked += 1
            if len(part) < MIN_PART:
                problems.append(f"{tag}: quote part too short to check: {part!r}")
                continue
            hits = [(s, a, c) for s in sources for (a, c) in texts[s].locations(part)]
            if not hits:
                problems.append(f"{tag}: quote part not found verbatim in {sources}: {part[:80]!r}")
                continue
            if not any((s, a) in {(cf, ca) for cf, ca, _, _ in cited} for s, a, _ in hits):
                where = sorted({f"{s} Art. {a}" for s, a, _ in hits})
                problems.append(f"{tag}: quote part sits in {where}, which is not cited: {part[:60]!r}")
            located.extend(hits)
        for fname, art, clause, item in cited:
            in_art = [(s, a, c) for s, a, c in located if s == fname and a == art]
            if not in_art:
                problems.append(f"{tag}: no quote part comes from {item!r}")
            elif clause is not None and not any(c == clause for _, _, c in in_art):
                problems.append(f"{tag}: no quote part comes from clause ({clause}) of {item!r}")

    for p in problems:
        print("  - " + p)
    mix = ", ".join(f"{v} {k}" for k, v in sorted(counts.items()))
    if problems:
        print(f"FAIL: {len(problems)} problem(s) in {len(rows)} rows ({mix})")
        return 1
    print(f"PASS: {len(rows)} rows ({mix}); {parts_checked} quote parts found verbatim in their cited articles")
    return 0


if __name__ == "__main__":
    sys.exit(main())
