# Study Evidence Record — Schraven, Windmann & Niggemann (2026), MAWIFlow

**Study ID:** SCHRAVEN-2026-MAWIFLOW  
**Citation:** Schraven, J., Windmann, A., & Niggemann, O. (2026). MAWIFlow Benchmark: Realistic Flow-Based Evaluation for Network Intrusion Detection. In *Proceedings of the 12th International Conference on Information Systems Security and Privacy (ICISSP 2026)*, Vol. 1, pp. 549–556. SciTePress. DOI: https://doi.org/10.5220/0014463900004061  
**Publication type:** Conference proceedings paper (2026), not merely an arXiv preprint. The 2025 arXiv version (arXiv:2506.17041) is a prior version of the same work and must not be counted separately.  
**Publisher full text:** https://www.scitepress.org/Papers/2026/144639/144639.pdf  
**Code and benchmark:** https://github.com/TheLurps/MAWIFlow  
**Review eligibility:** Provisional inclusion; within date cut-off.

## Aim and contribution

MAWIFlow introduces a multi-year flow benchmark derived from MAWILab v1.1 and an explicitly time-respecting evaluation protocol. Its focus is long-horizon temporal robustness rather than only static benchmark accuracy.

## Data construction

- Raw source: MAWILab v1.1 backbone traffic and annotations.
- Packet captures are processed using a corrected CICFlowMeter implementation based on Engelen et al. (2021), producing flows with 92 tabular features.
- MAWILab CSV and ADMD annotations are merged to assign severity, taxonomy classes and heuristic tags.
- Unannotated flows are labeled benign.
- For the benchmark's binary task, the 76 original taxonomy classes are mapped to 12 groups; anomalous samples are stratified by taxonomy group and month, with up to 1,000 anomalies per group/month and benign/anomalous balancing without oversampling.
- The benchmark covers MAWILab flows over 2007–2024 and uses year-wise temporal evaluation. The paper emphasizes temporal ordering and avoids random shuffling across future test periods.

## Models and evaluation

- Tabular baselines include Decision Tree, Random Forest, XGBoost and Logistic Regression.
- Deep-learning baseline: CNN-BiLSTM.
- Uses forward-chaining / time-respecting training and test splits.
- Introduces a horizon-limited normalized Area Under Time (nAUT) measure, with Rolling-1y nAUT as primary score and 3-year / 5-year horizons as stress tests.
- Main conclusion: all evaluated models show temporal degradation; 2–3 year training windows provide a useful trade-off between initial performance and long-term robustness. Aggregating all historical years can dilute recency.

## Critical interpretation

1. **Strong contribution to temporal evaluation.** This is a direct example of a study where a temporally ordered test design reveals information that a random split would hide.
2. **Real traffic does not eliminate label uncertainty.** MAWILab annotations are inherited, so label quality remains a concern rather than an assumed ground truth.
3. **Binary framing limits attack-specific conclusions.** Results concern benign-versus-anomalous detection, not reliable identification of individual attack families.
4. **Feature scope remains tabular flow statistics.** It does not test payload-based or packet-image representations.
5. **Temporal robustness depends on training-window choice.** The reported 2–3 year window recommendation is benchmark-specific and should not be universalized.
6. **Benchmark sampling is stratified and capped.** The sampled benchmark is not equivalent to every raw MAWILab flow; selection rules should be preserved when comparing results.

## Provisional risk-of-bias assessment

| Domain | Judgment | Evidence |
|---|---|---|
| D1 Dataset quality / labels | Some concerns | Real backbone traces, but anomaly labels inherited from MAWILab and unannotated traffic treated as benign. |
| D2 Identifier / feature leakage | Unclear | Need full feature list and pipeline audit to establish whether identifiers or timestamp-derived fields enter model inputs. Time is central to splitting and should not be confused with a predictive feature. |
| D3 Preprocessing leakage | Low / some concerns | Strict time-respecting protocol is described; verify all preprocessing and sampling statistics are fit only on historical training data in the implementation. |
| D4 Evaluation partitioning | Low concern (design strength) | Explicit forward-chaining, year-wise temporal splits rather than random shuffling. |
| D5 Metrics / imbalance | Some concerns | nAUT adds temporal perspective; binary aggregation and balanced sampling change natural prevalence and operational interpretation. |
| D6 Generalization / deployment | Some concerns | Multi-year real backbone traces improve realism, but one underlying measurement/annotation ecosystem limits external validity. |

## Source locations to verify before final numeric synthesis

- Data pipeline and labeling: PDF pages 3–4.
- Sampling and taxonomy grouping: PDF pages 4–5.
- Temporal protocol and nAUT definitions: PDF pages 5–7.
- Results and training-window comparisons: PDF pages 7–8.
- Limitations and conclusion: final pages.

## Version and publication note

The arXiv version https://arxiv.org/abs/2506.17041 and the 2026 ICISSP proceedings paper are versions of the same study. Count once, cite the final proceedings version as the primary bibliographic record, and use the arXiv version only as an accessible preprint copy if needed.

**Publisher DOI:** https://doi.org/10.5220/0014463900004061
