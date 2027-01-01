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
