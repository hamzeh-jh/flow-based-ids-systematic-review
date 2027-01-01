# Roponena, Poļaka & Grabis (2025) — Real-NetFlow Feature Preparation and Unsupervised Anomaly Detection

## Bibliographic record and version relationship
Evita Roponena, Inese Poļaka, and Jānis Grabis. “Anomaly detection in netflow traffic: workflow for dataset preparation and analysis.” *Frontiers in Computer Science*, 7 (2025), Article 1676362. Published 3 November 2025. DOI: 10.3389/fcomp.2025.1676362. Open full text: https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2025.1676362/full.

The article explicitly describes itself as complementary to the authors' 2024 IEEE conference paper, “NetFlow Anomaly Detection Dataset Creation for Traffic Analysis” (DOI 10.1109/ITMS64072.2024.10741602). These are closely related outputs from the same research programme, using the same institutional NetFlow collection and feature-engineering pipeline. Treat them as one study line for counting underlying empirical evidence; the 2025 journal article is the fuller record and the 2024 conference paper should not be counted as an independent dataset or replication.

## Study design and data provenance
The study follows design science research with four iterative design cycles. NetFlow v9 records were collected in JSON from multiple switches and routers at Riga Technical University. The traffic represents a real institutional network rather than a public synthetic benchmark. IP addresses were pseudonymized, but the authors state that the original values can be restored for validation. The dataset is not publicly available because it contains personal data; access is by request to the corresponding author.

The initially selected fields include source/destination address, flow start/end time, bytes, packets, and TCP flags. Records with NaN values were excluded; data types were normalized and the integer TCPFlags field was expanded into individual binary flag indicators. Initial aggregation used 10-minute windows based on TimeFlowEnd and grouping by time and source IP.

## Feature engineering
Two method-specific feature sets were developed:
- **SoF1 (clustering):** the final table lists 27 fields, of which 24 are used for clustering after excluding SrcAddr, TimeFlowEnd, and WeekDay. Features include byte/packet totals, averages, minima, maxima and variances; flow-duration statistics; total flow count; unique source-IP connection count; and TCP FIN/SYN/RST/PSH/ACK/URG/ECE/CWR counts.
- **SoF2 (time series):** the paper describes 12 input features and two outputs (Packets and Bytes). Inputs include duration, weekday, TCP flag indicators, and time delta between the current and preceding sample. The LSTM forecasts next-step packet and byte values.

A reporting nuance should be retained: the abstract says 24 features for clustering and 14 for LSTM; the Results section says SoF1 has 27 total fields (24 used by clustering) and SoF2 has 12 inputs plus two outputs. This is reconcilable as 24 model features plus three preprocessing/context fields and 12+2 for SoF2, but the distinction should be explicit when tabulating feature counts.

## Detection methods and reported results
- **K-means:** Spark K-means with Euclidean distance; PCA reduces the 24-dimensional clustering representation to two dimensions for visualization and outlier analysis. The data are separated into eight subdatasets by workday/weekend and time-of-day (morning, day, evening, night). A distance threshold is used to flag outliers. The authors report correctly identifying an average of 83.3% of the manually induced anomalous flows.
- **LSTM:** a six-layer model (two LSTM, two dense, dropout and batch normalization) uses the previous ten observations to forecast the next step. Forward and backward flows are modelled separately. The thresholding procedure differs by direction: forward flow uses an upper threshold; backward flow uses upper and lower thresholds. Reported true-outlier identification for both bytes and packets is 96.42% in forward flows and 55.57% in backward flows. For bytes alone, the respective figures are 95.32% and 59.58%; for packets, 93.51% and 30.48%.
- The forecasting metrics are MSE 2.95/0.72, MAE 0.99/0.47, R² 0.29/0.32, and extremely large MAPE values (2.9E+14/1.36E+14) for forward/backward flows. The paper stresses that lower forecasting error for backward flows does not mean better anomaly detection: forward anomalies are more pronounced and easier to detect by thresholding.
- **Combined reliability estimate:** the authors combine K-means and LSTM binary outputs using Bayes' theorem and assume conditional/independent model correctness in the derivation. Reported agreement cases yield reliability estimates 0.99 (forward) and 0.86 (backward); disagreement probabilities are direction-dependent (0.83/0.17 and 0.21/0.79). These are model-based estimates derived from empirical performance, not externally calibrated probabilities.

The injected anomalies are created by overloading selected web servers using Apache JMeter from a known IP address. The study therefore validates detection primarily against controlled high-load anomalies, not a broad taxonomy of confirmed malicious attacks.

## Dataset reliability and methodological caveats
1. **No public dataset:** the raw institutional traffic cannot be independently reprocessed by external researchers, limiting reproducibility and independent verification.
2. **Limited anomaly diversity:** the authors state that the current data include anomalies reflecting high-load conditions only. This does not establish detection of scans, malware command-and-control, credential attacks, exfiltration, or other attack families.
3. **Label/ground-truth scope:** the baseline real traffic is unlabeled; known anomalies are manually induced through load testing. This provides a controlled positive set but not comprehensive operational ground truth.
4. **IP dependence:** source IP is used for aggregation and UniqueIPfromSource is a feature; IP addresses are pseudonymized but reversible by the authors. This may be useful for device-specific baselines, yet can encode host identity and topology. No anonymized-host holdout or IP-ablation test is reported.
5. **Time-of-day segmentation:** eight workday/weekend and time-of-day subsets explicitly model periodic traffic patterns. This is a sensible operational baseline strategy but could overfit institution-specific schedules; transfer to other organizations or changed schedules is not evaluated.
6. **Outlier is not synonymous with attack:** the paper acknowledges that anomalous model outputs need not be actual malicious events. The manually induced load anomalies do not establish precision against naturally occurring benign bursts.
7. **K-means threshold heuristic:** the distance threshold is set using the midpoint of maximum and minimum distances. Sensitivity to contamination, cluster shape, and threshold calibration is not fully evaluated.
8. **PCA role:** the text describes reduction from 24 to two dimensions before clustering/outlier calculation; clarify whether clustering itself is performed in reduced space, because this affects information retention and reproducibility.
9. **LSTM distribution assumption:** the quantile/IQR thresholding procedure assumes symmetric error distributions, which the authors acknowledge is not satisfied; they report fewer false positives than alternative thresholds, but no broad external validation.
10. **Bayesian independence assumption:** the reliability formula assumes independence of model correctness. Both models use the same underlying institutional traffic and related flow observations, so independence is not demonstrated. Reported reliability values should be interpreted as conditional model estimates, not calibrated real-world confidence.
11. **Scalability:** authors identify possible challenges when extending preprocessing/aggregation to higher traffic rates and greater flow diversity; no production throughput benchmark is reported.
12. **Feature-count reporting:** abstract and results describe SoF1/SoF2 counts at different levels (24/14 versus 27 total and 12+2); preserve the distinction rather than silently selecting one number.

## Review relevance
- Feature Engineering: two task-specific feature representations, 10-minute aggregation, directional time-series and TCP flag decomposition.
- Dataset Quality and Bias: real institutional traffic, privacy-driven non-public data, manually injected high-load anomalies, limited attack diversity, host/time-of-day dependence.
- Evaluation Reliability: no conventional train/test split and broad external validation; empirical detection rates are specific to injected anomaly scenarios.
- Explainability: feature statistics and outlier distances offer some diagnostic traceability, but no systematic per-event explanation or validated attribution.
- Generalization and Deployment Readiness: real-network provenance is valuable, but one university network, no cross-organization test, and stated scalability limitations prevent broad deployment claims.

## Provisional risk-of-bias assessment
- D1 Dataset bias/label quality: **High** — underlying traffic is unlabeled and positive anomalies are limited to manually induced high-load conditions; not a representative attack ground truth.
- D2 Feature/identifier leakage: **Some concerns** — source IP and unique-source-IP features may encode device identity; pseudonymization is reversible for the authors; no host-disjoint test.
- D3 Preprocessing leakage: **Unclear** — the article does not describe a conventional held-out predictive pipeline with clear fit scopes.
- D4 Evaluation/data partitioning: **High** — results rely on controlled injected anomalies and do not establish independent temporal/host/cross-network evaluation.
- D5 Metric/class imbalance: **Some concerns** — detection rates and regression metrics are reported, but conventional class-sensitive metrics and calibrated false-alarm estimates on broad labeled traffic are absent.
- D6 Generalization/deployment: **High** — one institutional network, limited anomaly types, no external transfer, and no high-rate operational benchmark.

## References
Roponena, E., Poļaka, I., & Grabis, J. (2025). Anomaly detection in netflow traffic: workflow for dataset preparation and analysis. *Frontiers in Computer Science*, 7, 1676362. https://doi.org/10.3389/fcomp.2025.1676362

Related conference output (same research line; do not double-count): Roponena, E., Poļaka, I., & Grabis, J. (2024). NetFlow Anomaly Detection Dataset Creation for Traffic Analysis. *2024 IEEE 65th International Scientific Conference on Information Technology and Management Science of Riga Technical University*, 52–57. https://doi.org/10.1109/ITMS64072.2024.10741602
