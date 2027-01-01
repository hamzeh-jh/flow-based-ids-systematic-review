# Preliminary Candidate Screening Decisions

**Review:** Feature Engineering and Dataset Reliability in Flow-Based Network Intrusion Detection: A Systematic Review  
**Cut-off date:** 30 December 2026  
**Status:** Preliminary verification log — not the final PRISMA screening record.

This document records decisions about candidate records located during the current source-verification step. It does not represent a complete database search, and these records must not be used to calculate PRISMA totals.

| Candidate record | Verification and relevance | Preliminary decision | Reason / action |
|---|---|---|---|
| Sarhan, Layeghy & Portmann, *Feature Analysis for Machine Learning-based IoT Intrusion Detection* (arXiv:2108.12732; Research Square DOI: 10.21203/rs.3.rs-2035633/v1) | Directly studies feature ranking and reduction on UNSW-NB15, CSE-CIC-IDS2018, ToN-IoT and their NetFlow variants. Uses Chi-square, Information Gain and correlation; evaluates DFF and RF. | **Provisional core inclusion** | Strong fit for RQ1/RQ2 and feature reliability. Treat arXiv and Research Square versions as one study, not two. Peer-review status is not established; classify as preprint/posted content unless a peer-reviewed version is verified. Link related 2024 journal follow-up separately and check for overlapping experiments. |
| Ha Thanh, *A Transfer-Aware, Deployment-Oriented Evaluation Framework for NetFlow-Based Intrusion Detection Systems (TAN-IDS)* (PMC13061228) | Directly addresses NetFlow, shared feature schema, in-dataset and cross-dataset evaluation, mixed-domain training and target-domain fine-tuning. Reports train-only scaling and exclusion of raw IP addresses. | **Provisional core inclusion** | Strong fit for RQ3–RQ5. Verify journal, DOI, publication date, full author metadata and exact tables before final extraction. Its stated limitations include two datasets, single runs and no confidence intervals/statistical testing. |
| Schraven, Windmann & Niggemann, *MAWIFlow Benchmark: Realistic Flow-Based Evaluation for Network Intrusion Detection* (arXiv:2506.17041, 2025) | Flow benchmark generated from MAWILab traces; uses temporally distinct periods and evaluates temporal degradation. | **Provisional inclusion; preprint stratum** | Strong relevance to dataset realism and temporal evaluation. Keep distinct from peer-reviewed evidence; verify the repository, dataset release and any later peer-reviewed version. |
| *Failure modes in machine learning-based intrusion detection: Partitioning inflation, identifier leakage, multi-class collapse, and dataset-specific feature dependence* (Heliyon, article e45839; search result reports January 2027) | Highly relevant to partitioning, identifiers, class collapse and cross-dataset transfer. | **Exclude from the defined review period; retain as post-cut-off update** | The stated review cut-off is 30 December 2026. Do not include a 2027 publication in the main synthesis unless the protocol's date range is formally amended before final screening. |
| “SHAP-Guided Feature Selection for Cross-Dataset Generalization” | No sufficiently reliable bibliographic record, DOI or publisher page verified in this screening step. | **Do not screen as an eligible study yet** | Treat as an unverified search lead, not a real included/excluded study. Re-enter only if an exact record is found. |
| “Leakage-Controlled Cross-Dataset Evaluation” | No sufficiently reliable bibliographic record, DOI or publisher page verified in this screening step. | **Do not screen as an eligible study yet** | The phrase may describe a topic rather than an identifiable publication. Require exact title, authors and DOI/URL before screening. |

## Screening safeguards

1. The decisions above are provisional and based on title/abstract and accessible record content; full-text eligibility is still required.
2. A preprint is not equivalent to a peer-reviewed journal article. Keep publication type explicit in the evidence table.
3. Companion versions and follow-up studies must be linked to prevent double-counting the same experiment.
4. The 2027 Heliyon paper is retained only as a post-cut-off alert; it does not count toward the review's eligible set.
5. Do not infer leakage from incomplete reporting. Record unclear split or preprocessing details as **Unclear / Not reported** until the full text resolves them.

## Verified source links

- Sarhan et al. (arXiv): https://arxiv.org/abs/2108.12732
- Sarhan et al. (Research Square): https://doi.org/10.21203/rs.3.rs-2035633/v1
- TAN-IDS (PubMed Central): https://pmc.ncbi.nlm.nih.gov/articles/PMC13061228/
- MAWIFlow (arXiv): https://arxiv.org/abs/2506.17041
- Post-cut-off Heliyon paper: https://www.sciencedirect.com/science/article/pii/S240584402601354X

**Next required action:** retrieve and audit the complete texts of the provisional core studies, record exact page/table/figure evidence, and then populate the extraction and risk-of-bias sheets. No PRISMA counts are assigned in this document.
