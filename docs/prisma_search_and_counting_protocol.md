# PRISMA 2020 Search and Counting Protocol

**Review cut-off:** 30 December 2026  
**Status:** Operational protocol only. No database search totals or PRISMA flow counts are asserted here.

## 1. Sources and search record
Record each source separately: IEEE Xplore, ScienceDirect, SpringerLink, Scopus, and Web of Science. Google Scholar is supplementary and must be reported separately. For every executed search, preserve:
- exact date and time (with timezone);
- platform/interface and searched fields;
- exact query as submitted (including any platform-specific syntax);
- date limits, document-type/language filters, and other restrictions;
- result count displayed by the database;
- raw export file, export format, and any export cap/partial-export warning.

Do not mark a planned query as executed. Do not infer database counts from web-search results or search-engine estimates.

## 2. Search concept
Use the following core Boolean concept, adapting field codes and syntax only as required by each platform and preserving the exact executed version in the search log:

```text
("NetFlow" OR "network flow" OR "IPFIX" OR "flow-based")
AND
("intrusion detection" OR "network attack detection" OR "cyberattack detection")
AND
("feature selection" OR "feature extraction" OR "feature engineering" OR "dataset quality" OR "data leakage" OR "generalization" OR "temporal evaluation" OR "cross-dataset")
```

Searches are limited to publications available up to 30 December 2026. Google Scholar supplementary searches should record the exact query, displayed result window, sorting, and number of records actually screened; do not present its approximate hit count as a deduplicated database total.

## 3. Deduplication
Import raw exports into one master reference table. Preserve source-specific record IDs. Deduplicate in this order:
1. DOI exact match (normalized lowercase, remove URL prefix);
2. normalized title + first author + year;
3. manual comparison for preprint/journal, conference/journal, and dataset-version relationships.

A preprint and its peer-reviewed version describing the same experiment are one study for synthesis, while both bibliographic records remain traceable. Distinct follow-up experiments may be separate studies if the methods/results are materially distinct. Record each merge decision.

## 4. PRISMA flow categories
Report the following with auditable arithmetic:
- records identified from each database and other methods;
- duplicate records removed;
- records screened (title/abstract);
- records excluded at title/abstract;
- reports sought for retrieval;
- reports not retrieved;
- full-text reports assessed;
- full-text reports excluded, each with one primary reason;
- studies included in the qualitative synthesis;
- studies included in any quantitative synthesis, if applicable.

Keep **record**, **report**, and **study** distinct. A study can have multiple reports; companion versions must not inflate the study count.

## 5. Exclusion reasons
Use mutually exclusive primary reasons at full-text stage, for example:
- not flow-based / no network-flow analysis;
- not intrusion/anomaly detection;
- no relevant feature, dataset-quality, evaluation, explainability, or generalization evidence;
- outside date range;
- non-eligible publication type (only if the protocol formally excludes it);
- insufficient accessible full text;
- duplicate/companion report without distinct eligible evidence.

Do not exclude a relevant study merely because it reports weak results or has high risk of bias. Retain eligible studies and qualify their evidence.

## 6. Current evidence boundary
The 15 study records in the working evidence matrix are **provisional candidate studies**, not the final PRISMA included-study count. The six-domain risk-of-bias worksheet is also provisional. Neither may be used to back-calculate records identified, duplicates, screened records, or full-text exclusions.

## 7. Required files before PRISMA numbers can be finalized
Provide the raw RIS, BibTeX, CSV, or Excel exports from each searched database, plus any supplementary Google Scholar screening list. If a platform restricts exports, provide all available batches and document the limit. The search log and screening log should be populated from these source files, not reconstructed from memory.

## 8. Reviewer transparency
Screening and data extraction are being conducted by one author. Report this as a single-reviewer process and a limitation. Do not claim independent duplicate screening or inter-rater agreement.
