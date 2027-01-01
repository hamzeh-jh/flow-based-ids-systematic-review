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

## 8. Table-level retrieval update — 2027-01-02

### NFIoT-GATE-DTL (Li et al., 2025): image construction and partition order
- Full author-posted article text was retrieved. The methods explicitly order the pipeline as preprocessing → conversion into 3D images → splitting the transformed images into training, validation and test sets. Thus, the earlier uncertainty about whether splitting precedes image construction is resolved: image construction occurs first.
- NF-ToN-IoT-v2: each image is built from 138 consecutive samples × 46 columns and converted to 46×46×3. NF-BoT-IoT-v2: each image uses 135 consecutive samples × 45 columns and becomes 45×45×3; images are resized to 224×224.
- This does **not** prove that adjacent source flows leak across partitions, because each block is treated as an image before the split. However, the article does not establish that the source records were shuffled before block formation or that blocks are separated by capture/session/time. Consequently, sequentially adjacent blocks may still be correlated and randomly distributed across the later image-level partitions. Record ordering and block-level grouping remain a material unresolved dependence risk.
- The transformed image counts in Table 5 are NF-ToN-IoT-v2: 4,907 total (3,140 train; 785 validation; 982 test); NF-BoT-IoT-v2: 3,066 total (1,961 train; 491 validation; 614 test). These totals are far smaller than the original flow counts because of under-sampling and block aggregation; the unit of analysis for the CNN is an image, not an individual flow.
- The publisher abstract reports 100% accuracy across 15 attack classes, but this is an abstract-level aggregate statement. Do not infer 100% per-class recall or perfect generalization. Full per-dataset/per-class table transcription and reconciliation with the image-level sample counts remains required.
- Risk-of-bias implication: D3 preprocessing leakage remains Unclear (the ordering is now known, but all learned preprocessing fit scopes still need checking); D4 partitioning should be raised from Unclear to at least Some concerns for block-dependence and non-temporal random image splitting, pending exact split method and code. This is a concern about independence/generalization, not proof of train-test contamination.

### FlowTransformer: directly inspectable primary PDF
- A full 15-page author manuscript was retrieved. It describes sequence classification: each prediction concerns the final flow in a sequence, with preceding flows used as context. It is therefore a flow-sequence model, not a conventional independent-row classifier.
- On CSE-CIC-IDS2018, the authors report approximately 8,500 flows/s for the best shallow encoder (about 200K parameters), compared with about 300 flows/s for a deep encoder (about 29M parameters); deeper models did not improve F1 in the reported comparison.
- Figure 7 gives approximate F1 ranges across input encodings: CSE-CIC-IDS2018 0.967–0.971; NSL-KDD 0.969–0.979; UNSW-NB15 0.901–0.904. These are chart-derived approximate values and must be labelled as such, not treated as exact table values.
- Appendix Table IV provides exact NSL-KDD results; the visible rows include Last Token + Categorical Embedding Dense (F1 0.9704; detection rate 95.77%; FAR 1.02%) and Last Token + Categorical Embedding Lookup (F1 0.9785; detection rate 98.06%; FAR 1.31%). Additional rows and the main CSE-CIC-IDS2018 / UNSW-NB15 tables are being transcribed before a complete comparative summary.
- Important eligibility/version note: the retrieved PDF is the NDSS 2024 conference paper / arXiv version, whereas the evidence register currently treats the Expert Systems with Applications 2024 article (DOI 10.1016/j.eswa.2023.122564) as a journal study. These are related versions of the FlowTransformer research line, not independent studies. The journal article must remain the citation target for the journal evidence record; conference and journal experiments must be compared before merging numerical claims.

### Flow anonymisation (Manocchio et al., 2024)
- The SSRN landing page confirms the 2023 preprint abstract and the reported “up to 50%” reduction in information leakage, but it does not expose Table 4 or the complete PDF body in the readable route used here.
- The authors' public GitHub implementation was located: https://github.com/liamdm/NetworkTraceAnonymiser. This supports code-level inspection of the anonymisation procedure, but it is not a substitute for extracting the paper's per-class Table 4 results. The journal full text and its exact experimental tables remain pending.

### NFIoT-GATE-DTL: exact Table 17 results and an internal count inconsistency
- Table 17 reports the ensemble **without** hyperparameter optimization (HPO) and **with** HPO. Without HPO, NF-ToN-IoT-v2 has F1=0.0000 for Injection and Backdoor; NF-BoT-IoT-v2 has F1=0.0000 for Theft. With HPO, Table 17 reports precision, recall and F1=1.0000 for every listed class in both datasets.
- The article text also reports aggregate accuracy/F1 values: NF-ToN-IoT-v2 without HPO accuracy 98.47%, precision 97.04%, recall 98.47%, F1 97.73%, Cohen's kappa 98.14%, MCC 98.16%; with HPO it reports 100% for the listed aggregate measures. NF-BoT-IoT-v2 without HPO accuracy 99.35%; exact companion aggregate values should be transcribed from the corresponding results passage/table before citation.
- The perfect HPO results must be qualified by the severe random under-sampling, image-level evaluation unit, and absence of temporal/external-network testing. They are not evidence of perfect real-world attack detection.
- **Internal arithmetic inconsistency in Table 5:** for NF-ToN-IoT-v2, the DoS row lists 580 training + 123 validation + 160 test images, which sums to 863, but its total column states 235. For NF-BoT-IoT-v2, DoS lists 1,313 + 333 + 407 = 2,053, but its total column states 1,003. The overall dataset totals still match the sum of the class-total column, not the displayed DoS split counts. This is a material reporting inconsistency; do not silently correct it. The authors' source data/code would be needed to resolve which cells are erroneous.
- These findings increase concern about dataset/statistical reporting (D1) and partition/evaluation reliability (D4). The classwise perfect scores after HPO should be reported as author-reported values, alongside the imbalance and table inconsistency.

### FlowTransformer version and study-unit reconciliation
- The retrieved 15-page primary PDF is labelled as a paper in the NDSS Symposium 2024 proceedings and carries an NDSS DOI placeholder in its front matter, while the evidence register also contains an Expert Systems with Applications 2024 record (DOI 10.1016/j.eswa.2023.122564). The authors, framework and title overlap, so these must be treated as related outputs from one research line unless the journal version is shown to contain a materially distinct experiment.
- The PDF reports CSE-CIC-IDS2018 best shallow-encoder F1=97.05%, detection rate=95.96%, FAR=0.10%, 186,370 parameters and inference throughput 8,534 flows/s (Table III). A deep BERT configuration reports F1=95.80%, FAR=0.47%, 29,921,153 parameters and 277 flows/s. These values are from the retrieved NDSS proceedings manuscript and must not be attributed to the ESWA journal record until a table-by-table version comparison confirms they are identical.
- The model predicts the final flow in a sequence, using prior flows as context. This sequence-level task differs from independent per-flow classification. The dataset section includes NSL-KDD, UNSW-NB15 and CSE-CIC-IDS2018; NSL-KDD should be marked as a legacy connection-record benchmark rather than assumed to be native NetFlow.

## 9. Exact journal-table extraction and reference-code audit (2027-01-02)

### 9.1. Manocchio et al. (2024) — FlowTransformer, *Expert Systems with Applications* 241, 122564

The version-of-record full text was inspected as a 15-page journal article (received 3 July 2023; accepted 10 November 2023; available online 23 November 2023). This is the primary journal source for the study, distinct from the earlier NDSS 2024 conference paper/preprint. Do not merge their numbers without version reconciliation.

**Evaluation design and unit**
- The model classifies the final flow in a sequence using preceding flows as context; the authors explicitly contrast this with isolated single-flow classification.
- Three main benchmark datasets are CSE-CIC-IDS2018, NSL-KDD and UNSW-NB15. The authors use the flow-format versions of the datasets. NSL-KDD remains a legacy connection-record dataset, even though the framework accepts flow-format inputs.
- Additional Table 4 evaluations: MQTT, CSE_CIC_IDS_v2 and TON_IOT.
- The authors report preprocessing fitted on training data and then applied to evaluation data; the 90:10 holdout is reported in the earlier extraction. No temporal, host-disjoint or source-to-target external-network validation is established in the inspected protocol.
- Inference throughput is measured on an NVIDIA RTX 2070 Max-Q system; the paper also specifies an Intel Core i7-10750H CPU for timing context. Do not compare throughput directly with CPU-only or different batch/sequence settings.

**Table 2 — CSE-CIC-IDS2018 basic transformer (2 layers, 2 heads, FF dimension 128)**

| Classification head | Input encoding | Parameters | Train flows/s | Inference flows/s | F1 | Detection rate | False-alarm rate |
|---|---|---:|---:|---:|---:|---:|---:|
| Last token | Categorical embedding dense | 470,785 | 1,518 | 7,014 | 0.9651 | 95.75% | 0.22% |
| Last token | Categorical embedding lookup | 470,641 | 354 | 7,420 | 0.9674 | 95.53% | 0.26% |
| Last token | Categorical projection | 470,641 | 1,238 | 8,394 | 0.9682 | 95.84% | 0.21% |
| Last token | Record embedding dense | 384,897 | 1,653 | 7,877 | 0.9676 | 95.94% | 0.19% |
| Last token | Record projection | 193,409 | 1,341 | 8,258 | 0.9695 | 95.92% | 0.14% |
| Last token | No input encoding | 785,049 | 1,501 | 8,258 | 0.9690 | 95.96% | 0.15% |

Additional Table 2 rows show that Global Average Pooling and CLS heads perform poorly (F1 mostly around 0.32–0.36, with much higher false-alarm rates); the authors attribute this to aggregating context that may not be relevant to classification of the final flow. This is a meaningful architectural result, but it is internal benchmark evidence rather than external validation.

**Table 3 — best configurations on the three principal datasets (selected rows)**

| Dataset | Architecture/configuration | Parameters | Train flows/s | Inference flows/s | F1 | Detection rate | False-alarm rate |
|---|---|---:|---:|---:|---:|---:|---:|
| CSE-CIC-IDS2018 | Shallow encoder, 2 layers/2 heads/FF128, featurewise embedding + record dense | 186,370 | 1,606 | 8,534 | 97.05% | 95.96% | 0.10% |
| CSE-CIC-IDS2018 | Deep BERT, 12 layers/12 heads/FF768, flatten + record projection | 29,921,153 | 89 | 277 | 95.80% | 95.48% | 0.47% |
| NSL-KDD | Shallow encoder, 2 layers/2 heads/FF512, last token + no encoding | 920,865 | 1,469 | 6,400 | 97.95% | 98.48% | 0.55% |
| UNSW-NB15 | Shallow encoder, 2 layers/2 heads/FF128, last token + record dense | 382,081 | 1,630 | 7,877 | 90.45% | 99.89% | 1.03% |

The best shallow CSE model has about 186K parameters and 8,534 inference flows/s, whereas the listed deep BERT configuration has about 29.9M parameters and 277 flows/s. These are configuration-specific throughput results, not a general hardware-independent speed guarantee.

**Table 4 — best FlowTransformer F1 across six datasets**
- MQTT: 99.90% (2 layers, 2 heads, FF256, Last token, no input encoding).
- CSE_CIC_IDS_v2: 99.62% (2, 2, FF128, Last token, no input encoding).
- TON_IOT: 98.91% (2, 2, FF512, Last token, no input encoding).
- NSL-KDD: 98.00% (12, 12, FF768, Last token, record projection).
- CSE_CIC_IDS: 97.05% (2, 2, FF128, Last token, record embedding).
- UNSW_NB15: 90.45% (2, 2, FF128, Last token, record embedding).
These are best-selected configurations across datasets and should not be interpreted as one common model under a single fixed protocol. The 99%+ values on MQTT and revised CSE/ToN-IoT are dataset-specific results.

**Table 5 comparison caveat**
- The paper compares FlowTransformer with external models on NSL-KDD and CSE-CIC-IDS. The authors explicitly note different hardware: RTIDS used an RTX 2080, FlowTransformer an RTX 2070 Max-Q, and CNN-Transformer a GTX 1050. The reported training-time comparison is therefore hardware-confounded and should not be used as a clean algorithmic speed ranking.
- In the inspected article, the authors report 25.5 seconds training time for FlowTransformer on CSE-CIC-IDS versus 195.6 seconds for RTIDS and 7,350 seconds for CNN-Transformer; this is a benchmark-specific comparison, not a controlled same-hardware experiment.

**Interpretation / provisional bias**
- D3 preprocessing leakage: Low concern based on explicit train-fitted preprocessing, subject to code confirmation.
- D4 evaluation: Some concerns because a random holdout is used and the unit is sequential; the exact sequence construction, overlap handling across train/test and temporal ordering need verification in the reproducibility package.
- D5 metrics: Some concerns; F1, detection rate and FAR are reported, but class-wise results and confidence intervals are not consistently available in the headline comparisons; best configurations are selected across hyperparameter grids.
- D6 generalization: High concern for claims of operational transfer because temporal, host-disjoint and independent-network tests are not established.
- Treat the results as sequence-context flow classification. Do not pool with independent per-row models without stratifying the experimental unit.

### 9.2. Manocchio et al. (2024) — configurable flow anonymisation: exact Table 4

**Exact Table 4 values.** The paper defines per-class “classification accuracy” as correctly classified samples divided by the number of samples in that class; interpret this as class-wise recall/sensitivity, not precision. The evaluation set contains 222,032 records across the listed classes.

| UNSW-NB15 class | N | DT prefix-preserving | DT proposed | NN prefix-preserving | NN proposed |
|---|---:|---:|---:|---:|---:|
| Analysis | 105 | 17.1% | 19.9% | 22.2% | 17.2% |
| Backdoors | 107 | 23.1% | 8.9% | 4.4% | 4.6% |
| Benign | 217,444 | 96.4% | 99.7% | 98.8% | 99.8% |
| DoS | 233 | 13.6% | 25.3% | 7.8% | 23.7% |
| Exploits | 1,222 | 13.5% | 61.5% | 27.1% | 59.9% |
| Fuzzers | 1,015 | 18.9% | 57.9% | 54.0% | 63.6% |
| Generic | 1,504 | 84.3% | 95.9% | 91.7% | 95.8% |
| Reconnaissance | 352 | 85.8% | 87.8% | 85.7% | 86.3% |
| Shellcode | 45 | 18.2% | 24.8% | 21.2% | 50.3% |
| Worms | 5 | 8.2% | 4.4% | 4.1% | 0.0% |
| Overall accuracy | — | 92.7% | 98.9% | 97.1% | 99.0% |

- The proposed approach improves overall accuracy by 6.2 percentage points for the decision tree (92.7→98.9) and 1.9 points for the neural network (97.1→99.0), based on the displayed rounded values.
- Per-class results are highly uneven. For example, proposed DT recall is 61.5% for Exploits and 57.9% for Fuzzers, but only 8.9% for Backdoors and 4.4% for Worms. Proposed NN recall is 59.9% for Exploits, 63.6% for Fuzzers, but 0% for Worms (N=5). Thus, near-99% overall accuracy masks weak minority-class detection.
- The evaluation set is dominated by benign records (217,444/222,032, approximately 97.9%). Overall accuracy is therefore prevalence-dominated and should not be presented as balanced multiclass performance.
- Method: preprocessing (log-normalisation and one-hot encoding) precedes anonymisation; one-hot categories are capped using the 100 most frequent values in the training split. A 70:30 random holdout is used; SMOTE oversampling is applied to the training portion only; each model is repeated five times with different train/test samples and mean accuracy is reported.
- Topology roles are explicitly encoded (servers, routers, users, external, firewall, localhost/loopback); 40% of users are randomly assigned to the external class to avoid making “external” a soft label for attack traffic, because all external traffic in the original dataset was attack traffic.
- Table 4 is about ML utility after anonymisation. The abstract's “up to 50% reduced information leakage” is a separate privacy result and must not be conflated with classification accuracy.
- The proposed code implementation is public: https://github.com/liamdm/NetworkTraceAnonymiser. The Python code uses UUID4 pseudonyms, stores host→pseudonym state in a JSON file, maps original IP prefixes to administrator-defined logical groups, and emits anonymised IPs plus optional group columns. Unmatched IPs are returned unchanged. The mapping state file preserves a host-to-pseudonym correspondence and must be protected as sensitive linkage material; it is not appropriate to describe the whole release package as fully anonymous merely because the generated pseudonyms are non-reversible in isolation.
- Code audit nuance: the Python implementation applies modulo arithmetic to map a 128-bit UUID integer into a configured IPv4 output range. The resulting output is necessarily range-bounded and may collide; the code's persistent state preserves stable pseudonyms, but does not itself establish a formal privacy guarantee or collision-free mapping. The paper's formal privacy argument and the actual Python implementation should be distinguished.
- Study-level interpretation: privacy–utility trade-off is useful evidence for dataset reliability and safe data sharing. However, the extremely imbalanced evaluation set, very small Backdoors/Worms samples, and weak minority-class recalls mean the overall-accuracy advantage should be qualified. The model evaluation uses one benchmark lineage and random holdout; no cross-network or temporal validation is established.
