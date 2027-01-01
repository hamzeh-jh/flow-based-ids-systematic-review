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


## Access-independent search strategy (adopted when subscription databases are unavailable)

If Scopus and Web of Science institutional access is unavailable, do not imply that those databases were searched. Use a transparent, reproducible multi-source strategy based on openly accessible scholarly indexes and publisher platforms. Report exact sources, interfaces/API versions, search dates, complete queries, filters, retrieval limits, and actual record counts. This is an openly reproducible systematic search, not a Scopus- or Web of Science-indexed search.

### Core sources
1. **OpenAlex Works API** — primary broad bibliographic discovery source; search titles, abstracts and keywords; filter publication dates 2019-01-01 through 2026-12-30; retain exact query URL, retrieval timestamp, result count and raw JSON/CSV. Documentation: https://help.openalex.org/api/searching/ and https://help.openalex.org/api/filtering/.
2. **Crossref REST API** — complementary DOI and publisher-deposited metadata source; run separate bibliographic searches and preserve raw JSON and request URLs. Coverage depends on publisher deposits and abstracts are not present for every record. Documentation: https://www.crossref.org/documentation/retrieve-metadata/rest-api/.
3. **Publisher-native search** — IEEE Xplore, ScienceDirect and SpringerLink public search pages; record exact query/date/result count and export metadata where permitted. Do not claim access to subscription-only full text if unavailable.
4. **Google Scholar** — supplementary discovery and citation chasing only; record exact query, date, result cap and number actually screened, not approximate hit counts.
5. **Backward/forward citation searching** — record each seed paper, platform, date and newly identified records.

### Separate query families
- (NetFlow OR network flow OR IPFIX) AND (intrusion detection OR network intrusion detection)
- (flow-based OR network flows) AND (feature selection OR feature engineering OR feature extraction)
- (NetFlow OR network flow) AND (data leakage OR dataset quality OR label noise OR generalization OR cross-dataset OR temporal)
- (flow-to-image OR network traffic image OR image-based network intrusion detection) AND (flow OR NetFlow)

For OpenAlex, preserve exact parameters, publication-date filters, page size, selected fields and pagination. Deduplicate by OpenAlex ID and DOI, then normalized title/year. For Crossref, run separate bibliographic queries for NetFlow intrusion detection feature selection; network flow intrusion detection dataset quality; flow-based intrusion detection generalization/temporal evaluation; and network traffic flow image intrusion detection. Verify publication dates on publisher pages.

### Evidence and reporting rules
- Discovery metadata is not evidence of eligibility or reported results. Verify methodological and numerical claims against full text, author manuscript or accepted manuscript.
- If full text cannot be retrieved, classify as awaiting full text or exclude with a documented reason; do not infer methods/results from abstracts.
- OpenAlex and Crossref overlap and are not independent populations; report source-specific yields and deduplication transparently.
- Search dates are actual execution dates; never backdate or fabricate Scopus/WoS counts or exports.
- PRISMA must name the sources actually searched (OpenAlex, Crossref, publisher platforms, Google Scholar and citation searching) and use counts computed from raw records.
- Store raw exports under data/raw_search/, with separate merged master records and duplicate log. Re-run searches immediately before submission.

## Automated OpenAlex/Crossref metadata harvest

A standard-library Python harvester is available at `scripts/harvest_openalex_crossref.py`. Follow `docs/openalex_crossref_api_harvest.md` for execution and validation. The script is committed but its API retrieval is not considered executed until its raw JSON pages and generated search log are added to the repository. Do not populate PRISMA counts before those outputs exist.
