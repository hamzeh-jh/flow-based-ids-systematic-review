# Study extraction: Camacho & Rodríguez-Gómez (2025) — UGR’16 data-quality variants

## Bibliographic record
- Authors: José Camacho and Rafael A. Rodríguez-Gómez.
- Title: “Data Quality Tools to Enhance a Network Anomaly Detection Benchmark.”
- Venue: *Data*, 10(3), 33 (2025), 25 February 2025.
- DOI: https://doi.org/10.3390/data10030033
- Status: Peer-reviewed journal article.
- Version relationship: Explicitly an extended version of “Quality In/Quality Out: Data quality more relevant than model choice in anomaly detection with the UGR’16,” NOMS 2023. Count as one research line, not two independent studies.
- Dataset: UGR’16, real ISP NetFlow.
- Public data: https://codas.ugr.es/animalicos/en/results (UGR16 Feature data; CC-BY-NC).

## Review relevance
Highly relevant to dataset quality, flow parsing, feature engineering, anonymization, temporal selection, and label reliability. The paper demonstrates that seemingly minor changes to flow processing and training-observation selection can change anomaly-detection results more than changing the model.

## Dataset and feature construction
- Original UGR’16 traffic was collected from a tier-3 ISP using NetFlow from March to June 2016 under normal operating conditions; a separate July–August period included controlled attacks.
- Feature-as-a-Counter (FaaC) representation: one-minute aggregation windows, 134 counters in the complete feature representation described in the paper.
- Pipeline: nfcapd binary records → nfdump flow CSV → FCParser feature vectors.
- The authors provide four derived feature-data variants, each with training and test data and labels.

## Four variants and controlled differences
1. **UGR’16v1:** original non-anonymized NetFlow logs for the full March–June NOC period used to generate features; resulting feature data anonymized. This is the version widely used in earlier work.
2. **UGR’16v2:** June observations removed from v1 because June training data contained real anomalies, including suspicious IRC/MIRC-related activity.
3. **UGR’16v3:** bidirectional flows from the updated DF.2 parsing, also excluding June from training.
4. **UGR’16v4:** unidirectional flows from DF.2, excluding June; designed to isolate the flow-direction choice from anonymization effects.

## Models and evaluation
- Two substantially different anomaly-detection approaches: Multivariate Statistical Network Monitoring (MSNM) and radial-basis-function one-class SVM (OCSVM).
- Evaluation uses ROC curves, TPR/FPR, and attack-type AUC on labeled test observations.
- Interpretation uses the model-agnostic U-Squared feature diagnostic, time-series inspection, boxplots, t-tests, and raw-flow inspection with nfdump.
- This is anomaly detection on FaaC time-window observations, not conventional per-flow supervised multi-class classification. Keep its results in a separate synthesis stratum.

## Main findings
1. **Training-period contamination:** including June in the reference/training data (v1) reduces the ability to detect NERISBOTNET compared with excluding June (v2). The suspicious June IRC-related activity is absorbed into the learned normal profile.
2. **Feature-level explanation:** with v1 as reference, the NERISBOTNET pattern is associated with sport_mds, dport_telnet, and dport_irc; with v2, IRC activity becomes more discriminative. Removing sport_irc and dport_irc from v2 substantially harms NERISBOTNET detection.
3. **Flow direction matters:** unidirectional flows generally perform better for DOS, while bidirectional flows perform slightly better for NERISBOTNET. The preferred representation is attack-dependent; combining both representations (268 features) improves performance in general in their experiment.
4. **Potential attack-generation artefact:** for DOS, bidirectional parsing makes TELNET activity appear associated with attacks even though the labeled DOS flows themselves use HTTP. The authors suspect TELNET activity was inadvertently introduced during dataset generation.
5. **Test-label false negatives:** the authors inspect 13 consecutive background observations with high anomaly scores in v4, identify Gopher/Finger feature deviations, inspect raw flows, and find a device subtly scanning open ports. They conclude these observations are malicious and mislabeled as normal, showing that test-label errors can invalidate ROC/AUC interpretation.
6. **Model choice is secondary in this case study:** MSNM and OCSVM show minor performance differences compared with the effects of data variant, observation selection, and flow direction.

## Risk-of-bias notes (provisional)
- Dataset construction/label quality: **High concern for specific UGR’16 periods/labels examined** — training contamination and test false negatives are identified through raw-flow inspection.
- Feature/identifier leakage: **Unclear** — the study examines feature artifacts and parsing semantics, not a standard identifier-leakage audit.
- Preprocessing leakage: **Unclear** — the paper compares data variants and observation selection; it does not establish conventional train/test preprocessing leakage.
- Evaluation/partitioning: **Some concerns** — results depend on dataset variant and labeling; the test set is also used for diagnostic interpretation, so diagnostic conclusions should not be confused with an untouched external validation.
- Metrics/class imbalance: **Some concerns** — ROC/AUC depends on reliable test labels; false negatives among background observations can distort it.
- Generalization/deployment: **Some concerns** — realistic ISP background traffic is valuable, but the experiments are tied to one ISP dataset and a particular anomaly-detection setup.

## Limitations and evidence boundaries
- Do not treat the four variants as four independent datasets or independent studies; they are controlled derivatives of the same UGR’16 source.
- Do not combine these FaaC time-window anomaly-detection results directly with per-flow supervised classification metrics.
- The paper's suspicion about TELNET activity being introduced during dataset generation is an author interpretation supported by temporal association and flow inspection; retain the cautious wording rather than asserting proven cause.
- The NOMS 2023 paper is the conference precursor of this extended 2025 article; avoid double counting.
- Dataset license is CC-BY-NC; verify terms before redistribution or commercial reuse.

## Evidence sources
- Full text: https://www.mdpi.com/2306-5729/10/3/33
- DOI: https://doi.org/10.3390/data10030033
- Dataset variants and documentation: https://codas.ugr.es/animalicos/en/results
- Repository description of variant data: https://github.com/josecamachop/UGR16_FeatureData
- Original UGR’16 paper: https://doi.org/10.1016/j.cose.2017.11.004