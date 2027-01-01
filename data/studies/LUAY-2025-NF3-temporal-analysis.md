# Luay et al. (2025; arXiv v3, 2026) — Temporal Analysis of NetFlow Datasets for Network Intrusion Detection Systems

## Bibliographic record and version control
Majed Luay, Siamak Layeghy, Seyedehfaezeh Hosseininoorbin, Mohanad Sarhan, Nour Moustafa, and Marius Portmann. “Temporal Analysis of NetFlow Datasets for Network Intrusion Detection Systems.” arXiv:2503.04404; v1 submitted 6 March 2025, v3 dated 28 August 2026. Full text assessed: https://arxiv.org/html/2503.04404v3. Dataset resource: https://staff.itee.uq.edu.au/marius/NIDS_datasets/.

Treat v1–v3 as versions of one research work, not independent studies. The v3 HTML full text was accessible and used for this extraction. Publication status should be rechecked against the final search-date bibliographic record before journal-submission screening; the evidence below is attributed to the accessible arXiv version.

## Aim and study design
The work introduces NF3, a third iteration of four benchmark datasets converted to a common NetFlow representation and enriched with temporal fields. Its primary contribution is dataset construction and descriptive temporal analysis, not a predictive IDS benchmark comparison. The authors explicitly state that the analysis is not intended to classify or predict attack types.

## Datasets and scale
The four derivatives are NF3-UNSW-NB15, NF3-CSE-CIC-IDS2018, NF3-ToN-IoT, and NF3-BoT-IoT. Reported totals:
- NF3-UNSW-NB15: 2,365,424 flows (127,693 malicious; 2,237,731 benign).
- NF3-CSE-CIC-IDS2018: 20,115,529 flows (2,600,903 malicious; 17,514,626 benign).
- NF3-ToN-IoT: 27,520,260 flows (10,728,046 malicious; 16,792,214 benign).
- NF3-BoT-IoT: 16,933,808 flows (16,881,819 malicious; 51,989 benign).
The class distributions are highly dataset-dependent; NF3-BoT-IoT is especially imbalanced (99.7% malicious, 0.3% benign). These are counts reported by the paper, not independently recomputed.

## Feature engineering and conversion
The work retains the established common feature set and adds flow start/end timestamps plus directional inter-packet-arrival-time statistics (minimum, maximum, mean, standard deviation for source-to-destination and destination-to-source). The table describes 53 features overall (the extraction command is described as selecting 57 nProbe fields; this discrepancy should be resolved against the released schema before reproducing the feature count). The feature table also includes source/destination IP addresses and ports, protocol fields, DNS query identifiers/types and other categorical or potentially identifying attributes.

PCAPs are converted using nProbe on Ubuntu 20.04, NetFlow v9, with `--dont-reforge-time` to preserve original packet timestamps. Flows are labelled by matching timestamps and 5-tuple identifiers (source/destination IP, source/destination ports, protocol) against the original ground-truth files. This is an explicit label-assignment dependency on timestamp and endpoint identifiers; it does not by itself establish that these identifiers were used as model predictors.

## Temporal analysis
The paper analyses flow-duration distributions, directional IAT distributions, per-minute flow counts, time series for numerical and categorical fields, and spectrogram/time-frequency representations. It reports attack-class-specific temporal patterns and demonstrates spectrogram differences for selected UNSW-NB15 classes. It does not train/evaluate an IDS classifier, report predictive metrics, or conduct a temporal train/test holdout experiment. Accordingly, it supports the importance and availability of temporal descriptors, but not a claim that those descriptors improve detection performance.

## Reliability and bias observations
1. **Potential identifier shortcut:** IP addresses and ports remain in the published feature schema. The paper visualises unique IP/port counts over time, but does not report predictor ablations or leakage-controlled tests showing whether these fields encode the lab/testbed topology or attack schedule.
2. **Label provenance:** Ground truth is assigned through timestamp + 5-tuple matching. Matching tolerances, ambiguous matches, unmatched-flow handling, and label-conflict rates are not fully quantified in the accessible description; these are reproducibility and label-reliability questions, not proof of mislabelling.
3. **Feature-count discrepancy:** The table enumerates 53 fields, while the conversion paragraph states 57 extracted fields. Do not silently reconcile this discrepancy; verify the released CSV schema and code.
4. **Benchmark inheritance:** NF3 is derived from UNSW-NB15, BoT-IoT, ToN-IoT, and CSE-CIC-IDS2018. It standardises flow representation and adds temporal fields, but does not transform synthetic/testbed traffic into independent production-network evidence.
5. **Class imbalance:** NF3-BoT-IoT has only 0.3% benign flows in the reported binary distribution; aggregate metrics on this derivative would need class-sensitive reporting.
6. **Scope limitation:** No predictive model evaluation, confidence intervals, cross-dataset transfer experiment, or operational real-time validation is presented. The authors identify real-time practicality and model optimisation as future work.

## Review relevance
- Dataset Quality and Bias: label-matching provenance, inherited benchmark limitations, class imbalance, feature schema reproducibility.
- Feature Engineering: temporal flow timing and directional IAT statistics.
- Evaluation Reliability: no model evaluation; not eligible as evidence for comparative predictive performance.
- Explainability: descriptive temporal plots and spectrograms, not model-level explanations.
- Generalization and Deployment Readiness: enables future temporal studies but does not itself establish generalization or deployment readiness.

## Provisional risk-of-bias assessment (six-domain framework)
- D1 Dataset bias/label quality: **Some concerns** — labels inherited from benchmark ground truth and matched through timestamp/5-tuple; match-quality statistics are not sufficiently reported here.
- D2 Feature/identifier leakage: **Some concerns** — identifiers remain in schema, but predictor use and leakage are not established.
- D3 Preprocessing leakage: **Unclear** — no predictive train/test pipeline is evaluated.
- D4 Evaluation/data partitioning: **Unclear** — no classifier evaluation or partition protocol.
- D5 Metric/class imbalance: **Some concerns** — severe class imbalance in NF3-BoT-IoT; no predictive metric evaluation.
- D6 Generalization/deployment: **High** for claims of demonstrated deployment readiness, because no operational or predictive transfer validation is performed. This judgment concerns scope of evidence, not an allegation of flawed dataset construction.

## Extraction limitations
Full text was accessible. Exact values above are transcribed from the paper's tables. The 53-versus-57 feature discrepancy is retained as unresolved. The arXiv version and dataset release must be version-checked during final eligibility screening.

## References
Luay, M., Layeghy, S., Hosseininoorbin, S., Sarhan, M., Moustafa, N., & Portmann, M. (2025/2026 version history). Temporal Analysis of NetFlow Datasets for Network Intrusion Detection Systems. arXiv:2503.04404v3. https://arxiv.org/html/2503.04404v3
