# Comparative Evidence Matrix — Core Flow-IDS Studies

**Status:** Living evidence synthesis; not the final systematic-review results.  
**Review cut-off:** 30 December 2026.

| Study | Study design / datasets | Main feature or evaluation focus | Main evidence | Principal caveat |
|---|---|---|---|---|
| Komisarek et al. (2021), *Entropy* 23(11), 1532 | Five NetFlow datasets: NF-UNSW-NB15, NF-BoT-IoT, NF-CSE-CIC-IDS2018, NF-UQ-NIDS, NF-ToN-IoT | Chi-square, RF importance, LASSO; IPs/ports excluded; common 10-feature subset | Reports compact feature set and limited gains beyond small balanced samples | Feature-selection order vs split unclear; 500 vs 2,000 sample threshold discrepancy; balanced 50:50 subsets; no temporal or explicit cross-dataset transfer test |\n| Sarhan, Layeghy & Portmann (2021), arXiv:2108.12732 | Feature analysis across UNSW-NB15, ToN-IoT, CSE-CIC-IDS2018 and NetFlow variants | Chi-square, Information Gain, correlation; feature subset size; removal of IPs, ports, IDs and timestamps | Feature ranking varies by dataset/selector; selected subsets sometimes approach full-set performance; TTL-derived features may capture dataset topology artifacts | Preprint status; random split; preprocessing/selection order not fully clear; no temporal/cross-dataset transfer |
| Ha Thanh (2026), TAN-IDS, PLOS ONE 21(4), e0346801 | Two-domain framework: UNSW-NB15 NetFlow and NF-CSE-CIC-IDS2018 | Shared 8-D NetFlow interface; in-domain, cross-domain, mixed-domain, 5% target-label fine-tuning | High in-domain macro-F1 contrasts with cross-domain degradation; some models collapse to zero attack recall; mixed training and fine-tuning often improve results | Only two datasets; binary labels; numeric ports retained; fixed random splits; single runs/no CIs |
| Schraven, Windmann & Niggemann (2026), ICISSP, DOI 10.5220/0014463900004061 | MAWILab v1.1-derived multi-year real backbone traffic | Time-respecting evaluation, long-horizon temporal drift, nAUT | Models degrade on future years; 2–3 year training windows offer a useful benchmark-specific trade-off | Inherited MAWILab label uncertainty; binary framing; one underlying annotation ecosystem; verify pipeline details for feature leakage |\n| Awad et al. (2022), *Sensors* 22(16), 6164 | NF-ToN-IoT-v2, 16.94M reported flows | RF feature importance, Pearson correlation, IQR, 13 binary / 17 multiclass features | Reported binary F1=1.00 and weighted multiclass F1=0.98; RF MITM F1=0.59 | IPv4 addresses retained as integer features; preprocessing/split order unclear; record-count inconsistency (16.94M vs 4.42M); no cross-dataset/temporal validation |


| Engelen, Rimmer & Joosen (2021), IEEE SPW | CICIDS2017 PCAP-to-flow pipeline; original CICFlowMeter and corrected regenerated version | Flow construction, TCP termination, feature extraction, attack simulation, labeling validity | TCP appendices reported as 25.9% of dataset; >20% of traces reconstructed or relabeled; >25% meaningless artefact flows (some classes ~50%); corrections materially alter benchmark results | Deep audit of one controlled benchmark; supplementary documentation is same study; corrected data does not remove testbed limitations or establish production generalization |
| Liu et al. (2022), IEEE CNS | CIC-IDS-2017 and CSE-CIC-IDS-2018; corrected regenerated releases | Dataset lifecycle audit: attack orchestration, feature generation, documentation, labeling; reverse-engineered ground truth | Reports errors across both datasets and experiments showing benchmark outcomes are affected; publishes corrected datasets and labeling logic | Expanded follow-on work overlaps Engelen et al. (2021) on CICIDS2017; exact metric deltas and experiment details await proceedings full-text verification; not independent replication of shared findings |
| Medina-Arco et al. (2024), *Sensors* 24(2), 479 | Real ISP UGR’16 NetFlow; feature-as-a-counter representation; Kitsune/KitNET | Two-stage incremental search for a clean training window and temporal subset under hidden-anomaly contamination | Finds hidden botnet-like traffic in nominal training data; including May reduces reported botnet recall to 1% in the tabulated scenario; detects suspicious May activity and June labeling issues | Single benchmark/model; test-set-guided window selection may cause selection optimism; anomaly flags are not ground-truth confirmation; not yet validated on other real datasets |
| Camacho & Rodríguez-Gómez (2025), *Data* 10(3), 33 | Four controlled variants of real-ISP UGR’16 NetFlow; FaaC one-minute observations (134 features); MSNM and OCSVM | Training-period selection, anonymization, uni-/bidirectional parsing, feature diagnostics, label inspection | Excluding contaminated June training observations improves NERISBOTNET detection; flow direction has attack-specific effects; identifies likely mislabeled test background via raw-flow inspection | Extended version of NOMS 2023 work, not independent; FaaC window-level anomaly detection (not per-flow supervised classification); one ISP dataset; exact AUC values should be transcribed from figures/tables before numeric synthesis |
| Layeghy & Portmann (2023), *Computers & Electrical Engineering* 108, 108692 | Four common-format NetFlow datasets: NFv2-UNSW-NB15, NFv2-CIC-2018, NFv2-ToN-IoT, NFv2-BoT-IoT; journal abstract reports eight models | Domain-specific vs source-to-target cross-domain evaluation; SHAP interpretation of feature–label associations | No model generalizes across all dataset combinations; transfer is asymmetric; publisher abstract reports unsupervised methods perform better overall in the tested scenarios | Detailed preprint reports seven models while journal abstract reports eight; preprint-only decay figures (56.28% supervised, 28.33% unsupervised) require confirmation against final journal tables; not temporal evaluation; benchmark-label validity not independently audited |

8. **Ground-truth and flow-construction defects can invalidate feature evidence upstream.** Engelen et al. identify TCP appendix artefacts, direction-dependent labeling errors, and attempted/empty attack flows in the original CICIDS2017 pipeline; distinguish their separate reported quantities and check dataset/tool versions before applying the findings to derivatives.\n\n## Cross-study synthesis

1. **Feature utility is contextual.** Komisarek et al. identify a compact ten-feature subset across five NetFlow datasets, but also report inconsistent sample-size thresholds (about 500 versus 2,000) and an apparent inconsistency in the final feature list. These details should be treated as reporting uncertainty, not harmonized by assumption.  The Sarhan study indicates that feature rankings and useful subset sizes vary by dataset and selector; a universal feature ranking should not be assumed.
2. **Dataset reliability and deployment validity are coupled.** Dataset-specific artifacts (e.g., TTL/topology dependence) can produce apparently strong results without proving robust detection behavior.
3. **Random in-dataset testing is insufficient for deployment claims.** TAN-IDS shows marked cross-dataset performance degradation despite high in-dataset scores.
4. **Temporal drift is a distinct generalization axis.** MAWIFlow evaluates future-time performance, which is not interchangeable with cross-dataset transfer.
5. **Mitigation strategies require careful interpretation.** Mixed-domain training and limited-label fine-tuning can help, but benefits depend on model and transfer direction; temporal training-window recommendations are benchmark-specific.
6. **Feature-selection results can be inflated by identifier shortcuts.** Awad et al. retain IPv4 addresses after integer conversion; until IP-ablation and leakage-safe split experiments are available, their near-perfect aggregate scores should be interpreted cautiously.\n7. **Reporting quality affects confidence.** Single-run experiments without uncertainty estimates and unclear preprocessing order should be treated as evidence limitations, not automatically as proven leakage.

7. **Cross-domain evidence exposes hidden benchmark dependence.** Layeghy and Portmann compare source-to-target NetFlow evaluation and report asymmetric transfer; the detailed preprint's numerical decay values remain provisional until reconciled with the eight-model journal version.

## Evidence boundaries

- Do not compare accuracy/F1 values across studies as if tasks, labels, datasets, and splits were identical.
- Do not combine binary anomaly detection and multi-class attack-family classification without separate strata.
- Do not count the 2025 arXiv and 2026 proceedings versions of MAWIFlow twice.
- The 2024 Sarhan *Feature extraction for machine learning-based intrusion detection in IoT networks* journal article (DOI 10.1016/j.dcan.2022.08.012) is retracted and excluded from the valid evidence synthesis; see `docs/retraction_and_version_control_log.md`.
- The 2021 Sarhan *Feature Analysis* preprint (arXiv:2108.12732) is a separate bibliographic record and must be assessed independently.

## Study records

- `data/studies/KOMISAREK-2021-netflow-feature-processing.md`\n- `data/studies/SARHAN-2021-feature-analysis.md`
- `data/studies/SARHAN-2022-standard-features-shap.md`
- `data/studies/HATHANH-2026-TANIDS.md`
- `data/studies/SCHRAVEN-2026-MAWIFLOW.md`\n- `data/studies/AWAD-2022-nf-ton-iot-v2.md`
- `data/studies/LAYEGHY-2023-explainable-cross-domain.md`\n- `data/studies/ENGELEN-2021-CICIDS2017-dataset-audit.md`
- `data/studies/LIU-2022-error-prevalence-CIC-datasets.md`
- `data/studies/MEDINA-ARCO-2024-UGR16-contamination.md`
- `data/studies/CAMACHO-2025-UGR16-data-quality-variants.md`

## Remaining work

Continue full-text verification and extraction for the remaining eligible candidate studies, then finalize the domain-wise risk-of-bias synthesis. PRISMA counts remain unassigned until full database exports and screening are complete.


| Luay et al. (2025; arXiv v3, 2026) | NF3 derivatives of UNSW-NB15, CSE-CIC-IDS2018, ToN-IoT, BoT-IoT; descriptive dataset/temporal analysis | Adds flow start/end timestamps and directional IAT statistics; common NetFlow schema | Publishes four enriched datasets; reports flow-duration, IAT, per-minute traffic, categorical-field and spectrogram analyses | No predictive IDS evaluation or temporal holdout; identifiers remain in schema; labels matched via timestamp + 5-tuple; 53-feature table vs 57-field extraction discrepancy; inherits benchmark/testbed limitations |

### Additional temporal-dataset evidence — Luay et al.
The full-text extraction is stored in `data/studies/LUAY-2025-NF3-temporal-analysis.md`. NF3 adds flow timing and directional IAT summaries to four common-format benchmark derivatives. Its contribution is temporal dataset enrichment and descriptive analysis, not evidence of improved classifier performance: the authors explicitly do not train/evaluate an IDS model. The reported NF3-BoT-IoT distribution is 99.7% malicious and 0.3% benign. The paper states that labels are matched using timestamps and 5-tuples; this is label provenance, not proof that identifiers were used as predictors. IPs and ports remain in the feature schema and warrant ablation in future leakage-controlled experiments. A discrepancy between the 53 fields enumerated in the feature table and 57 fields stated for the nProbe extraction remains unresolved pending inspection of the released schema.

**Version rule:** arXiv v1–v3 are one study, not separate records. Confirm final publication status and the released feature schema during final eligibility screening.


| Xu et al. (2024), *Computer Networks* 248, 110495 | NEGSC self-supervised GNN on NF-BoT-IoT/v2 and NF-CSE-CIC-IDS2018/v2 | NEGAT edge-featured attention; IP endpoints as nodes; graph-contrastive subgraphs; Wasserstein + Gromov–Wasserstein losses | Reports high binary and weighted multiclass F1 on sampled benchmark derivatives; minority-class failures remain substantial (e.g., zero recall for several CSE-CIC attack classes; Theft F1 1.04% on NF-BoT-IoT) | Random 70/30 flow split; IP-defined nodes without host-disjoint tests/ablation; scaler-fit scope unclear; weighted metrics mask rare-class failures; v1/v2 are related derivatives, not independent domains; no temporal/cross-dataset transfer |

### Additional graph-based self-supervised evidence — Xu et al. (2024)
Full-text extraction: `data/studies/XU-2024-NEGSC-self-supervised-GNN.md`. NEGSC represents source/destination IPs as graph nodes and NetFlow records as edge attributes, then uses edge-aware attention (NEGAT) and graph-contrastive learning (NEGSC). This is relevant to feature representation and explainability, but the evaluation protocol limits generalization claims: the authors use random 70/30 flow-level holdout, do not report temporal or host-disjoint testing, and do not clearly state whether StandardScaler is fitted only on training data. IP-based graph nodes may encode stable host/testbed identity; this is a plausible shortcut risk, not proven leakage. Weighted F1 is high in some settings while several rare attack classes have zero or very low recall. The four dataset files comprise v1/v2 derivatives from two benchmark lineages, not four independent domains.



| Luay et al. (2026), *IEEE Access* 14, 66899–66913 | LSTM, 1D-CNN, Transformer on four NF3 benchmark derivatives; binary and multiclass | Adds timestamps and directional IAT statistics; removes IPs, ports and TTL; ten-flow chronological sequences; grouped permutation | Temporal inputs improve selected binary and multiclass results; e.g., NF-ToN DoS F1 improves substantially for all three architectures; permutation shows timestamps/IAT can be influential | Exact train/validation/test boundaries and sequence-overlap handling insufficiently explicit; scaler/encoder fit scope unclear; dataset-relative timestamps may encode attack schedule; no explicit source-to-target transfer matrix or prospective deployment validation; NF-BoT has ~99.7% malicious flows |

### Temporal feature efficacy evidence — Luay et al. (2026), *Time Matters*
Full-text extraction: `data/studies/LUAY-2026-TIME-MATTERS-temporal-features.md`. This is a distinct empirical paper from Luay et al.'s NF3 dataset-construction/temporal-description paper (arXiv:2503.04404), although both use the same NF3 dataset lineage. The 2026 IEEE Access study compares LSTM, 1D-CNN and Transformer models with and without timestamps and directional IAT features, and applies grouped permutation analysis. It reports task- and dataset-specific improvements, including large gains for selected multiclass classes. It removes IP addresses, ports and TTL, reducing one important family of identifier shortcuts.

The key evidence boundary is evaluation protocol: chronological ordering into ten-flow sequences is described, but the accessible full text does not clearly establish the train/validation/test time boundaries or sequence-overlap controls. Nor does it provide an explicit source-dataset-to-target-dataset transfer matrix in the reported results. Dataset-relative timestamps may encode the scheduled attack/capture windows. Thus, the paper supports the within-benchmark discriminative value of temporal fields, but should not be cited as conclusive proof of temporal generalization or cross-domain deployment readiness. NF-BoT's approximately 99.7% malicious prevalence also makes near-saturated binary scores weak evidence of balanced operational detection.



| Roponena, Poļaka & Grabis (2025), *Frontiers in Computer Science* 7, 1676362 | Real institutional NetFlow v9 from Riga Technical University; unsupervised K-means and LSTM | SoF1: 24 clustering features plus context fields; 10-minute aggregation; SoF2: 12 inputs + 2 forecast outputs; directional flow/time features | Reports 83.3% average detection of manually induced high-load anomalies by K-means; LSTM true-outlier estimates 96.42% forward vs 55.57% backward for bytes+packets; Bayesian output agreement estimates | One institution; raw data unavailable; positive anomalies mainly JMeter-induced overload; baseline unlabeled; source-IP/host dependence; time-of-day schedule specificity; Bayesian independence assumption unvalidated; no cross-network or high-rate deployment validation |

### Real institutional NetFlow workflow — Roponena et al. (2025)
Full-text extraction: `data/studies/ROPONENA-2025-real-netflow-workflow.md`. This study is important because it uses NetFlow v9 collected from multiple switches/routers in a real university network rather than a public synthetic testbed. It designs separate feature sets for K-means clustering and LSTM time-series forecasting, including 10-minute aggregation, TCP flag decomposition, time-of-day segmentation, and directional forward/backward flow analysis. The paper reports 83.3% average identification of manually induced high-load anomalies with K-means; LSTM detection estimates differ markedly by direction (96.42% forward versus 55.57% backward for bytes+packets).

The evidence must be bounded carefully: the baseline institutional traffic is unlabeled, injected anomalies are primarily server overload generated with Apache JMeter, and the authors explicitly note limited anomaly diversity. The raw dataset is not public. Source IP is used in grouping and unique-source-IP features; time-of-day partitions may encode institution-specific schedules. The proposed Bayesian reliability calculation assumes independence of the two models' correctness, which is not demonstrated for models operating on the same traffic. The 2024 IEEE conference paper is a related earlier output from the same research line and dataset; count the journal paper as the fuller study record and do not count the conference version as an independent dataset or replication.



## Public-candidate evidence extraction — batch 1 (provisional, 2027-01-01)

This batch adds publisher-verified evidence for candidates surfaced through public-web discovery. It does not replace formal database exports or establish the final PRISMA set. Exact split/preprocessing details are marked unclear where the publisher text inspected did not establish them.

### 1. Bilal et al. (2026) — hybrid feature selection for flow-based IDS
- **Data/task:** CIC-IDS-2017, CSE-CIC-IDS2018 and NF-UNSW-NB15; explicitly flow-based IDS.
- **Feature engineering:** deterministic hybrid selector fusing Mutual Information, Random Forest and XGBoost importances, with simplex search and a single threshold; compared 10 selectors with six ensemble learners.
- **Evaluation/reported evidence:** leakage-safe protocol is claimed by the authors; feature count reduced from 78 to 31 in the reported example. Throughput increases about 9–10%; p50 latency 0.44→0.40 ms and p99 1.40→1.20 ms. FPR reduction reported at 15–19%; macro-F1, AUROC, 95% CIs and paired tests reported. Also includes a 24-hour SOC replay.
- **Reliability caveat:** full publisher abstract establishes cross-dataset shift diagnosis, but detailed split boundaries and feature-selector fitting scope require full methods/table audit. Do not infer leakage-free cross-domain generalization merely from the phrase “leakage-safe protocol.”
- **DOI:** 10.1109/TDSC.2026.3664110.

### 2. Choi et al. (2025) — attack-specific NetFlow feature analysis
- **Data/task:** NF-BoT-IoT-v2 and NF-ToN-IoT-v2; explicitly NetFlow IoT datasets.
- **Feature engineering:** six filter-based feature-selection algorithms; attack-specific feature ranking rather than one global ranking; two unsupervised IDS validators (Isolation Forest and Autoencoder).
- **Reported evidence:** mean detection-accuracy improvement across attack types reported as 38.36% for Isolation Forest and 2.84% for Autoencoder.
- **Reliability caveat:** accessible publisher abstract establishes datasets and methods, but does not establish whether selector fitting and hyperparameter decisions were isolated from the test data. Preserve as unclear until complete methods are checked. The two datasets are benchmark derivatives and do not constitute independent operational networks.
- **DOI:** 10.1016/j.cose.2025.104536.

### 3. Mondragon et al. (2025) — Advanced IDS flow benchmark
- **Data/task:** benchmark of 14 network-flow datasets and seven algorithm families; each dataset is supplied with train/validation/test partitions. Macro-F1 is the main comparative metric.
- **Evaluation reliability:** study uses Friedman and Nemenyi post-hoc ranking; the reported top-ranked CFC method is not statistically distinguishable from LCCDE and NN in the cited comparison. Some methods fail to complete datasets due to resource constraints.
- **Dataset reliability observations:** authors note inconsistent preprocessing/label versions across prior work, substantial class imbalance (including extreme ratios in UNSW-NB15 and NDSec-1), and performance differences among datasets even when flow feature standards are similar. They caution that it is unclear whether erroneous or corrected CIC-IDS versions were used in some source studies.
- **Caveat:** preprocessed benchmark partitions improve reproducibility but do not themselves prove absence of temporal, host, or capture-level dependence. Dataset derivatives should not be treated as independent collection sites.
- **DOI:** 10.1007/s10489-025-06422-4.

### 4. Jablaoui et al. (2025) — CNN/GRU IoT IDS
- **Data/task:** NF-UNSW-NB15 and NF-CSE-CIC-IDS2018, binary classification; CNN, GRU and CNN-GRU compared.
- **Metrics/results:** accuracy, precision, recall, F1, FAR, AUC and processing time; CNN-GRU reports 98.60% accuracy on NF-UNSW-NB15 and 97.95% on NF-CSE-CIC-IDS2018.
- **Reliability caveat:** publisher text inspected confirms the flow datasets and reported headline results, but the exact partition protocol and scaler fitting boundary were not verified in the accessible extracted sections. Cross-dataset transfer is not established by testing separately on two datasets.
- **DOI:** 10.1186/s13638-025-02477-6.

### 5. Yang & Liu (2026) — XGA-E graph-based NetFlow anomaly detection
- **Data/task:** NF-CSE-CIC-IDS2018-v2; 10% stratified random sample, then 70:30 train/test. Flow records are represented as graph edges; source/destination IP addresses become nodes.
- **Feature/preprocessing:** source/destination ports and other redundant/missing columns are removed; categorical features are TargetEncoded on both sets; L2 normalization and StandardScaler are applied before graph construction. Edge features include TCP flags, protocol, duration, bytes and packets.
- **Metrics/results:** Macro-F1 98.81% reported for XGA-E on NF-CSE-CIC-IDS2018-v2; XGA-E-CatBoost detection rate 95.09% under 4% label pollution, with XGA-E-XGBoost at 92.79%. PGExplainer identifies influential edges/subgraphs.
- **Risk-of-bias signal:** applying TargetEncoder “on both sets” and fitting normalization/StandardScaler without a clearly stated train-only fit boundary raises a material preprocessing-leakage concern. Graph construction using IP nodes may also allow host identity/topology overlap across the random split. These are concerns requiring code/protocol verification, not proof that reported scores are invalid.
- **DOI:** 10.1186/s42400-025-00487-x.

### 6. Talpini et al. (2024) — uncertainty quantification and OoD detection
- **Data/task:** NF-ToN-IoT-v2 (43 NetFlow features) and CIC-IDS2017 (CICFlowMeter, 80 features), both explicitly per-flow. Timestamp and source/destination IP are removed; constant features are removed.
- **Evaluation:** closed-set classification and open-set/OoD scenarios; unknown classes are withheld at rates represented by 30%, 60% and 80% unknown-class scenarios. Known-class data are split 60% train, 20% validation, 20% test; standardization uses training data of known classes.
- **Contribution:** compares uncertainty methods and develops Bayesian Neural Network approach; relevant to calibration, unknown-attack recognition and reliability beyond closed-set F1.
- **Caveat:** three sparse CIC-IDS2017 classes are omitted; the benchmark setting is class-withholding rather than temporal or cross-network generalization. Do not conflate OoD detection with a demonstrated real-time zero-day deployment.
- **DOI:** 10.1007/s40860-024-00238-8.

### 7. Sarhan et al. (2022 online / 2023 issue) — federated CTI sharing
- **Data/task:** NF-UNSW-NB15-v2 and NF-BoT-IoT-v2, treated as two organizations/clients; both use common NetFlow v9 features. Three scenarios: federated, centralized and localized learning.
- **Evaluation:** each dataset split 70:30 train/test; Min-Max scaling is reported. In federated learning, each client retains its own dataset while a global server aggregates model updates.
- **Reliability contribution:** directly models non-IID cross-organization learning and compares privacy-preserving federation with centralized/local baselines.
- **Caveat:** a two-benchmark simulation is not equivalent to deployment across independently collected organizations. The inspected text does not establish whether Min-Max parameters are fitted only on training partitions; verify before final risk-of-bias rating.
- **DOI:** 10.1007/s10922-022-09691-3. Online publication 7 October 2022; issue year 2023.

### 8. Bakhtiar et al. (2026) — real organizational NetFlow anomaly prioritization
- **Data/task:** 341,061 de-duplicated real organizational flows collected 18–21 May 2026; one-minute behavioral features; compact Autoencoder; separately validated on NF-CSE-CIC-IDS2018-v3.
- **Private evaluation:** chronological split: 18–19 May training, 20 May validation/threshold calibration, 21 May unseen-day test; scaler fitted on training only. 7,082 of 123,259 unseen-day flows (5.75%) prioritized.
- **Public benchmark:** headline architecture comparison reports 91.55% accuracy, 91.02% recall and 91.48% F1 across three seeds. However, the P92.5 threshold was initially selected after inspecting labeled test results, and 2,570 rows overlapped with a later fixed test set in the exploratory history. A post-revision row-disjoint 200,000-row confirmation was subsequently performed with predictions sealed before labels were joined; this yielded 91.46% accuracy, 61.19% precision, 85.39% recall, 71.27% F1, 7.68% FPR and ROC-AUC 0.941 across three seeds. Infiltration recall remained low (31.75–32.77%).
- **Interpretation:** private organizational scores are anomaly-prioritization outputs without comprehensive attack ground truth, not confirmed attack-detection accuracy. The public benchmark's initial threshold-selection history must be disclosed alongside the later row-disjoint confirmation.
- **DOI:** 10.1007/s44163-026-02868-8.

### 9. FPGA-based VAE (ISOCC 2025)
- **Data/task:** CIC-IDS2017 flow-based features; FPGA VAE cores target attack categories.
- **Reported metrics:** recall up to 0.97 and F1 0.884; precision trade-off is reported for DoS (0.8003 versus 0.9605 for the software comparison).
- **Caveat:** IEEE Xplore abstract and proceedings metadata verify flow-level input and conference date (15–18 October 2025); complete split, feature preprocessing and hardware measurement details remain to be extracted from the full paper. Xplore indexing date (14 January 2026) is not the conference publication date.
- **DOI:** 10.1109/ISOCC66390.2025.11329785.

### 10. BigFlow-NIDS (Data in Brief, 2026) — dataset evidence stratum
- **Data/task:** dataset paper reporting 66,935,021 NetFlow records, 55 features and 32 attack categories.
- **Synthesis role:** dataset scale, feature schema, class distribution, label provenance, duplicate handling and benchmark lineage are more relevant than treating it as a model-comparison paper.
- **Caveat:** all dataset construction, labeling and duplicate/overlap details must be checked against the full data article and released files before quantitative claims are used.
- **DOI:** 10.1016/j.dib.2026.112530.

### 11. Tserenkhuu et al. (2025) — SDN-IoT IDS with XAI feature selection
- **Status:** remains provisional. Public IEEE metadata identifies flow-based datasets and XAI feature selection, but exact dataset/feature provenance, split design, preprocessing boundaries and class-wise results have not yet been extracted from full text.
- **DOI:** 10.1109/ACCESS.2025.3595595.

## Public publisher discovery — evidence extraction batch 2 (provisional, 2027-01-02)

The following records were located through public publisher records during the access-independent discovery pass. These are provisional evidence records, not final PRISMA inclusions. Extraction is limited to publisher-visible full text/abstract and must be reconciled against the complete article and final eligibility assessment.

| Study | Flow data / task | Features and methods | Evaluation evidence | Reliability questions / limitations to audit |
|---|---|---|---|---|
| Dung (2026), “Budget-aware two-stage NetFlow intrusion detection for high-traffic critical information infrastructure under domain shift,” *International Journal of Critical Infrastructure Protection*, 54, 100876. DOI: 10.1016/j.ijcip.2026.100876. | NF-UNSW-NB15-v3 source; NF-CICIDS2018-v3 and NF-ToN-IoT-v3 targets. NetFlow source-to-target risk ranking and selective Stage-2 verification. | RiskGate-IDS: source-trained Tiny-Gate, target-aware RiskGate ranker using a small labeled target calibration set, uncertainty/risk evidence, and adaptive BudgetBank allocation over time-ordered micro-batches; XGBoost/MLP Stage-2 verifiers. | Publisher full-text preview reports direct transfer failure (zero attack recall in one source-target direction); with 0.1% target calibration and 30% Stage-2 budget, attack recall 0.904896 ± 0.000018 and F1 0.949298 ± 0.000018; streaming-like micro-batch recall 0.549752→0.904788; Spark selection-stage throughput 1.59M flows/s. | Verify calibration/test separation and whether the small target labels are disjoint from final test; inspect chronological micro-batch construction, seed count and uncertainty intervals. The paper's proposed method is deployment-oriented risk ranking, not a simple source-only classifier. Source: https://www.sciencedirect.com/science/article/abs/pii/S187454822600048X |
| Căpîlnaș, Mureșan & Coroiu (2026), “Neural Network-Based Intrusion Detection for Imbalanced NetFlow Data,” *Procedia Computer Science*, 292, 1854–1865. DOI: 10.1016/j.procs.2026.09.261. | NF-UNSW-NB15-v2; publisher reports 2.39M flows, 9 attack types and 3.98% malicious traffic; binary benign/attack classification. | Shallow neural baseline on original imbalanced data; SMOTE; class-weighted deeper regularized network with dropout, early stopping on validation AUC, feature standardization and PR-curve threshold calibration. | Publisher full text says baseline has high accuracy but poor attack recall; SMOTE improves recall at the cost of very low precision; class-weighted pipeline improves precision/recall balance, and threshold tuning further improves attack F1. Exact numerical results and split details require extraction from the tables. | Critical audit: whether scaler and SMOTE are fitted/applied only within training folds; whether threshold is selected solely on validation data; exact class counts, split strategy and per-class metrics. Source: https://www.sciencedirect.com/science/article/pii/S1877050926034149 |
| “eXplicability AI (XAI) for attack detection toward smart rural applications” (2025), *Internet of Things*, 34, 101804. DOI: 10.1016/j.iot.2025.101804. Author metadata to verify from publisher citation export. | NF-UQ-NIDS-v2; publisher full text reports more than 76M labeled NetFlow records across 21 traffic classes; IoT intrusion/anomaly detection. | Classical DT/RF and MLP/LSTM; feature-selection procedures; SHAP and LIME; resource profiling across high- and low-performance execution settings. | Publisher abstract reports classification metrics and resource measures (inference time, memory, CPU cycles, energy per batch); classical models reportedly provide strong performance at lower computational cost than deep models. Exact model scores and split details are not yet transcribed. | Verify feature-selection fit scope, split/validation protocol, dataset label lineage, exact author list, per-class imbalance and whether resource results include end-to-end flow ingestion or model-only inference. Source: https://www.sciencedirect.com/science/article/pii/S254266052500318X |

## Public publisher discovery — evidence extraction batch 3 (provisional, 2027-01-02)

| Study | Flow data / task | Representation and methods | Evaluation evidence | Reliability questions / limitations to audit |
|---|---|---|---|---|
| Wasswa, Abbass & Lynar (2025), “ResDNViT: A hybrid architecture for Netflow-based attack detection using a residual dense network and Vision Transformer,” *Expert Systems with Applications*, 282, 127504. DOI: 10.1016/j.eswa.2025.127504. | NetFlow-based IoT attack detection; CICIDS2017_improved, Bot-IoT, CICIoT2022 and N-BaIoT. | NetFlow features reshaped into 2D matrices and divided into equal-sized patches for a ViT encoder; simplified residual dense network with two residual dense blocks performs classification. | Publisher abstract reports an unseen-device experiment: train on four N-BaIoT device-use categories and test on the held-out fifth category. It reports accuracy, precision, recall and F1 but exact values were not transcribed in this pass. | Verify exact input feature list/order, matrix construction, normalization, class balance, data split and whether device categories are genuinely disjoint; distinguish cross-device generalization from cross-dataset transfer. Source: https://www.sciencedirect.com/science/article/pii/S0957417425011261 |
| Adabara et al. (2026), “Trustworthy and ethical intrusion detection for healthcare internet of medical things using reinforcement learning and governance rules,” *Scientific Reports*, 16, 25847. DOI: 10.1038/s41598-026-55707-2. | CIC-IoMT 2024 WiFi/MQTT flow-level records with 45 numeric features; CSE-CIC-IDS2018 used as an external domain-shift stress test. Random Forest flow detector, DQN triage and governance rule engine. | Flow-level feature representation; RF detector, probability/entropy state, DQN response selection and rule-based governance oversight. | Publisher full text describes a 200,000-flow RF training subset, separate DQN sampling, corrected 200,000-flow balanced external stress sample, and 24-window temporal replay transitioning from in-domain to shifted traffic. | Audit subset selection/reproducibility, train/test separation, reused scaler across source/target, label mapping, external-domain comparability and whether temporal replay windows overlap. Offline simulation is not live clinical deployment evidence. Source: https://www.nature.com/articles/s41598-026-55707-2 |
| Liu, Tang & Yang (2019), “Predicting Network Attacks with CNN by Constructing Images from NetFlow Data,” IEEE BigDataSecurity/HPSC/IDS 2019. DOI: 10.1109/BigDataSecurity-HPSC-IDS.2019.00022. | VAST 2013 challenge NetFlow data; network attack prediction. | Feature-correlation analysis and surrounding-correlation (SC) matrices encode NetFlow features as images; CNN consumes generated NetFlow images. | Author publication page reports 95.86% accuracy. Exact sample count, split design, class balance and additional metrics require full proceedings extraction. | Check whether correlation structure is estimated using all data or training only; image generation must be fit within training data where learned parameters are involved; inspect sample-level grouping, class imbalance and reproducibility. Source: https://baijianyang.netlify.app/publication/attackcnn/ |

