# Manual title/abstract pre-screen — batch 002 (records 31–60)

Date: 2027-01-02

This is an assistant-supported, single-reviewer preliminary assessment of the next 30 rows in `data/raw_search/title_abstract_screening_queue.csv`. It is not an independent dual-review process, not full-text eligibility screening, and not a PRISMA final count.

## Triage outcome

| Provisional disposition | Records |
|---|---:|
| Advance to full text (including items needing a claim/version check) | 6 |
| Unclear — retrieve/inspect full text or verify flow provenance | 5 |
| Exclude from primary synthesis, subject to final reviewer confirmation | 19 |
| **Total assessed in this batch** | **30** |

## Records to retrieve first

- **Sarhan et al. (2022), DOI 10.1007/s10922-022-09691-3** — publisher abstract confirms NF-UNSW-NB15-v2 and NF-BoT-IoT-v2, common NetFlow v9 features, and federated/cross-organisation evaluation.
- **Sarhan, Layeghy & Portmann (2021), DOI 10.1007/s11036-021-01843-0** — public abstract explicitly evaluates 12- and 43-feature NetFlow sets; confirm publisher version and exact datasets.
- **León-Granizo et al. (2026), DOI 10.1007/s42979-025-04576-z** — title says NetFlow, but accessible abstract metadata lists N-BaIoT/UNSW datasets without enough detail to verify the actual representation. Treat NetFlow provenance as unconfirmed.
- **Dang & Nguyen (2026), DOI 10.1007/s42979-026-05490-8** — publisher full text describes CICIDS2017 flow records, 68 flow-level features, and SHAP-guided human feature refinement.
- **Zhao et al. (2026), DOI 10.1007/s44443-026-01241-0** — publisher full text explicitly represents NetFlow records as directed graph edges and uses NF-UNSW-NB15-v2 and NF-CSE-CIC-IDS2018-v2.
- **Deepanramkumar & Sharmila (2026), DOI 10.1007/s44443-026-01260-x** — publisher full text uses individual flow records and reports random, chronological and cross-network evaluation protocols.

## Items requiring caution

The five unresolved records are not exclusions. Their full text must establish the actual experimental unit and whether flow-based results can be separated from packet, host, IoT telemetry or other data modalities. In particular, broad IDS benchmark names do not by themselves establish NetFlow/IPFIX input.

## Exclusion handling

The 19 low-relevance records in this batch are provisionally excluded from the primary evidence synthesis because their titles/metadata concern unrelated domains (manufacturing survey, cloud energy, physical-barrier detection, medical imaging, chemistry/food science reference chapters, and similar topics). Keep their audit trail in the batch CSV; do not count these as final PRISMA exclusions until the reviewer confirms the decisions in the master screening register.

## Methodological note

One person is conducting this review. These decisions must not be described as independent dual-reviewer screening. The batch is a reproducible decision log to support the author's final verification. No final included-study count is inferred from this batch.
