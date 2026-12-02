#!/usr/bin/env python3
"""Shared helper: roles already applied to, read from APPLIED_ARCHIVE.md.
Used by pipeline.py (never re-save) and rank_jobs.py (never rank as 'apply next')."""
import os, re, unicodedata as _ud

ROOT = "/Users/ashnad/my_career"
ARCHIVE = os.path.join(ROOT, "APPLIED_ARCHIVE.md")


def _norm(s):
    s = _ud.normalize("NFKD", s or "")
    return re.sub(r'[^a-z0-9]', '', s.lower())


def _clean_title(title):
    """Drop 'JD:' prefix, ' — Company' suffix (curated JD files), parentheses and trailing ', ...'."""
    t = re.sub(r'^\s*jd\s*:\s*', '', title or '', flags=re.I)
    t = re.split(r'\s[—–]\s', t)[0]
    t = re.sub(r'\([^)]*\)', '', t).split(',')[0]
    return t


def load_applied():
    """List of (company_norm, title_norm) for every row in the archive table."""
    out = []
    if not os.path.exists(ARCHIVE):
        return out
    for line in open(ARCHIVE, encoding="utf-8", errors="ignore"):
        m = re.match(r'\|\s*\d+\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|', line)
        if not m:
            continue
        out.append((_norm(m.group(1)), _norm(_clean_title(m.group(2)))))
    return out


APPLIED = load_applied()


def already_applied(company, title):
    """True if the companies share a prefix (3 to 8 chars) and the titles share a 6 to 14 char prefix."""
    cn = _norm(company)
    tn = _norm(_clean_title(title))
    for acn, atn in APPLIED:
        c = min(len(cn), len(acn), 8)
        if c < 3 or cn[:c] != acn[:c]:
            continue
        k = min(len(tn), len(atn), 14)
        if k >= 6 and tn[:k] == atn[:k]:
            return True
    return False
