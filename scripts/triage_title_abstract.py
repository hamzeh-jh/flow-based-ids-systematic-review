#!/usr/bin/env python3
"""Conservative machine-assisted title/abstract triage; never makes final eligibility decisions."""
import csv, re, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data/raw_search/deduplicated_candidates.csv"
OUT = ROOT / "data/raw_search/title_abstract_screening_queue.csv"

FLOW = re.compile(
    r"\bnetflow\b|\bipfix\b|\bcicflowmeter\b|"
    r"\bflow[- ]based\b|\bnetwork[- ]flow\b|"
    r"\bflow records?\b|\bflow[- ]level\b|\bflow[- ]derived\b|"
    r"\bflow features?\b|\bflow dataset\b|"
    r"\bnf[-_ ](?:unsw|bot|ton|cse|iot)\b",
    re.I,
)
SECURITY = re.compile(
    r"intrusion detection|network intrusion|\bnids\b|"
    r"attack detection|cyber.?attack detection|anomaly detection|"
    r"botnet detection|\bddos\b|malicious traffic|network threat",
    re.I,
)
THEME = re.compile(
    r"feature selection|feature engineering|feature extraction|"
    r"dataset|data quality|label noise|label error|data leakage|"
    r"generaliz|domain shift|cross[- ]dataset|temporal evaluation|"
    r"explainab|shap|lime|class imbalance|sampling|evaluation|"
    r"contaminat|bias|calibration|deployment",
    re.I,
)

def norm(s):
    s = unicodedata.normalize("NFKC", s or "")
    return re.sub(r"\s+", " ", s).strip()

def main():
    with SRC.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    result = []
    for r in rows:
        title = norm(r.get("title"))
        abstract = norm(r.get("abstract"))
        text = title + " " + abstract
        flow = bool(FLOW.search(text))
        security = bool(SECURITY.search(text))
        theme = bool(THEME.search(text))
        year = (r.get("year") or "").strip()
        year_ok = year.isdigit() and 2019 <= int(year) <= 2026

        if flow and security:
            status = "Priority for manual screening"
            rationale = "Flow/NetFlow representation and IDS/attack/anomaly task signals both present; verify actual flow-level input and study type."
        elif flow and theme:
            status = "Maybe — verify scope"
            rationale = "Flow-related and review-theme signals present, but explicit IDS task or direct relevance needs confirmation."
        elif security and theme:
            status = "Maybe — verify flow provenance"
            rationale = "IDS/reliability theme present, but flow-level input is not established by metadata."
        elif flow or security or theme:
            status = "Maybe — inspect abstract"
            rationale = "Only one broad relevance signal detected; inspect title, abstract and input representation."
        else:
            status = "Low-priority — human check before exclusion"
            rationale = "No clear flow, network-security task, or review-theme signal in retrieved title/abstract; low priority only, never an automatic exclusion."
        if not year_ok:
            rationale += " Publication year is missing or outside 2019–2026; verify version/date and apply eligibility criteria."

        row = dict(r)
        row.update({
            "screening_suggestion": status,
            "machine_rationale": rationale,
            "flow_signal": "yes" if flow else "no",
            "security_task_signal": "yes" if security else "no",
            "review_theme_signal": "yes" if theme else "no",
            "year_within_scope": "yes" if year_ok else "no",
            "reviewer_decision": "",
            "reviewer_reason": "",
            "full_text_required": "",
        })
        result.append(row)

    fields = list(result[0].keys()) if result else []
    with OUT.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(result)

    from collections import Counter
    counts = Counter(x["screening_suggestion"] for x in result)
    print("Total records:", len(result))
    for k,v in counts.items():
        print(f"{k}: {v}")
    print("NOTE: machine-assisted triage only; no final Include/Exclude decisions and no PRISMA screening counts.")

if __name__ == "__main__":
    main()
