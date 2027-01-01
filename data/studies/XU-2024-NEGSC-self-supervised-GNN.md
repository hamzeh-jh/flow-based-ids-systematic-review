# Xu et al. (2024) — NEGSC: Self-Supervised Graph Learning for NetFlow IDS

## Bibliographic record and version control
Renjie Xu, Guangwei Wu, Weiping Wang, Xing Gao, An He, and Zhengpeng Zhang. “Applying Self-supervised Learning to Network Intrusion Detection for Network Flows with Graph Neural Network.” *Computer Networks*, 248 (2024), 110495. DOI: 10.1016/j.comnet.2024.110495. Open full-text version: arXiv:2403.01501. Publisher record: https://www.sciencedirect.com/science/article/pii/S138912862400327X. Code: https://github.com/renj-xu/NEGSC.

The arXiv manuscript and 2024 journal article are one study, not separate evidence records. The full manuscript was inspected; bibliographic details were cross-checked against the publisher record.

## Aim and method
The study proposes NEGSC, a self-supervised graph-contrastive framework for binary and multiclass classification of network flows. Its edge-featured encoder, NEGAT, uses graph attention to aggregate flow-edge information. Source and destination IP addresses are represented as graph nodes; flow attributes such as TCP markers, protocol and byte counts are represented as edge features. NEGSC samples each center node with its direct neighbors, generates contrastive subgraphs, and combines Wasserstein distance for edge embeddings with Gromov–Wasserstein distance for graph topology.

## Datasets and sampling
Four NetFlow derivatives are evaluated: NF-BoT-IoT, NF-BoT-IoT-v2, NF-CSE-CIC-IDS2018 and NF-CSE-CIC-IDS2018-v2. The paper reports 70/30 random hold-out evaluation. It also states that data are down-sampled by grouping on the “Attack” attribute and randomly sampling from each group; due to resource limits, 3%, 10% and 5% samples are used for NF-BoT-IoT-v2, NF-CSE-CIC-IDS2018 and NF-CSE-CIC-IDS2018-v2, respectively. The paper describes maintaining class-distribution consistency.

The v1 and v2 datasets are alternate feature/release versions derived from the same underlying benchmark families, not four independent network environments. In particular, v2 expands the basic feature set from 8 to 39 and increases the number of flows. Results across v1/v2 should therefore not be interpreted as independent external validation.

## Preprocessing and evaluation
Categorical attributes are encoded numerically and StandardScaler is applied. The paper does not make sufficiently clear in the accessible methods whether the scaler is fitted only on training data after the train/test partition, or fitted on the full sampled dataset before partitioning. This is a preprocessing-leakage uncertainty, not proof of leakage. The split is random rather than temporal or source-to-target. No forward-chaining, host-disjoint, or cross-dataset transfer protocol is reported.

The experiments use Python, PyTorch and DGL on one NVIDIA GeForce RTX 4090 (24 GB). Metrics include Accuracy, Precision, Recall and F1. Binary results include 96.76% F1 on NF-CSE-CIC-IDS2018, 98.59% on NF-BoT-IoT, 97.67% on NF-CSE-CIC-IDS2018-v2, and 99.46% on NF-BoT-IoT-v2. These values are dataset- and split-specific; they are not directly comparable to results from other studies with different sampling and protocols.

For multiclass evaluation, weighted F1 is reported as 94.79% and 97.43% on NF-CSE-CIC-IDS2018 and its v2 derivative, and 82.70% and 95.15% on NF-BoT-IoT and its v2 derivative. However, class-level performance is highly uneven: several rare attack categories have zero recall/F1 in the CSE-CIC variants; Theft recall is 0.52% (F1 1.04%) on NF-BoT-IoT and 31.82% (F1 24.35%) on NF-BoT-IoT-v2. Thus weighted averages conceal failure on minority classes.

## Reliability and bias observations
1. **Identifier/topology dependence:** Source and destination IP addresses define graph nodes. The paper does not report an IP ablation, pseudonymization experiment, host-disjoint split, or test on unseen hosts. The learned graph may therefore exploit stable host identities, topology, or testbed-specific communication patterns. This is a plausible shortcut risk, not a demonstrated leak.
2. **Random flow split:** Random 70/30 partitioning can place flows from the same hosts, attack sessions, or temporally adjacent activity in both partitions. No group-wise or temporal split is reported, so independence of test observations is uncertain.
3. **Preprocessing scope:** StandardScaler fitting scope relative to the split is insufficiently explicit. Treat as unclear rather than proven preprocessing leakage.
4. **Downsampling:** Attack-stratified random sampling and further percentage sampling reduce compute, but may alter rare-event prevalence and interaction structure. The paper does not establish that the selected subgraphs preserve real deployment distributions.
5. **Class imbalance and weighted metrics:** Several minority attack classes have near-zero or zero recall while weighted F1 remains high. Macro-F1, per-class recall, MCC, PR-AUC and false-alarm rates would provide a more balanced assessment.
6. **Dataset dependence:** Four dataset files represent two benchmark lineages with v1/v2 variants, not four independent external domains. No train-on-A/test-on-B experiment is reported.
7. **Operational evidence:** Runtime complexity is analysed theoretically and a GPU configuration is stated, but no real-time throughput/latency under realistic streaming conditions or production deployment validation is reported.
8. **Interpretability:** The attention/graph embedding mechanism is not accompanied by a user-facing explanation or systematic feature-attribution analysis connecting individual predictions to network behaviors.

## Review relevance
- Feature Engineering: graph representation with flow attributes as edge features and IP endpoints as nodes.
- Dataset Quality and Bias: dependence on derived benchmark versions, downsampling, class imbalance and host identity.
- Evaluation Reliability: random flow-level holdout, unclear scaler fit scope, weighted metrics masking rare-class failures.
- Explainability: graph attention is not by itself a validated explanation method.
- Generalization and Deployment Readiness: no temporal, host-disjoint, cross-dataset, or production evaluation.

## Provisional risk-of-bias assessment (six-domain framework)
- D1 Dataset bias/label quality: **Some concerns** — inherited benchmark labels and derived v1/v2 datasets; no independent label audit in this study.
- D2 Feature/identifier leakage: **Some concerns** — IP endpoints define graph nodes; no ablation or unseen-host evaluation.
- D3 Preprocessing leakage: **Unclear** — StandardScaler fit scope is not sufficiently explicit.
- D4 Evaluation/data partitioning: **High** — random flow-level holdout without temporal, session-, or host-disjoint validation for claims of deployment generalization.
- D5 Metric/class imbalance: **High** — weighted averages coexist with zero/near-zero recall for minority attack types; limited metric suite.
- D6 Generalization/deployment: **High** — no temporal or cross-dataset transfer validation and no operational deployment test.

These judgments assess confidence in broad robustness claims; they do not establish that the authors intentionally or actually leaked labels.

## Extraction limitations
The accessible arXiv full text includes the methods, dataset tables and results tables. Values above are transcribed from those tables. Publisher metadata confirms the 2024 *Computer Networks* article. The exact scaler-fit order and any implementation details not explicitly documented remain unresolved.

## References
Xu, R., Wu, G., Wang, W., Gao, X., He, A., & Zhang, Z. (2024). Applying self-supervised learning to network intrusion detection for network flows with graph neural network. *Computer Networks*, 248, 110495. https://doi.org/10.1016/j.comnet.2024.110495
