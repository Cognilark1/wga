# Semantic metrics lineage

| Artifact | Epoch | Effective state | Supersedes |
| --- | --- | --- | --- |
| data/semantic_metrics_rules21.json | Rules 21 | Frozen historical projection; no site-attribution denominator | none |
| data/semantic_metrics_v2.json | C | SUPERSEDED | none |
| data/semantic_metrics_phase_f.json | F | SUPERSEDED via lineage overlay | data/semantic_metrics_v2.json |
| data/semantic_metrics_epoch_o.json | O | CURRENT | data/semantic_metrics_phase_f.json |

The authoritative reciprocal C/F/O edges are in data/metric_lineage_epoch_o.json, with whole-file hash pins. F and C bytes remain unchanged; F's embedded CURRENT state is historical and overridden only in the lineage manifest. Epoch O is projected from its own recorded raw outputs, not historical attribution. It records runtime commit b4c1164369074f2a4984a687fa94e938c63cb444. Reusing frozen vectors does not add independent trials or increase the effective denominator. Prior F state-conditioned timings remain in data/latency_states_phase_h.json.

Page/claim report lineage: data/page_claim_report_phase_m.json is HISTORICAL and superseded by data/page_claim_report_epoch_o.json (CURRENT). Each pins source, normalized extracted content and its own archived PDF bytes.
