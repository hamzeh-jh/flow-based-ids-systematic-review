# Study Evidence Record — Sarhan et al. (2021)

**Study ID:** SARHAN-2021-FEATURE-ANALYSIS  
**Title:** Feature Analysis for Machine Learning-based IoT Intrusion Detection  
**Authors:** Mohanad Sarhan, Siamak Layeghy, Marius Portmann  
**Date/version:** arXiv preprint, 29 August 2021  
**Primary source:** https://arxiv.org/abs/2108.12732  
**Full-text status:** HTML full text inspected (arXiv).  
**Publication status:** Preprint in this record; do not label peer-reviewed without locating a peer-reviewed version and matching its experiments.

## Relevance and design

- **Review relevance:** Directly relevant to feature selection and flow-feature reliability; includes both original flow datasets and NetFlow variants.
- **Datasets:** UNSW-NB15, NF-UNSW-NB15, ToN-IoT, NF-ToN-IoT, CSE-CIC-IDS2018, NF-CSE-CIC-IDS2018.
- **Dataset construction noted by authors:** The three NF datasets are PCAP-derived using nProbe; each is described as having eight NetFlow features.
- **Classifiers:** Deep Feed Forward neural network (three hidden layers, ten nodes per layer, ReLU, 20% dropout, sigmoid output) and Random Forest (50 trees).
- **Feature selection:** Chi-square, Information Gain, and Pearson correlation. Feature subsets are built incrementally from the highest-ranked feature; the paper evaluates subsets up to 15 features.
- **Identifier handling:** Flow IDs, timestamps, source/destination IP addresses, and port numbers are removed. Non-numeric features are label-encoded; Min-Max scaling is applied.
- **Partitioning:** 70/30 train/test split; stratified five-fold cross-validation is also reported. The exact nesting/order of feature ranking, scaling, cross-validation and hold-out splitting is not sufficiently explicit in the accessible methodology to certify leakage-free preprocessing.
- **Metrics:** Accuracy, AUC, F1, detection rate/recall, false alarm rate, and per-sample prediction time.

## Quantitative evidence transcribed from tables

| Dataset / model | Full feature set | Selected subset | Key reported comparison |
|---|---:|---:|---|
| UNSW-NB15 / DFF | 35 features; Accuracy 96.93%, AUC 0.9890, F1 0.76 | Chi-square 7 features; Accuracy 96.63%, AUC 0.9843, F1 0.74 | Smaller subset is close to full-set performance. |
| UNSW-NB15 / RF | 35 features; Accuracy 99.27%, AUC 0.9580, F1 0.92 | Information Gain 7 features; Accuracy 98.62%, AUC 0.9800, F1 0.87 | AUC rises in selected subset while accuracy/F1 fall; metrics should not be conflated. |
| NF-UNSW-NB15 / DFF | 8 features; Accuracy 90.92%, AUC 0.9574, F1 0.57 | Chi-square 7 features; Accuracy 94.99%, AUC 0.9500, F1 0.65 | Accuracy/F1 improve, AUC declines slightly. |
| NF-UNSW-NB15 / RF | 8 features; Accuracy 98.50%, AUC 0.9622, F1 0.85 | Information Gain 3 features; Accuracy 98.00%, AUC 0.9814, F1 0.81 | AUC improves, accuracy/F1 decline. |
| CSE-CIC-IDS2018 / RF | 77 features; Accuracy 98.01%, AUC 0.9668, F1 0.93 | Chi-square 3 features; Accuracy 98.36%, AUC 0.9654, F1 0.94 | Similar performance with three features. |
| NF-CSE-CIC-IDS2018 / RF | 8 features; Accuracy 95.51%, AUC 0.9512, F1 0.84 | Chi-square 6 features; Accuracy 95.51%, AUC 0.9512, F1 0.84 | Reported metrics identical at six features. |

**Important transcription caution:** The accessible extracted text contains table layout irregularities around the ToN-IoT rows. Do not import those rows into the final quantitative synthesis until checked visually against the source PDF/table.

## Critical findings for this review

1. **Feature rankings are dataset- and selector-dependent.** The paper reports no stable universal ranking across datasets and feature-selection methods.
2. **A small subset can sometimes approach the full feature set**, reducing feature extraction, storage and inference costs; this is conditional, not a universal rule.
3. **TTL features are a major reliability warning.** In UNSW-NB15, TTL-derived features (sttl, dttl, ct_state_ttl) rank highly and a single TTL feature yields unexpectedly strong predictive performance. The authors hypothesize this may reflect testbed topology/placement of attack and victim nodes and recommend removing these features for reliable evaluation.
4. **The paper itself warns about dataset-generation artifacts.** This supports the review's argument that high predictive performance can reflect dataset construction rather than robust attack behavior.
5. **NetFlow conversion reduces the feature space to eight fields** in the NF variants described here; performance differs from the original richer flow formats.

## Preliminary risk-of-bias assessment (not a final score)

| Domain | Judgment | Evidence / rationale |
|---|---|---|
| D1 Dataset quality and labels | Some concerns | Synthetic/testbed datasets; the authors identify potential topology-related TTL artifacts. |
| D2 Identifier/feature leakage | Low for explicit identifiers; some concerns for proxy features | Flow ID, timestamps, IPs and ports are removed; TTL may act as a dataset-specific proxy or hidden label. |
| D3 Preprocessing leakage | Unclear | Method section states feature ranking on the complete feature set and later reports a 70/30 split; exact fit scope/order is not explicit enough to conclude leakage occurred or was prevented. |
| D4 Partitioning/evaluation | Some concerns | Random 70/30 split and stratified CV reported; no temporal or cross-dataset train-test transfer experiment in this study. |
| D5 Metrics/class imbalance | Some concerns | Multiple metrics reported, including AUC and FAR; macro-F1/per-class results and confidence intervals are not evident in the extracted methodology. |
| D6 Generalization/deployment | High concerns | Synthetic datasets and no temporal/cross-dataset deployment evaluation; conclusions are conditional on benchmark design. |

**Interpretation safeguard:** Unclear reporting is not proof of data leakage. TTL is a documented dataset-specific predictive artifact risk, not proof that the authors intentionally leaked labels.

## Study-level limitations for synthesis

- No temporal holdout or explicit train-on-one-dataset/test-on-another evaluation.
- The 70/30 split is described, but detailed split grouping and preprocessing-fit order require clarification.
- Performance can vary substantially across dataset, feature-selection method and classifier.
- The study's strong TTL finding is dataset-specific and should not be generalized to real networks without external validation.
- Preprint status must be distinguished from peer-reviewed journal evidence.

## Source locations to verify in PDF before final submission

- Dataset descriptions and NF conversion: Section 3.
- Feature selection, identifier removal, normalization, split: Section 4.
- TTL artifact discussion: Section 5.1, especially discussion around Figure 2.
- Full metrics: Tables 5, 7 and 9 (verify table numbering/layout in the final PDF).

## Source and version-integrity correction

- Preprint full text: https://arxiv.org/html/2108.12732
- **Do not conflate with** Sarhan et al., “Feature extraction for machine learning-based intrusion detection in IoT networks,” arXiv:2108.12722 / Digital Communications and Networks 10(1), 205–216 (2024), DOI: https://doi.org/10.1016/j.dcan.2022.08.012. These are distinct records with different arXiv identifiers, titles, author lists and experimental emphases.
- The 2024 journal article page currently explicitly marks that article as **retracted**. It is therefore excluded from the review's evidential synthesis and must not be used to support performance claims. Keep a separate retraction log entry for transparency. Source: https://journal.hep.com.cn/dcn/EN/10.1016/j.dcan.2022.08.012
- This 2021 Feature Analysis preprint is not thereby retracted; assess its own publication history independently. Do not infer its peer-review status from the 2024 paper.
