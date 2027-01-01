# Study extraction: Engelen, Rimmer & Joosen (2021) — CICIDS2017 dataset audit

## Bibliographic record
- Authors: Gints Engelen, Vera Rimmer, Wouter Joosen.
- Title: “Troubleshooting an Intrusion Detection Dataset: the CICIDS2017 Case Study.”
- Venue: 2021 IEEE Security and Privacy Workshops (SPW), pp. 7–12.
- DOI: https://doi.org/10.1109/SPW53761.2021.00009
- IEEE record: https://ieeexplore.ieee.org/document/9474286
- Supporting extended documentation and corrected artifacts: https://intrusion-detection.distrinet-research.be/WTMC2021/
- Code/tool: https://github.com/GintsEngelen/WTMC2021-Code and https://github.com/GintsEngelen/CICFlowMeter
- Evidence type: peer-reviewed conference paper plus author-maintained supplementary documentation. The supplementary web page expands the paper; it is not an independent study.

## Review relevance
Highly relevant to dataset quality, flow construction, feature extraction, labeling validity, and evaluation reliability. Although the audit focuses on CICIDS2017 and CICFlowMeter rather than exclusively on NetFlow/IPFIX, its findings directly inform the reliability risks of flow-based IDS datasets and the interpretation of derived flow features.

## Dataset and audit scope
- CICIDS2017, generated from PCAP traffic and converted to flow-level CSV using CICFlowMeter.
- The paper describes more than 2.8 million traffic traces, 15 classes, and 80 manually engineered high-level features; the flow extractor output is described as 83 features excluding the label.
- The authors inspect the dataset-generation pipeline: attack simulation, flow construction, labeling, feature extraction, and ML benchmarking.
- Their corrected version is regenerated from the original PCAPs using a modified feature extractor and revised labeling logic.

## Main findings
1. **TCP flow termination defect:** the original CICFlowMeter terminated a TCP flow on the first FIN packet rather than after the connection's FIN exchange. The resulting short “TCP appendices” were reported as 25.9% of the entire dataset. These artefacts could inherit the label of the original connection despite containing only leftover ACK/FIN packets.
2. **Flow direction and labels:** timeout/appendix interactions could reverse the direction assigned to a subsequent flow. Because labeling depended on source/destination direction, some malicious traffic could be labeled benign.
3. **Attempted attacks:** labeling based mainly on attacker/victim IPs and time windows marked some empty or failed connections as attacks even when no forward payload demonstrated that the attack behavior occurred within that individual flow. The authors introduced “X - Attempted” labels for such cases.
4. **Feature extraction defects:** the paper and supplementary documentation identify errors including TCP flag counters, duplicated Fwd Header Length, and implementation issues affecting flow statistics. The absolute-timestamp issue described in the extended documentation is noted as a tool implementation defect that did not affect the already-generated CICIDS2017/CSE-CIC-IDS2018 files, but could affect newly generated data using the faulty version.
5. **Attack-simulation validity:** the DoS Hulk implementation used in the dataset did not implement the intended Keep-Alive behavior. The authors caution that a model could learn the behavior of the misimplemented tool rather than a representative DoS pattern.
6. **Shortcut/generalization risk:** server configuration and timeout behavior may create dataset-specific signatures (for example, timing patterns) that fail to transfer to different server configurations.
7. **Magnitude of correction:** the paper reports that more than 20% of original traffic traces were reconstructed or relabeled. It also reports that more than 25% of flows were meaningless artefacts, reaching about 50% for some attack categories. These are distinct reported quantities and must not be conflated.

## Corrective actions and artifacts
- Modified CICFlowMeter flow termination behavior.
- Revised treatment of empty/failed attack connections using “Attempted” labels.
- Regenerated CICIDS2017 flow data from original PCAPs and revised labeling.
- Published source code, documentation, and corrected dataset artifacts.
- The authors report improved ML benchmark results after correction; these should be interpreted as evidence that data-pipeline defects materially affected evaluation, not as proof that the corrected benchmark is fully representative of production networks.

## Risk-of-bias notes (provisional)
- Dataset construction/label quality: **High concern for the original CICIDS2017 release in the specific audited pipeline** — direct packet/flow and label inconsistencies were identified. This is a dataset-specific judgment, not a claim about all flow datasets.
- Feature/identifier leakage: **Unclear** — the main contribution is pipeline correctness and labeling, not a systematic identifier-leakage audit.
- Preprocessing leakage: **Unclear** — no general train/test preprocessing leakage assessment is established by this audit.
- Evaluation/partitioning: **Some concerns** — benchmark results are used to illustrate correction impact; this is not a comprehensive comparison of modern leakage-safe or temporal split strategies.
- Metrics/class imbalance: **Some concerns** — class composition and attempted-flow treatment materially affect the benchmark; avoid interpreting a single aggregate score without class-level context.
- Generalization/deployment: **High concern for deployment claims based solely on the original benchmark** — simulator/tool/server-specific artefacts can become shortcuts. The study does not itself prove performance on independent production networks.

## Interpretation for this review
This study supports treating dataset reliability as an upstream condition for feature reliability and evaluation validity. A feature can be computed correctly from a flow and still encode a capture-tool defect, labeling convention, or testbed-specific behavior. Such features may yield strong within-dataset scores while failing to represent the intended attack phenomenon.

## Limitations and cautions
- The study is a deep audit of one benchmark pipeline, not a systematic audit of all CIC-family datasets or all flow datasets.
- Some findings are specific to the original CICFlowMeter version and original CICIDS2017 release; verify tool version and dataset revision before applying them to a derivative dataset.
- The authors did not rerun the entire attack simulation; the corrected dataset therefore does not eliminate all limitations of the controlled testbed.
- The extended documentation is supplementary material from the same research team, not a second independent publication.
- Distinguish “TCP appendices” (25.9% of dataset), “meaningless artefact flows” (>25%, some classes ~50%), and “traces reconstructed or relabeled” (>20%): they refer to different reported measures.

## Evidence sources
- Full paper PDF: https://intrusion-detection.distrinet-research.be/WTMC2021/Resources/wtmc2021_Engelen_Troubleshooting.pdf
- IEEE Xplore: https://ieeexplore.ieee.org/document/9474286
- Extended documentation: https://intrusion-detection.distrinet-research.be/WTMC2021/extended_doc.html
- Corrected dataset and tool notes: https://intrusion-detection.distrinet-research.be/WTMC2021/tools_datasets.html
