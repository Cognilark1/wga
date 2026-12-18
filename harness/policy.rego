package wga
import rego.v1

# Composition of authenticated Cedar appraisals and priced repair inputs.
# This is application policy for the real OPA baseline, not a new language.
known_costs if {
    input.costs != null
    is_number(input.costs.settle_micro_usd)
    is_number(input.costs.rework_micro_usd)
    is_number(input.costs.admit_expected_micro_usd)
    is_number(input.costs.deny_expected_micro_usd)
    input.costs.settle_micro_usd >= 0
    input.costs.rework_micro_usd >= 0
    input.costs.admit_expected_micro_usd >= 0
    input.costs.deny_expected_micro_usd >= 0
}
break_even if {
    known_costs
    repair := input.costs.settle_micro_usd + input.costs.rework_micro_usd
    repair < input.costs.admit_expected_micro_usd
    repair < input.costs.deny_expected_micro_usd
}
result := {"decision": "DENY", "reason_code": input.reason_code, "missing_witness": input.missing, "break_even_holds": false} if {
    count(input.missing) > 0
    not break_even
}
result := {"decision": "ADMIT", "reason_code": null, "missing_witness": [], "break_even_holds": false} if {
    count(input.missing) == 0
}
result := {"decision": "DEFER", "reason_code": input.reason_code, "missing_witness": input.missing, "break_even_holds": true} if {
    count(input.missing) > 0
    break_even
}
