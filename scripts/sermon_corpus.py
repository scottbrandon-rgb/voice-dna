#!/usr/bin/env python3
"""Sentence bank from Scott's own pre-cutoff sermons and solo voice memos.

Used by manuscript mode in the voice-dna skill.

  python3 sermon_corpus.py build  [--before 2024] [--out /path/corpus.json]
  python3 sermon_corpus.py stats  [--corpus /path/corpus.json]
  python3 sermon_corpus.py search "regex" ["regex2" ...]   (all must match one sentence)
  python3 sermon_corpus.py window INDEX [COUNT]             (read sentences around a hit)
  python3 sermon_corpus.py verify NOTE.md                   (sourced mode: every %%[[source]]%% paragraph must be copied word for word)
  python3 sermon_corpus.py lint NOTE.md                     (style mode: flags two-word sentences, em dashes, banned words, and "not X ... Y" pairs to review)

Only notes with type sermon (or funeral) dated before the cutoff, authored by Scott, are used.
Left out on purpose: other preachers' sermons (Larry C. Burton), research compilations
(UNSTOPPABLE, Thoughts on Unstoppable), and any transcription with more than one speaker
or that someone else recorded.
"""
import os, re, sys, json, statistics, collections, argparse

VAULT = "/Users/scottbrandon/Library/Mobile Documents/iCloud~md~obsidian/Documents/BBS Vault"
DEFAULT_OUT = "/tmp/voice-dna-corpus.json"
EXCLUDE_NOTES = {"UNSTOPPABLE", "Thoughts on Unstoppable"}
EXCLUDE_AUTHORS = re.compile(r"Larry C\. Burton", re.I)
EXCLUDE_TRANSCRIPTS = re.compile(
    r"Meeting|Staff|Board|Admin|Counseling|Session|Phone call|Creative|Bardwell|Cody|"
    r"conversation with|Budget|Garage|To-do|Shopping|Parking|Home Maintenance|Metrics|Puzzle|"
    r"Identity in Christ", re.I)
MULTI_SPEAKER = re.compile(r"Speaker [0-9]|^\*\*[A-Z][a-z]+( [A-Z][a-z]+)?:\*\*", re.M)


def frontmatter(text):
    if not text.startswith("---") or text.count("---") < 2:
        return ""
    return text.split("---", 2)[1]


def field(fm, key):
    m = re.search(rf"^{key}:\s*(.*)$", fm, re.M)
    return m.group(1).strip().strip("\"'") if m else ""


def clean(t):
    t = re.sub(r"^---\n.*?\n---\n", "", t, flags=re.S)
    t = re.sub(r"%%.*?%%", "", t, flags=re.S)
    t = re.sub(r"!\[\[[^\]]*\]\]", "", t)
    t = re.sub(r"\[\[([^\]|]*\|)?([^\]]*)\]\]", r"\2", t)
    t = re.sub(r"==|\*\*|__|(?<!\w)\*(?!\s)|(?<!\s)\*(?!\w)", "", t)
    t = re.sub(r"^\s*(>\s*)+(\[![^\]]*\][+-]?\s*)?", "", t, flags=re.M)
    t = re.sub(r"^\s*(#+|[-*+]|\d+\.)\s+", "", t, flags=re.M)
    return t


def sources(before):
    sermons, memos = [], []
    for root, dirs, files in os.walk(VAULT):
        if "/." in root:
            continue
        for f in files:
            if not f.endswith(".md"):
                continue
            path = os.path.join(root, f)
            rel = os.path.relpath(path, VAULT)
            if rel.startswith("Transcriptions/"):
                continue
            head = open(path, encoding="utf-8", errors="ignore").read(4000)
            fm = frontmatter(head)
            if field(fm, "type").lower() not in ("sermon", "funeral"):
                continue
            if f[:-3] in EXCLUDE_NOTES or EXCLUDE_AUTHORS.search(field(fm, "author")):
                continue
            date = field(fm, "preach_date") or field(fm, "preached") or field(fm, "date")
            m = re.search(r"\d{4}", date)
            if m and m.group(0) < str(before):
                sermons.append(rel)
    tdir = os.path.join(VAULT, "Transcriptions")
    for f in sorted(os.listdir(tdir)):
        if not f.endswith(".md") or EXCLUDE_TRANSCRIPTS.search(f):
            continue
        text = open(os.path.join(tdir, f), encoding="utf-8", errors="ignore").read()
        if not MULTI_SPEAKER.search(text):
            memos.append("Transcriptions/" + f)
    return sorted(sermons), memos


def split(text):
    for para in re.split(r"\n", text):
        para = para.strip()
        for s in re.split(r"(?:(?<=[.!?])|(?<=[.!?][\"”’)]))\s+(?=[A-Z“\"‘(])", para):
            s = s.strip()
            if len(s.split()) >= 3:
                yield s


def build(args):
    sermons, memos = sources(args.before)
    out = []
    for kind, lst in (("sermon", sermons), ("transcription", memos)):
        for rel in lst:
            text = clean(open(os.path.join(VAULT, rel), encoding="utf-8", errors="ignore").read())
            out += [{"s": s, "p": rel, "k": kind} for s in split(text)]
    json.dump(out, open(args.out, "w"))
    print(f"{len(sermons)} sermons, {len(memos)} solo memos, {len(out)} sentences -> {args.out}")


def load(args):
    if not os.path.exists(args.corpus):
        sys.exit(f"No corpus at {args.corpus}. Run: sermon_corpus.py build")
    return json.load(open(args.corpus))


def stats(args):
    C = load(args)
    S = [x["s"] for x in C if x["k"] == "sermon"
         and not re.match(r"^[\d“\"]", x["s"]) and "ESV" not in x["s"]]
    L = [len(s.split()) for s in S]
    print(f"sentences {len(S)}  median words {statistics.median(L)}  mean {statistics.mean(L):.1f}")
    print(f"short (<=6 words) {sum(l <= 6 for l in L) / len(L):.0%}   long (>=25) {sum(l >= 25 for l in L) / len(L):.0%}")
    print(f"questions {sum(s.endswith('?') for s in S) / len(S):.0%}")
    marks = {"parentheses": r"\(", "ellipsis": r"…|\.\.\.", "ALL CAPS word": r"\b[A-Z]{3,}\b",
             "slash pause": r" / ", "Church,": r"\bChurch,", "Can I tell you": r"Can I tell you"}
    for k, p in marks.items():
        print(f"{k}: {sum(bool(re.search(p, s)) for s in S) / len(S) * 1000:.0f} per 1000 sentences")
    starts = collections.Counter(s.split()[0] for s in S)
    print("top first words:", ", ".join(w for w, _ in starts.most_common(15)))


def search(args):
    C = load(args)
    pats = [re.compile(p, re.I) for p in args.patterns]
    n = 0
    for i, x in enumerate(C):
        if all(p.search(x["s"]) for p in pats) and len(x["s"]) < 300:
            print(f"{i}|{os.path.basename(x['p'])[:-3]}|{x['s']}")
            n += 1
            if n >= args.limit:
                break


def window(args):
    C = load(args)
    i, p = args.index, C[args.index]["p"]
    print("=====", p)
    for j in range(max(0, i - 3), min(len(C), i + args.count)):
        if C[j]["p"] == p:
            print(j, C[j]["s"])


def verify(args):
    C = load(args)
    bank = collections.defaultdict(str)
    for x in C:
        bank[os.path.basename(x["p"])[:-3]] += " " + x["s"]
    bad = checked = 0
    for line in open(args.note, encoding="utf-8"):
        m = re.match(r"^(.*?)\s*%%((?:\[\[[^\]]+\]\];?\s*)+)%%\s*$", line.strip())
        if not m or not m.group(1):
            continue
        text, names = m.group(1), re.findall(r"\[\[([^\]]+)\]\]", m.group(2))
        pool = " ".join(bank[n] for n in names)
        for s in split(text):
            checked += 1
            if s not in pool:
                bad += 1
                print("NOT FOUND:", s[:120], "<-", names)
    print(f"checked {checked} sentences, {bad} not found")


BANNED = re.compile(r"\b(delve|realm|harness|unlock|tapestry|crucial|pivotal|testament|highlight|emphasize|foster|"
    r"enhance|journey|navigate|robust|seamless|leverage|valuable|enduring|captivate|vibrant|underscore|furthermore|"
    r"moreover|serves as|stands as|in order to|let that sink|read that again|this changes everything)\b", re.I)


def lint(args):
    text = open(args.note, encoding="utf-8").read()
    body = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    body = re.sub(r"%%.*?%%", "", body, flags=re.S)
    prose = "\n".join(l for l in body.splitlines() if not l.startswith((">", "#")))
    sents = re.split(r"(?<=[.!?])\s+", prose)
    short = [s.strip() for s in sents if 0 < len(re.findall(r"[A-Za-z']+", s)) <= 2]
    print("two-word sentences:", short or "none")
    print("em dashes outside scripture:", [l[:80] for l in body.splitlines() if "\u2014" in l and not l.startswith(">")] or "none")
    print("banned words:", sorted(set(m.lower() for m in BANNED.findall(prose))) or "none")
    pat = re.compile(r"([^.!?\n]*\b(?:isn't|not|didn't|doesn't|don't|wasn't|never)\b[^.!?\n]*[.!?])\s+([^.!?\n]*[.!?])")
    pairs = [(m.group(1).strip(), m.group(2).strip()) for m in pat.finditer(prose)]
    print(f"{len(pairs)} negation pairs to read by hand (kill any that negate one idea then assert a corrected one):")
    for a, b in pairs:
        print("  -", a[:110], "||", b[:70])
    print("words:", len(prose.split()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", default=DEFAULT_OUT)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--before", type=int, default=2024); b.add_argument("--out", default=DEFAULT_OUT)
    sub.add_parser("stats")
    s = sub.add_parser("search"); s.add_argument("patterns", nargs="+"); s.add_argument("--limit", type=int, default=15)
    w = sub.add_parser("window"); w.add_argument("index", type=int); w.add_argument("count", type=int, nargs="?", default=20)
    v = sub.add_parser("verify"); v.add_argument("note")
    l = sub.add_parser("lint"); l.add_argument("note")
    a = ap.parse_args()
    if a.cmd == "build" and a.out != DEFAULT_OUT:
        a.corpus = a.out
    {"build": build, "stats": stats, "search": search, "window": window, "verify": verify, "lint": lint}[a.cmd](a)


if __name__ == "__main__":
    main()
