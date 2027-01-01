# Title/abstract triage queue — 2027-01-02

## Reproducibility
- Workflow run: https://github.com/hamzeh-jh/flow-based-ids-systematic-review/actions/runs/53200700416
- Result: successful; API harvest, DOI-first deduplication, triage generation, and repository commit all completed.
- Input: `data/raw_search/deduplicated_candidates.csv`
- Output: `data/raw_search/title_abstract_screening_queue.csv`
- Script: `scripts/triage_title_abstract.py`

## Machine-assisted prioritization (not reviewer decisions)
| Queue category | Records |
|---|---:|
| Priority for manual screening | 180 |
| Maybe — verify flow provenance | 224 |
| Maybe — inspect abstract | 146 |
| Maybe — verify scope | 9 |
| Low-priority — human check before exclusion | 734 |
| **Total** | **1,293** |

## How to use the queue
- The script looks for explicit flow/NetFlow/IPFIX/CICFlowMeter terms, network intrusion/attack/anomaly task terms, and themes such as feature engineering, dataset quality, leakage, explainability, temporal evaluation, and generalization.
- The categories only prioritize human attention. They are not Include/Exclude/Maybe eligibility decisions and must not be entered as PRISMA screening outcomes.
- The 734 low-priority records must not be automatically excluded. Inspect title/abstract and confirm whether the abstract is missing or metadata search failed before recording an exclusion.
- The 180 priority records must still be checked: flow terminology in an abstract does not prove that the experimental unit is a flow record; some records may be surveys, book chapters, generic IDS papers, or companion versions.
- Use the blank `reviewer_decision`, `reviewer_reason`, and `full_text_required` columns to record the single reviewer's decisions. Keep a reason for every exclusion.
- Where flow-level input, dataset lineage, or experimental unit is unclear, retain as Maybe and retrieve full text.
- Check retractions and companion versions before treating reports as distinct studies.

## Important limitation
This is a machine-assisted triage of the current bounded OpenAlex/Crossref discovery sample. It is not a completed title/abstract screening, it does not establish the number of eligible studies, and it does not repair the lack of Scopus/Web of Science institutional access. The PRISMA flow diagram remains provisional until human screening and full-text decisions are recorded.
