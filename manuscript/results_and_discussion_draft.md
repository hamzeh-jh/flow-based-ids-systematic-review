# Draft manuscript text — Results and Discussion

**Manuscript:** Feature Engineering and Dataset Reliability in Flow-Based Network Intrusion Detection: A Systematic Review  
**Status:** Structured narrative draft based on the current evidence-development inventory. This is not the final systematic-review Results section: formal database searching, final eligibility decisions, complete page-level verification and PRISMA counts are still pending.

---

# 4. Results

## 4.1. Overview of the evidence base

The repository currently contains 26 distinct study records under evidence development, comprising an initial group of studies with structured extraction notes and a subsequent group of provisionally screened candidates. This inventory should not be interpreted as the final number of included studies. The candidate records were identified through publicly accessible publisher and scholarly records, whereas the formal database search exports, deduplication across all sources and final full-text eligibility assessment remain to be completed. Related preprint and version-of-record publications, as well as conference and journal outputs derived from the same research line, are being linked to avoid double-counting.

The evidence spans several analytically distinct study types: supervised flow-based intrusion classification; unsupervised flow anomaly detection; dataset construction and quality audits; temporal and cross-domain generalization; and methods addressing explainability, uncertainty or federated learning. These categories address related but non-identical questions. In particular, anomaly prioritization on traffic without comprehensive ground truth cannot be interpreted as supervised attack-detection performance, while dataset-description papers contribute evidence about data provenance and quality rather than directly comparable classifier performance.

## 4.2. Flow-feature engineering and selection

Across the extracted studies, feature engineering is not a neutral preprocessing step: the selected representation, aggregation method and feature subset influence both predictive performance and the extent to which a model may exploit dataset-specific information. Studies comparing NetFlow and CICFlowMeter representations report differences in feature dimensionality and model performance, while feature-analysis studies identify dataset- and attack-dependent rankings. The evidence therefore does not support a universally optimal feature subset for flow-based intrusion detection (Komisarek et al., 2021; Sarhan et al., 2022; Awad et al., 2022).

Komisarek et al. examined feature processing across multiple NetFlow datasets and reported a common subset of features, while also presenting internal inconsistencies in the reported feature-removal rationale and final feature list. Sarhan and colleagues compared feature-ranking methods and standardized feature sets across several IoT-related datasets, showing that feature importance varies across datasets and models. Their later explainability analysis using SHAP further indicates that influential fields are context-dependent rather than universally predictive. Choi et al. extended this direction by examining attack-specific feature selection on NF-BoT-IoT-v2 and NF-ToN-IoT-v2, using multiple filter methods and unsupervised detection models (Choi et al., 2025).

More recent work considers hybrid feature-selection strategies, graph-based representations and temporal features. Bilal et al. report a hybrid selector evaluated on flow-based benchmarks, with reductions in feature count and improvements in selected operational measures. Luay et al. investigate temporal NetFlow features and sequence models, while XGA-E represents flow records as graph edges and uses endpoint addresses as graph nodes. These approaches expand the representational choices available to IDS designers, but they also introduce additional validation requirements: selector fitting must be confined to training data, graph construction must respect partition boundaries, and temporal features must not encode capture schedules or future information unavailable at inference time (Bilal et al., 2026; Luay et al., 2026; Xu et al., 2024; Yang & Liu, 2026).

Consequently, feature-selection performance should be reported together with the feature schema, identifier policy, fitting boundary, class-wise results and evaluation domain. A reduction in feature count or an increase in within-dataset F1 is insufficient to establish that a feature set captures transferable attack behaviour.

## 4.3. Dataset construction, label quality and contamination

Dataset reliability emerges as a foundational determinant of the validity of flow-based IDS results. Evidence from CICIDS2017 and CSE-CIC-IDS2018 audits documents issues arising at multiple stages of the data lifecycle, including traffic capture, flow reconstruction, feature generation, attack orchestration and label assignment. Engelen et al. describe flow-generation and labeling problems in CICIDS2017, while Liu et al. examine error prevalence across CIC-IDS-2017 and CSE-CIC-IDS-2018. These studies demonstrate why benchmark names alone are insufficient provenance information: the precise release, generation pipeline and correction status must be recorded (Engelen et al., 2021; Liu et al., 2022).

Research on UGR'16 further illustrates that nominally benign training data may contain anomalous or botnet-related activity. Medina-Arco et al. investigate contaminated training windows, while Camacho and Rodríguez-Gómez compare dataset variants that differ in time-window selection and flow directionality. Their results indicate that choices made during dataset construction can change the anomaly-detection problem and the apparent detectability of particular behaviours. These findings should be interpreted within their operational context: window-level anomaly detection and per-flow supervised classification are different tasks and should not be pooled as equivalent evidence (Medina-Arco et al., 2024; Camacho & Rodríguez-Gómez, 2025).

Newer dataset work, including BigFlow-NIDS, increases the scale and breadth of available flow records. However, scale and category count do not by themselves establish label validity, independence of source traffic or absence of duplicated records. Dataset papers should therefore be assessed for source lineage, flow-generation software and version, annotation procedures, duplicate handling, class prevalence, temporal coverage and release-level changes (BigFlow-NIDS, 2026; Schraven et al., 2026).

Real organizational NetFlow studies provide a complementary perspective. Roponena et al. describe a workflow using institutionally collected traffic and manually induced server-load anomalies, while Bakhtiar et al. examine anomaly prioritization in organizational traffic with incomplete attack ground truth. Such studies improve ecological relevance but require careful separation of confirmed incidents, injected anomalies, analyst-reviewed events and unlabeled outliers. An anomaly score or prioritized record should not be described as a confirmed attack in the absence of validated labels (Roponena et al., 2025; Bakhtiar et al., 2026).

## 4.4. Identifier leakage and preprocessing reliability

The treatment of identifiers and preprocessing operations varies across studies. Several investigations explicitly remove fields such as IP addresses, ports, timestamps or flow identifiers, whereas other approaches retain some endpoint or temporal information because it is part of the intended representation. The methodological question is not whether every identifier must always be removed, but whether its use is justified by the deployment objective and whether the evaluation prevents the model from exploiting unintended shortcuts.

Graph-based methods make this issue particularly important. In XGA-E, IP addresses are represented as graph nodes and flow records as edges. This design may capture useful communication structure, but a random partition of edges can leave the same endpoint nodes represented in both training and test graphs. In such a setting, performance may partly reflect learned host or topology characteristics. The inspected preprocessing description also raises a question about the fitting scope of target encoding and normalization. These observations constitute material risk-of-bias signals; they do not, without code-level confirmation, prove that the reported results are invalid (Xu et al., 2024; Yang & Liu, 2026).

Other studies leave the fitting scope of scaling, feature selection or encoding unclear. Such omissions should be recorded as unclear rather than automatically classified as demonstrated leakage (Komisarek et al., 2021; Sarhan et al., 2022; Ha Thanh, 2026). A reliable evaluation should state whether every learned transformation is fitted using training data only, whether feature selection occurs inside each training fold, and whether any information from validation or test data influences thresholds or model selection.

## 4.5. Evaluation protocols, class imbalance and metric interpretation

The reviewed studies use a range of partition strategies, including random holdouts, stratified cross-validation, temporal partitions, cross-dataset tests and federated client scenarios. These protocols answer different questions. Random within-dataset splits estimate performance under a particular sampling assumption; forward-chaining partitions test performance on later observations; cross-dataset experiments assess transfer between benchmark domains; and host- or organization-disjoint designs test whether performance depends on familiar endpoints or environments.

Evidence from cross-domain studies indicates that high within-dataset performance does not guarantee reliable transfer. Ha Thanh reports cross-dataset degradation for NetFlow-based models, with the magnitude and direction of the effect varying by model and transfer setting. Layeghy and Portmann likewise report that generalization across commonly used NetFlow datasets is not uniform. Temporal studies, including MAWIFlow and the work on temporal NetFlow features, show that traffic evolution and time-dependent characteristics require explicit evaluation rather than reliance on random partitions alone (Schraven et al., 2026; Luay et al., 2026).

Class imbalance further complicates comparisons. Some benchmark derivatives contain highly skewed benign/malicious proportions, and some studies report high aggregate or weighted scores alongside weak detection of minority attack categories. Accordingly, accuracy and weighted F1 should not be interpreted in isolation. Macro-F1, per-class precision and recall, Matthews correlation coefficient, precision-recall AUC and false-alarm rate provide complementary information. Where operational thresholds are used, the threshold-selection procedure and the prevalence under which false alarms are measured should also be reported.

Statistical procedures and uncertainty estimates improve the credibility of comparisons. Studies that report multiple seeds, confidence intervals or paired statistical tests provide more information than single-run point estimates (Talpini et al., 2024; Mondragon et al., 2025). Nevertheless, statistical significance within a benchmark does not establish external validity if the underlying dataset lineage, split design or label quality remains uncertain.

## 4.6. Explainability, uncertainty and deployment evidence

Explainability methods are increasingly used to inspect feature contributions and model decisions. SHAP, permutation importance and graph-based explanation methods can identify influential fields, features or substructures. Their value for reliability assessment depends on whether explanations are stable across datasets, time periods and feature perturbations. An important feature attribution is not, by itself, evidence of causal relevance; it may reflect a dataset artifact or a proxy for collection conditions (Sarhan et al., 2022; Layeghy & Portmann, 2023; Luay et al., 2026).

Uncertainty quantification and open-set evaluation address a complementary limitation of conventional closed-set classification. Talpini et al. evaluate uncertainty and out-of-distribution scenarios using flow-level datasets, including class-withholding experiments. Such experiments provide evidence about model behaviour when classes are unfamiliar, but they should not be equated with prospective zero-day detection in an operational network (Talpini et al., 2024).

Deployment-oriented studies report latency, throughput, resource use, streaming aggregation or hardware implementation. These measures are important because feature extraction and inference must operate within the timing and resource constraints of network monitoring. However, a benchmark replay, FPGA implementation or single-organization pilot provides bounded evidence (FPGA-Based VAE Study, 2025; Roponena et al., 2025; Bakhtiar et al., 2026). General deployment readiness also requires drift monitoring, calibration, stable false-alarm rates, failure recovery, and validation on independently collected traffic.

---

# 5. Discussion

## 5.1. Dataset reliability should be treated as part of model validity

A central implication of this review is that model performance cannot be interpreted independently of the data-generation process. Errors in capture, flow reconstruction, labeling, duplicate handling or baseline selection can alter both the training signal and the test target. In this context, dataset reliability is not merely a preliminary data-cleaning concern; it is part of the validity of the resulting scientific claim.

The CIC-family and UGR'16 studies illustrate different manifestations of this problem (Engelen et al., 2021; Liu et al., 2022; Medina-Arco et al., 2024; Camacho & Rodríguez-Gómez, 2025). In benchmark datasets, the concern may arise from flow-generation or labeling artifacts. In operational traffic, the challenge may be incomplete ground truth or contamination of a presumed-normal baseline. These settings require different audit procedures, but both show that a dataset's label semantics and provenance must be explicit before its metrics can be interpreted.

## 5.2. Generalization claims require stronger partition designs

A recurring weakness in the evidence base is the gap between within-dataset performance and the evidence needed to support deployment across time, hosts or networks. Random splitting is convenient and can be appropriate for a narrowly defined interpolation task, but it may not separate correlated flows from the same capture, endpoint, attack campaign or graph. Consequently, studies should state the unit of partitioning and justify why it represents the intended deployment setting.

A stronger evaluation strategy would combine several complementary tests: row-disjoint holdout for basic reproducibility; host- or entity-disjoint holdout for endpoint independence; chronological forward-chaining for temporal robustness; and source-to-target evaluation for domain transfer. These tests should be reported separately rather than compressed into one generalized claim. In zero-shot transfer experiments, target labels should not be used for feature selection, threshold tuning or model selection.

## 5.3. Feature engineering should be evaluated for stability, not only immediate score gains

Feature selection is often motivated by dimensionality reduction, lower inference cost or improved predictive performance. Yet the evidence indicates that selected features may vary by dataset, attack class and representation. A feature subset that performs well on one benchmark may encode collection-specific conditions and fail under distribution shift.

Future evaluations should therefore report feature-ranking stability across random seeds, time periods and independent datasets. They should also test the effect of removing or perturbing identifiers and suspected proxy variables. Where temporal or graph representations are used, ablation studies should isolate the contribution of time, endpoint identity, topology and flow statistics under identical data partitions.

## 5.4. Explainability and uncertainty should be integrated into reliability testing

Explainability and uncertainty are frequently presented as separate enhancements to IDS models. A more useful reliability perspective treats them as complementary diagnostics. Explanations can reveal which features or structures influence a prediction; uncertainty estimates can indicate when the model is operating outside familiar conditions. Neither is sufficient alone. Explanations may rationalize a shortcut, while uncertainty scores may be poorly calibrated under domain shift.

A robust assessment should examine explanation stability and calibration under temporal and cross-domain evaluation. It should also measure selective prediction or abstention performance, so that the system's ability to decline uncertain decisions is evaluated alongside its classification score.

## 5.5. Deployment readiness is a multi-dimensional property

Operational usefulness depends on more than accuracy or F1. A flow-based IDS must process records at the required rate, maintain acceptable tail latency, control false alarms, tolerate missing or delayed fields, and adapt to changing traffic. The current evidence contains useful examples of latency and hardware measurements, but operational validation remains limited and heterogeneous (Bilal et al., 2026; FPGA-VAE, 2025; Roponena et al., 2025).

A deployment-oriented reporting profile should include throughput, p50/p95/p99 latency, CPU and memory use, model size, feature-extraction cost, false alarms per unit time, calibration, drift sensitivity and recovery behaviour. These measures should be obtained under a clearly described traffic rate and hardware configuration. Results from a single site or a replay environment should be described as pilot or benchmark evidence, not universal deployment validation.

## 5.6. Implications for future research

The evidence suggests that future flow-based IDS research should move from isolated model comparisons toward reproducible, leakage-aware evaluation protocols. At minimum, studies should publish feature schemas, data lineage, label provenance, preprocessing fit boundaries, partition-generation scripts and class-wise metrics. When possible, they should include temporal and cross-domain tests using independent traffic sources.

Representation-learning approaches—including graph and image-based traffic representations—should be compared with tabular baselines on exactly the same flow records, labels and partitions. This is essential to determine whether performance improvements arise from the representation itself or from differences in grouping, sampling, feature provenance or leakage pathways. Computational cost and interpretability should be reported as part of the comparison.

## 5.7. Limitations of the present synthesis

This draft is based on an evolving evidence inventory rather than a completed systematic search. Publicly accessible publisher records have been used to identify and provisionally screen additional candidates, but official Scopus and Web of Science exports have not yet been reconciled with the repository. Final inclusion decisions, complete page-level verification and the PRISMA flow counts therefore remain pending.

The review is being conducted by a single author. Any subsequent verification is a consistency check by the same reviewer and must not be represented as independent duplicate screening or inter-rater agreement. The evidence is also heterogeneous in task definition, dataset lineage, partition strategy and metrics. For these reasons, the present synthesis is narrative and does not calculate a pooled effect estimate. Quantitative comparison should only be considered after task- and protocol-compatible studies have been identified.

---

## Editorial notes — remove before journal submission

1. Replace the provisional evidence-inventory description with final PRISMA counts only after official search exports, deduplication and eligibility decisions are complete.
2. Add exact citations and page/table/figure locators to every numerical result before submission.
3. Reconcile all study names, years, DOI metadata and companion versions with the final reference manager.
4. Do not report the current 26-record inventory as the final included-study count.
5. Check the current Journal of Network and Computer Applications author instructions and word limits before final formatting.

## 4.7. Additional evidence from the priority full-text extraction batch

A focused extraction of four priority research records adds detail to the themes above, while also illustrating why study types and evaluation designs must remain separate. BigFlow-NIDS is principally a large-scale dataset-construction contribution: it integrates 66.9 million NetFlow records from four existing benchmark derivatives and retains a broad schema that includes endpoint identifiers and timestamps. Its scale is therefore not equivalent to 66.9 million independent observations from a newly captured network. The source lineage, possible overlap, label harmonisation and row-level provenance remain important audit requirements. The inspected article material does not establish a conventional independent predictive test protocol, so its dataset statistics should not be presented as classifier performance.

FlowTransformer provides a comparatively explicit account of preprocessing boundaries: the reported approach fits preprocessing on training data before applying it to the evaluation data. This is a positive reporting feature for leakage control. However, its 90:10 evaluation remains a within-dataset design in the inspected protocol; it does not establish temporal, host-disjoint or external-domain generalization. Its use of NSL-KDD alongside flow-format datasets also requires care, because connection-record benchmarks and NetFlow-derived records are not interchangeable experimental units.

The configurable flow-anonymisation study adds privacy preservation to the reliability discussion. It evaluates address anonymisation using UNSW-NB15 and topology-role information, with training-only category limiting and SMOTE reported for the training partition. This offers evidence about the privacy–utility trade-off, but the retained topology categories should be understood as deliberate structural information rather than assumed equivalent to raw address exposure. Its random holdout on a single benchmark topology does not establish transfer to other networks.

NFIoT-GATE-DTL represents a distinct flow-to-image subgroup. It transforms consecutive flow samples into image tensors and reports very high within-dataset metrics after substantial random under-sampling. These results need to be interpreted in light of the altered class prevalence. In addition, the inspected methods do not resolve whether image blocks were formed before or after train/validation/test partitioning. Because neighbouring samples may be dependent, the order of these operations is a material reproducibility question; it is not sufficient evidence to conclude that leakage occurred. The study should therefore be discussed as a promising representation design with unresolved partition-independence details, not as proof of a universally superior IDS representation.

Two further studies have now had their bibliographic records and publisher abstracts reconfirmed, but remain incomplete for detailed numerical synthesis. Choi et al. (2025) evaluate six filter-based feature-selection methods and two unsupervised IDS models on NF-BoT-IoT-v2 and NF-ToN-IoT-v2; the abstract reports mean detection-accuracy improvements of 38.36% for Isolation Forest and 2.84% for an autoencoder. These are abstract-level averages: the metric denominator, per-attack values, split protocol and uncertainty are not yet verified, so they should not be interpreted as percentage-point gains. ResDNViT (Wasswa et al., 2025) converts NetFlow feature matrices into ViT patches and evaluates CICIDS2017_improved, Bot-IoT, CICIoT2022 and N-BaIoT. Its N-BaIoT experiment trains on four of five device-use categories and tests on the remaining category. This is an unseen-device-category test within one dataset, not evidence of unseen-network or cross-dataset transfer. The publisher reports that data are available on request. Exact tables, partitioning details and uncertainty estimates remain pending; no secondary-source performance figures have been substituted for primary-table extraction.

## 5.6. Implications of the priority extraction for evidence interpretation

The priority batch reinforces three distinctions that should guide the final synthesis. First, dataset scale, dataset diversity and dataset independence are separate properties: combining multiple benchmark derivatives increases the number of records but does not automatically create independent traffic provenance. Second, leakage prevention should be evaluated from the documented order and fitting scope of each transformation, rather than inferred from high scores alone. Third, representation-specific designs—particularly graph and image transformations—create additional partitioning questions because endpoints, adjacent records or derived samples may remain statistically dependent across splits.

These findings support a reliability-oriented interpretation of model performance. High within-dataset scores are meaningful only relative to the benchmark lineage, label process, resampling strategy, transformation boundaries and intended deployment domain. Until the unresolved full-text and code-level questions are answered, these studies should contribute to qualitative synthesis with explicit qualifications rather than to pooled quantitative comparisons.
