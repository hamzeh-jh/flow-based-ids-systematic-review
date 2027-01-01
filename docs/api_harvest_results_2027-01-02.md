# API harvest and deduplication results — 2027-01-02

## Execution
- GitHub Actions run: https://github.com/hamzeh-jh/flow-based-ids-systematic-review/actions/runs/53200087642
- Result: completed successfully; harvest, deduplication, and commit steps succeeded.
- Date filter: 2019-01-01 through 2026-12-30.
- Query families: five; each run separately against OpenAlex and Crossref.

## Verified retrieval counts
| Source | Retrieved records | Retrieval details |
|---|---:|---|
| OpenAlex | 500 | 100 first-page records for each of five query families. All cursor/page-two requests returned HTTP 401; no further pages were retrieved. |
| Crossref | 1,000 | 200 first-page records for each of five query families. |
| Total before deduplication | 1,500 | Source-level rows across overlapping query families and sources. |

## Deduplication
The DOI-first deduplication script produced:
- 1,293 unique discovery records from 1,500 source rows.
- 1,266 unique DOI-keyed records.
- 28 rows without DOI, grouped into 27 fallback title/year/first-author keys.
- 145 DOI duplicate groups, containing 351 source rows.
- One duplicate fallback group without DOI.

Files:
- `data/raw_search/openalex_crossref_master.csv`: unmodified combined metadata rows.
- `data/raw_search/deduplicated_candidates.csv`: DOI-first deduplicated discovery records.
- `data/raw_search/duplicate_audit.csv`: source rows in duplicate groups.
- `data/raw_search/deduplication_summary.json`: machine-readable counts.
- `data/raw_search/openalex_crossref_api_search_log.csv`: exact queries, reported totals, page sizes, request URLs, timestamps, and errors.
- Raw JSON pages for every successfully retrieved query/source family.

## Important interpretation limits
1. This is a bounded, relevance-ranked discovery sample, **not an exhaustive search** of OpenAlex or Crossref. OpenAlex's HTTP 401 cursor failure is retained in the search log.
2. The source-reported totals (e.g., Crossref millions of matches) are not the number retrieved and must not be summed across overlapping query families.
3. The 1,293 figure is a deduplicated bibliographic discovery count, not the number of eligible studies, included reports, or final PRISMA records.
4. Scopus and Web of Science were not searched because institutional access was unavailable; OpenAlex/Crossref are not equivalent substitutes.
5. No title/abstract eligibility decisions or full-text decisions are represented by this harvest. Next step is relevance screening, verification of publisher metadata, companion-version linkage, and full-text retrieval.

