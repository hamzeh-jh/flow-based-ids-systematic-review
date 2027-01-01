# Study Evidence Record — Awad et al. (2022), NetFlow Feature Suitability for IoT IDS

**Study ID:** AWAD-2022-NF-TON-IOT-V2  
**Citation:** Awad, M., Fraihat, S., Salameh, K., & Al Redhaei, A. (2022). Examining the Suitability of NetFlow Features in Detecting IoT Network Intrusions. *Sensors*, 22(16), 6164. https://doi.org/10.3390/s22166164  
**Publication type:** Peer-reviewed journal article; published 17 August 2022.  
**Full text:** https://www.mdpi.com/1424-8220/22/16/6164  
**Review eligibility:** Provisional inclusion (within review date range).

## Aim and design

The study evaluates whether feature importance thresholds can reduce a 43-feature NF-ToN-IoT-v2 representation while maintaining binary and multi-class intrusion-detection performance. Four conventional classifiers are evaluated: Decision Tree (DT), Random Forest (RF), XGBoost (XGB), and Naive Bayes (NB).

## Dataset and preprocessing

- Dataset: NF-ToN-IoT-v2, reported as 16,940,496 flow records and 43 features.
- Dataset class proportions reported by the paper: 63.99% attack and 36.01% benign.
- The authors report removing 131 rows containing incomplete/noisy values (missing, INF, Null) or duplicates.
- Constant/unnamed columns are removed; label/attack columns are separated according to binary or multi-class task.
- Categorical variables are encoded numerically.
- IPv4 source and destination address strings are converted to integers using a base-256 representation. Thus, raw IP fields are not removed from the feature space.
- IQR analysis identified approximately four million outlier rows. The authors retained the records rather than removing them, noting that removal would exclude three attack types; they instead applied standardization.
- Pearson correlation is used to identify highly correlated features; Random Forest importance scores guide which correlated feature is retained.
- Feature importance is computed using Random Forest, and threshold variants include fixed thresholds, median and mean importance.

## Feature selection and reported results

- **Binary classification:** 13 features selected using the mean-importance threshold; reported F1-score 1.00 and accuracy 100%.
- **Multi-class classification:** 17 features selected; reported weighted F1-score 0.98 and accuracy 98%.
- The authors report prediction-time reductions of 38% for binary and 40% for multi-class classification compared with their stated baseline.
- The four classifiers are DT, RF, XGB and NB; DT/RF generally perform strongly, while NB has markedly weaker results on several classes.
- In Table 6, Random Forest achieves MITM precision 0.59, recall 0.59 and F1 0.59. XGBoost has MITM recall 0.44; Naive Bayes recall is 0.00. This is important evidence that high aggregate accuracy can conceal poor minority-class detection.

## Critical interpretation for the review

1. **High headline scores require qualification.** Binary F1=1.00 and multi-class weighted F1=0.98 are reported on one benchmark; they do not establish temporal or cross-dataset generalization.
2. **IP-address encoding is a material shortcut risk.** Converting IPv4 addresses to integers retains endpoint identity information in a numeric form. This may allow models to learn dataset-, device-, or topology-specific associations. It is a risk requiring ablation, not proof of leakage.
3. **Class-level performance is heterogeneous.** The RF MITM F1-score is 0.59 despite a 0.98 weighted multi-class F1. The study itself attributes the weaker MITM result to low representation in the evaluated records.
4. **Feature-selection and preprocessing order need scrutiny.** The paper describes feature-importance analysis and standardization, but the exact fit/selection order relative to a held-out split is not sufficiently clear in the reported methodology. Mark this as unclear; do not claim confirmed train/test leakage.
5. **Outlier handling is a design choice, not validation of data quality.** Retaining millions of flagged outlier records avoids deleting rare attacks, but standardization does not establish that those records are valid or representative.
6. **Single-dataset evidence limits external validity.** The authors explicitly identify evaluation on other NetFlow datasets as future work.
7. **Reported record-count discrepancy needs resolution.** The paper describes NF-ToN-IoT-v2 as containing 16,940,496 records and says the dataset is used without sampling, yet the discussion of the multi-class RF result refers to 4,418,916 records. The MITM discussion cites 991 records, which also does not align transparently with the dataset-level class distribution table. Preserve this as an unresolved reporting/analysis discrepancy pending author-code/data reproduction; do not silently harmonize the counts.

## Provisional risk-of-bias assessment

| Domain | Judgment | Evidence |
|---|---|---|
| D1 Dataset quality / labels | Some concerns | Single benchmark; 131 rows removed; substantial outlier population retained; class-count/reporting discrepancy. |
| D2 Identifier / feature leakage | High concern | IPv4 source/destination addresses are converted to numeric features and retained; no reported IP-ablation experiment in the described evidence. This is a shortcut risk, not proof of target leakage. |
| D3 Preprocessing leakage | Unclear | Standardization and feature-importance selection are described, but fit/selection timing relative to the held-out evaluation split is not clearly established. |
| D4 Evaluation partitioning | Unclear | The exact split procedure and its ordering relative to feature selection/preprocessing require confirmation from the complete methods/code; no temporal or cross-dataset test is reported. |
| D5 Metrics / class imbalance | Some concerns | Precision/recall/F1 are reported per class, but weighted aggregate results mask MITM F1=0.59; natural class distribution is skewed. |
| D6 Generalization / deployment | High concern | One dataset only; no temporal or cross-dataset validation; authors identify other-dataset testing as future work. |

## Extraction cautions

- The paper's reported 100% binary performance should not be quoted without noting retained IP-address features and unresolved split/preprocessing details.
- Weighted multi-class F1 is not interchangeable with macro-F1.
- The reported 13/17 feature counts are study-specific and should not be presented as a universal optimal NetFlow feature set.
- The discrepancy between 16.94 million and 4.42 million records, and the MITM count, must be tracked rather than guessed.
- The 2022 study uses NF-ToN-IoT-v2; do not conflate it with NF-ToN-IoT or other versions.

## Source locations

- Dataset size, class distribution and feature inventory: Sections 1–2, Tables 1–2.
- Cleaning, encoding, IQR and standardization: Section 3.1.
- Correlation and feature importance: Sections 3.2–4.
- Binary and multi-class feature counts and overall results: Tables 5–7.
- Class-wise results including MITM: Table 6, PDF page 15.
- MITM explanation and record-count statement: Results discussion, PDF page 15.
- Limitations/future work: Conclusion, final page.

**Primary source:** https://doi.org/10.3390/s22166164
