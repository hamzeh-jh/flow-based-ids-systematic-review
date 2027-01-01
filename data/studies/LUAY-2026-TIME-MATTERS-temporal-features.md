# Luay et al. (2026) — Time Matters: Temporal NetFlow Features for ML-Based Network Intrusion Detection

## Bibliographic record and relationship to NF3 dataset paper
Majed Luay, Siamak Layeghy, Niloufar Noorbin, Mohanad Sarhan, Gayan Kulatilleke, Nour Moustafa, and Marius Portmann. “Time Matters: Temporal NetFlow Features for ML-Based Network Intrusion Detection.” *IEEE Access*, 14 (2026), 66899–66913. DOI: 10.1109/ACCESS.2026.3688204. Published 28 April 2026. Open full text: https://www.researchgate.net/publication/404642963_Time_Matters_Temporal_NetFlow_Features_for_ML-Based_Network_Intrusion_Detection. Publisher record: https://ieeexplore.ieee.org/document/11498288/.

This is a distinct empirical study from Luay et al. (2025/2026 arXiv:2503.04404), which introduced and descriptively analysed NF3. The 2026 IEEE Access paper reuses the NF3 dataset family and tests temporal features with sequential classifiers. The two papers are related by dataset lineage, not duplicate versions of one article; count them as separate studies but do not count NF3 as independent datasets in cross-study synthesis.

## Research question and design
The paper compares sequential LSTM, one-dimensional CNN, and Transformer classifiers with and without temporal features, for binary and multiclass flow classification. It also uses grouped permutation analysis to assess the contribution of durations, timestamps, and inter-arrival-time (IAT) statistics.

## Dataset and feature construction
Four NF3 derivatives are evaluated: NF-UNSW-NB15-v3, NF-CSE-CIC-IDS2018-v3, NF-ToN-IoT-v3, and NF-BoT-IoT-v3. NF3 adds ten temporal fields to earlier feature versions: flow start/end timestamps and directional IAT statistics (minimum, maximum, mean, standard deviation in both directions). The nProbe exporter uses a two-minute active timeout and default inactive timeout; original packet timestamps are retained. Flow labels are aligned to original ground truth using protocol, source/destination IPs and ports, and timestamp overlap.

Class balance differs markedly: the paper reports approximately 5.4% malicious flows in NF-UNSW, 12.9% in NF-CIC, 39% in NF-ToN, and 99.7% in NF-BoT. These are dataset-specific inherited benchmark distributions, not representative estimates of operational prevalence.

## Preprocessing and model pipeline
Numeric features are MinMax-scaled to [0,1]. Categorical fields use one-hot encoding for the 20 most frequent values, with remaining values grouped as “Other”. Flow timestamps are shifted so the earliest start time is zero and then scaled. IP addresses, port numbers, and TTL are excluded to reduce identifier shortcuts and known dataset-specific correlations.

Flows are arranged in chronological order into fixed-length sequences of ten consecutive flows; each flow retains its own label. LSTM, 1D-CNN, and Transformer models are trained for ten epochs, batch size 16, Adam learning rate 0.0001, with early stopping based on validation loss (patience 3). The paper states that MinMax normalisation and top-20 categorical encoding are applied, but the accessible methods do not clearly specify whether fitted preprocessing parameters and category vocabularies are learned exclusively on training data.

## Evaluation protocol: important reporting gap
The article describes chronological sequence construction and validation-loss-based early stopping, but the accessible methods do not clearly document the train/validation/test partition boundaries, whether adjacent sequences can overlap across partitions, or whether evaluation uses a forward-time holdout. The abstract refers to “controlled cross-dataset conditions”; however, the reported results are organised as separate within-dataset model results, and no explicit train-on-dataset-A/test-on-dataset-B transfer matrix is presented in the accessible full text. Therefore, do not treat this paper as demonstrated cross-dataset transfer evidence or assume that chronological sequence construction itself guarantees leakage-safe temporal evaluation.

A further concern is the use of absolute timestamps shifted relative to the earliest flow in each dataset. Such timestamps may encode attack schedules and capture-session chronology. Their predictive utility is real within the tested benchmark, but the study does not establish that the same timestamp patterns transfer to unseen capture periods or operational networks. This is a potential schedule/capture shortcut, not proof of label leakage.

## Main findings
- Binary F1 gains from adding temporal features are reported as architecture- and dataset-dependent. For LSTM, gains include +3.28 percentage points on NF-ToN and +1.12 on NF-UNSW; for 1D-CNN, +3.11 on NF-ToN and +1.07 on NF-CIC; for Transformer, +2.20 on NF-ToN and +0.94 on NF-CIC. NF-BoT binary performance remains near-saturated (reported Transformer F1 99.89%), making aggregate improvement difficult to interpret under its 99.7% malicious prevalence.
- Multiclass gains can be large for particular classes: on NF-ToN, LSTM DoS F1 rises from 34.75% to 78.16%; 1D-CNN DoS from 76.83% to 98.21%, and Injection from 82.30% to 96.91%; Transformer DoS from 77.49% to 98.48% and MITM from 15.30% to 53.70%.
- On NF-CIC, examples include LSTM BruteForce F1 43.39% to 72.08%, DoS 25.70% to 51.30%, and Infiltration 4.52% to 8.71%. Gains are not universal; the Transformer Web-Attack class declines relative to baseline.
- NF-UNSW remains difficult for rare classes: Worms and Shellcode have near-zero detection; the paper notes only 158 Worms flows.
- Permutation analysis shows timestamp/IAT information can be highly influential. In NF-ToN multiclass, timestamp shuffling reduces Transformer and CNN macro-F1 to around 18% and LSTM to 11.72%. In NF-CIC, shuffling all temporal features reduces macro-F1 below 30%. In NF-BoT multiclass, timestamp permutation roughly halves performance and shuffling all temporal fields reduces scores to around 18–19%.

These values are reported by the paper and should remain stratified by dataset, task, architecture, and class. Do not pool them as a single overall gain.

## Reliability and bias observations
1. **Potential temporal schedule shortcut:** dataset-relative absolute timestamps may encode the planned attack windows/capture schedule. The study does not demonstrate transfer to future periods or new capture schedules.
2. **Partition protocol underreported:** exact train/validation/test boundaries and sequence-overlap handling are not sufficiently explicit in the accessible methods. Chronological sequence generation is not equivalent to a chronological train/test split.
3. **Preprocessing leakage uncertainty:** the fit scope for MinMax scaling and top-20 categorical vocabularies is not clearly documented. Treat as unclear, not proven leakage.
4. **Cross-dataset claim boundary:** despite abstract wording, no explicit source-to-target transfer matrix is shown in the accessible results; classify evidence as within-dataset comparative evaluation unless the authors' supplementary materials establish otherwise.
5. **Inherited labels and benchmark artifacts:** NF3 labels are mapped using protocol, endpoints, ports and timestamp overlap from source benchmark ground truth. No independent incident adjudication is reported.
6. **Severe imbalance:** NF-BoT has only about 0.3% benign flows. Near-perfect binary F1 can obscure poor benign recognition or deployment-relevant false-alert behavior; per-class results and FPR are essential.
7. **Minority attack scarcity:** NF-UNSW Worms has 158 flows and some minority classes remain near zero performance despite temporal features.
8. **Permutation interpretation:** feature shuffling supports model reliance on temporal inputs, but does not establish causal validity, robustness, or that the features encode general attack behavior rather than benchmark timing.
9. **Operational readiness:** no production-network deployment, online latency/throughput, calibration, or future-time prospective replay is demonstrated.

## Review relevance
- Feature Engineering: empirical evidence that timestamps and directional IAT statistics can improve selected within-benchmark tasks.
- Dataset Quality and Bias: attack schedule and label-matching provenance; severe benchmark imbalance.
- Evaluation Reliability: incomplete reporting of split boundaries and sequence-overlap controls; no verified cross-dataset transfer matrix.
- Explainability: grouped permutation importance provides model-reliance evidence, not instance-level explanations.
- Generalization and Deployment Readiness: no demonstrated future-time or operational transfer; timestamp reliance needs schedule-shift testing.

## Provisional risk-of-bias assessment
- D1 Dataset bias/label quality: **Some concerns** — inherited labels and benchmark-generated traffic; no independent label audit.
- D2 Feature/identifier leakage: **Some concerns** — IP/ports/TTL are removed, but dataset-relative timestamps may encode capture/attack schedule.
- D3 Preprocessing leakage: **Unclear** — fit scope for scaling and categorical encoding is not clearly stated.
- D4 Evaluation/data partitioning: **High** — exact split boundaries and sequence overlap are not sufficiently reported to substantiate temporal generalization.
- D5 Metric/class imbalance: **Some concerns** — macro-F1 and per-class F1 are reported, but NF-BoT is extremely imbalanced and some rare classes remain poorly detected.
- D6 Generalization/deployment: **High** — no explicit source-to-target transfer matrix or prospective operational validation is established by the accessible full text.

## References
Luay, M., Layeghy, S., Noorbin, N., Sarhan, M., Kulatilleke, G., Moustafa, N., & Portmann, M. (2026). Time Matters: Temporal NetFlow Features for ML-Based Network Intrusion Detection. *IEEE Access*, 14, 66899–66913. https://doi.org/10.1109/ACCESS.2026.3688204
