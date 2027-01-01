# Study Evidence Record — Komisarek et al. (2021), Network Data Collection and Feature Processing

**Study ID:** KOMISAREK-2021-NETFLOW-FEATURES  
**Citation:** Komisarek, M., Pawlicki, M., Kozik, R., Hołubowicz, W., & Choraś, M. (2021). How to Effectively Collect and Process Network Data for Intrusion Detection? *Entropy*, 23(11), 1532. https://doi.org/10.3390/e23111532  
**Publication type:** Peer-reviewed journal article; published 18 November 2021.  
**Full text:** https://www.mdpi.com/1099-4300/23/11/1532  
**Review eligibility:** Provisional inclusion (within review date range).

## Aim and design

The study investigates (i) a reduced set of useful NetFlow features and (ii) the amount of labeled data needed to train flow-based machine-learning intrusion detectors. It evaluates four classifiers (Random Forest, AdaBoost, Naive Bayes and an artificial neural network) on five NetFlow-formatted benchmark datasets.

## Datasets and feature space

Five NetFlow datasets are used:
- NF-UNSW-NB15
- NF-BoT-IoT
- NF-CSE-CIC-IDS2018
- NF-UQ-NIDS
- NF-ToN-IoT

The paper describes 33 numeric and four text-valued parameters in the common feature schema. IPv4 source/destination addresses and source/destination ports are excluded from the feature-selection experiments because they are network-dependent and may limit portability.

## Feature selection

The authors compare three feature-selection approaches:
- Chi-square filter;
- Random Forest feature importance (Gini-based embedded ranking);
- LASSO L1 regularization.

They first remove highly correlated fields, reporting OUT_PKTS, CLIENT_TCP_FLAGS, MIN_TTL, SHORTEST_FLOW_PKT and DST_TO_SRC_SECOND_BYTES among the removed variables. Across the five datasets, the authors identify a compact set of ten features:

1. FLOW_DURATION_MILLISECONDS
2. TCP_WIN_MAX_IN
3. DURATION_OUT
4. MAX_TTL
5. L7_PROTO
6. SRC_TO_DST_AVG_THROUGHPUT
7. SHORTEST_FLOW_PKT
8. MIN_IP_PKT_LEN
9. TCP_WIN_MAX_OUT
10. OUT_BYTES

**Important internal detail:** SHORTEST_FLOW_PKT is listed among the correlated features removed earlier, but appears in the final ten-feature list. This apparent inconsistency should be resolved from the figures/data or reported as an internal reporting ambiguity; do not silently reconcile it.

## Training-data size experiment

- A 70/30 train/test division is described.
- The training data are reduced into nested subsets of increasing sizes; the paper reports a 10-fold cross-validation procedure for GridSearch hyperparameter tuning.
- Subset sizes are presented inconsistently: Algorithm 1 lists 10, 100, 500, 1,000, 2,000, 10,000, 20,000, 30,000 and N; the results narrative later lists 50 rather than 10.
- The results discussion says approximately 500 samples (250 benign and 250 attack) can produce ROC performance similar to larger subsets for the evaluated settings.
- The abstract and conclusion instead state that performance gains become limited after about 2,000 samples (1,000 normal and 1,000 infected). Preserve this discrepancy; the 500- and 2,000-sample claims are not interchangeable.
- The sampled subsets are balanced 50:50 benign/attack, which differs from natural deployment prevalence and limits direct conclusions about operational precision/FAR.

## Models and metrics

Models: Random Forest, AdaBoost, Naive Bayes and ANN.  
Metrics reported include accuracy, precision, recall, F1, balanced accuracy and Matthews correlation coefficient. GridSearch is used for hyperparameter tuning, with 10-fold cross-validation. Random Forest and AdaBoost are reported to perform strongly; Naive Bayes is weaker.

## Critical interpretation for the review

1. **Useful evidence for feature reduction.** The paper compares feature-selection methods across five NetFlow-formatted datasets and proposes a common ten-feature subset.
2. **Feature rankings are not universal.** The paper notes that feature importance varies by dataset and selection method, even though several fields recur.
3. **Identifier exclusion is a methodological strength.** Removing raw IP addresses and ports is explicitly motivated by their network dependence and limited portability.
4. **Potential feature-selection leakage remains unclear.** The reported workflow does not establish with sufficient clarity whether all feature selection/correlation analysis was fitted only on training folds after the train/test split. Mark as unclear, not confirmed leakage.
5. **Balanced subsets limit operational interpretation.** The 50:50 benign/attack sampling is useful for controlled learning-curve comparisons but does not preserve natural class prevalence.
6. **The sample-size conclusion is internally inconsistent.** The paper gives both approximately 500 samples and approximately 2,000 samples as a point beyond which larger data offer limited benefit. This must be flagged in synthesis rather than selecting one number.
7. **One compact feature list does not guarantee transfer.** Five datasets are used for feature exploration, but the reported design should not be described as a rigorous cross-dataset train-on-one/test-on-another generalization test.
8. **Temporal robustness is not established.** The paper does not report a forward-in-time evaluation protocol.

## Provisional risk-of-bias assessment

| Domain | Judgment | Evidence |
|---|---|---|
| D1 Dataset quality / labels | Some concerns | Five benchmark datasets increase breadth, but inherited dataset label quality and collection artifacts remain. |
| D2 Identifier / feature leakage | Low concern for raw endpoint IDs | IP addresses and ports are explicitly excluded; other dataset-specific artifacts (e.g., TTL/topology) remain possible. |
| D3 Preprocessing leakage | Unclear | Exact ordering of correlation analysis, feature selection and held-out split/folds is not sufficiently clear. |
| D4 Evaluation partitioning | Some concerns | 70/30 split reported; no temporal holdout and no explicit train-on-one-dataset/test-on-another design established. |
| D5 Metrics / class imbalance | Some concerns | Multiple metrics including MCC and balanced accuracy; learning-curve subsets are artificially balanced 50:50. |
| D6 Generalization / deployment | Some concerns | Multiple datasets and portable feature motivation, but no temporal or explicit cross-dataset transfer validation. |

## Source locations

- Metadata and study objectives: article front matter and Abstract.
- Dataset and common feature schema: Section 3.2.
- Feature selection methods: Section 3.3.
- Data-size protocol and 70/30 split: Section 3.4 and Algorithm 1.
- Feature correlation and top-ten list: Section 4 and Figures 2–7.
- Final feature list and discussion: Section 5, PDF page 22.
- 500-sample result: Section 4 discussion of ROC results.
- 2,000-sample conclusion: Abstract and Section 6 (Conclusions and Threats to Validity).

**Primary source:** https://doi.org/10.3390/e23111532
