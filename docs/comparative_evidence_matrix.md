# Comparative Evidence Matrix — Core Flow-IDS Studies

**Status:** Living evidence synthesis; not the final systematic-review results.  
**Review cut-off:** 30 December 2026.

| Study | Study design / datasets | Main feature or evaluation focus | Main evidence | Principal caveat |
|---|---|---|---|---|
| Sarhan, Layeghy & Portmann (2021), arXiv:2108.12732 | Feature analysis across UNSW-NB15, ToN-IoT, CSE-CIC-IDS2018 and NetFlow variants | Chi-square, Information Gain, correlation; feature subset size; removal of IPs, ports, IDs and timestamps | Feature ranking varies by dataset/selector; selected subsets sometimes approach full-set performance; TTL-derived features may capture dataset topology artifacts | Preprint status; random split; preprocessing/selection order not fully clear; no temporal/cross-dataset transfer |
| Ha Thanh (2026), TAN-IDS, PLOS ONE 21(4), e0346801 | Two-domain framework: UNSW-NB15 NetFlow and NF-CSE-CIC-IDS2018 | Shared 8-D NetFlow interface; in-domain, cross-domain, mixed-domain, 5% target-label fine-tuning | High in-domain macro-F1 contrasts with cross-domain degradation; some models collapse to zero attack recall; mixed training and fine-tuning often improve results | Only two datasets; binary labels; numeric ports retained; fixed random splits; single runs/no CIs |
| Schraven, Windmann & Niggemann (2026), ICISSP, DOI 10.5220/0014463900004061 | MAWILab v1.1-derived multi-year real backbone traffic | Time-respecting evaluation, long-horizon temporal drift, nAUT | Models degrade on future years; 2–3 year training windows offer a useful benchmark-specific trade-off | Inherited MAWILab label uncertainty; binary framing; one underlying annotation ecosystem; verify pipeline details for feature leakage |

## Cross-study synthesis

1. **Feature utility is contextual.** The Sarhan study indicates that feature rankings and useful subset sizes vary by dataset and selector; a universal feature ranking should not be assumed.
2. **Dataset reliability and deployment validity are coupled.** Dataset-specific artifacts (e.g., TTL/topology dependence) can produce apparently strong results without proving robust detection behavior.
3. **Random in-dataset testing is insufficient for deployment claims.** TAN-IDS shows marked cross-dataset performance degradation despite high in-dataset scores.
4. **Temporal drift is a distinct generalization axis.** MAWIFlow evaluates future-time performance, which is not interchangeable with cross-dataset transfer.
5. **Mitigation strategies require careful interpretation.** Mixed-domain training and limited-label fine-tuning can help, but benefits depend on model and transfer direction; temporal training-window recommendations are benchmark-specific.
6. **Reporting quality affects confidence.** Single-run experiments without uncertainty estimates and unclear preprocessing order should be treated as evidence limitations, not automatically as proven leakage.

## Evidence boundaries

- Do not compare accuracy/F1 values across studies as if tasks, labels, datasets, and splits were identical.
- Do not combine binary anomaly detection and multi-class attack-family classification without separate strata.
- Do not count the 2025 arXiv and 2026 proceedings versions of MAWIFlow twice.
- The 2024 Sarhan *Feature extraction for machine learning-based intrusion detection in IoT networks* journal article (DOI 10.1016/j.dcan.2022.08.012) is retracted and excluded from the valid evidence synthesis; see `docs/retraction_and_version_control_log.md`.
- The 2021 Sarhan *Feature Analysis* preprint (arXiv:2108.12732) is a separate bibliographic record and must be assessed independently.

## Study records

- `data/studies/SARHAN-2021-feature-analysis.md`
- `data/studies/HATHANH-2026-TANIDS.md`
- `data/studies/SCHRAVEN-2026-MAWIFLOW.md`

## Remaining work

Continue full-text verification and extraction for the remaining eligible candidate studies, then finalize the domain-wise risk-of-bias synthesis. PRISMA counts remain unassigned until full database exports and screening are complete.
