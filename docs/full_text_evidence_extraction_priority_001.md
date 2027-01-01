# Full-text evidence extraction — priority set 001

Date: 2027-01-02  
Status: preliminary extraction from accessible publisher full text, open-access PDFs and publisher abstracts. This is not a completed full-text review of every eligible record. Page/table locators should be finalized against downloaded PDFs before manuscript submission.

## 1. Korium et al. (2024) — IoV intrusion detection
**DOI:** 10.1016/j.adhoc.2023.103330  
**Source:** https://www.sciencedirect.com/science/article/pii/S1570870523002500/pdf

- **Representation/datasets:** CIC-IDS-2017, CSE-CIC-IDS-2018 and CIC-DDoS-2019; approximately 80 CICFlowMeter-derived features (V3 for CIC-IDS-2017/CSE-CIC-IDS-2018; V4 for CIC-DDoS-2019). This is flow-feature-derived CIC data, not native NetFlow/IPFIX export. Keep in a CICFlowMeter/flow-derived stratum.
- **Preprocessing:** LabelEncoder; min-max scaling for CIC-IDS-2017 and CSE-CIC-IDS-2018; Z-score for CIC-DDoS-2019 and merged data. CIC-DDoS-2019 and merged dataset randomly downsampled to 5% and 7%.
- **Split/evaluation:** single unbundled datasets divided 80/20 with scikit-learn. Feature selection is described after preprocessing and after the split in the text/flow diagram, but exact fitting boundary for all transformations should be confirmed. RF regressor selects features; SMOTE or SMOTE-ENN applied depending on dataset; Hyperopt/TPE tunes models.
- **Identifier leakage:** authors explicitly remove Flow ID, Source IP, Timestamp, Destination IP and SimilarHTTP as deceptive/non-invariant features. However, the reported top-feature table still lists Flow ID for CIC-IDS-2017 (importance 0.025501), creating an internal reporting/implementation ambiguity that must be checked against the actual selected feature list.
- **Results:** merged dataset reported accuracy around 0.998 and average F1 around 0.998 for RF/XGBoost/CatBoost/LightGBM. These unusually high results should not be read as cross-network transfer: the merged dataset is randomly sampled and then randomly split; no temporal or host-disjoint test is established in the retrieved methods.
- **Risk-of-bias notes:** Some concerns for random record split and unclear transformation/feature-selection fitting boundaries; identifier policy inconsistent in reporting; class-wise results are available but class imbalance and synthetic resampling affect interpretation. Do not label this proven leakage.
- **Extraction action:** retain as flow-feature-derived empirical study; verify exact feature matrix and model-specific splits from full PDF before using performance values.

## 2. Lee, Jung & Lee (2027) — topology-aware flow graph anomaly detection
**DOI:** 10.1016/j.comnet.2026.112940  
**Source:** https://www.sciencedirect.com/science/article/pii/S1389128626009527

- **Representation:** explicit flow-level communication graphs using IP-pair flow statistics/metadata; no payload inspection. Graph edges correspond to network flows.
- **Evaluation scope:** six datasets/eight conditions across enterprise, cloud, industrial IoT, testbed, encrypted DoH tunneling and C2 over TLS/QUIC. Six unsupervised baselines are compared.
- **Key reliability contribution:** a benign-vs-benign capture-origin control detects a strong dataset-origin confound in cross-corpus DoH evaluation (origin AUC 0.942). The authors consequently treat the same-origin DoH setup as primary evidence; same-origin ROC-AUC is 0.797. This is a particularly useful example of testing whether a model detects attacks or merely corpus origin.
- **Reported headline results:** mean ROC-AUC 0.986 on general benchmarks and 0.936 on encrypted conditions; mean cross-domain ROC-AUC 0.911, versus 0.415–0.609 for six baselines; under 18 ms per two-minute CPU window. Cross-domain mean loss described as 3.0% relative without target recalibration.
- **Partition detail available in publisher text:** DoH Setup 2 uses temporally separated Jeřábek benign periods, but class and capture origin are confounded; Setup 3 trains/tests within DoHBrw with chronological two-minute windows and boundary windows removed, reducing that confound. This design should be described accurately rather than quoting the higher Setup 2 score as attack-detection evidence.
- **Risk-of-bias notes:** comparatively strong domain-shift and origin-confound controls. Still inspect dataset-level split details, graph node/edge identifier handling, and whether other benchmark tests are temporally or randomly partitioned. Do not generalize the DoH-specific origin confound to every dataset.
- **Extraction action:** high-priority study for evaluation reliability and deployment; add a dedicated discussion of benign-vs-benign controls.

## 3. Manocchio et al. (2024) — flow anonymisation and NIDS utility
**DOI:** 10.1016/j.compeleceng.2024.109465  
**Source:** https://www.sciencedirect.com/science/article/pii/S0045790624003926

- **Data:** authors evaluate on UNSW-NB15 using flow features exported by the dataset authors; published network topology supplies groups (servers, routers, users, external, firewall, localhost/loopback).
- **Method:** configurable anonymisation preserves logical host-group information while anonymising addresses; comparison with prefix-preserving anonymisation. The paper also reports streaming implementation performance (>400 flows/s; near one million flows at max 250 MB memory).
- **ML utility experiment:** feed-forward neural network (3 hidden layers, 100 nodes) and decision tree (max depth 10); numerical log-normalisation and one-hot encoding, capped at 100 most frequent levels in training split. 70/30 holdout, training data SMOTE-balanced, multiclass attack prediction, five repeated random train/test samples.
- **Results:** proposed anonymisation yields 6% higher overall accuracy for decision tree and 2% for neural network versus prefix-preserving anonymisation; attack-class gains vary and poorly represented backdoor/worm classes remain weaker. Larger anonymity groups reduce accuracy by 4% for DT and 1% for NN.
- **Risk-of-bias notes:** repeated random holdout is not temporal or host-disjoint transfer; SMOTE changes training distribution; the study tests utility of anonymisation rather than general NIDS validity. Group information may retain topology cues, so privacy and model utility must be interpreted together.
- **Extraction action:** include in dataset governance/privacy-utility synthesis, not as direct evidence that a detector generalizes across networks.

## 4. Uddin, Arefin & Hussain (2026) — BigFlow-NIDS dataset
**DOI:** 10.1016/j.dib.2026.112530  
**Article:** https://pmc.ncbi.nlm.nih.gov/articles/PMC12915238/  
**Dataset:** https://data.mendeley.com/datasets/nv729tbdgz/2

- **Dataset lineage:** merged from NF-UNSW-NB15-v3, NF-ToN-IoT-v3, NF-BoT-IoT-v3 and NF-CSE-CIC-IDS2018-v3 using Apache Spark.
- **Reported size/schema:** 66,935,021 flows, 55 flow attributes and 32 fine-grained attack categories; CSV and Parquet, with 67 Parquet partitions in dataset version 2.
- **Pipeline described in Mendeley record:** deduplication, missing-value handling, label encoding and feature harmonisation.
- **Class balance:** article abstract reports 36.6 million benign and 30.3 million attack flows; therefore the merged data remain materially imbalanced (benign is not the dominant majority in the reported total). Verify exact per-class distribution in the actual versioned files; article abstract reports 32 attack categories while some dataset metadata snapshots have inconsistent category counts.
- **Important limitation:** this is a composite of four pre-existing benchmark derivatives, not four independent capture environments newly collected by the authors. Deduplication and harmonisation do not automatically remove lineage leakage or capture-origin confounding. A random row split across merged datasets could permit source-specific artefacts to predict labels.
- **Risk-of-bias notes:** dataset provenance and version control are critical; assess cross-source label harmonisation, deduplication scope, identifier retention, capture-source indicators, and temporal/host partitioning before recommending as a benchmark.
- **Extraction action:** retrieve dataset archive manifest/schema and verify counts/categories programmatically before citing exact distributions.

## 5. Manocchio et al. (2024) — FlowTransformer
**DOI:** 10.1016/j.eswa.2023.122564  
**Preprint:** https://arxiv.org/abs/2304.14746  
**Code:** https://github.com/liamdm/FlowTransformer

- **Contribution:** flexible transformer framework for flow-based NIDS; input encoding, transformer architecture and classification head are independently configurable.
- **Datasets evidenced in public implementation:** NF-CSE-CIC-IDS2018-v2, NF-UNSW-NB15-v2 and NSL-KDD. Public example configuration uses a window size of 8; last-row sampling for the two NetFlow datasets and random-row sampling for NSL-KDD.
- **Reported findings in abstract/preprint:** compares GPT-2/BERT-like architectures on three public NIDS benchmarks; classification-head choice has a strong effect; Global Average Pooling performs poorly; selected encoding/head choices reduce model size by >50% and improve speed/training time without reported accuracy loss.
- **Risk-of-bias notes:** public code is a strength, but evaluation sampling configuration and temporal ordering need inspection. Last-row evaluation is not automatically a strict temporal split unless training rows precede test rows and no overlapping windows cross the boundary. Dataset versions and exact configuration should be tied to the final journal paper.
- **Extraction action:** inspect released code/config and record exact sampling, preprocessing fit scope, sequence construction and per-class metrics.

## 6. Li et al. (2025) — NFIoT-GATE-DTL
**DOI:** 10.1016/j.engappai.2025.110046  
**Source:** https://www.sciencedirect.com/science/article/pii/S0952197625000466

- **Datasets:** NF-ToN-IoT-v2 and NF-BoT-IoT-v2; standard NetFlow feature set. The paper describes four flow identifier fields (source/destination IPv4 addresses and source/destination ports), eight basic flow fields and 31 extended fields.
- **Representation:** NetFlow records are transformed to image data; six pretrained CNN families (Xception, Inception, MobileNet, MobileNetV2, DenseNet121, EfficientNetB0) are evaluated with genetic-algorithm hyperparameter tuning and soft-voting ensemble.
- **Split:** 80% training and 20% test; training is further divided 80/20 into training and validation. The retrieved text does not establish a temporal, host-disjoint or cross-dataset source-to-target split.
- **Metrics:** accuracy, precision, recall, F1, Cohen's kappa and MCC are listed.
- **Risk-of-bias notes:** identifier fields remain in the described schema, so audit whether all four identifiers are retained in the image input or removed before image conversion. Random split and same-dataset evaluation do not demonstrate transfer generalization. Clarify whether feature scaling/encoding and image transformation are fit on training only.
- **Extraction action:** full text available in publisher search preview; retrieve tables and image-conversion parameters before using any headline metric.

## 7. Choi, Rheey & Park (2025) — attack-specific NetFlow feature analysis
**DOI:** 10.1016/j.cose.2025.104536  
**Source:** https://www.sciencedirect.com/science/article/pii/S0167404825002251

- **Datasets:** NF-BoT-IoT-v2 and NF-ToN-IoT-v2, sharing a standard NetFlow feature set.
- **Method:** six filter-based feature-selection methods and two unsupervised IDS models; attack-specific feature importance is examined to reduce bias toward attacks with many records.
- **Risk-of-bias notes:** exact split design, feature-selection fitting boundary, identifier treatment and attack-wise counts require full-text table extraction. Because two derivatives share a common feature schema and lineage, treat them as two benchmark datasets, not independent network deployments.
- **Extraction action:** inspect per-attack feature rankings and class sample counts; distinguish feature-importance analysis from independent validation of feature causality.

## 8. Wasswa, Abbass & Lynar (2025) — ResDNViT
**DOI:** 10.1016/j.eswa.2025.127504  
**Source:** https://www.sciencedirect.com/science/article/pii/S0957417425011261

- **Representation:** NetFlow features are arranged as 2D matrices and partitioned into equal-sized submatrices/patches for a Vision Transformer encoder; a simplified residual dense network with two residual dense blocks performs classification.
- **Datasets:** CICIDS2017_improved, Bot-IoT, CICIoT2022 and N-BaIoT.
- **Generalization test:** N-BaIoT device types grouped into five categories; train on four device categories and test on the remaining category. This is a useful device-category holdout, but not necessarily cross-dataset or temporal generalization.
- **Data availability:** paper says data available on request.
- **Risk-of-bias notes:** image conversion may preserve feature ordering and identifier artefacts; inspect matrix construction, feature order, padding, normalization, and whether source IP/ports/time are retained. Device-category holdout is stronger than random row split but may still share capture environment and dataset lineage.
- **Extraction action:** extract exact image dimensions, feature ordering, patch sizes, split repetitions and class-wise metrics from full text.

## Synthesis implications from this set

1. Flow-based IDS studies must be stratified by input origin: native NetFlow/IPFIX, CICFlowMeter-derived flow features, and flow-to-image transformations. Do not merge these as interchangeable representations.
2. High within-dataset scores (e.g., Korium et al.) are not evidence of cross-network generalization when a random 80/20 record split is used.
3. Identifier handling must be audited at the actual model input. A statement that identifiers are dropped is insufficient if feature-ranking tables or image-generation pipelines retain them.
4. Dataset-origin controls (Lee et al.) are a strong example of diagnosing capture-source confounding; include this as a central evaluation-reliability recommendation.
5. BigFlow-NIDS increases scale but inherits four benchmark lineages; size and harmonisation alone do not establish independent external validity.
6. The anonymisation study shows that privacy transformations can change predictive utility; report privacy-utility trade-offs and residual topology cues.
7. Flow-to-image work should be a subgroup in the review, not the overall scope. Its reliability depends on feature ordering, identifier removal and transformation/split boundaries.

## Evidence confidence

- Publisher full text/PDF inspected: Korium et al. (2024), Lee et al. (2027), Manocchio et al. (2024) anonymisation.
- Full article text via PMC/open access search result: BigFlow-NIDS (2026).
- Publisher full-text preview/abstract and public code inspected: FlowTransformer (2024), NFIoT-GATE-DTL (2025), Choi et al. (2025), ResDNViT (2025).
- The latter four require a final table-by-table extraction pass before exact quantitative claims are used in the manuscript.
