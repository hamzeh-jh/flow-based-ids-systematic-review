# OpenAlex and Crossref API harvest

## Purpose and status

This workflow creates a reproducible, access-independent bibliographic metadata harvest for the review. It does not replace Scopus or Web of Science, and metadata discovery is not a full-text eligibility decision. The script has been committed but **has not yet been executed in the review environment**; no API result counts are asserted until its raw JSON output is generated.

## Execution

From the repository root with Python 3.9+:

```bash
python scripts/harvest_openalex_crossref.py
```

The script uses only Python standard-library modules. It creates `data/raw_search/` and saves:
- every raw OpenAlex and Crossref API page as JSON;
- `openalex_crossref_master.csv` with bibliographic metadata and reconstructed OpenAlex abstracts where available;
- `openalex_crossref_api_search_log.csv` with exact queries, request URLs, retrieval timestamps, page counts, and source-reported totals.

An optional OpenAlex API key can be set as `OPENALEX_API_KEY`; Crossref's polite pool can be used by setting `CROSSREF_MAILTO`. Do not commit personal API keys or private contact information.

## Query families

The script runs five separate query families for both sources:
1. NetFlow intrusion detection;
2. flow feature engineering and selection;
3. flow dataset reliability, data leakage and label noise;
4. temporal/cross-dataset generalization and domain shift;
5. NetFlow-to-image and graph representations.

The publication date filter is inclusive from 2019-01-01 through 2026-12-30. OpenAlex and Crossref use different search/ranking semantics; their result sets overlap and must be deduplicated by normalized DOI, then normalized title/first author/year. Preserve all source rows and map duplicates to a retained master record.

## Required quality checks after execution

1. Confirm all pages were retrieved by following each API's cursor until exhausted.
2. Compare the last page and source-reported totals; note any rate-limit or partial retrieval errors.
3. Check dates against publisher version-of-record pages, especially online-first versus issue year.
4. Identify preprint/conference/journal companion versions and do not count the same experiment as multiple studies.
5. Screen titles/abstracts, then retrieve full text for potentially eligible reports.
6. Calculate PRISMA counts only from the actual harvested records and screening decisions. Do not use search-engine hit counts or the existing 27 public-candidate records as database totals.

## API documentation

- OpenAlex search: https://help.openalex.org/api/searching/
- OpenAlex date filters: https://help.openalex.org/data/works/dates/
- Crossref REST API: https://www.crossref.org/documentation/retrieve-metadata/rest-api/
