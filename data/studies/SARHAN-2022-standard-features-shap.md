# Study Evidence Record — Sarhan, Layeghy & Portmann (2022), Standard Feature Sets and SHAP

**Study ID:** SARHAN-2022-STANDARD-FEATURES-SHAP  
**Citation:** Sarhan, M., Layeghy, S., & Portmann, M. (2022). Evaluating Standard Feature Sets Towards Increased Generalisability and Explainability of ML-Based Network Intrusion Detection. *Big Data Research*, 30, 100359. https://doi.org/10.1016/j.bdr.2022.100359  
**Publication type:** Peer-reviewed journal article. The arXiv manuscript arXiv:2104.07183 is a preprint/version of this same work and must not be counted as a separate study.  
**Publisher page:** https://www.sciencedirect.com/science/article/pii/S2214579622000533  
**Accessible full text:** https://arxiv.org/pdf/2104.07183  
**Review eligibility:** Provisional inclusion (within review date range).

## Aim and contribution

The paper compares two common flow feature representations—43-feature NetFlow and 83-feature CICFlowMeter—across CSE-CIC-IDS2018, ToN-IoT and BoT-IoT. It also uses SHAP to inspect which features influence model decisions. Two CICFlowMeter-formatted datasets (CIC-ToN-IoT and CIC-BoT-IoT) are generated from PCAPs and made available.

## Dataset construction and label handling

- NetFlow datasets: NF-CSE-CIC-IDS2018-v2, NF-ToN-IoT-v2, NF-BoT-IoT-v2.
- CICFlowMeter datasets: CSE-CIC-IDS2018, CIC-ToN-IoT, CIC-BoT-IoT.
- CIC-ToN-IoT: 5,351,760 flows; 53.00% attack and 47.00% benign.
- CIC-BoT-IoT: 13,428,602 flows; 99.34% attack and 0.66% benign.
- Original ToN-IoT and BoT-IoT PCAPs are processed with CICFlowMeter-v4 to generate 83-feature representations.
- Ground-truth event matching uses source/destination IPs, ports and protocol to locate and label samples. These identifiers are used in dataset construction; the authors later remove endpoint IPs/ports from model inputs to avoid learning device-specific biases.
- Binary and multi-class labels are generated for the derived CIC datasets, but the main comparative classifier evaluation reported in the paper is binary.

## Models, preprocessing and evaluation

- Models: Random Forest (50 trees) and Deep Feed Forward network (three hidden layers, ten nodes each; ReLU; sigmoid output; Adam).
- Source/destination IP addresses, source/destination ports, timestamp and flow ID are dropped from model features.
- Min-max scaling is applied.
- Reported split: 70% training / 30% testing, with five cross-validation splits and mean results.
- Metrics: accuracy, F1, detection rate, false alarm rate, AUC and per-sample prediction time.
- Important distinction: despite the paper's title and motivation referring to generalisability across environments, the described experiment trains/tests within each dataset (70/30 with repeated splits). It does **not** constitute a strict cross-dataset transfer experiment in which a model is trained on dataset A and tested on dataset B.

## Main quantitative findings

### Random Forest (Table 1)

| Dataset | Accuracy | F1 | Detection rate | FAR | AUC | Prediction time |
|---|---:|---:|---:|---:|---:|---:|
| NF-CSE-CIC-IDS2018-v2 | 99.47% | 0.98 | 96.82% | 0.17% | 0.9833 | 20.98 μs |
| CSE-CIC-IDS2018 | 98.01% | 0.93 | 94.75% | 1.42% | 0.9667 | 22.39 μs |
| NF-ToN-IoT-v2 | 99.66% | 1.00 | 99.80% | 0.58% | 0.9961 | 7.57 μs |
| CIC-ToN-IoT | 99.33% | 0.99 | 99.80% | 1.22% | 0.9929 | 10.14 μs |
| NF-BoT-IoT-v2 | 100.00% | 1.00 | 100.00% | 0.25% | 0.9988 | 3.60 μs |
| CIC-BoT-IoT | 98.24% | 0.99 | 98.24% | 1.53% | 0.9836 | 7.07 μs |

### Deep Feed Forward (Table 2)

| Dataset | Accuracy | F1 | Detection rate | FAR | AUC | Prediction time |
|---|---:|---:|---:|---:|---:|---:|
| NF-CSE-CIC-IDS2018-v2 | 99.24% | 0.97 | 94.67% | 0.14% | 0.9831 | 8.23 μs |
| CSE-CIC-IDS2018 | 97.05% | 0.90 | 85.71% | 0.96% | 0.9502 | 8.31 μs |
| NF-ToN-IoT-v2 | 94.74% | 0.96 | 95.27% | 6.08% | 0.9843 | 8.12 μs |
| CIC-ToN-IoT | 93.80% | 0.94 | 92.29% | 4.49% | 0.9782 | 7.26 μs |
| NF-BoT-IoT-v2 | 99.54% | 1.00 | 99.54% | 0.20% | 0.9996 | 8.37 μs |
| CIC-BoT-IoT | 96.01% | 0.98 | 95.99% | 1.20% | 0.9907 | 9.88 μs |

The authors report generally higher F1 and lower prediction times for the 43-feature NetFlow representation than for the 83-feature CICFlowMeter representation in these within-dataset experiments. These values must not be interpreted as cross-dataset transfer scores.

## SHAP findings

- TreeSHAP is used for RF and KernelSHAP for DFF.
- NetFlow features that recur among influential features include L7_PROTO, TCP-related fields and TTL-related fields.
- For RF on NF-CSE-CIC-IDS2018-v2, TCP_WIN_MAX_OUT is highly influential; for DFF, it is also among the leading features.
- Feature influence varies substantially by dataset. The authors explicitly report wide error bars and no single universally optimal set of most influential features.
- For NetFlow, five features overlap among the top features of the deep and shallow models; for CICFlowMeter, the overlap is two.
- SHAP is used for feature attribution, not for proving causal relevance or eliminating dataset shortcuts.

## Critical interpretation for the review

1. **Common feature schemas improve comparability, not automatically transfer validity.** Evaluating a common feature set separately within several datasets is useful, but is not equivalent to train-on-A/test-on-B validation.
2. **NetFlow's lower dimensionality may help operational efficiency.** The 43-feature set is smaller than the 83-feature CICFlowMeter set, and reported per-sample inference times are often lower. This does not alone prove lower end-to-end feature extraction cost in a live network.
3. **Feature importance is dataset-dependent.** The SHAP analysis directly supports the review's argument against universal feature rankings.
4. **TTL and TCP features deserve artifact checks.** Their high SHAP influence can reflect useful protocol behavior, but may also encode testbed topology or collection environment. This paper does not establish that these features are spurious; targeted ablation and domain transfer are needed.
5. **Endpoint identifiers are removed from model inputs.** This is a methodological strength. However, they are used during ground-truth matching in dataset construction; this distinction should be stated accurately.
6. **Severe class imbalance exists in BoT-IoT.** CIC-BoT-IoT has only 0.66% benign flows, so accuracy/F1 interpretation and operational FAR need prevalence-aware caution.
7. **Repeated random splits do not establish temporal robustness.** No forward-in-time holdout is described.
8. **Preprocessing fit scope should be checked.** The paper says min-max scaling is applied, but the exact scaler-fit boundary relative to each split/fold is not sufficiently explicit in the reported text; assess as unclear rather than confirmed leakage.

## Provisional risk-of-bias assessment

| Domain | Judgment | Evidence |
|---|---|---|
| D1 Dataset quality / labels | Some concerns | Three benchmark environments and derived datasets; inherited testbed labels and extreme class imbalance in BoT-IoT. |
| D2 Identifier / feature leakage | Low concern for model inputs | IPs, ports, timestamp and flow ID are explicitly removed from classifier features; used for label matching during dataset construction. |
| D3 Preprocessing leakage | Unclear | Min-max scaling is reported; exact fit-only-on-training-fold procedure is not explicit in accessible methods text. |
| D4 Evaluation partitioning | Some concerns | 70/30 and five cross-validation splits; no strict cross-dataset transfer or temporal holdout. |
| D5 Metrics / class imbalance | Some concerns | F1, DR, FAR and AUC reported; extreme benign scarcity in BoT-IoT; macro-F1 and PR-AUC not clearly reported. |
| D6 Generalization / deployment | Some concerns | Multiple datasets and SHAP analysis are strengths; no train-on-one/test-on-another, time-forward or live deployment validation. |

## Source locations

Accessible arXiv full text (arXiv:2104.07183v2):
- Aim, datasets and common feature comparison: pp. 1–3.
- Dataset sizes and derived CIC datasets: pp. 3–5.
- Models, dropped identifiers, scaling and 70/30 split: p. 5, Section 4.1.
- RF and DFF quantitative results: pp. 5–6, Tables 1–2.
- SHAP methodology and results: pp. 7–10, Section 5 and Figures 3–4.
- Conclusions: p. 11.

**Primary DOI:** https://doi.org/10.1016/j.bdr.2022.100359
