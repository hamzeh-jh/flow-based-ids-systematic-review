# Draft manuscript — Methodology

**Manuscript:** Feature Engineering and Dataset Reliability in Flow-Based Network Intrusion Detection: A Systematic Review  
**Status:** Operational-method draft. This section distinguishes the review protocol from procedures and searches already executed. Actual search dates, result counts, export identifiers, final eligibility decisions and PRISMA counts must be populated from the original records before submission.

## 3.1. Review design and reporting framework

This study is designed as a systematic review of empirical and methodological research on feature engineering and evidence reliability in flow-based network intrusion and anomaly detection. Reporting is structured around PRISMA 2020. PRISMA is used as a reporting guideline for transparent identification, screening, eligibility assessment and inclusion; it is not treated as a tool for judging the methodological quality of individual studies.

A structured narrative synthesis is planned because the evidence is heterogeneous in task definition, traffic source, dataset lineage, feature representation, partition strategy and outcome measures. Supervised intrusion classification, unsupervised anomaly detection, dataset-quality audits, temporal generalization experiments and deployment evaluations do not estimate the same outcome. A pooled quantitative effect will not be calculated unless a sufficiently homogeneous subset is identified after full-text extraction.

The unit of synthesis is the distinct study, not an individual dataset, model, paper version or benchmark variant. Preprint, conference and journal reports describing the same underlying experiment are linked and treated as one study unless they contain materially distinct experiments. Dataset derivatives are tracked by lineage and are not assumed to be independent datasets.

## 3.2. Review questions and analytical scope

The review addresses five questions:

- **RQ1 — Feature engineering:** Which flow-level features, feature-selection methods and representation strategies are used, and how stable are their reported contributions across datasets, attack classes and evaluation settings?
- **RQ2 — Dataset reliability:** How do provenance, flow generation, annotation, class composition, duplicate handling and contamination affect the validity of flow-based IDS evidence?
- **RQ3 — Evaluation reliability:** To what extent do identifier use, preprocessing boundaries, partitioning, class imbalance and metric selection affect the interpretation of reported performance?
- **RQ4 — Explainability and uncertainty:** How are feature attribution, model explanation, calibration, uncertainty and out-of-distribution behaviour assessed?
- **RQ5 — Generalization and deployment:** What evidence supports temporal, cross-dataset, cross-host or operational generalization, and which computational or operational constraints are reported?

The scope includes NetFlow, IPFIX and comparable flow-level representations. Flow-to-image and graph-based approaches are eligible when their inputs are derived from flow records or flow features; they are analyzed as representation subgroups rather than assumed to be directly comparable with tabular models. Packet- or payload-only studies are outside the main scope unless they also provide substantive flow-level analysis.

## 3.3. Information sources and search strategy

Because institutional access to Scopus and Web of Science is unavailable, these two subscription databases will not be represented as searched. The access-independent bibliographic discovery sources are OpenAlex Works API and Crossref REST API, supplemented by publisher-native public search on IEEE Xplore, ScienceDirect and SpringerLink. Google Scholar and backward/forward citation searching are supplementary discovery methods. OpenAlex and Crossref overlap substantially and are metadata indexes rather than substitutes for Scopus or Web of Science; their source-specific yields will be recorded separately and deduplicated before screening. For this current work session, publisher-native records and public indexed search results have been inspected; the direct OpenAlex/Crossref API harvest remains a separate execution task and must not be marked complete until raw API responses, exact request URLs, pagination and counts are saved.

The target publication window is 1 January 2019 through 30 December 2026. Earlier publications may be cited for foundational context but are not included in the in-scope study count. The search strategy combines three concept groups: flow-based traffic terminology, intrusion/anomaly detection terminology, and feature/data/evaluation reliability terminology. The core Boolean query is:

```text
("NetFlow" OR "network flow" OR "IPFIX" OR "flow-based")
AND
("intrusion detection" OR "network attack detection" OR "cyberattack detection")
AND
("feature selection" OR "feature extraction" OR "feature engineering"
 OR "dataset quality" OR "data leakage" OR "generalization"
 OR "temporal evaluation" OR "cross-dataset")
```

The query is adapted to the syntax and searchable fields of each platform. Platform-specific changes, including field codes, phrase syntax, filters and date restrictions, are preserved exactly in the search log. Searches are executed separately for each source. For every executed search, the review records the actual date and time, platform/interface, fields searched, exact query, date limits, filters, displayed result count, export format, export filename and any export cap or partial-export warning. A query in the protocol is not treated as evidence that the search has been executed.

Google Scholar searches record the exact query, screening date, sort order, displayed result window and number of records actually screened. Approximate hit counts are not used as deduplicated record totals. Backward and forward citation searching may identify additional reports; these are logged by source and method and remain distinguishable from database-identified records.

## 3.4. Eligibility criteria

Studies are eligible when they meet all of the following conditions:

1. They investigate network intrusion or anomaly detection using flow-level records, including NetFlow, IPFIX or comparable flow representations.
2. They provide empirical or methodological evidence relevant to at least one review dimension: feature engineering or selection; feature interpretation; dataset provenance, quality, labeling, contamination or imbalance; leakage, partitioning or evaluation validity; temporal or cross-dataset generalization; explainability; uncertainty; or deployment constraints.
3. The eligible report was published or publicly released between 1 January 2019 and 30 December 2026.
4. The report contains sufficient methodological or empirical information to assess relevance. Full-text retrieval status is recorded separately.
5. It is a peer-reviewed article or conference paper, or a directly relevant preprint/technical report retained in a clearly labelled supplementary evidence stratum when no equivalent peer-reviewed version is available.

Studies are excluded when they are exclusively packet-, payload-, host- or application-log-based without substantive flow-level analysis; discuss cybersecurity or machine learning generically without flow-based intrusion/anomaly detection; provide no extractable evidence relevant to the review questions; are duplicate or companion reports without distinct eligible evidence; are retracted; fall outside the date window; or are non-scholarly/promotional or bibliographically unverifiable.

Surveys, editorials and tutorials without extractable primary evidence may inform background discussion and citation chasing but are not counted as primary empirical studies. Flow-to-image work is eligible only when the image is derived from flow records or features. Dataset construction and audit papers are eligible when they contribute evidence about provenance, reliability or evaluation, but their findings are synthesized separately from predictive-model performance. Supervised classification and unsupervised anomaly detection are also kept analytically distinct, particularly where ground-truth labels are incomplete or absent.

A preprint and its peer-reviewed version are linked to one study when they describe the same experiment; the most complete verified report is used for extraction. Conference and journal versions are treated similarly unless the experimental evidence is materially distinct. Retracted publications are excluded from the evidence synthesis, and their status is recorded.

## 3.5. Record management, deduplication and screening

Original exports are retained unchanged. Records are imported into a separate master reference table, preserving source-specific identifiers. Deduplication proceeds in a prespecified order: (1) exact normalized DOI match, with URL prefixes removed and case normalized; (2) normalized title combined with first author and publication year for records without a DOI; and (3) manual comparison for preprint/journal, conference/journal and dataset-version relationships. Each merge decision is recorded in a duplicate log mapping the removed record to the retained record and its source databases.

Screening is conducted in two stages. First, titles and abstracts are assessed against the eligibility criteria. Records coded as unclear advance to full-text assessment where retrieval is feasible. Second, full texts are assessed for final eligibility. Each full-text exclusion receives one primary reason using prespecified categories: not flow-based; not intrusion/anomaly detection; no relevant review dimension or extractable evidence; duplicate/companion report; retracted; outside the date window; or non-scholarly/unverifiable. Reports that cannot be retrieved are recorded separately from reports that are retrieved and excluded.

The review is conducted by a single author/reviewer. Screening, extraction and risk-of-bias judgments are therefore single-reviewer decisions. The method does not claim independent duplicate screening, independent adjudication or inter-rater agreement. Any repeated inspection by the same reviewer is described as a consistency check only.

## 3.6. Data extraction

Data are extracted at the distinct-study level using a structured evidence matrix. The minimum fields include:

- bibliographic metadata, publication type and version relationship;
- dataset name, version, source, collection period and lineage;
- flow-generation tool/version, aggregation method and record granularity;
- feature schema, feature-selection method and selected feature subset;
- preprocessing operations, including encoding, scaling, imputation, filtering and resampling;
- treatment of IP addresses, ports, timestamps, flow identifiers, endpoint identity and other potentially identifying fields;
- model family, learning paradigm and detection task;
- train/validation/test partition strategy, partition unit and chronology;
- class distribution, label provenance and availability of ground truth;
- evaluation metrics, per-class results and uncertainty/statistical reporting;
- explainability, calibration, out-of-distribution or drift analysis;
- temporal, cross-dataset, cross-host or operational validation;
- computational/deployment measures, limitations, and code/data availability.

Numeric results are recorded only when located in the report's text, table, figure or supplementary material. Each extracted number is accompanied by a page, table, figure or section locator. If the report does not provide enough information to establish a value or methodological detail, the field is coded as “Unclear” or “Not reported”; it is not inferred from related publications or secondary summaries. Conflicting values within a report are preserved as discrepancies with their respective locations until resolved through source verification.

## 3.7. Risk-of-bias and methodological-reliability assessment

A domain-based qualitative assessment characterizes threats to the reliability of each study's evidence. Six domains are assessed separately:

- **D1 — Dataset bias and label quality:** provenance, representativeness, annotation validity, contamination, duplicates and class composition.
- **D2 — Feature and identifier leakage:** use of IP addresses, ports, timestamps, flow identifiers, endpoint identity or other proxies that may encode labels or collection artifacts.
- **D3 — Preprocessing leakage:** whether scaling, encoding, feature selection, resampling, imputation and threshold selection are fitted or selected using training data only.
- **D4 — Evaluation and partitioning:** independence of train/test records, grouping by host or capture, temporal separation, graph/sequence overlap and suitability of the split for the stated claim.
- **D5 — Metrics and class imbalance:** appropriateness and completeness of metrics, class-wise reporting, prevalence effects and uncertainty estimates.
- **D6 — Generalization and deployment:** independent-domain validation, temporal robustness, operational realism, resource/latency evidence and drift considerations.

Each domain receives one of four judgments: **Low**, **Some concerns**, **High** or **Unclear**. A short evidence note and source locator are required for each judgment. “Unclear” is used when reporting is insufficient to make a defensible judgment; it is not equivalent to “High.” A plausible leakage pathway is recorded as a concern, not as proof that leakage occurred. No overall numerical score is calculated because the domains represent distinct threats and a simple sum could conceal important differences.

The worksheet supports transparent interpretation rather than exclusion solely because a study has methodological limitations. Eligible studies with concerns remain in the synthesis, with the strength and scope of their evidence qualified accordingly.

## 3.8. Synthesis methods

A structured narrative synthesis is organized around five themes: (1) feature engineering and representation; (2) dataset quality, provenance and label reliability; (3) identifier/preprocessing leakage and evaluation design; (4) explainability and uncertainty; and (5) temporal/cross-domain generalization and deployment readiness.

Within each theme, evidence is compared by task type, dataset lineage, feature representation, partition design and label availability. Dataset-audit studies are not pooled with classifier evaluations. Unsupervised anomaly-detection studies with incomplete ground truth are not ranked directly against supervised classification studies with labeled test sets. Multiple variants derived from the same source dataset are treated as related evidence rather than independent replications.

Reported metrics are interpreted in context. Macro-F1, per-class precision and recall, Matthews correlation coefficient, precision-recall AUC and false-alarm rate are considered alongside accuracy and weighted F1 where available. Latency, throughput, resource consumption and calibration are summarized as operational outcomes when reported. No metric is imputed when absent, and no pooled effect estimate is calculated across incompatible tasks or evaluation protocols. If a sufficiently homogeneous subset is identified after final extraction, any quantitative synthesis will be justified and specified separately.

The synthesis distinguishes observed performance from evidence supporting reliability. High random-split F1 is treated as within-dataset evidence, not proof of temporal or cross-network generalization. Feature attribution is treated as model explanation, not causal validation.

## 3.9. PRISMA flow and audit trail

The PRISMA flow diagram will be populated only from executed searches, raw exports, deduplication records and logged screening decisions. The review will report records identified separately for each database and supplementary method; duplicates removed; records screened and excluded; reports sought and not retrieved; full-text reports assessed and excluded with reasons; and distinct studies included in the qualitative synthesis. Records, reports and studies will be counted separately because one study may have multiple reports.

No final PRISMA count is asserted in this draft. The repository's preliminary candidate inventory and risk-of-bias worksheet are evidence-development materials and cannot be used to infer records identified, duplicates, screened records, full-text exclusions or final included-study totals.

## 3.10. Protocol deviations and transparency

Any deviation from the search strategy, date range, eligibility criteria, screening procedure, extraction fields or synthesis plan will be documented with the reason and date of change. Search logs, raw exports, duplicate mappings, screening decisions, extraction records and risk-of-bias notes will be retained in the project repository or accompanying research records, subject to database licensing and copyright restrictions. Copyrighted full-text documents will not be redistributed unless permission or a suitable open licence allows it.

The final manuscript will state the actual search execution dates and platform-specific restrictions. It will explicitly report the single-reviewer process as a limitation. No independent second-reviewer procedure or inter-rater statistic will be claimed unless such a procedure is genuinely carried out and documented.

## Reference

Page, M. J., et al. (2021). The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. *BMJ*, 372, n71. https://doi.org/10.1136/bmj.n71

---

## Editorial completion checklist — remove before journal submission

- [ ] Execute and archive the exact searches in all five principal databases.
- [ ] Record actual search dates, platform fields, filters, hit counts and export filenames.
- [ ] Add supplementary Google Scholar and citation-chasing records, clearly labelled.
- [ ] Import raw exports, deduplicate and preserve the duplicate mapping.
- [ ] Complete title/abstract and full-text screening with one primary exclusion reason per full-text exclusion.
- [ ] Reconcile report-level and study-level counts and generate the PRISMA 2020 flow diagram.
- [ ] Complete page/table/figure verification for every extracted numeric result and risk-of-bias judgment.
- [ ] Confirm preprint companion versions and publication/retraction status.
- [ ] Report only procedures actually performed; do not imply protocol registration or independent dual screening unless documented.
