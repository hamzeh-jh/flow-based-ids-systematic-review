# Feature Engineering and Dataset Reliability in Flow-Based Network Intrusion Detection

### A Systematic Literature Review

**Author:** Javad Hamzeh  
**Affiliation:** Islamic Azad University, Hamedan Branch, Iran  
**Degree:** M.Sc. Student in Artificial Intelligence  
**ORCID:** [0009-0003-8064-7743](https://orcid.org/0009-0003-8064-7743)  
**Email:** did.sevom@yahoo.com

---

## Abstract

Flow-based network intrusion detection has become an important approach for identifying malicious network activities without requiring continuous inspection of packet payloads. However, the reliability of reported detection performance depends not only on machine learning algorithms but also on feature engineering, dataset quality, preprocessing procedures, and evaluation protocols.

This systematic literature review investigates the relationship between feature engineering and dataset reliability in flow-based network intrusion detection systems. It examines feature extraction and selection, dataset construction and labeling, information leakage, evaluation reliability, explainability, and cross-domain generalization.

The review follows the PRISMA 2020 reporting framework.

## Research Objectives

1. Investigate commonly used NetFlow and network-flow features.
2. Examine feature relevance across different attack categories.
3. Assess dataset quality, labeling reliability, and class imbalance.
4. Identify information leakage and weaknesses in experimental evaluation.
5. Investigate generalization and real-world deployment challenges.

## Research Questions

- RQ1: Which network-flow features are used in intrusion detection?
- RQ2: Which features are informative for different attack categories?
- RQ3: How do dataset quality and limitations affect reported results?
- RQ4: What methodological weaknesses affect experimental evaluation?
- RQ5: What challenges limit deployment in real-world networks?

## Review Methodology

The review uses the PRISMA 2020 reporting framework. Search sources and their actual access status are reported transparently. Public bibliographic discovery has been performed through bounded OpenAlex and Crossref API retrieval, supplemented by publisher-native searches and citation chasing. Scopus and Web of Science were not searched because institutional access was unavailable; OpenAlex/Crossref are not equivalent substitutes. The current API harvest is a discovery sample, not an exhaustive search or a completed screening dataset.

Title/abstract machine-assisted triage is used only to prioritize manual review. It does not make final eligibility decisions. The review is conducted by a single author/reviewer; no independent dual-reviewer process is claimed.

## Main Review Dimensions

1. Feature Engineering
2. Dataset Quality and Bias
3. Evaluation Reliability
4. Explainability
5. Generalization and Deployment Readiness

## Repository Structure

```text
.
├── README.md
├── Flow_IDS_Systematic_Review_Extraction.xlsx
├── .github/workflows/          # Reproducible public-API harvest workflow
├── scripts/                    # API harvesting, deduplication, triage
├── data/
│   ├── raw_search/              # Raw API pages, logs, deduplicated records, triage queue
│   ├── studies/                 # Study-level evidence notes
│   └── *_template.csv           # Canonical screening/extraction/risk templates
├── docs/                        # Search, eligibility, PRISMA, synthesis, audit protocols
└── manuscript/                  # Draft manuscript, references, citation audit
```

## Research Transparency

This repository is intended to provide transparent documentation of the review methodology, literature screening, evidence extraction, and methodological assessments.

Preliminary records and templates must not be interpreted as a completed or fully verified systematic-review dataset. Final records will be updated following source verification and full-text assessment.

## Data and Code Availability

Research protocols, extraction templates, and verified supporting materials will be made available through this repository as the review progresses.

## Publication

**Target Journal:** Journal of Network and Computer Applications (JNCA), Elsevier.

A versioned research release and DOI will be considered after the underlying research materials have been verified and finalized.

## License

The repository license will be selected before the first formal research release.
