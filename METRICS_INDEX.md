# Semantic metrics lineage

| Artifact | Epoch | State | Supersedes |
| --- | --- | --- | --- |
| data/semantic_metrics_rules21.json | Rules 21 | Frozen historical projection; no site-attribution denominator | — |
| data/semantic_metrics_v2.json | C | SUPERSEDED | — |
| data/semantic_metrics_phase_f.json | F | CURRENT | data/semantic_metrics_v2.json |

The C and F artifacts retain their measured payloads. Reciprocal lineage fields
identify the current F epoch; supersession does not erase C or make the epochs
interchangeable. State-conditioned F timings are in data/latency_states_phase_h.json.
