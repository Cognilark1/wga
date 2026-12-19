package wga
import rego.v1

# Composition of authenticated Cedar appraisals and priced repair inputs.
# This is application policy for the real OPA baseline, not a new language.
known(costs) if {
    costs != null
    is_number(costs.settle_micro_usd)
    is_number(costs.rework_micro_usd)
    is_number(costs.admit_expected_micro_usd)
    is_number(costs.deny_expected_micro_usd)
    costs.settle_micro_usd >= 0
    costs.rework_micro_usd >= 0
    costs.admit_expected_micro_usd >= 0
    costs.deny_expected_micro_usd >= 0
}
costs := input.costs if { not object.get(input, "repair_options", false) }
valid_options if {
    is_array(input.repair_options)
    count(input.repair_options) > 0
    every option in input.repair_options { known(option); is_string(option.choice) }
    count({o.choice | some o in input.repair_options}) == count(input.repair_options)
}
ordered := sort([[o.settle_micro_usd + o.rework_micro_usd, o.choice, o] | some o in input.repair_options]) if { valid_options }
costs := ordered[0][2] if { valid_options }
costs := null if { object.get(input, "repair_options", false); not valid_options }
extra := {} if { not object.get(input, "repair_options", false) }
extra := {"repair_choice": costs.choice, "repair_total_micro_usd": costs.settle_micro_usd + costs.rework_micro_usd} if { valid_options }
extra := {"repair_choice": null, "repair_total_micro_usd": null} if { object.get(input, "repair_options", false); not valid_options }
break_even if {
    known(costs)
    repair := costs.settle_micro_usd + costs.rework_micro_usd
    repair < costs.admit_expected_micro_usd
    repair < costs.deny_expected_micro_usd
}
result := object.union({"decision": "DENY", "reason_code": input.reason_code, "missing_witness": input.missing, "break_even_holds": false}, extra) if {
    count(input.missing) > 0
    not break_even
}
result := {"decision": "ADMIT", "reason_code": null, "missing_witness": [], "break_even_holds": false} if {
    count(input.missing) == 0
}
result := object.union({"decision": "DEFER", "reason_code": input.reason_code, "missing_witness": input.missing, "break_even_holds": true}, extra) if {
    count(input.missing) > 0
    break_even
}
