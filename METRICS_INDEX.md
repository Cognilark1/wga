# Semantic metrics lineage

| Artifact | Epoch | Effective state | Supersedes / origin |
| --- | --- | --- | --- |
| data/semantic_metrics_rules21.json | Rules 21 | Frozen historical projection; no site-attribution denominator | none |
| data/semantic_metrics_v2.json | C | SUPERSEDED | none |
| data/semantic_metrics_phase_f.json | F | ORIGIN, retained | supersedes C; compared by O |
| data/semantic_metrics_epoch_o.json | O | CURRENT, revised instrument | origin F; supersedes none |

The authoritative overlay `data/metric_lineage_epoch_o.json` pins whole files and reciprocal origin/comparison edges. O does not erase F: it re-derives the endpoint under revised logic at runtime commit b4c1164369074f2a4984a687fa94e938c63cb444. F/C bytes are unchanged; the overlay scopes their historical embedded states. Portable O summaries use B0/B1/B2; raw records keep their original labels. Pre-editorial O summaries remain in data/editorial_before. Five repeated evaluations share the same frozen vectors: independent_trials is false and the effective denominator remains 360. Per-repetition outcome pins are in data/repetition_pins_epoch_o.json; F state-conditioned timings remain in data/latency_states_phase_h.json.

Page/claim reports: M and O are historical, linked to their archived source/PDFs; data/page_claim_report_editorial.json is historical; data/page_claim_report_closure.json is CURRENT. Each uses writeup_source_sha256, content_sha256 and a byte hash identifying its archived PDF. Historical density notes retain M 392, O 406 and editorial 368 source words; current page 4 has 350 and density_flags is empty at the unchanged 350-word threshold. C17/C21 display three decimals; exact values remain in pinned C/F JSON. Root WRITEUP.md and the current archived source must have identical hashes.
