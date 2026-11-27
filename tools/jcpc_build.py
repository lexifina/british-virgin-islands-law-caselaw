"""Append Judicial Committee of the Privy Council judgments on appeal from the Virgin Islands (jcpc.uk, caselaw/jcpc.json
from tools/jcpc_fetch.py) to british-virgin-islands-law-caselaw: one file and one commit per judgment, dated noon
America/Tortola on the judgment date jcpc.uk records. Judgments already in the repository (same day, same first party,
from the ECSC site) are skipped; protected matters are left out.

python -I tools/jcpc_build.py <caselaw-repo> [--dry]"""
import json, os, re, sys, subprocess, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import caselaw_build as C  # noqa: E402


def first_word(t):
    w = re.findall(r"[A-Za-z]{3,}", t.lower())
    return next((x for x in w if x not in ("the", "and", "another", "others", "appellant", "appellants", "respondent", "respondents", "limited", "ltd", "inc")), "")


def main():
    repo = sys.argv[1]
    recs = json.load(open(os.path.join(ROOT, "caselaw", "jcpc.json"), encoding="utf8"))
    tree = subprocess.run(["git", "-C", repo, "ls-tree", "-r", "--name-only", "main"], capture_output=True, text=True, encoding="utf8").stdout.split("\n")
    have_src = set(subprocess.run(["git", "-C", repo, "log", "--format=%(trailers:key=Source,valueonly,separator=%x0A)", "main"],
                                  capture_output=True, text=True, encoding="utf8").stdout.split())
    existing = {}
    for p in tree:
        m = re.match(r"(?:privy-council|court-of-appeal|high-court)/\d{4}/(\d{4}-\d{2}-\d{2})-(.*)\.md$", p)
        if m:
            existing.setdefault(m.group(1), []).append(m.group(2))
    rows, held, seen_pdf = [], [], set()
    import pymupdf
    for u, r in recs.items():
        title = re.sub(r"\s+", " ", r["title"]).strip()
        title = re.sub(r"\s*\((?:Appellants?|Respondents?)\)", "", title).strip()
        if u in have_src:
            continue
        if not r.get("judgment_date"):
            held.append((u, title, "no judgment date recorded (pending or withdrawn)")); continue
        d = datetime.datetime.strptime(r["judgment_date"], "%d %B %Y").date()
        if r.get("pdf") in seen_pdf:
            continue
        if C.PROTECTED_TITLE.search(title) or C.ANON.search(re.sub(r"\s*\(.*$", "", title)) or C.same_surname(re.sub(r"\s*\([^)]*\)", "", title)):
            held.append((u, title, "protected matter")); continue
        if not r.get("file") or (r.get("chars") or 0) < 300 * max(1, r.get("pages") or 1):
            held.append((u, title, "no judgment PDF with a text layer")); continue
        fw = first_word(title)
        if any(fw and fw in s for s in existing.get(d.isoformat(), [])):
            continue
        text = "\n".join(pg.get_text() for pg in pymupdf.open(os.path.join(ROOT, r["file"])))
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
        if C.PROTECTED_HEAD.search(text[:4000]):
            held.append((u, title, "protected matter")); continue
        seen_pdf.add(r.get("pdf"))
        rows.append(dict(d=d, title=re.sub(r"\s*\((?:British )?Virgin Islands\)\s*$", "", title), text=text, link=u, pdf=r["pdf"],
                         cit=r.get("citation"), case=u.rsplit("/", 1)[1].upper().replace("JCPC-", "JCPC/").replace("-", "/")))
    rows.sort(key=lambda r: (r["d"], r["title"]))
    if "--dry" in sys.argv:
        for r in rows:
            print(r["d"], r["cit"], r["title"][:90])
        print(len(rows), "rows;", len(held), "held")
        for h in held:
            print("HELD", h[1][:80], "|", h[2])
        return
    if not rows:
        print("nothing new"); return
    parent = subprocess.run(["git", "-C", repo, "rev-parse", "main"], capture_output=True, text=True).stdout.strip()
    p = subprocess.Popen(["git", "-C", repo, "fast-import", "--quiet", "--done"], stdin=subprocess.PIPE)
    w = p.stdin

    def data(b):
        w.write(f"data {len(b)}\n".encode()); w.write(b); w.write(b"\n")
    used = set(tree)
    court = "Judicial Committee of the Privy Council"
    for seq, r in enumerate(rows):
        path = f"privy-council/{r['d'].year}/{r['d'].isoformat()}-{C.slug(r['title'])}.md"
        k = 2
        while path in used:
            path = f"privy-council/{r['d'].year}/{r['d'].isoformat()}-{C.slug(r['title'])}-{k}.md"; k += 1
        used.add(path)
        body = (f"{r['title']}, {court}, on appeal from the Virgin Islands, as the Judicial Committee publishes it at jcpc.uk.\n"
                f"The text is the text layer of the judgment PDF, as served.\n\n"
                f"Kind: judgment\nCourt: {court}\nCase-number: {r['case']}\n" + (f"Citation: {r['cit']}\n" if r["cit"] else "") +
                f"Decided: {r['d'].isoformat()}\nIn-force: {r['d'].isoformat()}\nIn-force-basis: judgment date jcpc.uk records for the case\n"
                f"Text-source: PDF text layer\nSource: {r['link']}\nSource-pdf: {r['pdf']}\n")
        msg = f"{r['title']}: {court}, judgment of {r['d'].isoformat()}\n\n{body}"
        when = C.git_when(r["d"], seq)
        w.write(b"commit refs/heads/main\n")
        w.write(f"author {court} <privy-council@jcpc.uk.invalid> {when}\ncommitter Lexifina <british-virgin-islands-law@lexifina.com> {when}\n".encode("utf-8"))
        data(msg.encode("utf-8"))
        if seq == 0:
            w.write(f"from {parent}\n".encode())
        hdr = f"# {r['title']}\n\n{court}, {r['d'].isoformat()}" + (f", {r['cit']}" if r["cit"] else "") + f"\nSource: {r['link']}\n\n"
        w.write(f"M 100644 inline {path}\n".encode("utf-8")); data((hdr + r["text"]).encode("utf-8"))
        w.write(b"\n")
    w.write(b"done\n"); w.close(); p.wait()
    json.dump(held, open(os.path.join(ROOT, "caselaw", "held_jcpc.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"committed {len(rows)}; held {len(held)}; rc {p.returncode}")


if __name__ == "__main__":
    main()
