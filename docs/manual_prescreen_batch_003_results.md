# Manual title/abstract pre-screen — batch 003 (records 61–90)

Date: 2027-01-02

This is an assistant-supported, single-reviewer preliminary assessment of records 61–90 from the machine-generated discovery queue. It is not independent dual-review screening, not full-text eligibility screening, and not a PRISMA final count.

## Triage outcome

| Provisional disposition | Records |
|---|---:|
| Advance to full text | 1 |
| Exclude from the flow-record primary synthesis | 29 |
| **Total assessed** | **30** |

## Key decision: HTTP-flood paper (record 83)

Sreeram and Vuppala, “HTTP flood attack detection in application layer using machine learning metrics and bio inspired bat algorithm” (DOI: 10.1016/j.aci.2017.10.003), is relevant to application-layer DDoS detection but does not use flow records as its experimental unit. The paper describes CAIDA 2007 transaction/session data, constructs absolute-time-interval records, and classifies those aggregate records using five engineered attributes. It is therefore excluded from the flow-record primary synthesis, but may be cited as adjacent background if the manuscript discusses application/session-level detection. This is an explicit scope decision, not a judgement that the paper is poor quality.

## Priority for full-text extraction: record 86

Korium et al., “Intrusion detection system for cyberattacks in the Internet of Vehicles environment” (DOI: 10.1016/j.adhoc.2023.103330), evaluates CIC-IDS-2017, CSE-CIC-IDS-2018 and CIC-DDoS-2019 using flow-analysis-derived data. The publisher's full text discusses flow features and potential shortcut attributes including Flow ID, source/destination IP and timestamp. This makes it directly relevant to feature reliability and leakage-risk analysis. Full extraction must still verify flow generation, partitioning, feature removal, class-wise metrics and whether the reported merged-dataset result has a leakage-safe split.

## Remaining records

The other 28 items are clearly unrelated to network intrusion detection or flow-based traffic analysis based on their titles and bibliographic metadata (chemistry, environmental health, biomedical topics, medical imaging, acoustics, manufacturing and related domains). They are provisionally excluded from the primary synthesis. Retain the complete audit trail in the batch CSV; the author should confirm the exclusion decisions in the master screening register.

## Methodological note

Because the review is single-author, these decisions must not be represented as independent dual-reviewer screening. No final PRISMA exclusion or inclusion count is inferred here.
