# Study extraction: Liu et al. (2022) — Error prevalence in CIC-IDS datasets

## Bibliographic record
- Authors: Lisa Liu, Gints Engelen, Timothy Lynar, Daryl Essam, Wouter Joosen.
- Title: “Error Prevalence in NIDS datasets: A Case Study on CIC-IDS-2017 and CSE-CIC-IDS-2018.”
- Venue: 2022 IEEE Conference on Communications and Network Security (CNS), pp. 254–263 (some indexes list 254–262; retain the discrepancy pending proceedings PDF verification).
- DOI: https://doi.org/10.1109/CNS56114.2022.9947235
- Status: Peer-reviewed conference paper.
- Supplementary materials: https://intrusion-detection.distrinet-research.be/CNS2022/
- Code: https://github.com/GintsEngelen/CNS2022_Code
- Relationship: Follow-on/expanded audit by an overlapping research team with Engelen et al. (2021). Treat as a distinct publication and dataset scope, but do not describe shared CICIDS2017 findings as independent replication.

## Review relevance
Directly relevant to dataset quality, labeling validity, feature-generation correctness, and benchmark reliability in flow-based NIDS. The work examines both CIC-IDS-2017 and CSE-CIC-IDS-2018 and provides corrected datasets and reverse-engineered labeling logic.

## Scope and evidence available
- The authors critically review the dataset-generation lifecycle for CIC-IDS-2017 and CSE-CIC-IDS-2018.
- The abstract and official supplementary site identify errors in attack orchestration, feature generation, documentation, and labeling.
- They report experiments demonstrating that these errors destabilize model results and challenge conclusions drawn from the original benchmarks.
- A recreated dataset and corrected labeling logic are made publicly available.
- The supplementary site provides per-dataset, per-attack labeling rules and examples of contaminated labels. For example, its CSE-CIC-IDS-2018 documentation identifies flows assigned to web-attack classes despite lacking expected attack payload, as well as background traffic mixed into attack windows.

## Main findings (conservative extraction)
1. **Lifecycle-wide error sources:** problems are not confined to model training; they can originate in attack orchestration, feature generation, dataset documentation, and labeling.
2. **Ground-truth reconstruction:** the authors reverse-engineer and correct labeling logic and release the logic for public inspection.
3. **Benchmark instability:** experiments show that dataset errors materially affect evaluation outcomes; exact metric deltas are not transcribed here because the proceedings full text was not accessible for line-by-line verification.
4. **Cross-dataset relevance:** the audit includes both CIC-IDS-2017 and CSE-CIC-IDS-2018, making it relevant to derived flow datasets that reuse the same generation tools and labeling conventions.
5. **Transparency recommendation:** dataset releases should include executable labeling logic and detailed documentation.

## Risk-of-bias notes (provisional)
- Dataset construction/label quality: **High concern for the audited original CIC releases** — the authors document errors in labeling and data generation.
- Feature/identifier leakage: **Unclear** — the primary focus is error prevalence and dataset construction, not a systematic identifier-leakage test.
- Preprocessing leakage: **Unclear** — no general fit/transform leakage audit established from the accessible evidence.
- Evaluation/partitioning: **Some concerns** — experiments establish that corrected data changes benchmark outcomes, but detailed split procedures require full-text verification.
- Metrics/class imbalance: **Unclear** — do not infer metric reliability or class-balance handling from the abstract alone.
- Generalization/deployment: **Some concerns** — benchmark-specific data errors undermine external validity; this paper does not by itself establish performance on independent operational networks.

## Limitations and evidence boundaries
- The proceedings full text was not available in the accessible sources during this extraction. Exact experiment settings, numerical performance changes, sample counts, and detailed feature-level findings must be checked against the full paper before quantitative synthesis.
- The supplementary website is detailed but is companion material from the same study, not an independent publication.
- This paper overlaps substantially with Engelen et al. (2021) on CICIDS2017. Do not count shared observations as independent corroboration; use this paper for its expanded CICIDS2017/CSE-CIC-IDS2018 scope.
- Corrected benchmark files do not eliminate limitations inherent in controlled testbeds or establish production-network representativeness.

## Evidence sources
- Official project page and abstract: https://intrusion-detection.distrinet-research.be/CNS2022/
- CIC-IDS-2017 supplementary labeling documentation: https://intrusion-detection.distrinet-research.be/CNS2022/CICIDS2017.html
- CSE-CIC-IDS-2018 supplementary labeling documentation: https://intrusion-detection.distrinet-research.be/CNS2022/CSECICIDS2018.html
- Code: https://github.com/GintsEngelen/CNS2022_Code
- DOI: https://doi.org/10.1109/CNS56114.2022.9947235
