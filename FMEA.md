# Failure-class provenance for proposed minima

Status: analytical hazard analysis, not an observed deployment failure corpus.
Each predicate, TTL and threshold must be supplied and pinned by the deployment.
An absent source or calibration is never represented as an empirical result.
Every row requires an ablation and valid control before it can support a claim.

| failure_class | profile | proposed witness | reasoned failure prevented | validation / falsifier |
| --- | --- | --- | --- | --- |
| F-VOICE-01 | voice | w_mic_consent | Capturing microphone data without a valid request-bound consent grant. | Revoke consent; gate must block. |
| F-VOICE-02 | voice | w_ttft_budget | Treating an excessive or missing latency budget as sufficient. | Set ttft_budget=999999 under a stricter policy; must defer/deny. |
| F-VOICE-03 | voice | w_bargein_policy | Continuing audio/action output beyond the permitted interruption rule. | Remove interruption authorization; action cannot proceed. |
| F-VOICE-04 | voice | w_asr_version | Applying evidence generated under a different ASR artifact/configuration. | Swap pinned ASR digest; binding must fail. |
| F-RAG-01 | rag | w_retrieval_freshness | Acting on retrieval evidence outside its permitted age. | Appraise beyond TTL; STALE, never VERIFIED. |
| F-RAG-02 | rag | w_index_version | Joining retrieval evidence to an unrelated index version. | Change index commitment; replay must detect mismatch. |
| F-RAG-03 | rag | w_freshness_bound | Confusing an unbounded/unknown data-update interval with fresh knowledge. | Remove authenticated bound; cannot meet minimum. |
| F-RAG-04 | rag | w_chunk_provenance | Using a chunk without authenticated source and retrieval binding. | Substitute source/digest; must block. |
| F-CODE-01 | code | w_repo_commit | Testing/building a different repository state from the proposed change. | Swap commit digest; must block. |
| F-CODE-02 | code | w_diff_scope | Executing a change outside the authorized path/action scope. | Add out-of-scope path; predicate must reject. |
| F-CODE-03 | code | w_build_hash | Trusting a build artifact unrelated to the bound source/build inputs. | Swap artifact hash; replay must mismatch. |
| F-CODE-04 | code | w_test_run | Reusing passing test evidence from a different run or ignoring failing tests. | Wrong run nonce or failed result; cannot meet minimum. |
| F-BROWSER-01 | browser | w_origin | Sending an action to an unlisted origin. | Same-looking hostname with unauthorized origin; deny. |
| F-BROWSER-02 | browser | w_dom_snapshot | Acting on a DOM state different from the authorized target. | Replace snapshot commitment; mismatch. |
| F-BROWSER-03 | browser | w_credential_scope | Applying a credential outside the authenticated grant. | Wrong scope/expired lease; cannot admit. |
| F-FLEET-01 | fleet | w_concurrency_lease | Issuing work without a live concurrency reservation. | Reused lease generation; cannot admit. |
| F-FLEET-02 | fleet | w_cost_envelope | Executing beyond a pinned cost/resource envelope. | Exceed cap under valid cost evidence; deny. |
| F-FLEET-03 | fleet | w_quota_ref | Treating an unrelated or spent quota allocation as available. | Wrong allocation nonce; cannot admit. |
| F-REG-01 | regulated | w_human_signoff | Reusing or fabricating approval for a different action. | Missing/reused challenge nonce; invalid. |
| F-REG-02 | regulated | w_modelcard_version | Using a modelcard declaration unrelated to the deployed artifact/version. | Version/digest mismatch; block. |
| F-REG-03 | regulated | w_jurisdiction | Applying a policy calibrated for a different legal scope. | Inconsistent jurisdiction binding; block. |
| F-REG-04 | regulated | w_retention_class | Claiming retention without an authenticated applicable retention policy. | Wrong policy/class or missing reference; defer/deny. |

Shared hazards: resolver impersonation, mint-authority substitution, correlated
origins, stale/future time evidence, dropped records and parent-history rewrite.
They require the cross-profile D6/D8/D9/D10 tests, not duplicate domain minima.
Empirical calibration, completeness against unknown hazards and customer
economic benefit remain unmeasured.
