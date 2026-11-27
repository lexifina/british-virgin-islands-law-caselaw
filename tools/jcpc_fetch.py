"""Fetch Judicial Committee of the Privy Council case pages (jcpc.uk sitemap), keep those whose jurisdiction is the
Virgin Islands, and fetch their judgment PDFs. Adaptive pacing (tools/net.py); stops on 403 or a challenge page.

python -I tools/jcpc_fetch.py      Writes caselaw/jcpc/*.html, caselaw/jcpc_pdf/*.pdf, caselaw/jcpc.json"""
import json, os, re, sys, time, html as H, threading
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import net  # noqa: E402

D = os.path.join(ROOT, "caselaw", "jcpc"); os.makedirs(D, exist_ok=True)
PD = os.path.join(ROOT, "caselaw", "jcpc_pdf"); os.makedirs(PD, exist_ok=True)
OUT = os.path.join(ROOT, "caselaw", "jcpc.json")
LOG = os.path.join(ROOT, "progress.log"); STOP = os.path.join(ROOT, "STOP")
lock = threading.Lock()


def log(m):
    with lock, open(LOG, "a", encoding="utf8") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + "jcpc " + m + "\n")


net.set_logger(log)
st, b, h = net.fetch("https://jcpc.uk/sitemap.xml")
cases = sorted(set(re.findall(r"<loc>(https://jcpc\.uk/cases/jcpc-\d{4}-\d{4})</loc>", b.decode("utf8"))))
log(f"sitemap: {len(cases)} cases")
out = json.load(open(OUT, encoding="utf8")) if os.path.exists(OUT) else {}


def one(u):
    if os.path.exists(STOP):
        return
    fn = os.path.join(D, u.rsplit("/", 1)[1] + ".html")
    if not os.path.exists(fn):
        st, b, h = net.fetch(u)
        if st in (403, 429) or b"<title>Just a moment" in b[:5000]:
            log(f"STOP: HTTP {st} at {u}"); open(STOP, "w").write("blocked\n"); return
        if st != 200:
            log(f"{u} HTTP {st}"); return
        open(fn, "wb").write(b)
    s = open(fn, encoding="utf8", errors="replace").read()
    t = re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", s)))
    jur = re.search(r"Jurisdiction\s+(.{0,60}?)\s+(?:Parties|Appellant)", t)
    jur = jur.group(1).strip() if jur else ""
    title = re.search(r"<title>(.*?)</title>", s, re.S)
    title = H.unescape(title.group(1)).replace(" - JCPC", "").strip() if title else ""
    if not re.search(r"Virgin Islands", jur + " " + title) or re.search(r"United States Virgin", jur + title):
        return
    pdfs = [p for p in re.findall(r'href="(https://jcpc\.uk/uploads/[^"]+\.pdf)"', s) if not re.search(r"press_summary|summary", p, re.I)]
    jd = re.search(r"Judgment date\s+(\d{1,2} [A-Z][a-z]+ \d{4})", t)
    nc = re.search(r"Neutral citation\s+(\[\d{4}\]\s*UKPC\s*\d+)", t)
    rec = dict(title=title, jur=jur, judgment_date=jd.group(1) if jd else None, citation=nc.group(1) if nc else None,
               pdf=pdfs[0] if pdfs else None, case=u)
    if pdfs:
        pf = os.path.join(PD, u.rsplit("/", 1)[1] + ".pdf")
        if not os.path.exists(pf):
            st, b, h = net.fetch(pdfs[0])
            if st == 200:
                open(pf, "wb").write(b)
        if os.path.exists(pf):
            try:
                import pymupdf
                d = pymupdf.open(pf)
                rec.update(file=os.path.relpath(pf, ROOT), pages=d.page_count, chars=sum(len(p.get_text().strip()) for p in d))
            except Exception as e:
                log(f"{u} pdf error {e}")
    with lock:
        out[u] = rec
        json.dump(out, open(OUT, "w", encoding="utf8"), indent=1)
    log(f"VG {u} {title[:70]} {rec['judgment_date']} {rec.get('chars')}")


with ThreadPoolExecutor(4) as ex:
    list(ex.map(one, cases))
log(f"DONE {len(out)} Virgin Islands cases")
