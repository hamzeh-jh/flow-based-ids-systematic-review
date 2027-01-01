# Eligibility Criteria for Study Screening

**Review title:** Feature Engineering and Dataset Reliability in Flow-Based Network Intrusion Detection: A Systematic Review  
**Publication window:** 1 January 2019–30 December 2026  
**Reviewer model:** Single-author review; all screening decisions are made and logged by the author. No independent dual-reviewer process is claimed.

## Inclusion criteria
1. Investigates network intrusion/anomaly detection using flow-level records, including NetFlow, IPFIX, or comparable flow representations.
2. Provides empirical or methodological evidence on at least one dimension: flow feature engineering/selection/interpretation; dataset provenance, quality, labeling, contamination or imbalance; leakage, partitioning or evaluation validity; temporal/cross-dataset generalization; explainability or deployment constraints.
3. Eligible version published or publicly released from 1 January 2019 through 30 December 2026. Earlier work may be cited as background only.
4. Contains sufficient methodological or empirical information for relevance assessment; full-text retrieval is logged separately.
5. Peer-reviewed articles and conference papers are eligible. Directly relevant preprints/technical reports may be retained in a separately labelled supplementary stratum when no equivalent peer-reviewed version exists.

## Exclusion criteria
- Exclusively packet-, payload-, host-, or application-log-based, without flow-level analysis.
- Generic cybersecurity/ML without substantive flow-based intrusion or anomaly detection.
- Survey/editorial/tutorial without extractable primary evidence (may be used for citation chasing/background).
- Duplicate or companion version of the same experiment; link to the canonical study rather than count twice.
- Retracted publication; record status and exclude findings from synthesis.
- Outside the date window, except clearly labelled background references.
- Insufficient relevance after full-text assessment.
- Non-scholarly promotional item or bibliographic record that cannot be verified.

## Special handling
- **Flow-to-image:** Include only when the input is derived from flow records/features. Keep as a separate representation subgroup.
- **Anomaly detection vs supervised IDS:** Include both when flow-based, but synthesize separately by task and label availability.
- **Dataset vs model papers:** Include dataset/quality studies when they inform provenance, reliability or evaluation; distinguish them from predictive-model evaluations.
- **Dataset variants:** Record lineage; do not treat derivatives or benchmark variants as independent studies.
- **Preprint/journal versions:** Prefer the most complete verified version; link earlier versions and count one underlying study unless experiments are materially distinct.
- **Post-cut-off work:** Exclude from main synthesis and PRISMA included-study counts; optionally mention in a separate update note.
- **Missing reporting:** Use Unclear or Not reported. Missing detail alone does not prove leakage, invalidity or high risk.

## Screening codes
| Stage | Codes | Rule |
|---|---|---|
| Title/abstract | Include / Exclude / Unclear | Unclear advances to full-text assessment where feasible. |
| Full text | Include / Exclude | Every exclusion receives one primary reason. |
| Retrieval | Retrieved / Not retrieved | Inaccessible reports are recorded separately. |
| Publication status | Peer-reviewed / Preprint / Technical report / Other | Keep status explicit in extraction. |

## Primary full-text exclusion reasons
- E1: Not flow-based
- E2: Not intrusion/anomaly detection
- E3: No relevant review dimension or extractable evidence
- E4: Duplicate/companion version
- E5: Retracted
- E6: Outside date window
- E7: Non-scholarly or unverifiable
- E8: Full text unavailable (report separately as not retrieved where appropriate)

## Reporting safeguards
1. Preserve raw exports and exact search strings.
2. Log database-specific counts before deduplication.
3. Keep duplicate mapping and exclusion reasons auditable.
4. Never infer PRISMA numbers from the preliminary repository bibliography.
5. Report the single-author process as a limitation; claim additional verification only if it actually occurs.
6. Distinguish reports from distinct studies, especially for companion versions and shared dataset lineages.
