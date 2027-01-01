# Cross-study synthesis and research gaps (working draft)

**Project:** Feature Engineering and Dataset Reliability in Flow-Based Network Intrusion Detection: A Systematic Review  
**Status:** Working synthesis, not final Results. Prepared from the current repository evidence matrix and provisional candidate screening as of 2027-01-01.

## 1. Scope and counting discipline

The repository currently contains evidence notes for 26 distinct study records: 15 previously extracted records and 11 additional candidate records. This is an evidence-development inventory, **not** the final number of included studies. The additional candidates were discovered through public publisher/web records; formal Scopus and Web of Science exports, complete database deduplication, final full-text eligibility decisions and page-level verification remain outstanding. Time Matters is already represented and is not counted twice. Related preprint/journal versions and conference/journal outputs from the same research line must be linked rather than treated as independent studies.

The synthesis separates:
1. supervised flow classification;
2. unsupervised flow anomaly detection and prioritization;
3. dataset construction/audit;
4. temporal and cross-domain evaluation;
5. explainability, uncertainty and federated learning.

Metrics from these task types are not pooled as if they measured the same outcome.

## 2. Comparative thematic synthesis

| Theme | Evidence represented in current matrix | What the evidence supports | Main limitation / interpretation |
|---|---|---|---|
| Flow feature engineering and selection | Komisarek 2021; Sarhan 2021/2022; Awad 2022; Choi 2025; Bilal 2026; Tserenkhuu 2025; FPGA-VAE 2025 | Feature utility is dataset-, attack- and representation-dependent. Standardized NetFlow schemas and attack-specific selection can reduce dimensionality and improve operational efficiency. | Feature rankings and headline scores are not directly comparable across different labels, datasets, splits and tasks. Selection fit boundaries and identifier treatment are often incompletely reported. |
| Dataset and label reliability | Engelen 2021; Liu 2022; Medina-Arco 2024; Camacho 2025; BigFlow-NIDS 2026; Bakhtiar 2026; Roponena 2025 | Errors can enter at capture, flow generation, labeling, aggregation, deduplication and baseline selection. Real traffic and large record counts do not automatically imply trustworthy ground truth. | Dataset audits are concentrated in a small number of benchmark lineages or single operational environments. Dataset versions and derived subsets can share source traffic and errors. |
| Identifier and preprocessing leakage | Sarhan 2021/2022; Awad 2022; Xu 2024; XGA-E 2026; Bakhtiar 2026; Roponena 2025 | IP addresses, ports, timestamps, flow IDs, graph nodes and source-specific counters may act as shortcuts. Train-only fitting and row/host/time isolation are essential to interpret performance. | The evidence ranges from explicit identifier removal to unresolved fit scopes and graph overlap. A plausible shortcut is a risk signal, not proof of leakage unless the pipeline demonstrates it. |
| Evaluation reliability and imbalance | Sarhan 2022; Awad 2022; Ha Thanh 2026; Xu 2024; Mondragon 2025; Talpini 2024; Luay 2026; Bakhtiar 2026 | Accuracy/weighted F1 can obscure rare-class failures; macro-F1, per-class recall, MCC, PR-AUC and false-alarm measures are needed. Statistical comparisons and confidence intervals improve interpretability. | Random splits remain common; severe class imbalance and benchmark-specific prevalence constrain headline metrics. Some papers omit confidence intervals, repeated seeds or class-wise results. |
| Temporal and cross-domain generalization | Layeghy & Portmann 2023; Ha Thanh 2026; Schraven 2026; NF3 temporal analysis 2025; Luay 2026; Mondragon 2025; Sarhan et al. federated 2023 | Performance may degrade across datasets, time periods, organizations and traffic conditions. Temporal features can help within a benchmark, while source-to-target transfer is often asymmetric. | Temporal holdout, cross-dataset transfer, host-disjoint evaluation and real multi-organization validation are not consistently combined in one protocol. |
| Explainability and uncertainty | Sarhan 2022 (SHAP); Layeghy & Portmann 2023 (SHAP); Xu 2024; Luay 2026 (permutation); XGA-E 2026 (graph explanations); Talpini 2024 (uncertainty) | Explanations can expose influential fields and possible shortcuts; uncertainty/OoD methods extend evaluation beyond closed-set classification. | Feature importance is not causal evidence. Explanations may inherit dataset artifacts, and open-set class withholding is not equivalent to real zero-day validation. |
| Deployment readiness | Komisarek 2021; Bilal 2026; Roponena 2025; Bakhtiar 2026; FPGA-VAE 2025 | Throughput, latency, resource constraints, streaming aggregation and hardware implementation matter alongside predictive metrics. | Operational evidence is limited and context-specific; replay or a single-site pilot does not establish broad deployment readiness. |

## 3. Cross-study findings suitable for a cautious Results narrative

### 3.1 Feature quality is conditional, not universal
The reviewed evidence does not support a universal best feature subset. NetFlow and CICFlowMeter schemas differ; feature importance changes with dataset, attack class, model and evaluation domain. Attack-specific selection can reveal useful subsets hidden by global rankings, but this creates a need to report the selection procedure and its fit boundary. Feature reduction should therefore be assessed jointly with per-class detection, false alarms, latency and transfer performance.

### 3.2 Dataset validity can dominate apparent model performance
CIC-family audits and UGR'16 contamination studies show that flow generation, label assignment, incomplete traces, duplicate records and contaminated nominal training data can materially change the apparent detection problem. A large dataset or a high benchmark score is not, by itself, evidence of reliable labels. Dataset papers should be evaluated for lineage, annotation method, duplicate policy, capture period, feature-generation software and release version.

### 3.3 High random-split scores do not establish operational generalization
Several studies report strong within-dataset performance, while cross-domain and temporal studies document degradation or asymmetric transfer. A random split can place flows from the same hosts, campaigns, capture windows or graph nodes on both sides of the partition. Unless the grouping unit is explicit, performance should be described as within-dataset interpolation rather than external generalization.

### 3.4 Class imbalance changes the interpretation of results
Near-perfect accuracy or weighted F1 can coexist with poor minority-class recall. This is visible in benchmark studies where rare attacks are poorly detected and in extremely skewed datasets such as BoT-IoT derivatives. Comparative synthesis should prioritize macro-F1, per-class recall, MCC, PR-AUC and false-alarm rate, while retaining prevalence and support counts.

### 3.5 Explainability and uncertainty are complementary reliability tools
SHAP, permutation importance and graph explainers can help identify influential features, but they cannot independently establish causal relevance or rule out leakage. Uncertainty quantification and open-set evaluation address a different question: whether a model recognizes that an input is unfamiliar or unreliable. These methods should be synthesized as complementary evidence, not interchangeable measures.

### 3.6 Deployment claims require evidence beyond model scores
Latency, throughput, resource use, data pipeline stability, drift, calibration and false-alarm burden determine whether a flow-based IDS can operate in practice. FPGA implementation, SOC replay and single-organization anomaly prioritization provide useful but bounded evidence; they should not be generalized to arbitrary network environments.

## 4. Research gaps

| Gap ID | Evidence gap | Why it matters | Recommended future protocol |
|---|---|---|---|
| G1 | Lack of unified, leakage-aware evaluation across flow datasets | Results may reflect identifiers, capture schedules or shared hosts rather than attack behavior. | Pre-register a feature policy; document every field; fit all transforms/selectors on training data only; run row-, host-, time- and campaign-disjoint tests. |
| G2 | Limited joint temporal and cross-domain evaluation | Temporal robustness within one dataset and transfer across datasets are often tested separately. | Use forward-chaining temporal splits in source and target domains, then report a source→target transfer matrix with no target-label tuning in zero-shot tests. |
| G3 | Inconsistent dataset lineage and label-quality reporting | Derivative datasets can inherit the same capture artifacts, labels and contamination. | Publish dataset lineage graphs, flow-generation versions, label provenance, duplicate hashes, class supports and known limitations. |
| G4 | Insufficient minority-class and prevalence-aware reporting | Aggregate accuracy/weighted F1 can hide failure on rare attacks and inflate operational expectations. | Report macro-F1, per-class precision/recall, MCC, PR-AUC, FAR at a stated operating threshold, calibration and confidence intervals. |
| G5 | Feature selection and explainability are rarely tested for stability across domains | A feature can be predictive because of a benchmark artifact and fail under distribution shift. | Compare feature rankings across seeds, time periods and datasets; quantify rank stability; test removal/perturbation of identifiers and suspected proxies. |
| G6 | Limited ground-truth validation for real operational NetFlow | Unlabeled anomaly rankings are easily over-interpreted as attack detection. | Separate confirmed incidents, analyst triage, injected anomalies and unlabeled outliers; report adjudication procedure and label uncertainty. |
| G7 | Weak integration of uncertainty, calibration and drift monitoring | Closed-set metrics do not tell operators when a model is outside its competence. | Evaluate calibration, selective prediction, OoD detection, drift alarms and abstention under temporal/cross-network shift. |
| G8 | Deployment metrics and reproducibility are inconsistently reported | A high-scoring model may be too slow, memory-intensive or operationally noisy. | Report throughput, p50/p95/p99 latency, CPU/RAM/accelerator use, model size, feature extraction cost and false alarms per unit time. |
| G9 | Limited independent replication and statistical uncertainty | Single runs and derivative benchmarks can overstate confidence. | Use multiple seeds, paired tests, confidence intervals, effect sizes and independent capture sources; distinguish benchmark replication from external replication. |
| G10 | Flow-to-image / graph representations lack sufficiently controlled comparison with tabular baselines | A representation may appear stronger because it changes sampling, grouping or leakage pathways. | Compare tabular, image and graph views on identical flow IDs, labels, partitions and feature provenance; include compute cost and representation ablations. |

## 5. Candidate review questions

The following questions can guide the final review after formal screening is complete:

- **RQ1:** Which flow-feature engineering and selection strategies are used, and how stable are their benefits across datasets and attack classes?
- **RQ2:** Which dataset construction, labeling, duplication and preprocessing issues threaten the reliability of flow-based IDS evidence?
- **RQ3:** How do identifier leakage, preprocessing boundaries and data partition strategies affect reported performance?
- **RQ4:** To what extent do temporal, cross-dataset and cross-domain evaluations support generalization beyond benchmark-specific random splits?
- **RQ5:** How are explainability, uncertainty, class imbalance and deployment constraints incorporated into reliability assessment?

## 6. Proposed conceptual synthesis

The current evidence supports a conceptual chain:

**Flow provenance and label quality → feature reliability → evaluation reliability → generalization evidence → deployment readiness.**

This is a review-derived organizing framework, not a validated causal model or a new IDS algorithm. Failures upstream can invalidate downstream claims: for example, contaminated labels can distort feature rankings; identifier shortcuts can inflate random-split metrics; and weak temporal validation can overstate deployment readiness.

A parallel diagnostic layer should cut across the chain:
- provenance and lineage audit;
- identifier and proxy-feature audit;
- train-only preprocessing audit;
- row/host/time/campaign partition audit;
- class-wise and prevalence-aware metric audit;
- explanation stability and uncertainty audit;
- operational cost and drift audit.

## 7. What must be completed before final submission

1. Obtain and archive the actual search exports from Scopus and Web of Science, plus reproducible exports/search records from IEEE Xplore, ScienceDirect and SpringerLink.
2. Reconcile duplicates by DOI, title, author and related-study lineage; retain a decision log.
3. Complete title/abstract and full-text eligibility decisions for all records, with one primary exclusion reason per full-text exclusion.
4. Verify every numerical result against exact page/table/figure locations in the final version of record.
5. Complete the same-reviewer consistency pass for extraction and risk-of-bias judgments; state clearly that this is a single-author review.
6. Update PRISMA counts only from recorded database exports and screening logs.
7. Check current JNCA author guidelines and article-type requirements before final formatting.

## 8. Manuscript-ready caution

Do not describe the current candidate inventory as 26 included studies. The accurate statement at this stage is: **“The repository contains 26 distinct study records under evidence development, including provisional candidates; the final included-study set will be determined after formal database searching, deduplication and full-text eligibility assessment.”**
