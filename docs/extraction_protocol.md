# Data Extraction Protocol

## Unit of analysis
The unit is the distinct study, not the dataset or model. Companion preprint/journal versions are linked to one Study_ID unless they report materially separate experiments.

## Minimum extraction evidence
For every included study, extract: bibliographic metadata; dataset/version; flow-generation method; feature set; preprocessing; identifier fields; split strategy; model; task; metrics; class imbalance; explainability; generalization; limitations; code/data availability.

## Verification
Every numeric result must have a page/table/figure reference. If a field cannot be established, code it as `Unclear` or `Not reported`; never infer it.

## Risk of bias
Assess six domains separately. Provide a short evidence note and exact source location for every judgment. Do not calculate a total score unless a justified, pre-specified scoring method is added.

## Screening
Record each database search separately, deduplicate exported records, screen title/abstract, then full text. Record one primary exclusion reason per full-text exclusion.

## Reproducibility
Preserve original database exports, search strings, screening decisions, extraction versions, and change log. Do not upload copyrighted full-text PDFs unless redistribution is explicitly permitted.


## Current risk-of-bias worksheet status (2027-01-01)
A provisional six-domain assessment is now entered for 26 distinct study records (156 domain-level judgments) in `data/risk_of_bias_template.csv`: 15 previously extracted studies plus 11 newly screened candidate records. The already represented Time Matters paper is not duplicated. The judgments are qualitative and domain-specific; no aggregate score is calculated. New-candidate judgments remain provisional because exact page/table/figure locators and a complete same-reviewer consistency pass remain pending.

## Reviewer and process transparency
This review is being conducted by a single author/reviewer. Do not describe title/abstract screening, full-text eligibility, extraction, or risk-of-bias assessment as independently duplicated by two reviewers. Any verification by the same reviewer is a consistency check, not independent inter-rater assessment. Disagreements or ambiguities in source reporting are documented as uncertainty rather than resolved by assumption.
