#!/usr/bin/env python3
"""Backfill empty 'Full Job Description' sections in jds/ for LinkedIn listings.
Uses LinkedIn's public guest job page (no login). Usage: python3 backfill_linkedin_desc.py [DATE]
Added 2026-12-02 after a sweep ran with linkedin_fetch_description=False."""
import os, re, sys, time, html, glob, urllib.request
JD = os.path.join(os.path.dirname(__file__), "..", "..", "jds")
DATE = sys.argv[1] if len(sys.argv) > 1 else ""
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"

def fetch(jid):
    req = urllib.request.Request(f"https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/{jid}", headers={"User-Agent": UA})
    raw = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
    m = re.search(r'show-more-less-html__markup[^>]*>(.*?)</div>', raw, re.S)
    if not m: return "", raw
    h = m.group(1)
    h = re.sub(r'<br\s*/?>', '\n', h); h = re.sub(r'</(p|li|ul|ol|h\d)>', '\n', h); h = re.sub(r'<li[^>]*>', '- ', h)
    t = html.unescape(re.sub(r'<[^>]+>', '', h))
    t = re.sub(r'[ \t]+', ' ', t); t = re.sub(r'\n\s*\n+', '\n\n', t).strip()
    closed = "No longer accepting applications" in raw
    return t, ("CLOSED" if closed else "")

done = fail = 0
for f in sorted(glob.glob(os.path.join(JD, f"*{DATE}*.md"))):
    s = open(f, encoding="utf-8").read()
    jm = re.search(r'Job ID:\s*li-(\d+)', s)
    if not jm: continue
    sec = re.search(r'## Full Job Description \(verbatim\)\n(.*?)\n---', s, re.S)
    if not sec or sec.group(1).strip(): continue
    try:
        desc, flag = fetch(jm.group(1))
    except Exception as e:
        print("ERR", os.path.basename(f), e); fail += 1; time.sleep(3); continue
    if not desc:
        print("EMPTY", os.path.basename(f)); fail += 1; time.sleep(2); continue
    s = s.replace(sec.group(0), "## Full Job Description (verbatim)\n\n" + desc + "\n\n---", 1)
    if flag == "CLOSED":
        s = re.sub(r'Status: .*', 'Status: CLOSED (no longer accepting applications, checked 2026-12-02)', s, count=1)
    open(f, "w", encoding="utf-8").write(s); done += 1
    time.sleep(4)
print(f"backfilled={done} failed={fail}")
