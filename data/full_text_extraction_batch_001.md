# Full-text extraction batch 001 — priority records

Date: 2027-01-02  
Review: Feature Engineering and Dataset Reliability in Flow-Based Network Intrusion Detection: A Systematic Review

**Status:** Working extraction from accessible publisher full text/article previews. Not a final eligibility decision. Unknown fields remain pending. Single-reviewer process; no independent duplicate extraction is claimed.

## 1. Uddin, Arefin & Hussain (2026) — BigFlow-NIDS
- **Reference:** Data in Brief, 65, 112530. DOI: https://doi.org/10.1016/j.dib.2026.112530. Open access, CC BY-NC.
- **Study type:** Dataset construction and exploratory/anomaly-detection baseline; not a conventional supervised classifier comparison.
- **Flow unit and lineage:** 66,935,021 NetFlow records integrated from NF-UNSW-NB15-v3, NF-ToN-IoT-v3, NF-BoT-IoT-v3 and NF-CSE-CIC-IDS2018-v3 using Apache Spark.
- **Schema:** 55 columns: 53 named attributes plus Label and Attack. Includes start/end timestamps, source/destination IPv4 addresses and ports, protocol, L7 protocol, byte/packet counts, TCP flags, TTL, DNS query identifiers/types, FTP return codes and directional IAT statistics.
- **Class distribution:** 32 fine-grained attack classes; binary counts 36,596,560 benign and 30,338,461 attack.
- **Evaluation:** Inspected text documents exploratory correlation analysis and CSV/Parquet load-time comparison, not a clearly defined independent predictive test protocol for a standard IDS model.
- **Reliability concerns:** A merger of four benchmark derivatives, not a new independent capture. Potential overlap among source datasets requires tracing. Identifier/time fields remain in the schema; their intended use/exclusion is not established by the schema alone. Source-specific distributions and label mapping need auditing.
- **Access / limitations:** Mendeley Data DOI 10.17632/nv729tbdgz.2. CSV and Parquet. Authors report 12.9 GB CSV and 1.79 GB Parquet; in-memory processing was impractical in their Colab environment.
- **Judgement:** Include as dataset-provenance/quality evidence if dataset-construction papers are in scope; do not pool its statistics as an independent capture.
- **Locators:** Article pp. 2–4 for abstract/specification/lineage; pp. 6–7 for schema/class counts; p. 9 for processing limitations.

## 2. Manocchio et al. (2024) — FlowTransformer
- **Reference:** Expert Systems with Applications, 241, 122564. DOI: https://doi.org/10.1016/j.eswa.2023.122564. Open access.
- **Task:** Transformer framework and component comparison for binary flow-based NIDS.
- **Datasets:** Flow-format NSL-KDD, UNSW-NB15 and CSE-CIC-IDS2018. NSL-KDD is a legacy connection-record benchmark; distinguish it from NetFlow-derived UNSW-NB15 and CSE-CIC-IDS2018 results.
- **Features / preprocessing:** Dataset-specific numeric/categorical schema; categorical encoding; log transform and min-max scaling of numerical fields.
- **Split:** 90:10 training/evaluation. Preprocessing is fitted on training data and then applied to the full dataset, explicitly intended to prevent evaluation-set preprocessing leakage.
- **Model / metrics:** Grid search over input encoding, transformer block/depth, feed-forward size, attention heads, classification head and learning rate. At least three repeats per experiment, but best repeat selected. Early stopping patience 5; maximum 20 epochs. Reports F1, detection rate, false-alarm rate, throughput and model size.
- **Selected result:** On CSE-CIC-IDS2018, Table 2 reports a best basic-transformer configuration with F1=0.9705, detection rate=95.96%, FAR=0.10% (featurewise embedding).
- **Reliability concerns:** Best-of-three reporting is not a mean with uncertainty interval. The 90:10 split is not described as temporal, host-disjoint or cross-dataset. NSL-KDD should be separated from strict NetFlow evidence.
- **Reproducibility:** Public source code and documentation reported.
- **Judgement:** Eligible primary study for flow-based transformer architecture; stratify results by dataset lineage.
- **Locators:** Publisher full text, Sections 6.1–6.2 (ingestion/preprocessing), 7 (method/splits/metrics), Table 2 and appendices.

## 3. Manocchio, Layeghy, Gwynne & Portmann (2024) — configurable flow anonymisation
- **Reference:** Liam Daly Manocchio, Siamak Layeghy, David Gwynne and Marius Portmann. Computers and Electrical Engineering, 118(B), 109465. DOI: https://doi.org/10.1016/j.compeleceng.2024.109465. Open access.
- **Task / unit:** Privacy-preserving anonymisation of network-flow data, evaluated for ML-NIDS utility.
- **Dataset:** UNSW-NB15 flow features and published network topology; multiclass attack classification.
- **Method:** Configurable anonymisation groups addresses by topology roles (servers, routers, users, external, firewall, localhost/loopback), compared with prefix-preserving anonymisation. Numerical fields log-normalised; categorical fields one-hot encoded, limited to 100 most frequent levels in the training split.
- **Split / models:** 70% train / 30% holdout; training data oversampled with SMOTE. Decision tree and feed-forward neural network. Five repetitions with different splits; average overall and per-class accuracy reported.
- **Reported results:** Up to 50% reduction in information leakage is reported for the anonymisation method. Separately, implementation throughput exceeds 400 flows/s and peak memory is 250 MB near one million flows. Do not conflate privacy leakage reduction with IDS accuracy.
- **Reliability concerns:** Random holdout, not temporal or topology-disjoint. Topology-derived address groups are intentionally supplied to the model, so deployment assumptions and shortcut dependence require discussion. SMOTE is described on training only. Per-class Table 4 values need extraction before quantitative synthesis.
- **Judgement:** Include in privacy/utility and identifier-handling synthesis, not as a general detection-model benchmark.
- **Locators:** Publisher full text, Sections 8.2–8.3 and 9.1–9.4; especially dataset, preprocessing, split and repeat protocol.

## 4. Li et al. (2025) — NFIoT-GATE-DTL
- **Reference:** Engineering Applications of Artificial Intelligence, 143, 110046. DOI: https://doi.org/10.1016/j.engappai.2025.110046. Open access.
- **Task:** NetFlow IoT multiclass IDS using tabular-to-image transformation, ImageNet-pretrained CNNs, genetic-algorithm hyperparameter optimisation and soft-voting ensemble.
- **Datasets:** NF-ToN-IoT-v2 and NF-BoT-IoT-v2.
- **Imbalance handling:** Majority and some minority classes randomly under-sampled; highly minority classes retained. NF-ToN-IoT-v2 reduced from 13,135,881 to 682,762 records; NF-BoT-IoT-v2 from 37,763,497 to 417,176. Original NF-BoT-IoT-v2 distribution includes DDoS 48.54%, DoS 44.15%, benign 0.36%, Theft 0.01%.
- **Image construction:** NF-ToN-IoT-v2: 46 columns × 138 consecutive samples mapped to 46×46×3; NF-BoT-IoT-v2: 45 columns × 135 consecutive samples mapped to 45×45×3; images resized to 224×224. Labels assigned by attack class.
- **Split:** 80% training / 20% test; training portion further divided 80%/20% into train/validation. Inspected text does not establish whether grouping consecutive rows into images occurs before or after partitioning, or whether blocks cross partition boundaries. This is an audit question, not proven leakage.
- **Models / metrics:** Xception, InceptionV3, MobileNet, MobileNetV2, DenseNet121, EfficientNetB0; GA optimisation; top five models soft-voted. Accuracy, precision, recall, F1, Cohen's kappa and MCC.
- **Results:** With HPO, selected base models and ensemble report up to 100% on within-dataset metrics. This is not evidence of cross-dataset transfer. Results follow substantial under-sampling and image construction.
- **Reliability concerns:** Original extreme imbalance; resampling changes evaluation distribution. Consecutive-sample image formation may create dependence across samples; partition order requires code/method verification.
- **Judgement:** Include in flow-to-image subgroup, qualified by class resampling and image-block/split dependence.
- **Locators:** Publisher full text, Sections 3.1.2–3.1.4, Tables 4–5, Tables 8–9 and ensemble results.

## 5. Choi, Rheey & Park (2025) — attack-specific feature analysis
- **Reference:** Computers & Security, 157, 104536. DOI: https://doi.org/10.1016/j.cose.2025.104536.
- **Task / datasets:** Attack-specific feature ranking for NF-BoT-IoT-v2 and NF-ToN-IoT-v2; two unsupervised IDS validation models. The publisher preview indicates four attack types were analysed in NF-BoT-IoT-v2 and nine in NF-ToN-IoT-v2.
- **Feature engineering:** Six filter-based feature-selection algorithms; the full dataset is reformatted into attack-specific subsets, each containing normal traffic and one attack type. Features are ranked separately for each subset.
- **Abstract-level result:** Mean detection-accuracy improvement of 38.36% with Isolation Forest and 2.84% with autoencoder across attack types. The institutional repository confirms the same abstract and bibliographic metadata.
- **Access status:** The institutional repository exposes the abstract and bibliographic record but the publisher marks the full text as subscription/purchase access. A PDF link advertised by an institutional page could not be retrieved as readable article bytes in this session; detailed tables remain uninspected.
- **Pending:** Exact selector names, per-attack rankings, split, preprocessing fit boundaries, per-class confusion matrices, metric denominator, repeat count and uncertainty.
- **Reliability note:** Do not interpret abstract-level averages as percentage-point gains until the metric definition is checked.
- **Judgement:** Eligible flow-based feature-analysis candidate; quantitative extraction remains pending inspection of the author PDF.

## 6. Wasswa, Abbass & Lynar (2025) — ResDNViT
- **Reference:** Expert Systems with Applications, 282, 127504. DOI: https://doi.org/10.1016/j.eswa.2025.127504. Open access.
- **Task / representation:** NetFlow attack classification using 2D feature matrices, Vision Transformer patches and residual dense classifier.
- **Datasets:** CICIDS2017_improved, Bot-IoT, CICIoT2022 and N-BaIoT.
- **Generalization:** N-BaIoT devices grouped into five categories (thermostats, baby monitors, doorbells, security cameras, webcams); train on four categories and test on the remaining category. This is device-category holdout, not cross-dataset transfer.
- **Results:** Abstract reports high accuracy, precision, recall and F1 across categories; exact values and variance not available in inspected abstract.
- **Pending:** Dataset-specific flow provenance, matrix construction order, schema, splits for other datasets, sample counts, per-class metrics, repeated runs and code. Data availability says available on request.
- **Judgement:** Likely eligible; full-text extraction and exact metrics pending.

## 7. Lee, Jung & Lee (online 2027) — topology-aware encrypted-flow IDS
- **Reference:** Seonwoo Lee, Hyeran Jung and Taejin Lee, “Topology-aware unsupervised intrusion detection from network flows in encrypted traffic,” Computer Networks, DOI 10.1016/j.comnet.2026.112940. An external article catalogue reports online publication on 1 January 2027; the DOI contains 2026, so final volume/year metadata must be checked against Elsevier.
- **Scope:** Title explicitly identifies unsupervised intrusion detection from network flows in encrypted traffic. This is a strong flow-level candidate, but graph construction and evaluation details remain unknown.
- **Status:** Advance to full-text retrieval. Do not extract model performance or risk-of-bias judgements until publisher full text is inspected.

## Cross-study synthesis from this batch
1. FlowTransformer explicitly fits preprocessing on training data only; the anonymisation study limits one-hot category levels using training data.
2. Random record-level splits remain common; temporal, host-disjoint and external-domain validation answer different questions.
3. Flow-to-image methods introduce a specific dependence risk if adjacent rows are grouped into images before splitting. This remains an audit question for NFIoT-GATE-DTL, not a proven flaw.
4. Dataset scale must be separated from dataset independence: BigFlow-NIDS merges four existing benchmark derivatives.
5. Anonymisation is a dataset-reliability dimension: privacy protection can alter model utility, and retained topology information should be reported.
6. Choi and ResDNViT remain abstract-level pending full text and detailed result tables.

## Next actions
- Inspect the author-posted Choi PDF; obtain full text or author manuscript for ResDNViT; retrieve Lee et al. from the publisher and verify online publication year versus DOI year.
- Extract per-class Table 4 results from the anonymisation study and relevant FlowTransformer tables.
- Audit BigFlow source versions, merge/deduplication, label mapping and source lineage per row.
- Inspect NFIoT-GATE-DTL code/method to establish image-block formation relative to train/validation/test split.
- Update reference register and risk-of-bias worksheet only after exact bibliographic metadata and page/table evidence are verified.


## Retrieval verification update (2027-01-02)
- ResDNViT: publisher metadata and abstract reconfirmed directly from the Elsevier ScienceDirect result. Open-access/Creative Commons status, publication date (5 July 2025), complete author names, four dataset names, five N-BaIoT device categories, four-category-train/one-category-test design, and “data available on request” statement are confirmed. The publisher full-text body was not readable through the available retrieval route; no table-level numerical values were copied from secondary sources.
- Choi et al.: author names, October 2025 publication, journal/volume/article number, DOI, peer-review metadata and abstract result were corroborated by the authors' institutional repository. Elsevier page indicates access by institution or purchase. Full-text tables remain pending.
- A later review article surfaced secondary accuracy figures for ResDNViT (CICIDS2017_improved 99.93%, Bot-IoT 99.85%, CICIoT2022 98.42%, N-BaIoT binary/3-class 99.99%, 10-class 99.80%). These figures are **not** transcribed into the primary-study extraction or manuscript results because the original ResDNViT tables were not inspected. They may be used only as a retrieval lead, never as primary extracted evidence.
