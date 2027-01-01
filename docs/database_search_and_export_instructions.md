# Database Search and Export Instructions

## Review scope
Search period: 1 January 2019 to 30 December 2026. Include earlier papers only when needed for foundational context; do not mix them into the in-scope study count.

## Core search string
```text
("NetFlow" OR "network flow" OR "IPFIX" OR "flow-based")
AND
("intrusion detection" OR "network attack detection" OR "cyberattack detection")
AND
("feature selection" OR "feature extraction" OR "feature engineering" OR "dataset quality" OR "data leakage" OR "generalization" OR "temporal evaluation" OR "cross-dataset")
```

## Run and export separately
Record the actual search date, exact query as executed, date limits, filters, result count, and export filename in `data/search_log_template.csv`. Do not enter estimated counts.

| Source | Export format preferred | Important note |
|---|---|---|
| Scopus | CSV (all available citation fields) or RIS | Export title, authors, year, DOI, source, abstract, keywords, affiliations, references if available. |
| Web of Science | Excel/CSV or BibTeX | Export full record and cited references when permitted. |
| IEEE Xplore | CSV or RIS/BibTeX | Preserve DOI, abstract, keywords, publication type. |
| ScienceDirect | RIS/BibTeX or CSV | If bulk export is limited, export citation metadata and retain the exact search history/count. |
| SpringerLink | CSV/RIS/BibTeX where available | Preserve abstract, DOI, publication type and date. |
| Google Scholar (supplementary only) | BibTeX/RIS or citation manager export | Record the exact query and screening date; document any result cap and do not treat Scholar as equivalent to the subscription databases. |

## File naming
Use stable names such as:
- `scopus_2027-01-01.csv`
- `wos_2027-01-01.txt`
- `ieee_2027-01-01.csv`
- `sciencedirect_2027-01-01.ris`
- `springer_2027-01-01.csv`
- `google_scholar_2027-01-01.ris`

Use the real execution date in the filename if the search is run later.

## Screening and deduplication rules
1. Keep each database export unchanged as a raw source file.
2. Combine records only in a separate working copy.
3. Deduplicate primarily by normalized DOI; then use normalized title plus year for records without DOI.
4. Preserve a duplicate log mapping each removed record to its retained record and source database(s).
5. Do title/abstract screening before full-text screening. Record one primary exclusion reason per excluded record.
6. Resolve companion versions (preprint, conference, journal extension) as one research line when they report the same underlying experiment; retain the most complete eligible version and document the relationship.
7. Keep retracted work out of evidence synthesis and record its status in the retraction/version log.
8. Never infer missing PRISMA counts from the number of papers already extracted in the repository.

## PRISMA count fields to populate from the actual exports
- Records identified from each database/source
- Duplicate records removed
- Records screened (title/abstract)
- Records excluded at title/abstract
- Reports sought for retrieval
- Reports not retrieved
- Full-text reports assessed
- Full-text reports excluded, with reasons
- Studies included in the qualitative synthesis
- Studies included in any quantitative synthesis, if appropriate

## Required handoff
Upload the original exports (and, if possible, the citation-manager merged library) to this conversation. Do not upload only screenshots or a manually typed list. Once the files are available, records can be merged, deduplicated, screened, and reconciled into an auditable PRISMA flow without inventing counts.

## Reporting limitation
This is a single-author review. Search execution, screening, and risk-of-bias judgments must be transparently reported as performed by one reviewer; do not claim independent duplicate screening. If feasible, a second person may verify a sample prospectively, but that must be recorded only if it actually occurs.
