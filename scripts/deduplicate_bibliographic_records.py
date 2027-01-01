#!/usr/bin/env python3
"""Deduplicate bibliographic discovery exports without making eligibility decisions."""
import csv, json, re, unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw_search"
SOURCE = RAW / "openalex_crossref_master.csv"

def norm(value):
    value = unicodedata.normalize("NFKD", (value or "").lower())
    value = "".join(c for c in value if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", value).strip()

def doi_norm(value):
    value = (value or "").strip().lower()
    value = re.sub(r"^https?://(dx\.)?doi\.org/", "", value)
    value = re.sub(r"^doi:\\s*", "", value)
    return value.rstrip(" .,;")

def main():
    with SOURCE.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    groups = defaultdict(list)
    for row in rows:
        doi = doi_norm(row.get("doi"))
        if doi:
            key = "doi:" + doi
        else:
            title = norm(row.get("title"))
            year = (row.get("year") or "").strip()
            authors = norm(row.get("authors")).split()
            first_author = " ".join(authors[:2])
            key = "fallback:" + "|".join((title, year, first_author))
        groups[key].append(row)

    merged, audit = [], []
    for key, members in sorted(groups.items()):
        first = dict(members[0])
        first["source"] = "; ".join(sorted({x.get("source","") for x in members if x.get("source")}))
        first["query_family"] = "; ".join(sorted({x.get("query_family","") for x in members if x.get("query_family")}))
        first["source_record_ids"] = "; ".join(sorted({x.get("source_record_id","") for x in members if x.get("source_record_id")}))
        first["raw_json_files"] = "; ".join(sorted({x.get("raw_json_file","") for x in members if x.get("raw_json_file")}))
        first["discovery_record_count"] = len(members)
        first["deduplication_key"] = key
        merged.append(first)
        if len(members) > 1:
            for item in members:
                audit.append({"deduplication_key":key,"doi":doi_norm(item.get("doi")),"title":item.get("title",""),"year":item.get("year",""),"source":item.get("source",""),"query_family":item.get("query_family",""),"source_record_id":item.get("source_record_id",""),"group_size":len(members)})

    out_fields = list(merged[0].keys()) if merged else []
    with (RAW / "deduplicated_candidates.csv").open("w",encoding="utf-8-sig",newline="") as f:
        if out_fields:
            w=csv.DictWriter(f,fieldnames=out_fields); w.writeheader(); w.writerows(merged)
    with (RAW / "duplicate_audit.csv").open("w",encoding="utf-8-sig",newline="") as f:
        fields=["deduplication_key","doi","title","year","source","query_family","source_record_id","group_size"]
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(audit)

    doi_groups = [v for k,v in groups.items() if k.startswith("doi:")]
    fallback_groups = [v for k,v in groups.items() if k.startswith("fallback:")]
    summary = {
        "raw_discovery_rows":len(rows),
        "unique_deduplicated_records":len(merged),
        "doi_keyed_unique_records":len(doi_groups),
        "records_without_doi":sum(len(v) for v in fallback_groups),
        "unique_fallback_groups":len(fallback_groups),
        "duplicate_groups":sum(1 for v in groups.values() if len(v)>1),
        "duplicate_groups_doi":sum(1 for v in doi_groups if len(v)>1),
        "duplicate_rows_in_doi_groups":sum(len(v) for v in doi_groups if len(v)>1),
        "fallback_duplicate_groups":sum(1 for v in fallback_groups if len(v)>1),
        "note":"Discovery-level deduplication only. No title/abstract screening, eligibility decision, or final PRISMA count is implied."
    }
    (RAW / "deduplication_summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    print(json.dumps(summary,indent=2))

if __name__ == "__main__":
    main()
