# Study extraction: Layeghy & Portmann (2023) — Explainable Cross-domain Evaluation

## Bibliographic record
- Authors: Siamak Layeghy and Marius Portmann.
- Published title: **Explainable Cross-domain Evaluation of ML-based Network Intrusion Detection Systems**.
- Journal: *Computers & Electrical Engineering*, Volume 108, May 2023, article 108692.
- DOI: https://doi.org/10.1016/j.compeleceng.2023.108692
- Publisher record: https://www.sciencedirect.com/science/article/pii/S0045790623001167
- Earlier preprint: “On Generalisability of Machine Learning-based Network Intrusion Detection Systems,” arXiv:2205.04112 (9 May 2022), https://arxiv.org/abs/2205.04112.
- **Version control:** Treat the 2022 arXiv preprint and 2023 journal article as one study, not two independent studies. The published title differs, and the publisher abstract reports eight models, whereas the preprint abstract reports seven. Use the journal article as the primary bibliographic record; do not silently transfer all preprint-level details to the revised journal version where they may differ.

## Review relevance
Directly relevant to evaluation reliability and cross-dataset generalization in NetFlow-based NIDS. The study deliberately distinguishes domain-specific evaluation (train/test within one dataset) from cross-domain evaluation (train on one dataset, test on another).

## Datasets and representation
The detailed preprint describes four common-format NetFlow datasets:
- NFv2-UNSW-NB15
- NFv2-CIC-2018
- NFv2-ToN-IoT
- NFv2-BoT-IoT

The preprint states that these are converted to a common NetFlow representation with 43 features. For unsupervised experiments, balanced variants with a “-b” suffix are used because of severe attack/benign imbalance in some source datasets. Dataset conversion and labeling are inherited from the referenced NetFlow dataset-generation work; this study is not an independent re-annotation audit.

## Experimental design
- Domain-specific baseline: training and evaluation use subsets of the same dataset.
- Cross-domain: each dataset is used as a source domain and each of the other three as a target domain, without target-domain training in the reported transfer test.
- Four supervised models are named in the detailed preprint: Extra Trees, Random Forest, feed-forward neural network (five hidden layers, ten nodes per layer), and LSTM (same stated layer/node configuration).
- The preprint names three semi-supervised/one-class anomaly models: Isolation Forest, one-class SVM (oSVM), and SGD-based one-class SVM (SGD-oSVM). The 2023 publisher abstract reports **eight** models in total; the exact eighth-model identity and any other revision differences must be checked against the final publisher full text before reproducing a complete model inventory.
- The preprint says default library hyperparameters were used to reduce tuning-induced overfitting.
- SHAP values are used to examine feature contributions and interpret differences between source/target combinations.

## Quantitative evidence (preprint version; do not attribute automatically to revised journal tables)
- Domain-specific supervised F1 scores were often high. For example, NFv2-BoT-IoT yielded approximately 99.76–99.92% across the four listed supervised models; NFv2-CIC-2018 results varied substantially, from 46.27% (feed-forward) to 95.44% (Random Forest).
- The preprint reports an average supervised F1 performance decay of **56.28%** when testing on a dataset other than the training dataset.
- For its three unsupervised models, it reports an average performance decay of **28.33%** under cross-domain evaluation.
- These are averages under the authors’ specific datasets, models, and calculation protocol; they are not universal estimates of expected deployment degradation.
- Cross-domain transfer is asymmetric: reversing source and target can materially change performance. The authors report no model that generalizes across every source/target combination.

## Feature and dataset-reliability interpretation
The SHAP analysis links strong performance in some model–dataset combinations to one or more features whose values strongly correspond with Attack/Benign labels in that dataset. When feature distributions or label associations differ in the target dataset, the apparent decision rule may not transfer. This is evidence of dataset-/domain-specific feature–label association and distribution shift; it is **not, by itself, proof of direct train/test leakage**.

## Risk-of-bias notes (provisional)
- Dataset construction/label reliability: **Some concerns** — four benchmark datasets share a common converted feature representation, but the study does not independently validate original labels or establish real-world representativeness.
- Feature/identifier leakage: **Unclear** — the accessible preprint/publisher material does not provide enough verified detail here to conclude that identifier shortcuts are present or absent.
- Preprocessing leakage: **Unclear** — do not infer leakage without verified fit/transform order from the final paper.
- Evaluation/partitioning: **Low concern for the cross-domain separation design**, as the target dataset is held out from model training in the described protocol; domain-specific random partition details still need checking in the final version.
- Metrics/class imbalance: **Some concerns** — F1 is reported; extreme imbalance motivated balanced variants for unsupervised experiments, which changes the evaluated class distribution.
- Generalization/deployment: **Some concerns** — explicit cross-dataset tests are a strength, but four benchmark datasets do not establish generalization to operational networks or temporal future traffic.

## Limitations and extraction cautions
1. The journal abstract reports eight models; the detailed 2022 preprint reports seven. Reconcile the final model inventory and numerical tables against the published full text before final quantitative synthesis.
2. The preprint’s 56.28% and 28.33% average decays are version-specific and must be labeled as preprint-reported values unless confirmed unchanged in the journal article.
3. The datasets are benchmark datasets converted into common NetFlow format; shared feature compatibility does not guarantee equivalent traffic distributions, labeling quality, or operational realism.
4. Cross-dataset evaluation is not temporal evaluation. It should be synthesized separately from MAWIFlow-style forward-in-time testing.
5. SHAP association analysis is explanatory evidence, not causal proof of why a feature behaves differently.

## Evidence sources
- Publisher record and abstract: https://www.sciencedirect.com/science/article/pii/S0045790623001167
- DOI: https://doi.org/10.1016/j.compeleceng.2023.108692
- Detailed earlier preprint: https://arxiv.org/abs/2205.04112
