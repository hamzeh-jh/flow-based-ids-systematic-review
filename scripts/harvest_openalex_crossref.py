#!/usr/bin/env python3
"""Harvest reproducible bibliographic metadata from OpenAlex and Crossref.

Usage:
  python scripts/harvest_openalex_crossref.py

Optional environment variables:
  OPENALEX_API_KEY  Free OpenAlex API key (raises available request budget)
  CROSSREF_MAILTO   Email address for Crossref polite pool

This script collects metadata only. It does not determine eligibility, read full text,
or calculate final PRISMA counts. Keep every raw JSON page and search log.
"""
from __future__ import annotations
import csv
import json
import os
import urllib.error
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw_search"
OUT.mkdir(parents=True, exist_ok=True)
START = "2019-01-01"
END = "2026-12-30"
OPENALEX_KEY = os.getenv("OPENALEX_API_KEY", "").strip()
CROSSREF_MAILTO = os.getenv("CROSSREF_MAILTO", "").strip()
MAX_OPENALEX_PAGES = 5  # relevance-ranked discovery cap per query; not exhaustive
MAX_CROSSREF_PAGES = 3  # relevance-ranked discovery cap per query; not exhaustive

QUERY_FAMILIES = [
    ("netflow_ids", '"NetFlow" intrusion detection'),
    ("flow_feature_engineering", '"network flow" intrusion detection feature selection feature engineering'),
    ("flow_dataset_reliability", '"NetFlow" intrusion detection dataset quality data leakage label noise'),
    ("flow_generalization_temporal", '"flow-based" intrusion detection cross-dataset temporal generalization domain shift'),
    ("flow_to_image_graph", '"NetFlow" intrusion detection image graph representation CNN'),
]

def get_json(url: str) -> dict:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "FlowBasedIDSSystematicReview/1.0 (bibliographic research; contact via repository)"},
    )
    with urllib.request.urlopen(req, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))

def reconstruct_abstract(inverted):
    if not isinstance(inverted, dict):
        return ""
    words = {}
    for token, positions in inverted.items():
        for pos in positions:
            words[int(pos)] = token
    return " ".join(words[i] for i in sorted(words))

def harvest_openalex(log_rows, master_rows):
    for tag, query in QUERY_FAMILIES:
        cursor = "*"
        page = 0
        total_reported = None
        while cursor:
            params = {
                "search": query,
                "filter": f"from_publication_date:{START},to_publication_date:{END}",
                "per-page": "100",
                "cursor": cursor,
            }
            if OPENALEX_KEY:
                params["api_key"] = OPENALEX_KEY
            url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
            try:
                data = get_json(url)
            except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as exc:
                log_rows.append({
                    "source": "OpenAlex",
                    "query_family": tag,
                    "exact_query": query,
                    "date_filter": f"{START} to {END}",
                    "page": page + 1,
                    "reported_total_for_query": total_reported,
                    "records_in_page": 0,
                    "request_url": url,
                    "retrieved_utc": datetime.now(timezone.utc).isoformat(),
                    "raw_file": f"ERROR: {type(exc).__name__}: {exc}",
                })
                print(f"OpenAlex unavailable for {tag}: {exc}; continuing with Crossref.")
                break
            page += 1
            total_reported = data.get("meta", {}).get("count", total_reported)
            raw_path = OUT / f"openalex_{tag}_page{page:03d}.json"
            raw_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            for w in data.get("results", []):
                authors = []
                for a in w.get("authorships", []):
                    name = (a.get("author") or {}).get("display_name")
                    if name:
                        authors.append(name)
                source = ((w.get("primary_location") or {}).get("source") or {}).get("display_name", "")
                master_rows.append({
                    "source": "OpenAlex",
                    "query_family": tag,
                    "source_record_id": w.get("id", ""),
                    "doi": (w.get("doi") or "").replace("https://doi.org/", ""),
                    "title": w.get("title", ""),
                    "authors": "; ".join(authors),
                    "publication_date": w.get("publication_date", ""),
                    "year": w.get("publication_year", ""),
                    "type": w.get("type", ""),
                    "venue": source,
                    "abstract": reconstruct_abstract(w.get("abstract_inverted_index")),
                    "landing_page": ((w.get("primary_location") or {}).get("landing_page_url") or ""),
                    "openalex_cited_by_count": w.get("cited_by_count", ""),
                    "raw_json_file": str(raw_path.relative_to(ROOT)),
                })
            log_rows.append({
                "source": "OpenAlex",
                "query_family": tag,
                "exact_query": query,
                "date_filter": f"{START} to {END}",
                "page": page,
                "reported_total_for_query": total_reported,
                "records_in_page": len(data.get("results", [])),
                "request_url": url,
                "retrieved_utc": datetime.now(timezone.utc).isoformat(),
                "raw_file": str(raw_path.relative_to(ROOT)),
            })
            cursor = (data.get("meta") or {}).get("next_cursor") if page < MAX_OPENALEX_PAGES else None
            if data.get("results"):
                time.sleep(0.15)

def harvest_crossref(log_rows, master_rows):
    for tag, query in QUERY_FAMILIES:
        cursor = "*"
        page = 0
        total_reported = None
        while cursor:
            params = {
                "query.bibliographic": query,
                "filter": f"from-pub-date:{START},until-pub-date:{END}",
                "rows": "1000",
                "cursor": cursor,
            }
            if CROSSREF_MAILTO:
                params["mailto"] = CROSSREF_MAILTO
            url = "https://api.crossref.org/works?" + urllib.parse.urlencode(params)
            try:
                data = get_json(url)
            except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as exc:
                log_rows.append({
                    "source": "Crossref",
                    "query_family": tag,
                    "exact_query": query,
                    "date_filter": f"{START} to {END}",
                    "page": page + 1,
                    "reported_total_for_query": total_reported,
                    "records_in_page": 0,
                    "request_url": url,
                    "retrieved_utc": datetime.now(timezone.utc).isoformat(),
                    "raw_file": f"ERROR: {type(exc).__name__}: {exc}",
                })
                print(f"Crossref request failed for {tag}: {exc}; continuing.")
                break
            message = data.get("message", {})
            page += 1
            total_reported = message.get("total-results", total_reported)
            items = message.get("items", [])
            raw_path = OUT / f"crossref_{tag}_page{page:03d}.json"
            raw_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            for w in items:
                authors = []
                for a in w.get("author", []):
                    name = " ".join(x for x in [a.get("given", ""), a.get("family", "")] if x).strip()
                    if name:
                        authors.append(name)
                date_parts = (((w.get("published") or {}).get("date-parts") or [[]])[0])
                pub_date = "-".join(str(x).zfill(2) if i else str(x) for i, x in enumerate(date_parts))
                master_rows.append({
                    "source": "Crossref",
                    "query_family": tag,
                    "source_record_id": w.get("DOI", ""),
                    "doi": w.get("DOI", ""),
                    "title": (w.get("title") or [""])[0],
                    "authors": "; ".join(authors),
                    "publication_date": pub_date,
                    "year": date_parts[0] if date_parts else "",
                    "type": w.get("type", ""),
                    "venue": (w.get("container-title") or [""])[0],
                    "abstract": w.get("abstract", ""),
                    "landing_page": w.get("URL", ""),
                    "openalex_cited_by_count": "",
                    "raw_json_file": str(raw_path.relative_to(ROOT)),
                })
            log_rows.append({
                "source": "Crossref",
                "query_family": tag,
                "exact_query": query,
                "date_filter": f"{START} to {END}",
                "page": page,
                "reported_total_for_query": total_reported,
                "records_in_page": len(items),
                "request_url": url,
                "retrieved_utc": datetime.now(timezone.utc).isoformat(),
                "raw_file": str(raw_path.relative_to(ROOT)),
            })
            cursor = message.get("next-cursor") if page < MAX_CROSSREF_PAGES else None
            if items:
                time.sleep(1.0)

def main():
    log_rows, master_rows = [], []
    harvest_openalex(log_rows, master_rows)
    harvest_crossref(log_rows, master_rows)
    if master_rows:
        fields = list(master_rows[0].keys())
        with (OUT / "openalex_crossref_master.csv").open("w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(master_rows)
    if log_rows:
        fields = list(log_rows[0].keys())
        with (OUT / "openalex_crossref_api_search_log.csv").open("w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(log_rows)
    print(f"Search log entries: {len(log_rows)}")
    print(f"Metadata rows before deduplication: {len(master_rows)}")
    print(f"Output directory: {OUT}")
    if not master_rows:
        raise SystemExit("No metadata records were harvested. Check API availability and saved error entries in the search log.")

if __name__ == "__main__":
    main()
