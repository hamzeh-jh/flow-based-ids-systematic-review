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
