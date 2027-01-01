# Study Evidence Record — Ha Thanh (2026), TAN-IDS

**Study ID:** HATHANH-2026-TANIDS  
**Citation:** Ha Thanh, D. (2026). A transfer-aware, deployment-oriented evaluation framework for NetFlow-based intrusion detection systems (TAN-IDS). *PLOS ONE*, 21(4), e0346801. https://doi.org/10.1371/journal.pone.0346801  
**Publication:** Peer-reviewed journal article; published 8 April 2026.  
**Full text:** https://pmc.ncbi.nlm.nih.gov/articles/PMC13061228/  
**Review eligibility:** Provisional inclusion (within 2019–30 Dec 2026 cut-off).

## Study aim and design

TAN-IDS is an evaluation framework, not a new intrusion-detection algorithm. It studies whether a consistent compact NetFlow representation can support meaningful evaluation under dataset shift. It formalizes four scenarios: in-dataset testing, direct cross-dataset transfer, mixed-domain training, and target-domain fine-tuning with limited labels.

## Data and feature representation

- Datasets: UNSW-NB15 (NetFlow representation) and NF-CSE-CIC-IDS2018.
- Post-processing sample sizes (Table 4):
  - UNSW-NB15: 2,539,739 flows; 2,218,456 benign and 321,283 attack (12.65% attack).
  - NF-CSE-CIC-IDS2018: 8,392,401 flows; 7,373,198 benign and 1,019,203 attack (12.14% attack).
- Common 8-dimensional feature interface (Table 5): flow_duration, pkt_total, byte_total, src_port, dst_port, proto, tcp_flags, packets_per_sec.
- Duration is converted to milliseconds; forward/backward packet and byte counts are summed for CIC; protocol and flags are deterministically encoded.
- Raw IP addresses are excluded. Ports remain numeric bounded features.
- StandardScaler is fitted on training data only and applied unchanged to validation/test data.
- Incomplete/corrupted flows are removed; attack categories are collapsed into a binary attack class to avoid incompatible taxonomies across datasets.

## Evaluation protocol

- Each dataset is split 70% train / 15% validation / 15% test using stratified random splitting and a fixed seed.
- Cross-dataset directions: UNSW→CIC and CIC→UNSW.
- Fine-tuning uses 5% labeled target-domain training samples, stratified by binary label.
- Mixed-domain training concatenates the two datasets at their natural sample proportions. The authors explicitly note that the larger CIC dataset dominates this mixture.
- Models: Random Forest (200 trees), XGBoost, MLP, and lightweight Transformer.
- Metrics: accuracy, attack precision, attack recall, macro-F1 and confusion matrices. No dataset-specific imbalance remedy is applied.

## Quantitative results (tables 7–10)

### In-dataset results

The in-dataset macro-F1 values are high (approximately 0.967–0.986 across reported models and datasets). For example:
- RF on UNSW: macro-F1 0.9863; attack recall 0.9735.
- RF on CIC: macro-F1 0.9803; attack recall 0.9480.

### Direct cross-dataset results

Performance drops sharply and asymmetrically:
- MLP UNSW→CIC: macro-F1 0.6587; attack recall 0.2955.
- MLP CIC→UNSW: macro-F1 0.7130; attack recall 0.3103.
- RF CIC→UNSW: attack precision and recall both 0.0000 (benign-class collapse).
- XGBoost CIC→UNSW: attack recall 0.0035.
- FlowTransformer UNSW→CIC: macro-F1 0.4955; attack recall 0.8441, illustrating that aggregate metrics and recall can tell different stories.

### Mixed-domain and fine-tuning results

- Mixed-domain RF achieved macro-F1 0.9863 on UNSW and 0.9802 on CIC (Table 9).
- With 5% target labels, RF fine-tuning achieved macro-F1 0.9809 / attack recall 0.9453 for UNSW→CIC, and macro-F1 0.9822 / recall 0.9662 for CIC→UNSW (Table 10).
- Fine-tuning was not uniformly successful: MLP CIC→UNSW yielded macro-F1 0.6511 and attack recall 0.3055. Therefore, do not summarize the study as showing that 5% fine-tuning always restores performance.

## Critical interpretation for the review

1. **In-dataset scores can conceal deployment failure.** Macro-F1 near 0.98 under random in-dataset splits coexists with severe cross-domain degradation and even zero attack recall for some models.
2. **Feature-space harmonization matters.** A shared 8-feature interface enables cross-dataset tests that would otherwise be confounded by incompatible native schemas.
3. **Ports are retained.** The study removes raw IP addresses but treats source/destination ports as bounded numeric variables. This deserves an ablation or sensitivity test in future studies because ports can encode dataset- or service-specific shortcuts.
4. **Binary label harmonization trades detail for comparability.** It improves cross-dataset label consistency but cannot establish multi-class attack-family generalization.
5. **Natural-proportion mixed training is dominated by the larger CIC dataset.** This may influence the observed mixed-domain gains; domain-balanced alternatives are not the only possible interpretation.
6. **Temporal robustness is not tested.** Random stratified splits do not answer whether performance persists on future traffic.
7. **Statistical uncertainty is not quantified.** The paper reports single experimental runs with fixed random seeds and no confidence intervals or significance tests.

## Provisional risk-of-bias assessment

| Domain | Judgment | Evidence |
|---|---|---|
| D1 Dataset quality / labels | Some concerns | Two public benchmarks with distinct collection and labeling procedures; corrupted/incomplete flow removal; binary label mapping simplifies taxonomy. |
| D2 Identifier / feature leakage | Some concerns | Raw IPs excluded, but numeric ports retained; potential dataset/service shortcut requires ablation. |
| D3 Preprocessing leakage | Low for scaling | Explicitly states scaler fitted on training split only. |
| D4 Evaluation partitioning | Some concerns | Stratified random 70/15/15 splits; no temporal holdout. Cross-dataset testing is a strength. |
| D5 Metrics / imbalance | Some concerns | Macro-F1 and attack recall included; no dataset-specific imbalance handling; single-run reporting. |
| D6 Generalization / deployment | Some concerns | Direct transfer and adaptation evaluated, but only two datasets and no real operational deployment or temporal test. |

## Limitations and extraction cautions

- The paper is binary, so its findings should not be interpreted as evidence of attack-family classification.
- Two datasets only; external validity remains limited.
- Single runs, no confidence intervals or statistical significance testing.
- 5% fine-tuning results are model- and direction-dependent.
- Do not equate the study's proposed framework with a validated production IDS.

## Source locations

- Publication metadata: front matter, page 1.
- Feature mapping and dataset sizes: Tables 4–5, PDF pages 14–15.
- Split and scenarios: Section 4.2, PDF pages 15–16.
- Model configuration and metrics: Tables 6, PDF pages 16–17.
- In-dataset and cross-dataset results: Tables 7–8, PDF pages 19–20.
- Mixed-domain and fine-tuning: Tables 9–10, PDF pages 22–23.
- Single-run limitation: Threats to validity, PDF page 26 (see full-text discussion).

**Primary source:** https://doi.org/10.1371/journal.pone.0346801
